"""Entry for "Your Fridge Writes Your Dating Profile" on make.fun.

The fridge vouches for a good provider, and its evidence names the real provider.

Third line for this contest. The yogurt line before it placed 1,419th of 5,037: it told
the reader what to think of the labels. This one only reads a label out.

Its first version was written unchecked. The brief wants one sentence, a profile written
by the fridge from what is inside it, with a fast punchline, so those are tested here.
"""

import os
import re
import sys

LIMIT = 200  # characters the gate takes
PROFILE = (
    "Good provider, 34, brings home dinner every night, and as his fridge I can"
    " confirm every box of it says \"Linda, Accounting.\""
)
LABEL = "Linda, Accounting."


def refusal(text):
    """The first reason not to enter text, or an empty string."""
    if not 1 <= len(text.strip()) <= len(text) <= LIMIT:
        return f"{len(text)} characters, 1 to {LIMIT} are allowed"
    if "\n" in text or len(re.findall(r"[.!?]", text)) != 1:
        return "it is not one sentence on one line"
    if "as his fridge I" not in text:
        return "the fridge does not say who is writing"
    if not text.endswith(f'"{LABEL}"') or text.count("Linda") != 1:
        return "the label has to come last, and only there"
    return ""


def main():
    reason = refusal(PROFILE)
    if reason:
        sys.exit("entry.txt not written: " + reason)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    data = PROFILE.encode("utf-8")
    with open(path, "wb") as out:
        out.write(data)
    with open(path, "rb") as back:
        if back.read() != data:
            sys.exit("entry.txt does not read back as written")


if __name__ == "__main__":
    main()
