"""Terminal presentation themes without external dependencies."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Theme:
    """ANSI color palette used by terminal output."""

    name: str
    primary: str
    secondary: str
    success: str
    warning: str
    reset: str = "\033[0m"

    def paint(self, text, color):
        """Wrap text in a theme color when colors are enabled."""
        return f"{color}{text}{self.reset}"


NO_COLOR = Theme("plain", "", "", "", "", "")
DARK = Theme(
    "dark",
    "\033[96m",
    "\033[90m",
    "\033[92m",
    "\033[93m",
)
CONTRAST = Theme(
    "contrast",
    "\033[97m",
    "\033[94m",
    "\033[92m",
    "\033[91m",
)

THEMES = {theme.name: theme for theme in (NO_COLOR, DARK, CONTRAST)}


def get_theme(name="plain"):
    """Return a configured theme by name."""
    normalized = name.lower().strip()
    if normalized not in THEMES:
        choices = ", ".join(sorted(THEMES))
        raise ValueError(f"Unknown theme '{name}'. Available: {choices}")
    return THEMES[normalized]


def render_status(message, level="primary", theme=None):
    """Render a status message using a semantic theme color."""
    selected = theme or NO_COLOR
    color = getattr(selected, level, selected.primary)
    return selected.paint(message, color)


def render_title(title, theme=None):
    """Render a compact title line for the command-line interface."""
    selected = theme or NO_COLOR
    return selected.paint(f"== {title} ==", selected.primary)
