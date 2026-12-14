"""Central definitions and deterministic discovery for pipeline data folders."""
from __future__ import annotations

import hashlib
import re
from datetime import date, datetime
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = ROOT / "data"
RAW_DIR = DATA_ROOT / "raw"                 # MCX bhavcopy source files (read-only)
REFERENCE_DIR = DATA_ROOT / "reference"     # MCX date-wise report (read-only)
INTERIM_DIR = DATA_ROOT / "interim"         # validated per-day cache
PROCESSED_DIR = DATA_ROOT / "processed"     # derived outputs
FINAL_TEST_DIR = DATA_ROOT / "final_test"   # explicitly authorized sealed-period outputs
DEVELOPMENT_END = date(2026, 11, 30)

# Existing user folders remain in place and participate in discovery.
EXTRA_BHAVCOPY_DIRS = (DATA_ROOT / "refrence_datewise", DATA_ROOT / "raw_json")
BHAVCOPY_DIRS = (RAW_DIR, *EXTRA_BHAVCOPY_DIRS)
DATA_SEARCH_DIRS = (RAW_DIR, REFERENCE_DIR, INTERIM_DIR, PROCESSED_DIR, *EXTRA_BHAVCOPY_DIRS)
REFERENCE_SEARCH_DIRS = DATA_SEARCH_DIRS


class DiscoveryError(ValueError):
    """A required input was missing, ambiguous, or invalid."""

    exit_code = 2


def _unique_paths(paths):
    seen = set()
    result = []
    for path in paths:
        resolved = Path(path).resolve()
        if resolved not in seen:
            seen.add(resolved)
            result.append(Path(path))
    return tuple(result)


def discover_files(pattern: str, folders=DATA_SEARCH_DIRS) -> list[Path]:
    found = set()
    for folder in _unique_paths(folders):
        if folder.is_dir():
            found.update(p.resolve() for p in folder.rglob(pattern) if p.is_file())
    return sorted(found, key=lambda p: str(p).casefold())


def discover_reference(override: Path | None = None) -> Path:
    """Choose exactly one report, validating its required columns."""
    if override is not None:
        chosen = Path(override).expanduser()
        if not chosen.is_file():
            raise DiscoveryError(f"Reference report does not exist: {chosen}")
    else:
        matches = discover_files("*DateWise*Detail_report*.xls", REFERENCE_SEARCH_DIRS)
        if not matches:
            searched = ", ".join(str(p) for p in _unique_paths(REFERENCE_SEARCH_DIRS))
            raise DiscoveryError(f"No DateWise Detail report found; searched: {searched}")
        if len(matches) > 1:
            raise DiscoveryError("Multiple DateWise Detail reports found:\n" + "\n".join(map(str, matches)))
        chosen = matches[0]
    try:
        import pandas as pd
        from io import StringIO
        tables = pd.read_html(StringIO(chosen.read_text(encoding="utf-8", errors="replace")))
        required = {"Instrument", "Date", "Commodity", "Traded Contract (Lots)", "Total Value (Lakhs)"}
        if not any(required.issubset(set(table.columns)) for table in tables):
            columns = [list(table.columns) for table in tables]
            raise DiscoveryError(f"Invalid reference report {chosen}: expected columns {sorted(required)}; found {columns}")
    except DiscoveryError:
        raise
    except Exception as exc:
        raise DiscoveryError(f"Invalid reference report {chosen}: could not read expected columns ({type(exc).__name__}: {exc})") from exc
    print(f"Reference report chosen: {chosen}")
    return chosen


def discover_bhavcopies(folders=BHAVCOPY_DIRS) -> tuple[list[Path], dict[Path, int]]:
    """Return all discovered bhavcopies and an inventory count per folder."""
    dirs = _unique_paths(folders)
    inventory = {folder: len(discover_files("BhavCopy*.xls", (folder,))) for folder in dirs}
    files = discover_files("BhavCopy*.xls", dirs)
    return files, inventory


def print_bhavcopy_inventory(folders=BHAVCOPY_DIRS) -> tuple[list[Path], dict[Path, int]]:
    files, inventory = discover_bhavcopies(folders)
    print("Bhavcopy inventory:")
    for folder, count in inventory.items():
        print(f"  {folder}: {count}")
    print(f"  total unique files: {len(files)}")
    return files, inventory


def bhavcopy_filename_date(path: Path):
    """Return the filename's ddmmyyyy date without opening the file."""
    match = re.search(r"(\d{2})(\d{2})(\d{4})", Path(path).stem)
    if not match:
        raise DiscoveryError(f"no ddmmyyyy date in file name {Path(path).name}")
    day, month, year = map(int, match.groups())
    try:
        return datetime(year, month, day).date()
    except ValueError as exc:
        raise DiscoveryError(f"invalid ddmmyyyy date in file name {Path(path).name}") from exc


class _DateColumnParser(HTMLParser):
    """Read only the Date header and date-cell text from an HTML bhavcopy."""
    def __init__(self):
        super().__init__()
        self.in_row = False
        self.in_cell = False
        self.cell_tag = ""
        self.capture_cell = False
        self.row = []
        self.cell_chunks = []
        self.date_column = None
        self.date_text = None

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.in_row = True
            self.row = []
        elif self.in_row and tag in ("td", "th"):
            self.in_cell = True
            self.cell_tag = tag
            self.cell_chunks = []
            self.capture_cell = self.date_column is None or len(self.row) == self.date_column

    def handle_data(self, data):
        if self.in_cell and self.capture_cell:
            self.cell_chunks.append(data)

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.in_cell:
            text = " ".join("".join(self.cell_chunks).split())
            index = len(self.row)
            self.row.append(text if self.date_column is None or index == self.date_column else "")
            if self.date_column is None and text.casefold() == "date":
                self.date_column = index
            elif self.date_column is not None and index == self.date_column and self.date_text is None:
                self.date_text = text
            self.in_cell = False
        elif tag == "tr" and self.in_row:
            self.in_row = False


def sealed_file_metadata(path: Path) -> dict:
    """Return only sealed-file metadata and a filename-vs-content date check.

    The parser retains only header text and the Date cell. It never extracts or
    stores prices, quantities, signals, or P&L from a sealed file.
    """
    path = Path(path)
    expected = bhavcopy_filename_date(path)
    digest = hashlib.sha256()
    parser = _DateColumnParser()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
            parser.feed(chunk.decode("utf-8", errors="ignore"))
    raw_date = parser.date_text
    try:
        actual = datetime.strptime(raw_date, "%d %b %Y").date() if raw_date else None
    except ValueError:
        actual = None
    return {"filename_date": expected, "inside_date": actual,
            "date_matches": actual == expected, "sha256": digest.hexdigest()}


def split_development_and_sealed(files):
    """Classify inputs by filename date; only development paths are analysed."""
    development, sealed = [], []
    cutoff = DEVELOPMENT_END
    for path in sorted((Path(item) for item in files), key=lambda p: str(p).casefold()):
        (development if bhavcopy_filename_date(path) <= cutoff else sealed).append(path)
    return development, sealed
