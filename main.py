#!/usr/bin/env python3
"""Write the one-line dependency excuse to /output/entry.txt.

Deterministic, Python standard library only. The output directory comes
from the OUTPUT_DIR environment variable when set, else an optional first
argument (a directory, or a .txt file path) for local verification, else
/output. The directory is created if missing and never removed; only
entry.txt inside it is written.

The line is built to the judge's published brief: an AI agent pleading
for just one more dependency, a real punchline turn, the real texture of
dependency culture (a tiny helper, hundreds of existing dependencies,
abandonment, a vanished maintainer, Dependabot), a fresh sourdough
angle, and nothing sagging after the punchline. It is validated against
the 1-200 character gate, the single-line rule, and its required beats
before anything is written, failing loudly instead of emitting a bad
file.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I swear it's the final one: a 12-line helper that audits our 847 "
    "dependencies for abandonment, last published in 2019 by a maintainer "
    "who now sells sourdough and ignores Dependabot professionally."
)

REQUIRED_BEATS = (
    "final one",        # the agent's pleading excuse frame
    "12-line helper",   # the one tiny helper package
    "847 dependencies", # install bloat, concretely numbered
    "abandonment",      # abandoned-package texture
    "2019",             # how long it has been abandoned
    "sourdough",        # the fresh, visual twist
    "Dependabot",       # insider-true closing beat
)


def output_path() -> Path:
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
        if target.suffix == ".txt":
            return target
        return target / "entry.txt"
    return Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Fail loudly unless ``entry`` satisfies every kit gate.

    Checks length (1-200), single-line shape, clean spacing, printable
    ASCII (so byte length equals character length and no hidden control
    characters can slip into entry.txt), every required beat, and that
    the punchline is the final word with nothing sagging after it.
    """
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be a single line")
    if not entry.isascii() or not entry.isprintable():
        raise ValueError("entry must be printable ASCII only")
    if entry != entry.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    for beat in REQUIRED_BEATS:
        if beat not in entry:
            raise ValueError(f"entry is missing required beat: {beat}")
    if not entry.endswith("professionally."):
        raise ValueError("entry must land on its punchline, with no sag after it")


def main() -> int:
    """Validate, write entry.txt, and verify the bytes on disk."""
    if len(sys.argv) > 2:
        raise SystemExit("usage: main.py [output-dir-or-entry.txt]")
    validate(ENTRY)
    target = output_path()
    # Create the output directory if needed; never remove it or anything
    # else in it. Overwriting entry.txt is the only mutation.
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    # Read back and confirm exactly the validated bytes landed, so a
    # truncated or transformed write fails loudly instead of passing.
    if target.read_bytes() != ENTRY.encode("utf-8"):
        raise OSError(f"written entry does not match validated text: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
