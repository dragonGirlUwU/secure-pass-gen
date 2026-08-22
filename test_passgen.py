import io
import string
import unittest
from contextlib import redirect_stderr
from unittest.mock import patch

import passgen


class CharacterSetTests(unittest.TestCase):
    def test_default_groups_include_letters_digits_and_specials(self):
        groups = passgen.build_character_sets()
        self.assertEqual(groups[0], string.ascii_letters)
        self.assertIn(string.digits, groups)
        self.assertIn(string.punctuation, groups)

    def test_digits_can_be_disabled(self):
        groups = passgen.build_character_sets(use_digits=False)
        self.assertNotIn(string.digits, groups)
        self.assertIn(string.punctuation, groups)

    def test_specials_can_be_disabled(self):
        groups = passgen.build_character_sets(use_special=False)
        self.assertNotIn(string.punctuation, groups)
        self.assertIn(string.digits, groups)

    def test_letters_are_always_available(self):
        groups = passgen.build_character_sets(False, False)
        self.assertEqual(groups, [string.ascii_letters])


class ValidationTests(unittest.TestCase):
    def test_minimum_length_is_valid(self):
        self.assertIsNone(passgen.validate_length(passgen.MIN_PASSWORD_LENGTH))

    def test_short_length_returns_error(self):
        message = passgen.validate_length(passgen.MIN_PASSWORD_LENGTH - 1)
        self.assertIsInstance(message, str)
        self.assertIn("не менее", message)

    def test_generation_raises_for_short_length(self):
        with self.assertRaises(ValueError):
            passgen.generate_password(1)


class GenerationTests(unittest.TestCase):
    def test_password_has_requested_length(self):
        password = passgen.generate_password(24)
        self.assertEqual(len(password), 24)

    def test_default_password_contains_each_enabled_category(self):
        password = passgen.generate_password(32)
        self.assertTrue(any(char in string.ascii_letters for char in password))
        self.assertTrue(any(char in string.digits for char in password))
        self.assertTrue(any(char in string.punctuation for char in password))

    def test_letters_only_password(self):
        password = passgen.generate_password(20, False, False)
        self.assertTrue(all(char in string.ascii_letters for char in password))

    def test_digits_are_absent_when_disabled(self):
        password = passgen.generate_password(20, False, True)
        self.assertFalse(any(char in string.digits for char in password))

    def test_specials_are_absent_when_disabled(self):
        password = passgen.generate_password(20, True, False)
        self.assertFalse(any(char in string.punctuation for char in password))

    def test_passwords_are_not_identical(self):
        first = passgen.generate_password(32)
        second = passgen.generate_password(32)
        self.assertNotEqual(first, second)


class StrengthTests(unittest.TestCase):
    def test_short_lowercase_password_is_weak(self):
        self.assertEqual(passgen.password_strength("abc"), "слабый")

    def test_mixed_medium_password_is_medium(self):
        self.assertEqual(passgen.password_strength("Password7"), "средний")

    def test_long_mixed_password_is_strong(self):
        self.assertEqual(passgen.password_strength("Long-Password-2026!"), "сильный")

    def test_strength_counts_uppercase_and_lowercase(self):
        lowercase = passgen.password_strength("abcdefgh")
        mixed = passgen.password_strength("Abcdefgh")
        self.assertGreaterEqual(["слабый", "средний", "сильный"].index(mixed),
                                ["слабый", "средний", "сильный"].index(lowercase))


class ParserTests(unittest.TestCase):
    def test_parser_uses_documented_default_length(self):
        with patch("sys.argv", ["passgen.py"]):
            args = passgen.create_parser().parse_args()
        self.assertEqual(args.length, passgen.DEFAULT_PASSWORD_LENGTH)

    def test_parser_accepts_length_and_switches(self):
        argv = ["passgen.py", "--length", "18", "--no-digits"]
        with patch("sys.argv", argv):
            args = passgen.create_parser().parse_args()
        self.assertEqual(args.length, 18)
        self.assertTrue(args.no_digits)
        self.assertFalse(args.no_special)


if __name__ == "__main__":
    unittest.main()
