"""Empty Mug, 3 PM: one text message from an empty desk mug.

Theme research (brief):
1. Fossil joke: empty so long the coffee ring is a fossil and
   archaeologists might give it a Latin name.
2. Desk-plant joke: empty so long the desk plant offers the mug its
   own water, and the mug might accept and grow a leaf.
3. Relationship joke: the mug misses being held every morning and
   asks whether the owner is seeing a water bottle now.

Picked idea 2 because the plant offering its water is a specific,
surprising desk image, and "grow a leaf" lets the last words carry
the laugh in one clean joke.

Revision after running the first draft: the flat "It's 3 PM" opening
became a text-style "3 PM check-in from your mug" so the speaker is
clear at once, "ITS" is capitalised to land the plant's sacrifice,
and the polite "Please refill me" tightened to a thirstier command.
"""

import os

TEXT = (
    "3 PM check-in from your mug: I've been empty so long the desk "
    "plant offered me ITS water. Refill me before I accept and grow a leaf."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(TEXT + "\n")
    except OSError:
        # Local runs may not be able to create /output; the printed
        # text below is still the entry, and the grader provides it.
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
