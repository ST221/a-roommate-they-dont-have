"""Entry for "Your Fridge Writes Your Dating Profile" on make.fun.

The fridge vouches for its owner with one flattering claim, offers the
labels on its top shelf as proof, and the last four words undo it.

Second line for this contest. The first one (protein shakes in front of a
cheesecake) placed in the lower half of the first blind round: its
punchline took a long clause to arrive. This one keeps the same earnest
voice and gets to the turn sooner.
"""

import os
import sys

LIMIT = 200  # the gate takes 1 to 200 characters of UTF-8 text
LINE = (
    "My owner sets healthy boundaries: every yogurt on my top shelf is"
    " labeled \"NOT YOURS,\" and they live alone."
)


def problem(text):
    """Returns why the gate or the brief would refuse text, or None."""
    if not text.strip():
        return "the line is blank"
    if len(text.splitlines()) != 1:
        return "the profile breaks across more than one line"
    if len(text) > LIMIT:
        return "the line has %d characters, more than %d" % (len(text), LIMIT)
    if text.count('"') % 2:
        return "a quotation mark is left open"
    return None


def main():
    why = problem(LINE)
    if why:
        sys.exit("entry.txt not written: " + why)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(LINE)
    with open(path, encoding="utf-8", newline="") as back:
        if back.read() != LINE:
            sys.exit("entry.txt did not read back as written")


if __name__ == "__main__":
    main()
