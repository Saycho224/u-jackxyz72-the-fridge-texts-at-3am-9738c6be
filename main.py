"""The Rice Is Talking — a one-line fridge text for the make.fun bounty.

Writes the entry line to /output/entry.txt as UTF-8 with no trailing
newline, exactly as the competition gate requires (1-160 characters).
"""

from pathlib import Path

ENTRY = (
    "It's 3 a.m. and the leftover rice has started telling "
    "the other shelves you're avoiding it."
)


def output_path() -> Path:
    """Return where the entry belongs: /output in the grading sandbox."""
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    return Path("output") / "entry.txt"


def check_gate(text: str) -> None:
    """Fail loudly rather than emit an entry the gate would refuse."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} characters, gate allows 1-160")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be a single non-blank line")


def main() -> None:
    check_gate(ENTRY)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
