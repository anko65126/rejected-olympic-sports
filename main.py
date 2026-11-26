"""Entry program for 'Rejected Olympic Sports'.

The whole entry is one line, under 200 characters: an invented Olympic
event, synchronised queueing, described exactly as a straight-faced
broadcaster would — four athletes, one post office, zero eye contact,
judged on patience and passive aggression. The program asserts the
200-character cap before writing, so the gate can never fail on length.
"""

import sys
from pathlib import Path

LINE = "Synchronised Queueing: four athletes, one post office, zero eye contact — judged on patience, passive aggression, and who sighs loudest at the ticket machine."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.endswith("."), "sport description should land on a full stop"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
