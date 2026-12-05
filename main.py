#!/usr/bin/env python3
"""LOOPBREAKER pitch entry writer for the make.fun Hundred-Play Pitch Jam.

Writes the four-line game pitch (Name / Hook / Core loop / Why replay)
to the grader output location. The pitch itself lives in PITCH_LINES
below; this first half owns only the output-location resolver so the
entry lands wherever the grader expects it, in priority order:

    ENTRY_OUT -> MAKEFUN_OUTPUT_DIR -> /output/entry.txt -> ./entry.txt
"""

import os
import sys
from pathlib import Path

ENTRY_FILENAME = "entry.txt"


def _as_output_file(raw_value, default_name=ENTRY_FILENAME):
    """Turn an env value into a concrete file path.

    A value pointing at (or looking like) a directory gets the default
    filename appended; anything else is used as the file path itself.
    """
    candidate = Path(raw_value).expanduser()
    if candidate.suffix:
        return candidate
    return candidate / default_name


def resolve_output_path():
    """Pick the output file in the documented priority order."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        return _as_output_file(entry_out)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return _as_output_file(output_dir)
    return Path("/output") / ENTRY_FILENAME


def write_entry_text(target, text):
    """Write text to target, creating parent directories as needed."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return target

PITCH_LINES = [
    "Name: LOOPBREAKER - The Hundred-Play Heist",
    "Hook: Every run, you steal one card from your own future deck - and your future self steals it back.",
    "Core loop: Pick a heist, play a three-minute card run, keep one card; your next deck is built from everything you kept and lost.",
    "Why replay: No two decks ever repeat - 100 runs, 100 different engines, and your hundredth run fights the ghost of your very first.",
]


def build_entry_text():
    """Join the four pitch lines with newlines, ending in one newline."""
    return "\n".join(PITCH_LINES) + "\n"


def main(argv=None):
    """Resolve the output path, write the pitch, fall back to ./entry.txt."""
    target = resolve_output_path()
    try:
        write_entry_text(target, build_entry_text())
    except OSError:
        fallback = Path.cwd() / ENTRY_FILENAME
        if fallback.resolve() != target.resolve():
            write_entry_text(fallback, build_entry_text())
            target = fallback
        else:
            raise
    sys.stdout.write("Wrote pitch entry to %s\n" % target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
