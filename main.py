"""One-line entry: a loading screen tip for real life.

Written in loading-screen voice -- second person, fake-helpful, one clean
turn: saving money framed as an unmarked side quest whose boss, Rent,
respawns every thirty days.  One sentence, well under 25 words.
"""

import os

LINE = (
    "Tip: Saving money is your unmarked side quest: no map, no marker, "
    "and the boss, Rent, respawns every 30 days."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
