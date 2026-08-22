"""Password entropy and policy helpers."""

import math
import string


CATEGORY_SIZES = {
    "lowercase": len(string.ascii_lowercase),
    "uppercase": len(string.ascii_uppercase),
    "digits": len(string.digits),
    "special": len(string.punctuation),
}


def character_pool_size(password):
    """Estimate the alphabet size used by a password."""
    size = 0
    if any(char in string.ascii_lowercase for char in password):
        size += CATEGORY_SIZES["lowercase"]
    if any(char in string.ascii_uppercase for char in password):
        size += CATEGORY_SIZES["uppercase"]
    if any(char in string.digits for char in password):
        size += CATEGORY_SIZES["digits"]
    if any(char in string.punctuation for char in password):
        size += CATEGORY_SIZES["special"]
    return size


def entropy_bits(password):
    """Return an approximate entropy value in bits."""
    pool_size = character_pool_size(password)
    if not password or not pool_size:
        return 0.0
    return len(password) * math.log2(pool_size)


def entropy_label(bits):
    """Convert entropy into a simple human-readable category."""
    if bits < 40:
        return "low"
    if bits < 70:
        return "moderate"
    if bits < 100:
        return "high"
    return "very high"


def entropy_report(password):
    """Return all entropy details used by displays and exports."""
    bits = entropy_bits(password)
    return {
        "length": len(password),
        "pool_size": character_pool_size(password),
        "bits": round(bits, 2),
        "label": entropy_label(bits),
    }
