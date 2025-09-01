"""
Configuration management for the Insulin Calculator project.
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Configuration manager for the Insulin Calculator project."""

    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize configuration.

        Args:
            config_path: Path to the configuration file. If None, uses default.
        """
        self.config_path = config_path or "config/config.yaml"
        self._config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        try:
            with open(self.config_path, "r", encoding="utf-8") as file:
                config = yaml.safe_load(file)
            return config or {}
        except FileNotFoundError:
            print(
                f"Warning: Configuration file {self.config_path} not found. Using defaults."
            )
            return self._get_default_config()
        except yaml.YAMLError as e:
            print(f"Error parsing configuration file: {e}")
            return self._get_default_config()

    def _get_default_config(self) -> Dict[str, Any]:
        """Get default configuration values."""
        return {
            "data": {
                "raw_path": "data/raw",
                "processed_path": "data/processed",
                "interim_path": "data/interim",
                "external_path": "data/external",
            },
            "model": {
                "save_path": "results/models",
                "version": "1.0.0",
                "random_state": 42,
                "test_size": 0.2,
                "validation_size": 0.1,
            },
            "logging": {
                "level": "INFO",
                "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                "file": "logs/insulin_calculator.log",
            },
        }

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value by key.

        Args:
            key: Configuration key (supports dot notation like 'data.raw_path')
            default: Default value if key not found

        Returns:
            Configuration value
        """
        keys = key.split(".")
        value = self._config

        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default

    def get_path(self, key: str) -> Path:
        """
        Get configuration path and ensure it exists.

        Args:
            key: Configuration key for path

        Returns:
            Path object
        """
        path_str = self.get(key)
        if not path_str:
            raise ValueError(f"Path configuration '{key}' not found")

        path = Path(path_str)
        path.mkdir(parents=True, exist_ok=True)
        return path

    def reload(self) -> None:
        """Reload configuration from file."""
        self._config = self._load_config()


# Global configuration instance
config = Config()


def get_config() -> Config:
    """Get the global configuration instance."""
    return config

