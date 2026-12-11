import os

REVIEW = (
    "4 stars. He locks the bathroom door like I haven't seen worse. "
    "At 3 a.m. he sits on the kitchen floor, splits one banana, tells me everything. "
    "Ambience: haunted. Staff: mine."
)


def main() -> None:
    assert "\n" not in REVIEW
    assert 1 <= len(REVIEW) <= 199
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    target = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
