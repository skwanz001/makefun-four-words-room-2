#!/usr/bin/env python3
"""Entry for make.fun bounty: Four Words, One Room.

Writes one line (<=140 chars): a sentence said out loud in a room and
immediately regretted, with at most one sentence of context before it.
Standard library only.
"""

ENTRY = (
    "First day, the CEO asked for my honest opinion. "
    "'It reads like someone wrote it on the plane.' He had."
)
# Angle, chosen over a whisper-overheard-by-the-client draft and a layoff-meeting
# blurt: the room is visible in three beats (first day, the CEO, an honest
# opinion asked for), the regret needs no explanation (the speaker just told
# the CEO his own work reads rushed, to his face, on day one), and the
# two-word kicker "He had." lands the sting. The quoted line sounds said,
# not written: blunt, unpolished, no polish for its own sake. 103 chars.


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
