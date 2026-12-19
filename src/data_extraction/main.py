"""Entry point:  python -m data_extraction.main  (run from the src/ folder or with PYTHONPATH=src)."""
from __future__ import annotations

import json
import logging.config
from pathlib import Path

import yaml

from data_extraction.config_loader import PROJECT_ROOT, load_config
from data_extraction.extractor import extract


def setup_logging() -> None:
    (PROJECT_ROOT / "logs").mkdir(exist_ok=True)
    with open(PROJECT_ROOT / "config" / "logging.yaml", encoding="utf-8") as fh:
        cfg = yaml.safe_load(fh)
    cfg["handlers"]["file"]["filename"] = str(PROJECT_ROOT / "logs" / "app.log")
    logging.config.dictConfig(cfg)


def main() -> None:
    setup_logging()
    cfg = load_config()
    input_file = PROJECT_ROOT / cfg["env"]["input_dir"] / "customers.csv"
    output_dir = PROJECT_ROOT / cfg["env"]["output_dir"]
    output_dir.mkdir(parents=True, exist_ok=True)

    records = extract(input_file, cfg)
    out_path = output_dir / cfg["output"]["filename"]
    out_path.write_text(json.dumps(records, indent=cfg["output"]["indent"]), encoding="utf-8")
    logging.getLogger(__name__).info("Wrote %s", out_path)


if __name__ == "__main__":
    main()
