"""Display formatting helpers for generated passwords."""

from entropy import entropy_report


def group_password(password, group_size=4, separator="-"):
    """Split a password into readable chunks without changing its contents."""
    if group_size < 1:
        raise ValueError("Group size must be at least one.")
    return separator.join(
        password[index:index + group_size]
        for index in range(0, len(password), group_size)
    )


def mask_password(password, visible_characters=4):
    """Mask all but the requested number of trailing password characters."""
    if visible_characters < 0:
        raise ValueError("Visible character count cannot be negative.")
    if visible_characters == 0:
        return "*" * len(password)
    if len(password) <= visible_characters:
        return password
    return "*" * (len(password) - visible_characters) + password[-visible_characters:]


def format_metadata(password):
    """Format non-sensitive metadata for terminal display."""
    report = entropy_report(password)
    return [
        f"Length: {report['length']}",
        f"Character pool: {report['pool_size']}",
        f"Estimated entropy: {report['bits']} bits",
        f"Entropy level: {report['label']}",
    ]


def format_password_block(password, grouped=False, show_metadata=False):
    """Build a multi-line output block for a generated password."""
    display_value = group_password(password) if grouped else password
    lines = [f"Generated password: {display_value}"]
    if show_metadata:
        lines.extend(format_metadata(password))
    return "\n".join(lines)


def format_preset_summary(preset):
    """Present a preset configuration in a compact, stable format."""
    categories = ["letters"]
    if preset.use_digits:
        categories.append("digits")
    if preset.use_special:
        categories.append("special")
    return f"{preset.name}: {preset.length} characters ({', '.join(categories)})"
