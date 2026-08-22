"""Password policy checks for auditing generated values."""

import re
import string
from dataclasses import dataclass


@dataclass(frozen=True)
class PolicyResult:
    """Outcome of evaluating one password against a policy."""

    passed: bool
    issues: tuple
    score: int

    def as_dict(self):
        """Return a serializable policy result."""
        return {"passed": self.passed, "issues": list(self.issues), "score": self.score}


class PasswordPolicy:
    """Configurable rules for minimum password quality."""

    def __init__(self, minimum_length=12, require_digits=True, require_special=True):
        self.minimum_length = minimum_length
        self.require_digits = require_digits
        self.require_special = require_special

    def evaluate(self, password):
        """Evaluate a password and return all discovered issues."""
        issues = []
        if len(password) < self.minimum_length:
            issues.append(f"length below {self.minimum_length}")
        if not any(char.islower() for char in password):
            issues.append("missing lowercase letter")
        if not any(char.isupper() for char in password):
            issues.append("missing uppercase letter")
        if self.require_digits and not any(char in string.digits for char in password):
            issues.append("missing digit")
        if self.require_special and not any(char in string.punctuation for char in password):
            issues.append("missing special character")
        if re.search(r"(.)\1\1", password):
            issues.append("contains three repeated characters")
        score = max(0, 5 - len(issues))
        return PolicyResult(not issues, tuple(issues), score)

    def require(self, password):
        """Raise a descriptive error when a password fails this policy."""
        result = self.evaluate(password)
        if not result.passed:
            raise ValueError("Password policy failed: " + "; ".join(result.issues))
        return result


def strict_policy():
    """Return a policy suitable for high-value accounts."""
    return PasswordPolicy(minimum_length=20, require_digits=True, require_special=True)


def relaxed_policy():
    """Return a policy for systems that reject punctuation."""
    return PasswordPolicy(minimum_length=8, require_digits=True, require_special=False)
