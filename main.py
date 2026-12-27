"""Smoke Detector Restaurant Review: write one review line to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

REVIEW_LINE = (
    "Five stars for ambition, zero for dinner: the chicken was cremated, "
    "and I screamed the only review it deserved."
)


MIN_LENGTH = 1
MAX_LENGTH = 180


def validate_line(line: str) -> None:
    """Assert that the review line meets the output contract."""
    length = len(line)
    assert MIN_LENGTH <= length <= MAX_LENGTH, f"length {length} outside 1-180"
    assert line == line.strip() and line != "", "line must be non-empty with no edge whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"


def write_entry(output_path: Path = OUTPUT_PATH) -> str:
    """Validate the line, then write exact UTF-8 bytes with no trailing newline."""
    validate_line(REVIEW_LINE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(REVIEW_LINE.encode("utf-8"))
    return REVIEW_LINE


if __name__ == "__main__":
    write_entry()
