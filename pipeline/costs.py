"""Config-driven per-order fee and slippage calculations for research backtests."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import math

import yaml

from . import paths

CONFIG = paths.ROOT / "config" / "costs.yaml"
EXPECTED_BROKERAGE_MODELS = ("flat_20", "zerodha_style", "upstox_style", "ats_style")


class CostConfigError(ValueError):
    """Missing, null, or unsupported cost configuration."""


@dataclass(frozen=True)
class BrokerageModel:
    name: str
    kind: str
    flat_per_order: float | None = None
    pct: float | None = None
    pct_cap: float | None = None


@dataclass(frozen=True)
class CostConfig:
    txn_pct: float
    sebi_per_crore: float
    gst_pct: float
    stamp_pct: float
    ctt_pct: float
    slippage_bps_grid: tuple[float, ...]
    brokerage_models: tuple[BrokerageModel, ...]


def _required_number(mapping: dict, key: str, context: str) -> float:
    if key not in mapping or mapping[key] is None:
        raise CostConfigError(f"{context}.{key} is missing or null")
    value = mapping[key]
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
        raise CostConfigError(f"{context}.{key} must be a finite number")
    if float(value) < 0:
        raise CostConfigError(f"{context}.{key} must be nonnegative")
    return float(value)


def load_costs(path: Path = CONFIG) -> CostConfig:
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise CostConfigError(f"cannot load costs config {path}: {exc}") from exc
    if not isinstance(raw, dict):
        raise CostConfigError("costs.yaml must contain a mapping")
    # Reject null inputs without consulting any legacy brokerage.model field.
    def find_null(value, prefix="costs"):
        if value is None:
            return prefix
        if isinstance(value, dict):
            for key, child in value.items():
                found = find_null(child, f"{prefix}.{key}")
                if found:
                    return found
        elif isinstance(value, list):
            for index, child in enumerate(value):
                found = find_null(child, f"{prefix}[{index}]")
                if found:
                    return found
        return None
    null_path = find_null(raw)
    if null_path:
        raise CostConfigError(f"{null_path} is null")

    statutory = raw.get("statutory")
    if not isinstance(statutory, dict):
        raise CostConfigError("statutory must be a mapping")
    aliases = {"txn_pct": "exchange_txn_pct", "sebi_per_crore": "sebi_per_crore",
               "gst_pct": "gst_pct", "stamp_pct": "stamp_pct_buy", "ctt_pct": "ctt_pct_sell"}
    rates = {target: _required_number(statutory, source, "statutory")
             for target, source in aliases.items()}
    grid_key = "slippage_bps_grid"
    if grid_key not in raw or not isinstance(raw[grid_key], list) or not raw[grid_key]:
        raise CostConfigError("slippage_bps_grid must be a nonempty list")
    slip_grid = tuple(_required_number({"value": value}, "value", f"slippage_bps_grid[{i}]")
                      for i, value in enumerate(raw[grid_key]))
    models_raw = raw.get("brokerage_models")
    if not isinstance(models_raw, dict):
        raise CostConfigError("brokerage_models must be a mapping")
    absent = set(EXPECTED_BROKERAGE_MODELS) - set(models_raw)
    if absent:
        raise CostConfigError(f"brokerage_models missing required model(s): {', '.join(sorted(absent))}")
    models = []
    for name in EXPECTED_BROKERAGE_MODELS:
        item = models_raw[name]
        if not isinstance(item, dict):
            raise CostConfigError(f"brokerage_models.{name} must be a mapping")
        kind = item.get("type")
        if kind not in ("flat", "min_flat_pct", "pct"):
            raise CostConfigError(f"brokerage_models.{name}.type must be flat, min_flat_pct, or pct")
        if kind == "flat":
            model = BrokerageModel(name, kind, flat_per_order=_required_number(item, "flat_per_order", name))
        elif kind == "min_flat_pct":
            model = BrokerageModel(name, kind,
                                   flat_per_order=_required_number(item, "flat_per_order", name),
                                   pct_cap=_required_number(item, "pct_cap", name))
        else:
            model = BrokerageModel(name, kind, pct=_required_number(item, "pct", name))
        models.append(model)
    return CostConfig(**rates, slippage_bps_grid=slip_grid, brokerage_models=tuple(models))


def brokerage_amount(model: BrokerageModel, turnover: float) -> float:
    turnover = float(turnover)
    if not math.isfinite(turnover) or turnover < 0:
        raise ValueError("turnover must be finite and nonnegative")
    if model.kind == "flat":
        assert model.flat_per_order is not None
        return model.flat_per_order
    if model.kind == "min_flat_pct":
        assert model.flat_per_order is not None and model.pct_cap is not None
        return min(model.flat_per_order, model.pct_cap / 100 * turnover)
    if model.kind == "pct":
        assert model.pct is not None
        return model.pct / 100 * turnover
    raise CostConfigError(f"unsupported brokerage type {model.kind}")


def order_fees(config: CostConfig, model: BrokerageModel, side: str, turnover: float) -> dict[str, float]:
    side = side.upper()
    if side not in ("BUY", "SELL"):
        raise ValueError("side must be BUY or SELL")
    turnover = float(turnover)
    brokerage = brokerage_amount(model, turnover)
    txn = config.txn_pct / 100 * turnover
    sebi = config.sebi_per_crore / 1e7 * turnover
    gst = config.gst_pct / 100 * (brokerage + txn + sebi)
    stamp = config.stamp_pct / 100 * turnover if side == "BUY" else 0.0
    ctt = config.ctt_pct / 100 * turnover if side == "SELL" else 0.0
    return {"brokerage": brokerage, "txn": txn, "sebi": sebi, "gst": gst,
            "stamp": stamp, "ctt": ctt,
            "total": brokerage + txn + sebi + gst + stamp + ctt}


def slippage_cost(turnover: float, bps: float) -> float:
    return float(turnover) * float(bps) / 10000
