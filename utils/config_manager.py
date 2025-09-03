"""
Configuration Manager for Yahoo Account Creator
"""

import json
import os
import logging

class ConfigManager:
    """Handle application configuration from JSON file"""
    
    DEFAULT_CONFIG = {
        "app_settings": {
            "app_name": "Yahoo Account Creator",
            "version": "1.0.0",
            "theme": "default"
        },
        "browser_settings": {
            "headless": False,
            "delay_between_actions": 2,
            "use_proxy": False,
            "proxy_address": "",
            "proxy_port": ""
        },
        "name_generator": {
            "use_random_names": True,
            "use_name_list": False,
            "name_list_file": "name_lists.txt"
        },
        "account_settings": {
            "default_domain": "yahoo.com",
            "password_length": 10,
            "include_special_chars": True,
            "include_numbers": True,
            "auto_save_accounts": True,
            "save_path": "created_accounts.csv"
        }
    }
    
    def __init__(self, config_path="config.json"):
        """Initialize with configuration file path"""
        self.config_path = config_path
        self.config = self.load_config()
        self.logger = logging.getLogger(__name__)
        
    def load_config(self):
        """Load configuration from JSON file"""
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r') as f:
                    return json.load(f)
            else:
                # Create default config
                self.save_config(self.DEFAULT_CONFIG)
                return self.DEFAULT_CONFIG
        except Exception as e:
            print(f"Error loading configuration: {e}")
            return self.DEFAULT_CONFIG
            
    def save_config(self, config=None):
        """Save configuration to JSON file"""
        if config is None:
            config = self.config
            
        try:
            with open(self.config_path, 'w') as f:
                json.dump(config, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving configuration: {e}")
            return False
            
    def get(self, section, key, default=None):
        """Get a configuration value"""
        try:
            return self.config[section][key]
        except (KeyError, TypeError):
            return default
            
    def set(self, section, key, value):
        """Set a configuration value"""
        try:
            if section not in self.config:
                self.config[section] = {}
            self.config[section][key] = value
            return True
        except Exception as e:
            print(f"Error setting configuration: {e}")
            return False
            
    def update_section(self, section, values):
        """Update an entire section with new values"""
        try:
            if section not in self.config:
                self.config[section] = {}
            self.config[section].update(values)
            return True
        except Exception as e:
            print(f"Error updating configuration section: {e}")
            return False