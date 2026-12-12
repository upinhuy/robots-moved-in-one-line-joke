"""One-line joke entry: robots quietly taking over everyday life.

The program writes a single joke to /output/entry.txt. The joke is built
on a specific everyday chore (a robot vacuum cleaning the house) and turns
on a fresh twist that belongs only to this joke: the vacuum files a noise
complaint against the family dog, and the dog ends up in mediation.
"""

import os

JOKE = (
    "My robot vacuum filed a noise complaint against the dog, "
    "and now the dog has to attend mediation on Tuesdays."
)


def main():
    # The sealed gate requires UTF-8 text of 1 to 240 characters, not only
    # white space; refuse to write anything that would fail it.
    text = JOKE.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"joke is {len(text)} characters, gate needs 1-240")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
