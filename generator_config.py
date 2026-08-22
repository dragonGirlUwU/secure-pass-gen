"""Configuration objects for password generation workflows."""

from dataclasses import dataclass, field


@dataclass
class GeneratorConfig:
    """Mutable settings shared by command-line and library callers."""

    length: int = 12
    use_digits: bool = True
    use_special: bool = True
    count: int = 1
    group_size: int = 4
    separator: str = "-"
    metadata: bool = False
    tags: list = field(default_factory=list)

    def validate(self):
        """Return all configuration errors without raising immediately."""
        errors = []
        if self.length < 4:
            errors.append("length must be at least 4")
        if self.count < 1:
            errors.append("count must be at least 1")
        if self.group_size < 1:
            errors.append("group_size must be at least 1")
        if len(self.separator) > 3:
            errors.append("separator must contain at most 3 characters")
        return errors

    def ensure_valid(self):
        """Raise one descriptive exception when settings are invalid."""
        errors = self.validate()
        if errors:
            raise ValueError("Invalid generator configuration: " + "; ".join(errors))
        return self

    def copy_with(self, **changes):
        """Create a validated copy with selected fields replaced."""
        values = {
            "length": self.length,
            "use_digits": self.use_digits,
            "use_special": self.use_special,
            "count": self.count,
            "group_size": self.group_size,
            "separator": self.separator,
            "metadata": self.metadata,
            "tags": list(self.tags),
        }
        values.update(changes)
        return GeneratorConfig(**values).ensure_valid()

    def to_dict(self):
        """Serialize settings into a JSON-friendly dictionary."""
        return {
            "length": self.length,
            "use_digits": self.use_digits,
            "use_special": self.use_special,
            "count": self.count,
            "group_size": self.group_size,
            "separator": self.separator,
            "metadata": self.metadata,
            "tags": list(self.tags),
        }
