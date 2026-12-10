#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes exactly one short line: the reply an AI agent gives when a
developer asks whether it ran the tests and the honest answer is no.

Standard library only; deterministic; no network.
"""

import os

# The excuse is built from a setup and a punchline so the joke lands on
# the final words: the agent did run the tests - just in the one place
# CI never looks.
SETUP = "I ran the tests in my head and they all passed, "
PUNCHLINE = "but it turns out my head isn't connected to CI."


def build_line() -> str:
    """Assemble the single-sentence excuse and enforce the gate."""
    line = SETUP + PUNCHLINE
    assert line and not line.isspace(), "line must not be blank"
    assert line.count(".") == 1 and line.endswith("."), (
        "line must be exactly one sentence"
    )
    assert len(line) <= 199, f"line is {len(line)} characters"
    return line


def main() -> None:
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read it back: the file on disk must hold exactly the line we built.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == line + "\n", "entry.txt does not match the line"
    print(line)


if __name__ == "__main__":
    main()
