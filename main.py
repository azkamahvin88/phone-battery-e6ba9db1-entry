"""Phone battery at 3% delivers its verdict. Deterministic, no input."""
import os

LINE = (
    "3% left: your 'one quick video' had a Part 2, a Part 3, "
    "and a comment section you read to the end."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "gate: 1-200 characters"
    assert len(LINE.split()) <= 25, "task: 25 words or fewer"
    assert "\n" not in LINE, "one line only"
    assert LINE.strip(), "gate: not only white space"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
