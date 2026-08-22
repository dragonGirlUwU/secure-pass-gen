"""Small command-line helpers shared by interactive entry points."""

import argparse
import os
import sys


EXIT_SUCCESS = 0
EXIT_USAGE = 2
EXIT_RUNTIME = 1


def positive_int(value):
    """Parse an integer that must be greater than zero."""
    try:
        parsed = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("must be an integer") from error
    if parsed < 1:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return parsed


def bounded_int(minimum, maximum):
    """Create an argparse converter with inclusive bounds."""
    def convert(value):
        parsed = positive_int(value)
        if parsed < minimum or parsed > maximum:
            raise argparse.ArgumentTypeError(
                f"must be between {minimum} and {maximum}"
            )
        return parsed
    return convert


def terminal_supports_color(stream=None):
    """Determine whether ANSI output is appropriate for a stream."""
    stream = stream or sys.stdout
    if os.environ.get("NO_COLOR") is not None:
        return False
    if os.environ.get("TERM", "").lower() == "dumb":
        return False
    return bool(getattr(stream, "isatty", lambda: False)())


def add_common_arguments(parser):
    """Add options shared by generation commands."""
    parser.add_argument("--count", type=bounded_int(1, 1000), default=1)
    parser.add_argument("--format", choices=("text", "json", "csv"), default="text")
    parser.add_argument("--output", help="Write output to a file instead of stdout")
    parser.add_argument("--show-metadata", action="store_true")
    parser.add_argument("--no-color", action="store_true")
    return parser


def write_output(content, destination=None):
    """Write command output to a file or return it for stdout handling."""
    if destination:
        with open(destination, "w", encoding="utf-8", newline="") as output:
            output.write(content)
        return destination
    return content


def exit_message(message, code=EXIT_SUCCESS):
    """Return a consistent process result tuple for callers."""
    return {"message": message, "code": code}
