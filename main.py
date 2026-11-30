"""Cat Hotel Review: One Line, No Mercy.

Writes the winning one-line hotel review, in a cat's voice, to
/output/entry.txt. The line reviews the human the way a guest would
review a hotel stay: check-in, the staff, and the room.
"""

import os

ENTRY = (
    "Check-in took nine years. The staff kept calling it "
    "'adoption paperwork'. I signed with a paw and took the "
    "penthouse windowsill."
)


def main():
    # The gate allows 1 to 159 characters; refuse to write an over-long line.
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars, cap is 159"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
