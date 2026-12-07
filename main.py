"""Emit the competition one-line Python entry deterministically to entry.txt.

Reads ``line.txt`` beside this module (independent of the caller's working
directory) and writes its exact bytes with mode ``0644`` to ``entry.txt``
inside ``$MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target output directory from MAKEFUN_OUTPUT_DIR or /output."""
    # Treat an unset or empty variable identically so callers can fall back cleanly.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt bytes deterministically into the resolved output directory."""
    # Resolve relative to main.py so invocation from any working directory works.
    line_path = Path(__file__).resolve().parent / "line.txt"

    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    # Copy raw bytes to avoid newline translation and enforce world-readable 0644.
    entry_path = out_dir / "entry.txt"
    entry_path.write_bytes(line_path.read_bytes())
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
