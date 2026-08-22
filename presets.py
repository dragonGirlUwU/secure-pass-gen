"""Named password-generation presets for common security policies."""

from dataclasses import dataclass


@dataclass(frozen=True)
class PasswordPreset:
    """Configuration describing one password policy."""

    name: str
    length: int
    use_digits: bool = True
    use_special: bool = True
    description: str = ""

    def as_options(self):
        """Return options compatible with the generator function."""
        return {
            "length": self.length,
            "use_digits": self.use_digits,
            "use_special": self.use_special,
        }


PRESETS = {
    "short": PasswordPreset(
        "short", 12, True, True, "Compact password for everyday accounts."
    ),
    "standard": PasswordPreset(
        "standard", 20, True, True, "Balanced default for most services."
    ),
    "long": PasswordPreset(
        "long", 32, True, True, "Long password for important accounts."
    ),
    "letters": PasswordPreset(
        "letters", 20, False, False, "Letters-only password for restricted systems."
    ),
    "numeric": PasswordPreset(
        "numeric", 16, True, False, "Alphanumeric password without punctuation."
    ),
}


def list_presets():
    """Return presets in stable display order."""
    return list(PRESETS.values())


def get_preset(name):
    """Get a named preset or raise a useful error."""
    try:
        return PRESETS[name]
    except KeyError as error:
        available = ", ".join(sorted(PRESETS))
        raise ValueError(f"Unknown preset '{name}'. Available: {available}") from error


def describe_presets():
    """Build human-readable lines for a CLI help screen."""
    return [f"{preset.name}: {preset.description}" for preset in list_presets()]
