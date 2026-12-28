"""Write the song-on-repeat line to entry.txt.

The entry line is 197 characters, within the 200-character limit.
"""

import os
from pathlib import Path

ENTRY = (
    "'Mr. Brightside' - 214 replays since the 6:18 train down Mill "
    "Street, because at 3:42 the drums kick in exactly when I decide "
    "not to text her, and by 4:05, third winter running, I've "
    "decided again."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
