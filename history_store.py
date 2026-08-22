"""In-memory history for generated password metadata."""

from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class HistoryEntry:
    """A password event without storing the password itself."""

    created_at: str
    length: int
    strength: str
    tags: list = field(default_factory=list)

    def as_dict(self):
        """Return a serializable metadata record."""
        return {
            "created_at": self.created_at,
            "length": self.length,
            "strength": self.strength,
            "tags": list(self.tags),
        }


class PasswordHistory:
    """Bounded history collection that intentionally excludes secret values."""

    def __init__(self, limit=50):
        if limit < 1:
            raise ValueError("History limit must be at least 1.")
        self.limit = limit
        self._entries = []

    def add(self, password, strength, tags=None):
        """Record metadata for a password and discard the secret immediately."""
        entry = HistoryEntry(
            created_at=datetime.now(timezone.utc).isoformat(),
            length=len(password),
            strength=strength,
            tags=list(tags or []),
        )
        self._entries.append(entry)
        del password
        if len(self._entries) > self.limit:
            self._entries = self._entries[-self.limit:]
        return entry

    def recent(self, count=None):
        """Return newest entries first, optionally limited by count."""
        entries = list(reversed(self._entries))
        return entries if count is None else entries[:max(0, count)]

    def clear(self):
        """Remove all recorded metadata."""
        self._entries.clear()

    def __len__(self):
        return len(self._entries)

    def to_list(self):
        """Serialize the complete history without secret values."""
        return [entry.as_dict() for entry in self._entries]
