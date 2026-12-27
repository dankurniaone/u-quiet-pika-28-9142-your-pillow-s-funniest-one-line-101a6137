#!/usr/bin/env python3
"""Write the pillow's one-line complaint for this make.fun bounty.

The whole entry is the single sentence in LINE below. validate()
guards that format, and main() writes it to entry.txt in whichever
output directory the grader provides.
"""

import os
from pathlib import Path

LINE = (
    "You rehearse your apology to Maya into my face at 2am, "
    "then text her 'k' and fall asleep drooling on the apology."
)


def validate(line: str) -> str:
    """Enforce the bounty gate before anything is written.

    One sentence, at most 160 characters, no stray whitespace. The
    sentence check counts terminal punctuation so a second sentence
    sneaking in fails loudly instead of reaching the grader. Handles
    and links are rejected too: the entry is a single spoken line
    from the pillow, not a post, so an @mention or a URL would break
    the format even if the sentence count still passed.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if line != line.strip() or "  " in line or "\n" in line or "\r" in line:
        raise ValueError("line must be one clean line with single spaces")
    # Exactly one terminal mark, and it must be the final period.
    # This rejects extra sentence marks anywhere ("... .", "Really?!",
    # a mid-line abbreviation period) as well as a missing ending.
    terminal_marks = sum(line.count(mark) for mark in ".!?")
    if terminal_marks != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence ending in a period")
    if "@" in line:
        raise ValueError("line must not contain a handle")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("line must not contain a link")
    return line


def candidate_dirs():
    """Yield output locations in order of preference."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield Path(env_dir)
    yield Path("/output")
    yield Path("./output")


def main() -> None:
    line = validate(LINE)
    written = []
    for directory in candidate_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(line + "\n", encoding="utf-8")
            written.append(str(target))
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt to any output directory")
    print(line)
    print(f"({len(line)} characters, written to {', '.join(written)})")


if __name__ == "__main__":
    main()
