"""Human-readable passphrase generation utilities."""

import secrets


DEFAULT_WORDS = (
    "amber", "anchor", "apple", "autumn", "beacon", "birch", "blossom",
    "canyon", "cobalt", "comet", "copper", "coral", "crystal", "dawn",
    "delta", "desert", "ember", "falcon", "forest", "garden", "glacier",
    "harbor", "hazel", "horizon", "island", "juniper", "lantern", "maple",
    "meadow", "meteor", "midnight", "monsoon", "moss", "ocean", "olive",
    "orchard", "otter", "pebble", "pine", "planet", "prairie", "quartz",
    "rainbow", "river", "rocket", "saffron", "shadow", "silver", "spruce",
    "sunset", "thunder", "valley", "violet", "willow", "winter", "zephyr",
)


def validate_word_options(word_count, separator):
    """Validate passphrase-specific options."""
    if word_count < 2:
        raise ValueError("A passphrase needs at least two words.")
    if not separator:
        raise ValueError("Passphrase separator cannot be empty.")
    if len(separator) > 5:
        raise ValueError("Passphrase separator is too long.")


def generate_passphrase(word_count=4, separator="-", words=DEFAULT_WORDS):
    """Generate a passphrase from independently selected words."""
    validate_word_options(word_count, separator)
    if len(words) < 2:
        raise ValueError("Word list must contain at least two entries.")
    selected = [secrets.choice(words) for _ in range(word_count)]
    return separator.join(selected)


def generate_unique_passphrase(word_count=4, separator="-", words=DEFAULT_WORDS):
    """Generate a passphrase without repeating words when possible."""
    validate_word_options(word_count, separator)
    if word_count > len(words):
        raise ValueError("Word list is too short for a unique passphrase.")
    selected = secrets.SystemRandom().sample(list(words), word_count)
    return separator.join(selected)


def passphrase_words(passphrase, separator="-"):
    """Split a generated passphrase back into its word components."""
    if not separator:
        raise ValueError("Passphrase separator cannot be empty.")
    return passphrase.split(separator)
