"""Configuration loader with profile support (dev / full)."""
from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any, Optional

import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG_PATH = PROJECT_ROOT / "config.yaml"


def _deep_merge(base: dict, override: dict) -> dict:
    out = deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = _deep_merge(out[key], value)
        else:
            out[key] = value
    return out


def load_config(path: Optional[Path] = None, profile: Optional[str] = None) -> dict[str, Any]:
    """Load config.yaml, optionally applying a profile ('dev' or 'full').

    Path values under ``paths`` are resolved to absolute paths from the project root.
    """
    path = Path(path) if path else DEFAULT_CONFIG_PATH
    if not path.is_file():
        raise FileNotFoundError(f"Config file not found: {path}")
    with path.open("r", encoding="utf-8") as fh:
        cfg = yaml.safe_load(fh) or {}

    profiles = cfg.pop("profiles", {}) or {}
    if profile:
        if profile not in profiles:
            raise ValueError(f"Unknown profile '{profile}'. Available: {sorted(profiles)}")
        cfg = _deep_merge(cfg, profiles[profile])
    cfg["active_profile"] = profile or "default"

    cfg["paths"] = {k: str((PROJECT_ROOT / v).resolve()) for k, v in cfg.get("paths", {}).items()}
    cfg["project_root"] = str(PROJECT_ROOT)
    return cfg
