#!/usr/bin/env python3
"""One-Star Review, Written by the Cat -- entry program.

Writes the tournament-winning one-star review to /output/entry.txt.

The review won a 10-candidate knockout tournament judged pairwise by a
local judge following the bounty brief (owner's perspective, feline
grievance, concrete home-office detail, punchline that lands), including a
tie-break decider against the runner-up. It is 21 words / 97 characters,
inside the gate of 1-130 characters.
"""

import os

REVIEW = "One star. He feeds me late for 'deadlines', then naps at his desk. I have met the boss: it is me."

# Gate from RULES.txt: /output/entry.txt must be UTF-8 text of 1-130 chars.
assert 1 <= len(REVIEW) <= 130, "review outside the 1-130 character gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
