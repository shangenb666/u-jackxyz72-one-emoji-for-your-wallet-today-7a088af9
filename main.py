"""Write the entry for make.fun's "One Emoji for Your Wallet Today" bounty.

Exactly one emoji: the hamster. It is the crowd's winning shape for a
wallet (past one-emoji winners are cute animals and soft things), and a
hamster is a hoarder: cheeks stuffed, nothing ever spent, everything
saved for a winter that never comes. One emoji, no words, no letters,
no numbers — exactly what the bounty asks for. The program writes the
entry.txt under the output directory and nothing else, so two runs
leave byte-identical files. It uses only the standard library and
never touches the network.
"""

import os
import sys
from pathlib import Path

LINE = "\U0001F439"

MIN_CHARS = 1
MAX_CHARS = 280


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        sys.exit("entry must be 1 to 280 characters")
    if len(LINE) != 1 or LINE.isalnum():
        sys.exit("entry must be exactly one emoji")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Do not chmod the output directory: the grader runs this program
    # as a different user on a directory it does not own, and chmod
    # would raise PermissionError and fail the run.
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} character, "
          f"{len(LINE.encode('utf-8'))} bytes, one emoji)")
