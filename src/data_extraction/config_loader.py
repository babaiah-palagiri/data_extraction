"""Load settings from config/config.yaml, config/config.local.yaml and .env."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_DIR = PROJECT_ROOT / "config"


def _deep_merge(base: dict, override: dict) -> dict:
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            _deep_merge(base[key], value)
        else:
            base[key] = value
    return base


def load_config() -> dict[str, Any]:
    """Return merged config: config.yaml <- config.local.yaml <- environment vars."""
    load_dotenv(PROJECT_ROOT / ".env")

    with open(CONFIG_DIR / "config.yaml", encoding="utf-8") as fh:
        config = yaml.safe_load(fh)

    local = CONFIG_DIR / "config.local.yaml"
    if local.exists():
        with open(local, encoding="utf-8") as fh:
            _deep_merge(config, yaml.safe_load(fh) or {})

    config["env"] = {
        "app_env": os.getenv("APP_ENV", "development"),
        "log_level": os.getenv("LOG_LEVEL", "INFO"),
        "api_base_url": os.getenv("API_BASE_URL"),
        "api_key": os.getenv("API_KEY"),  # never log this
        "input_dir": os.getenv("INPUT_DIR", "data/sample"),
        "output_dir": os.getenv("OUTPUT_DIR", "data/processed"),
    }
    return config
