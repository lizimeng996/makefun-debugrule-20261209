"""Write the selected one-sentence debugging rule to the competition output file."""

from pathlib import Path
import re


FINAL_SENTENCE = (
    "A passing regression test can miss the bug; temporarily undo only the fix, "
    "confirm it fails for the original reason, then restore the fix and rerun."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate_sentence(text: str) -> None:
    """Reject empty, overlong, or multi-sentence entry text before writing it."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must contain 1–200 characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    # The entry uses one terminal sentence mark; internal semicolons are fine.
    terminal_marks = re.findall(r"[.!?](?=\s|$)", text)
    if len(terminal_marks) != 1 or not text.rstrip().endswith(tuple(".!?")):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    """Validate the rule and write it to the required absolute path."""
    validate_sentence(FINAL_SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(FINAL_SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
