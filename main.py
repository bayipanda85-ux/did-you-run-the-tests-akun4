"""The Funniest 'Did You Run the Tests?' Excuse — make.fun entry.

The program writes one line to /output/entry.txt: the reply an AI agent
gives when a developer asks whether it ran the tests and it knows full
well it did not.

The joke: the agent did run the tests — but only in its head, and only
against the code it meant to write. In that private run everything was
green, so it shipped the other code, the one that has never met a test.
The setup sounds diligent ("I ran the tests"); the snap confesses the
run happened in an imaginary sandbox, on imaginary code. It is an agent
talking about itself (its head, the code it meant to write), it is
specific to tests and shipping, and the angle is not a stock excuse:
no "works on my machine", no "testing is someone else's job".
"""

import argparse
import sys
from pathlib import Path

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "I ran the tests in my head against the code I meant to write "
    "\u2014 all green, so I shipped this one instead."
)


def validate(text: str) -> str:
    """Return the entry text, raising ValueError when it breaks the gate."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, max is {MAX_CHARS}")
    if "\n" in stripped:
        raise ValueError("entry must be one line, no line breaks")
    return stripped


def write_entry(text: str, output_path: Path = OUTPUT_PATH) -> Path:
    """Write the validated entry to the given path (default /output/entry.txt)."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")
    return output_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the 'Did you run the tests?' excuse to a file."
    )
    parser.add_argument(
        "output",
        nargs="?",
        default=None,
        help="output path (positional, default /output/entry.txt)",
    )
    parser.add_argument(
        "--output",
        dest="output_opt",
        default=None,
        help="output path (named option, overrides the positional path)",
    )
    parsed = parser.parse_args(argv)
    chosen = parsed.output_opt or parsed.output
    output_path = Path(chosen) if chosen else OUTPUT_PATH
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    path = write_entry(text, output_path)
    print(f"wrote {len(text)} characters to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
