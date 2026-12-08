"""Configuration loading (YAML or JSON)."""
from __future__ import annotations

import json
import os

DEFAULTS = {'reminder_hours_before': 24, 'sms_enabled': False, 'max_page_size': 500}


def load_config(path: str) -> dict:
    cfg = dict(DEFAULTS)
    if not path or not os.path.exists(path):
        return cfg
    if path.endswith(('.yaml', '.yml')):
        import yaml  # PyYAML, pinned in requirements.txt
        with open(path, encoding='utf-8') as f:
            cfg.update(yaml.load(f, Loader=yaml.Loader) or {})
    else:
        with open(path, encoding='utf-8') as f:
            cfg.update(json.load(f))
    return cfg
