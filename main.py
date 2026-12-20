"""
Mom just learned to text: entry design notes.

Candidates I weighed before settling:
  1. A long all-caps ramble about passwords and the wifi router. Funny,
     but it reads like a tech-support joke wearing a mom costume; the
     prompt wants the specific chaos of a mother discovering group chats.
  2. A sweet sign-off gag ("LOVE, MOM" under a grocery list). Warm, yet
     the stakes are zero, so the laugh evaporates before the sign-off.
  3. A birthday reminder sent to the wrong thread. Relatable, but the
     wrong-recipient mechanic alone is a well-worn trope by now.
  4. The favorite-child secret detonating inside the family chat. This
     one stacks three jokes in a single breath: the caps lock she cannot
     find, the confession no parent is supposed to make out loud, and
     the dawning horror as the supposedly private thread turns out to be
     the whole family. Then the formal signature lands like a letter
     closing, which is exactly how a new texter thinks messages end.

Why the winner works: every clause escalates. A whispered instruction,
a double question mark as panic sets in, the realization, and finally
the unbothered sign-off. Nothing needs explaining; the scene plays in
the reader's head instantly, brother included.

Character count: the line is 97 characters, comfortably under the 120
cap, so the shouting stays punchy instead of sprawling. No lowercase
anywhere, because mom has not found that key yet and honestly may
never need it.
"""

import os
import sys
from pathlib import Path

MOMS_BROADCAST = (
    "DONT TELL YOUR BROTHER YOURE MY FAVORITE. WHY IS HE REPLYING?? "
    "IS THIS THE FAMILY CHAT. LOVE, MOM"
)
SHOUTING_LIMIT = 120
EXPECTED_LENGTH = 97


def inspect_the_damage(line):
    """Refuse to send anything mom would regret twice."""
    if not line:
        raise ValueError("mom sent an empty text, impossible")
    if line != line.strip():
        raise ValueError("stray whitespace at the edges of the text")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("mom texts in one line only, no tabs or breaks")
    if len(line) > SHOUTING_LIMIT:
        raise ValueError(f"over the {SHOUTING_LIMIT}-character cap")
    if len(line) != EXPECTED_LENGTH:
        raise ValueError("length drifted from the rehearsed 97 characters")
    if line != line.upper():
        raise ValueError("caps lock must stay on for the whole message")
    if "LOVE, MOM" not in line:
        raise ValueError("no sign-off, so it cannot be from mom")
    # The joke needs both the brother reading along and mom's panic
    # punctuation; without either, the escalation collapses.
    if "BROTHER" not in line or "??" not in line:
        raise ValueError("brother and the double question mark are essential")
    if line.count("  "):
        raise ValueError("double spaces would break the rehearsed length")
    return line


def deliver_to_family_chat(line):
    """Write the entry exactly as mom typed it: no trailing newline."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main():
    checked = inspect_the_damage(MOMS_BROADCAST)
    written_to = deliver_to_family_chat(checked)
    print(f"mom's text delivered to {written_to} ({len(checked)} chars)")
    print(checked)
    return 0


if __name__ == "__main__":
    sys.exit(main())
