"""Mom Just Learned to Text: one line, at most 120 characters.

Builder-session revision, re-weighing the candidates against real
mom texture first and the laugh second. The all-caps announcement
and the small-letters plea each carry only one joke. The family
group-chat reveal stacks three recognisable tells in a single
breath: caps lock she cannot switch off, a favorite-child
confession meant for one kid, and signing her own text
"LOVE, MOM". The brother replying is the punchline, so no word
is spent setting it up twice. At 97 characters the line stays
well under the cap, which keeps it feeling like a panicked
burst rather than a crafted paragraph. Nothing here needs
explanation, and that instant recognition is the whole entry.
"""

import os
from pathlib import Path

MAX_CHARS = 120

# The entry itself: one breath, three mom tells, brother as punchline.
TEXT = (
    "DONT TELL YOUR BROTHER YOURE MY FAVORITE. WHY IS HE REPLYING?? "
    "IS THIS THE FAMILY CHAT. LOVE, MOM"
)


def validate(text: str, max_chars: int) -> str:
    """Fail loudly if the line breaks any contest constraint."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty, no outer whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must stay on a single line, no tabs")
    if len(text) > max_chars:
        raise ValueError(f"entry is {len(text)} chars, cap is {max_chars}")
    return text


def write_entry(output_dir: Path, text: str) -> Path:
    """Write entry.txt as UTF-8, exactly the line, no trailing newline."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="")
    return target


def main() -> None:
    """Validate the entry, then write it to the output directory."""
    line = validate(TEXT, MAX_CHARS)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    target = write_entry(output_dir, line)
    print(f"wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
