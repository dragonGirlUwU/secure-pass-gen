"""Batch generation helpers for producing multiple passwords."""

from dataclasses import dataclass

from passgen import generate_password


@dataclass(frozen=True)
class GeneratedPassword:
    """One generated value with its position in a batch."""

    index: int
    value: str
    length: int

    def as_dict(self):
        """Return a serializable representation of this result."""
        return {"index": self.index, "value": self.value, "length": self.length}


def generate_many(length, count, use_digits=True, use_special=True):
    """Generate a numbered collection of independent passwords."""
    if count < 1:
        raise ValueError("Count must be at least 1.")
    if count > 1000:
        raise ValueError("Count cannot exceed 1000 passwords at once.")
    results = []
    for index in range(1, count + 1):
        value = generate_password(length, use_digits, use_special)
        results.append(GeneratedPassword(index, value, len(value)))
    return results


def values_only(results):
    """Extract password strings from generated result records."""
    return [result.value for result in results]


def numbered_lines(results):
    """Format a batch as stable, one-password-per-line text."""
    return [f"{result.index}. {result.value}" for result in results]


def ensure_unique(results):
    """Raise when a batch unexpectedly contains duplicate values."""
    values = values_only(results)
    if len(values) != len(set(values)):
        raise ValueError("Generated batch contains duplicate passwords.")
    return results


def batch_summary(results):
    """Return basic non-sensitive information about a batch."""
    lengths = [result.length for result in results]
    return {
        "count": len(results),
        "minimum_length": min(lengths) if lengths else 0,
        "maximum_length": max(lengths) if lengths else 0,
        "unique": len(values_only(results)) == len(set(values_only(results))),
    }
