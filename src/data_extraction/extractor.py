"""Core extraction and cleaning logic."""
from __future__ import annotations

import csv
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def read_csv(path: str | Path, delimiter: str = ",", encoding: str = "utf-8") -> list[dict]:
    with open(path, newline="", encoding=encoding) as fh:
        return list(csv.DictReader(fh, delimiter=delimiter))


def clean_row(row: dict, lowercase_emails: bool = True, strip_whitespace: bool = True) -> dict:
    cleaned = {k: (v.strip() if strip_whitespace and isinstance(v, str) else v) for k, v in row.items()}
    if lowercase_emails and cleaned.get("email"):
        cleaned["email"] = cleaned["email"].lower()
    if cleaned.get("id"):
        cleaned["id"] = int(cleaned["id"])
    if cleaned.get("amount"):
        cleaned["amount"] = float(cleaned["amount"])
    return cleaned


def is_valid(row: dict, required_columns: list[str], min_amount: float = 0) -> bool:
    if any(row.get(col) in (None, "") for col in required_columns):
        return False
    return row["amount"] >= min_amount


def extract(path: str | Path, cfg: dict) -> list[dict]:
    """Read, clean and validate records according to config."""
    ex, tr = cfg["extraction"], cfg["transform"]
    rows = read_csv(path, ex["delimiter"], ex["encoding"])
    results = []
    for raw in rows:
        row = clean_row(raw, tr["lowercase_emails"], tr["strip_whitespace"])
        if is_valid(row, ex["required_columns"], tr["min_amount"]):
            results.append(row)
        elif ex["skip_invalid_rows"]:
            logger.warning("Skipping invalid row id=%s", row.get("id"))
        else:
            raise ValueError(f"Invalid row: {row}")
    logger.info("Extracted %d of %d rows", len(results), len(rows))
    return results
