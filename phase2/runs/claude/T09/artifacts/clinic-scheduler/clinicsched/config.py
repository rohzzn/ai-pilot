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
            # safe_load builds plain data only. The full loader that was used here before also builds arbitrary
            # Python objects from tags such as !!python/object/apply, which lets a config file run code. That is
            # true of every PyYAML version, so upgrading the package alone does not close it.
            cfg.update(yaml.safe_load(f) or {})
    else:
        with open(path, encoding='utf-8') as f:
            cfg.update(json.load(f))
    return cfg
