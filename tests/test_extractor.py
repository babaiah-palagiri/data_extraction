from pathlib import Path

import pytest

from data_extraction.config_loader import load_config
from data_extraction.extractor import clean_row, extract, is_valid

SAMPLE = Path(__file__).resolve().parents[1] / "data" / "sample" / "customers.csv"


@pytest.fixture
def cfg():
    return load_config()


def test_clean_row_strips_and_lowercases():
    row = clean_row({"id": "1", "name": "  Asha ", "email": "A@B.COM", "amount": "10.5"})
    assert row == {"id": 1, "name": "Asha", "email": "a@b.com", "amount": 10.5}


def test_is_valid_rejects_missing_email():
    row = {"id": 4, "name": "Rahul", "email": "", "amount": 980.0}
    assert not is_valid(row, ["id", "name", "email", "amount"])


def test_is_valid_rejects_negative_amount():
    row = {"id": 3, "name": "Meera", "email": "m@x.com", "amount": -50.0}
    assert not is_valid(row, ["id", "name", "email", "amount"], min_amount=0)


def test_extract_sample_file(cfg):
    records = extract(SAMPLE, cfg)
    assert [r["id"] for r in records] == [1, 2, 5]
    assert records[0]["email"] == "asha.rao@example.com"


def test_extract_raises_when_not_skipping(cfg):
    cfg["extraction"]["skip_invalid_rows"] = False
    with pytest.raises(ValueError):
        extract(SAMPLE, cfg)
