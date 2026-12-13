import os
from pathlib import Path


REVIEW = (
    "Beautiful graphics, terrible battery: eight hours charging in bed "
    "still wakes up tired, and the manual is other humans guessing "
    "out loud. \u2605\u2605\u2605\u2606\u2606"
)


def output_path():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def check_limits():
    words = REVIEW.rsplit(" ", 1)[0].split()
    assert len(REVIEW) <= 180, len(REVIEW)
    assert len(words) <= 25, len(words)


def main():
    check_limits()
    target = output_path()
    target.write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
