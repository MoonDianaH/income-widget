"""Configuration management — extracted from widget.py, no tkinter dependency."""
import json
import os

CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")

DEFAULT_CONFIG = {
    "theme": "dark",
    "monthly_income": 15000.0,
    "is_new_hire": False,
    "month_start_day": 1,
    "work_start": "09:00",
    "work_end": "18:00",
    "lunch_start": "12:00",
    "lunch_end": "13:00",
    "payday": 15,
}


class ConfigManager:
    @staticmethod
    def load():
        if os.path.exists(CONFIG_PATH):
            try:
                with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                    data = json.load(f)
                cfg = dict(DEFAULT_CONFIG)
                cfg.update(data)
                return cfg
            except (json.JSONDecodeError, ValueError):
                return dict(DEFAULT_CONFIG)
        return dict(DEFAULT_CONFIG)

    @staticmethod
    def save(cfg):
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(cfg, f, ensure_ascii=False, indent=2)
