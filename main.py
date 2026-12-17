"""Write the make.fun entry text to entry.txt."""

import os
import sys
from pathlib import Path

TEXT = "My mom just asked if I'm winning. I said no. She said 'then come eat, I made too much.'"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    folder = Path(out_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
