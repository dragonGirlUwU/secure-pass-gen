import argparse
import secrets
import string
import sys
from dataclasses import dataclass

MIN_PASSWORD_LENGTH = 4
DEFAULT_PASSWORD_LENGTH = 12


def build_character_sets(use_digits=True, use_special=True):
    """Return the enabled character groups for password generation."""
    groups = [string.ascii_letters]

    if use_digits:
        groups.append(string.digits)
    if use_special:
        groups.append(string.punctuation)

    return groups


def validate_length(length):
    """Validate a requested password length and return a friendly error."""
    if length < MIN_PASSWORD_LENGTH:
        return f"Длина пароля должна быть не менее {MIN_PASSWORD_LENGTH} символов."
    return None


def generate_password(length, use_digits=True, use_special=True):
    """Generate a password containing at least one character from each group."""
    error = validate_length(length)
    if error:
        raise ValueError(error)

    groups = build_character_sets(use_digits, use_special)
    characters = ''.join(groups)
    required_characters = [secrets.choice(group) for group in groups]
    remaining_length = length - len(required_characters)

    password_characters = required_characters + [
        secrets.choice(characters) for _ in range(remaining_length)
    ]
    secrets.SystemRandom().shuffle(password_characters)
    return ''.join(password_characters)


def password_strength(password):
    """Estimate password strength using length and character diversity."""
    score = 0
    categories = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if any(char.islower() for char in password):
        categories += 1
    if any(char.isupper() for char in password):
        categories += 1
    if any(char.isdigit() for char in password):
        categories += 1
    if any(char in string.punctuation for char in password):
        categories += 1

    score += categories
    if score <= 2:
        return "слабый"
    if score <= 4:
        return "средний"
    return "сильный"


def create_parser():
    """Create the command-line parser used by the application."""
    parser = argparse.ArgumentParser(
        description="CLI утилита для генерации надежных паролей."
    )
    parser.add_argument(
        '-l', '--length',
        type=int,
        default=DEFAULT_PASSWORD_LENGTH,
        help=f"Длина пароля (по умолчанию: {DEFAULT_PASSWORD_LENGTH})",
    )
    parser.add_argument(
        '--no-digits',
        action='store_true',
        help="Исключить цифры из пароля",
    )
    parser.add_argument(
        '--no-special',
        action='store_true',
        help="Исключить спецсимволы из пароля",
    )
    return parser


def main():
    parser = create_parser()
    args = parser.parse_args()

    try:
        password = generate_password(
            length=args.length,
            use_digits=not args.no_digits,
            use_special=not args.no_special,
        )
    except ValueError as error:
        parser.error(str(error))

    print(f"Ваш сгенерированный пароль: {password}")


if __name__ == "__main__":
    sys.exit(main())
