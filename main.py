"""The Fridge Texts at 3AM - one-line entry for make.fun.

Writes the fridge's 3am text message to /output/entry.txt.
The line was picked from eight drafted candidates for being the
most distinctive: a specific late-night image (shredded cheese
eaten by the handful in the fridge light), a fresh angle (the
light as a confession booth), and a dry reversal at the end
(the fridge, not the snacker, feels exposed).
"""

import os

LINE = (
    "it's 3am and you're eating shredded cheese by the handful "
    "in my light like a confession booth. somehow I'm the one "
    "who feels exposed."
)


def main():
    # Gate: /output/entry.txt must be 1-160 UTF-8 characters.
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
