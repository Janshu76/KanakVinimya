"""Validate contract facts and normalize quoted prices to fine-gram prices."""
from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd
import yaml


class ContractNotVerified(ValueError):
    """Raised when normalization depends on an unverified contract fact."""


@dataclass(frozen=True)
class ContractSpec:
    lot_grams: float
    quote_grams: float | None
    purity: float | None
    verified: bool
    spec_applies_from_expiry: pd.Timestamp | None = None


def load_contracts(path: Path) -> dict[str, ContractSpec]:
    """Load typed specifications; reject malformed or incomplete config shape."""
    try:
        raw: Any = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise ValueError(f"cannot load contract config {path}: {exc}") from exc
    if not isinstance(raw, dict) or not isinstance(raw.get("contracts"), dict):
        raise ValueError("contract config must contain a contracts mapping")
    result: dict[str, ContractSpec] = {}
    for symbol, item in raw["contracts"].items():
        if not isinstance(item, dict):
            raise ValueError(f"{symbol}: contract spec must be a mapping")
        lot, quote, purity, verified = (item.get(k) for k in ("lot_grams", "quote_grams", "purity", "verified"))
        if isinstance(lot, bool) or not isinstance(lot, (int, float)) or lot <= 0:
            raise ValueError(f"{symbol}: lot_grams must be a positive number")
        if quote is not None and (isinstance(quote, bool) or not isinstance(quote, (int, float)) or quote <= 0):
            raise ValueError(f"{symbol}: quote_grams must be a positive number or null")
        if purity is not None and (isinstance(purity, bool) or not isinstance(purity, (int, float)) or not 0 < purity <= 1):
            raise ValueError(f"{symbol}: purity must be a fraction in (0, 1], not a percentage")
        if not isinstance(verified, bool):
            raise ValueError(f"{symbol}: verified must be true or false")
        applies_raw = item.get("spec_applies_from_expiry")
        applies = None
        if applies_raw is not None:
            applies = pd.to_datetime(applies_raw, errors="coerce")
            if pd.isna(applies):
                raise ValueError(f"{symbol}: spec_applies_from_expiry must be a valid date or null")
            applies = pd.Timestamp(applies).normalize()
        result[str(symbol)] = ContractSpec(float(lot), float(quote) if quote is not None else None,
                                           float(purity) if purity is not None else None, verified, applies)
    return result


def price_per_fine_gram(price: float, quote_grams: float, purity: float) -> float:
    """Convert a quoted price to fine-gold grams using fractional purity."""
    if quote_grams <= 0 or not 0 < purity <= 1:
        raise ValueError("quote_grams must be positive and purity must be a fraction in (0, 1]")
    return price / (quote_grams * purity)


def normalize_frame(df: pd.DataFrame, contracts: dict[str, ContractSpec]) -> pd.DataFrame:
    """Add fine-price values to traded rows after verifying every used contract."""
    out = df.copy()
    out["fine_price_per_gram"] = float("nan")
    for symbol in sorted(set(out.symbol)):
        if symbol not in contracts:
            raise ValueError(f"{symbol}: missing contract specification")
        spec = contracts[symbol]
        if not spec.verified:
            raise ContractNotVerified(f"{symbol}: verified must be true; confirm quote_grams and purity against MCX")
        missing = [name for name, value in (("quote_grams", spec.quote_grams), ("purity", spec.purity)) if value is None]
        if missing:
            raise ContractNotVerified(f"{symbol}: missing verified fact(s): {', '.join(missing)}")
        mask = (out.symbol == symbol) & out.traded.astype(bool)
        out.loc[mask, "fine_price_per_gram"] = out.loc[mask, "close"].map(
            lambda price: price_per_fine_gram(float(price), spec.quote_grams, spec.purity))
    return out


def report_legacy_spec_warnings(df: pd.DataFrame, contracts: dict[str, ContractSpec]) -> None:
    """Warn when a pre-February-2027 expiry predates the configured spec coverage."""
    cutoff = pd.Timestamp("2027-02-01")
    older = df[(df.symbol.str.startswith("GOLD")) & (pd.to_datetime(df.expiry) < cutoff)]
    for symbol, expiry in sorted(set(zip(older.symbol, pd.to_datetime(older.expiry).dt.normalize()))):
        spec = contracts.get(symbol)
        applies = spec.spec_applies_from_expiry if spec is not None else None
        if applies is not None and expiry < applies:
            print(f"[WARN] {symbol} expiry {expiry.date()}: spec document has not been checked for this expiry")


def normalize_file(input_path: Path, config_path: Path, output_path: Path) -> int:
    try:
        df = pd.read_parquet(input_path)
        contracts = load_contracts(config_path)
        report_legacy_spec_warnings(df, contracts)
        result = normalize_frame(df, contracts)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        result.to_parquet(output_path, index=False)
        print(f"Saved normalized data -> {output_path}")
        return 0
    except (ValueError, OSError, KeyError) as exc:
        print(f"Normalization failed: {exc}")
        return 1


def main() -> int:
    if len(sys.argv) != 4:
        print("Usage: python -m pipeline.normalize INPUT.parquet CONFIG.yaml OUTPUT.parquet")
        return 2
    return normalize_file(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))


if __name__ == "__main__":
    sys.exit(main())
