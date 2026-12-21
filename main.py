"""Write one funny line: the excuse the cat gave for knocking it over.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only white space. The guard below enforces the stricter
entry contract before anything is written: exactly one line, at most 280
characters, no trailing newline.
"""

from pathlib import Path

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")

LINE = "I pushed your engagement ring off the counter because after 3 years, somebody in this house had to make a move."


def validate(text: str) -> str:
    """Return text unchanged if it passes the gate, else raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line, no newline")
    if not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over the {MAX_CHARS} cap")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return text


def main() -> None:
    line = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
