"""Write the one-line pillow complaint entry to OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

# The pillow speaks in the first person and borrows office language, so a
# long record of bodily abuse ends with the owner's most shameless fiction:
# pretending that flipping an unwashed pillow somehow makes it clean.
ENTRY_LINE = (
    "I am filing an HR complaint because after nine years of drool, sweat "
    "and being punched flat, you still call the unwashed side 'the clean side.'"
)


def main() -> None:
    assert 1 <= len(ENTRY_LINE) <= 160, f"entry length is {len(ENTRY_LINE)}"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
