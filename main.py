import os
from pathlib import Path

REVIEW = (
    "4 stars. He locks the bathroom door like I haven't seen worse. "
    "At 3 a.m. he sits on the kitchen floor, splits one banana, tells me everything. "
    "Ambience: haunted. Staff: mine."
)


def main() -> None:
    assert "\n" not in REVIEW
    assert 1 <= len(REVIEW) <= 199
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
