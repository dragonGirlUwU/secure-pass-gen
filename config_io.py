"""JSON configuration persistence for repeatable generator runs."""

import json
from pathlib import Path

from generator_config import GeneratorConfig


DEFAULT_CONFIG = GeneratorConfig()


def config_from_dict(data):
    """Build validated settings from a decoded JSON object."""
    if not isinstance(data, dict):
        raise ValueError("Configuration root must be an object.")
    allowed = {
        "length", "use_digits", "use_special", "count",
        "group_size", "separator", "metadata", "tags",
    }
    unknown = sorted(set(data) - allowed)
    if unknown:
        raise ValueError("Unknown configuration fields: " + ", ".join(unknown))
    return GeneratorConfig(**data).ensure_valid()


def load_config(path):
    """Load a configuration file and return validated settings."""
    source = Path(path)
    try:
        payload = json.loads(source.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return GeneratorConfig()
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON configuration: {error}") from error
    return config_from_dict(payload)


def save_config(config, path):
    """Write validated settings as readable JSON."""
    config.ensure_valid()
    destination = Path(path)
    destination.write_text(
        json.dumps(config.to_dict(), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return destination


def merge_config(config, overrides):
    """Apply only non-None override values to existing settings."""
    changes = {key: value for key, value in overrides.items() if value is not None}
    return config.copy_with(**changes)


def config_template():
    """Return a template suitable for documentation or first-run setup."""
    return DEFAULT_CONFIG.to_dict()
