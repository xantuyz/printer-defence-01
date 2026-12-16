#!/usr/bin/env python3
"""The Printer's Defence entry: write the printer's one-line excuse."""

import os
import sys
from pathlib import Path

EXCUSE = "I didn't jam; I read page one and staged an intervention."


def output_dir() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path("/output")


def check_gate(text: str) -> None:
    stripped = text.strip()
    if not 1 <= len(stripped) <= 200:
        raise SystemExit(f"entry length {len(stripped)} outside gate 1-200")
    if "\n" in stripped:
        raise SystemExit("entry must stay on one line")


def main() -> int:
    check_gate(EXCUSE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    path.write_text(EXCUSE + "\n", encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    if written != EXCUSE + "\n":
        raise SystemExit("read-back mismatch: entry.txt differs from the excuse")
    check_gate(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
