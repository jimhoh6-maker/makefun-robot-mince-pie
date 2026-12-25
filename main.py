"""The robot did it — write the one-line entry to ``entry.txt``.

Blaming the robot only works if the alibi fits on one line. This script
keeps the excuse in :data:`LINE`, runs it through :func:`_validate` to
confirm it is a single line of at most 160 characters, and writes it to
``/output/entry.txt`` for the bounty runner.

If ``/output`` cannot be created or written — the usual case outside the
runner — the entry is written to ``./output/entry.txt`` instead, and
:func:`main` returns ``0``. A validation failure prints the reason to
stderr and returns ``1`` without writing anything.
"""

import sys
from pathlib import Path

LINE = "I would never eat the last mince pie; the robot did, then vacuumed the crumbs to destroy the evidence."
MAX_CHARS = 160
ENTRY_FILENAME = "entry.txt"


def _validate(line: str = LINE, max_chars: int = MAX_CHARS) -> None:
    """Raise ``ValueError`` unless *line* is a single line within the limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline characters)")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(line) <= max_chars:
        raise ValueError(
            f"entry must be 1-{max_chars} characters, got {len(line)}"
        )


def _write_entry(output_dir: Path) -> Path:
    """Create *output_dir* if needed, write the entry there, return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> int:
    """Validate the entry and write it out; return a process exit code."""
    try:
        _validate()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        _write_entry(Path("/output"))
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        _write_entry(Path.cwd() / "output")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
