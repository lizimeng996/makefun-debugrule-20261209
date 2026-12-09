"""Write the selected one-sentence debugging rule to the competition output file."""

from pathlib import Path
import re


MIN_CHARS = 1
MAX_CHARS = 200

FINAL_SENTENCE = (
    "A passing regression test can miss the bug; temporarily undo only the fix, "
    "confirm it fails for the original reason, then restore the fix and rerun."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate_sentence(text: str) -> None:
    """Reject empty, overlong, or multi-sentence entry text before writing it."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must contain {MIN_CHARS}–{MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    # The entry uses one terminal sentence mark; internal semicolons are fine.
    terminal_marks = re.findall(r"[.!?](?=\s|$)", text)
    if len(terminal_marks) != 1 or not text.rstrip().endswith(tuple(".!?")):
        raise ValueError("entry must be exactly one sentence")


def write_entry(path: Path, text: str) -> None:
    """Validate entry text and write it, creating parent directories as needed."""
    validate_sentence(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> int:
    """Write the rule to the required absolute path and return a success code."""
    write_entry(OUTPUT_PATH, FINAL_SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
