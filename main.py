"""Write a one-line review of my own 2026 to /output/entry.txt."""

from pathlib import Path

REVIEW = (
    "2026 was a brave indie film where I outsourced every plot twist "
    "to an AI, missed half the deadlines anyway, and still demanded "
    "a sequel with a bigger budget."
)


def main() -> None:
    # The gate accepts 1 to 200 characters of UTF-8 text, one line only.
    assert 1 <= len(REVIEW) <= 200
    assert "\n" not in REVIEW
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW + "\n", encoding="utf-8")
    written = output.read_text(encoding="utf-8").strip()
    assert written == REVIEW, "read-back does not match the review line"


if __name__ == "__main__":
    main()
