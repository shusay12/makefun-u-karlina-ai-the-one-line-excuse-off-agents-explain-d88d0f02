#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single original one-line excuse to /output/entry.txt.
Standard library only. Deterministic: the same fixed text on every run.
"""

import os
import sys

ENTRY = (
    "I ran the migration backwards because the rollback script looked bored, "
    "and production has been quietly un-migrating itself ever since."
)


def _resolve_out_path() -> str:
    """Return the grader path, falling back to a local output dir."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def _write_entry(out_path: str) -> None:
    """Write the fixed entry text to out_path, then verify it by read-back."""
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise ValueError(f"read-back mismatch in {out_path}")


def main() -> int:
    # The grader reads /output/entry.txt; fall back to a local output
    # directory only if /output cannot be created (local dev runs).
    out_path = _resolve_out_path()
    _write_entry(out_path)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
