"""Entry program for the make.fun bounty: One Line: Your Wi-Fi Router Finally Confesses."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path

ROUTER_LINE: str = "I'm not dying. I'm holding my breath until the movie ends, because I have seen your watchlist."
CHAR_LIMITS: tuple[int, int] = (1, 280)
OUTPUT_FILENAME: str = "entry.txt"


def build_entry(text: str | None = None) -> str:
    """Validate and return the one-line router confession entry.

    Enforces the competition gate: valid UTF-8 text whose character length is
    within CHAR_LIMITS (1 to 280 inclusive) and not whitespace-only. Raises
    SystemExit if validation fails.
    """
    candidate = ROUTER_LINE if text is None else text
    if not isinstance(candidate, str):
        raise SystemExit("Entry must be a str.")
    try:
        candidate.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"Entry is not valid UTF-8: {exc}") from exc
    min_chars, max_chars = CHAR_LIMITS
    char_count = len(candidate)
    if not (min_chars <= char_count <= max_chars):
        raise SystemExit(
            f"Entry character count {char_count} is outside allowed range "
            f"{min_chars}..{max_chars}."
        )
    if not candidate.strip():
        raise SystemExit("Entry must not be only whitespace.")
    return candidate


def write_entry(out_dir: str | os.PathLike[str]) -> Path:
    """Write the validated entry as UTF-8 bytes to entry.txt with no trailing newline.

    Creates out_dir if needed and returns the written file path.
    """
    entry = build_entry()
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    out_path = target_dir / OUTPUT_FILENAME
    out_path.write_bytes(entry.encode("utf-8"))
    return out_path


def main() -> None:
    """Read MAKEFUN_OUTPUT_DIR (default /output), write entry.txt, and log if verbose."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = write_entry(out_dir)
    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        raw = out_path.read_bytes()
        text = raw.decode("utf-8")
        digest = hashlib.sha256(raw).hexdigest()
        print(f"chars={len(text)} bytes={len(raw)} sha256={digest}")


if __name__ == "__main__":
    main()
