import json
import os

class SettingsManager:
    def __init__(self, config_path="config/default_config.json"):
        self.config_path = config_path
        self.settings = self.load_settings()

    def load_settings(self):
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                return json.load(f)
        return {
            "sensitivity": 1.5,
            "pinch_threshold": 30,
            "scroll_speed": 3,
            "toggle_hotkey": "alt+g"
        }

    def get(self, key, default=None):
        return self.settings.get(key, default)

    def save_settings(self):
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
        with open(self.config_path, 'w') as f:
            json.dump(self.settings, f, indent=4)
