"""Write this entry's single line of text for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "Friday Dec 18, BTC $46,500. Everyone's calling the bounce, but the bounce is the trap: sellers are parked at $47,900."

assert 1 <= len(TEXT) <= 280, "entry length must be between 1 and 280 characters"


def main() -> None:
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
