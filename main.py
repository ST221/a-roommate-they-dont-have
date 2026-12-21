"""Entry for "Your Fridge Writes Your Dating Profile" on make.fun.

The fridge writes its owner's profile in earnest, the way a proud friend
would: one flattering claim, one shelf of evidence, and the last words
give the owner away.

Revised once against the judge brief. The first draft took two sentences
("... They live alone."), and the brief asks for one sentence said in one
breath, so the reveal now closes a single sentence.
"""

import os
import sys

LIMIT = 200  # the gate takes 1 to 200 characters of UTF-8 text
LINE = (
    "Very into fitness: nine protein shakes, lined up in front of a cheesecake"
    " they swear belongs to a roommate they don't have."
)


def problem(text):
    """Returns why the gate would refuse text, or None when it passes."""
    if not text.strip():
        return "the line is blank"
    if "\n" in text or "\r" in text:
        return "the line breaks across more than one line"
    if len(text) > LIMIT:
        return "the line has %d characters, more than %d" % (len(text), LIMIT)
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
