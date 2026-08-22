"""Audit helpers for inspecting password collections without exposing secrets."""

from collections import Counter
import string


SENSITIVE_KEYS = {"password", "secret", "token", "value"}


def category_flags(password):
    """Describe which character categories are represented."""
    return {
        "lowercase": any(char in string.ascii_lowercase for char in password),
        "uppercase": any(char in string.ascii_uppercase for char in password),
        "digits": any(char in string.digits for char in password),
        "special": any(char in string.punctuation for char in password),
        "whitespace": any(char.isspace() for char in password),
    }


def repeated_characters(password):
    """Return characters that occur more than once."""
    counts = Counter(password)
    return sorted(char for char, count in counts.items() if count > 1)


def audit_password(password):
    """Return non-secret quality facts for one password."""
    flags = category_flags(password)
    return {
        "length": len(password),
        "categories": flags,
        "category_count": sum(flags.values()),
        "repeated_character_count": len(repeated_characters(password)),
        "has_whitespace": flags["whitespace"],
    }


def audit_collection(passwords):
    """Summarize a collection while retaining no password values."""
    reports = [audit_password(password) for password in passwords]
    lengths = [report["length"] for report in reports]
    return {
        "count": len(reports),
        "minimum_length": min(lengths) if lengths else 0,
        "maximum_length": max(lengths) if lengths else 0,
        "average_length": round(sum(lengths) / len(lengths), 2) if lengths else 0,
        "reports": reports,
    }


def redact_mapping(data):
    """Copy a mapping and replace common sensitive fields with a marker."""
    redacted = {}
    for key, value in data.items():
        redacted[key] = "[REDACTED]" if key.lower() in SENSITIVE_KEYS else value
    return redacted
