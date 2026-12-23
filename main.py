"""Your Phone at 3%: one original funny sentence from a dying phone."""

import os
from pathlib import Path

LINE = (
    "At 3% I told Greg you left him the house, Mom the car, and me "
    "the charger — they're already arguing, goodbye."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert "Greg" in LINE and "Mom" in LINE and "charger" in LINE
    assert "3%" in LINE and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
