"""Mom Just Learned to Text: one line, at most 120 characters.

Candidates weighed against the judge's order (real mom texture first,
then the laugh): an all-caps "THIS IS MOM, I AM TEXTING" announcement,
a plea to make the letters small again after shouting at Dad all
morning, and a secret meant for one kid landing in the family group
chat. The group-chat reveal wins: it stacks three recognisable mom
tells in one breath (caps lock she cannot switch off, a confession
about the favorite child, and signing her own text "LOVE MOM"), and
the punch lands in the brother replying. Every word earns its place.
"""

import os
from pathlib import Path

MAX_CHARS = 120

TEXT = (
    "DONT TELL YOUR BROTHER YOURE MY FAVORITE. WHY IS HE REPLYING?? "
    "IS THIS THE FAMILY CHAT. LOVE, MOM"
)


def validate(text: str, max_chars: int) -> str:
    """Guard the contest constraints before anything is written."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or not text:
        raise ValueError("entry must be non-empty with no outer whitespace")
    if len(text) > max_chars:
        raise ValueError(f"entry is {len(text)} chars, cap is {max_chars}")
    return text


validate(TEXT, MAX_CHARS)


def write_entry(output_dir: Path, text: str) -> Path:
    """Write the one-line entry as UTF-8 with no trailing newline."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    with target.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return target


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    target = write_entry(output_dir, TEXT)
    print(f"wrote {len(TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
