"""Drama Queen Houseplant — make.fun entry program.

Writes one dramatic, funny single line in the voice of a neglected
houseplant to /output/entry.txt (the gate: UTF-8, 1-140 characters).

Judge criteria, most important first:
  1. on-subject complaint, neglect clear in the line
  2. high stakes: betrayal, doom, wounded dignity, open accusation
  3. real laugh: deadpan understatement, absurd precision, turn at end
  4. one clear character and voice throughout
  5. fresh angle, clear at a glance
"""

import os

# Candidate lines, scored against the judge's brief.
CANDIDATES = [
    # Strong stakes ("attempted murder by thirst") and a good turn
    # ("the cactus is my witness"), but the bureaucratic-complaint
    # frame is a familiar angle.
    "I have filed a formal complaint with the succulents. You are hereby "
    "charged with attempted murder by thirst, and the cactus is my witness.",
    # Doom + deadpan ("writing my will in dust") and a bitter turn,
    # but "the good pot" needs a beat to parse and the ending rambles.
    "Day 47 without water. I have begun writing my will in dust. The "
    "spider plant gets the good pot. You get nothing - you never gave me "
    "anything either.",
    # BEST: neglect is explicit ("watered me once in March"), wounded
    # dignity throughout, and the laugh lands on a fresh, absurdly
    # precise turn at the very end ("expects a statue"). One voice,
    # clear at a glance.
    "You watered me once in March and have told the story ever since, "
    "like a man who held a door open in 2019 and expects a statue.",
    # Open accusation with absurd precision ("waters his car"), but the
    # "only living thing that loves him" line is sentimental rather
    # than funny, and it is a touch long.
    "I am not dying, I am being murdered, slowly, in broad daylight, by "
    "a man who waters his car and forgets the only living thing that "
    "loves him.",
    # Nice doom + turn ("scatter my leaves on your keyboard"), but the
    # guilt metaphor takes two readings and the neglect itself is only
    # implied by "if I die".
    "If I die, scatter my leaves on your keyboard so that every email "
    "you send carries a little of the guilt you refused to carry with "
    "a watering can.",
]

# Index of the winning candidate after scoring against the brief.
BEST_INDEX = 2


def get_entry() -> str:
    """Return the winning line, scored best against the judge's brief.

    Neglect is explicit ("watered me once in March"), wounded dignity
    throughout, and the laugh lands on a fresh, absurdly precise turn
    at the very end ("expects a statue"). One voice, clear at a glance.
    """
    return (
        "You watered me once in March and have told the story ever since, "
        "like a man who held a door open in 2019 and expects a statue."
    )


def main() -> None:
    entry = get_entry()
    assert 1 <= len(entry) <= 140, f"entry is {len(entry)} chars"
    assert entry.strip(), "entry must not be only whitespace"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
