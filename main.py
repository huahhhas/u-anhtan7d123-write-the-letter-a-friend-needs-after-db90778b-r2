#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""
import os
from pathlib import Path

LETTER = """Hey —
I know that sick, quiet shame. You bought because the group chat wouldn't stop, then sat in the kitchen at 2 a.m. refreshing the app, as if your thumb could pull the price back up. I did that too, and hid it like I'd failed a test everyone else passed.
You didn't. You just paid for the lesson I keep relearning: never buy to stop feeling left out. That urge makes any price look reasonable and any size feel too small, right up until it isn't.
Put the phone down tonight; you don't have to win it back to prove anything. The loss stings, but it can leave you with a clearer head. You're still the person I trust with hard things. This was tuition, not a verdict.
— Me
"""


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
