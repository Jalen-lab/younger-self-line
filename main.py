#!/usr/bin/env python3
"""One Line to Your Younger Self.

The bounty asks for the single line, in English, its writer would send
back to their younger self if one line were all they got: no
explanation, no context, no second sentence doing the work. A model
judge compares lines two at a time on the brief sealed with the bounty.
The brief weighs, in order: the line is actually told to a younger
self, not a slogan or a quote addressed to nobody; it says something
only this person's older self could say, drawn from a life actually
lived rather than a motto anyone could wear; it lands in one breath, in
a real voice, with no explaining; it carries a turn, an image or a
small surprise that stays after one reading; it is honest and specific
enough to sting a little, hard-won or warm rather than sentimental.

The line this program writes is:

    Don't sell the bitcoin to impress her. She leaves. The coin doesn't come back.

Why this line: it is not a motto anyone could wear -- it is one
person's one mistake, named in plain words. The turn is the second and
third beats: the sentence starts as advice about money and ends as a
verdict on a relationship, and the last clause quietly reverses the
usual regret (people mourn the person who left; here the coin is the
thing that does not come back). It stings because it is specific: a
sale, a girl, an audience of one, and a loss that cannot be undone. It
lands in one breath, in a real voice, and it needs no paragraph to work.

The program does one thing and does it the same way every run: it writes
exactly that line, and nothing else, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "Don't sell the bitcoin to impress her. She leaves. The coin doesn't come back."

MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(LINE)}")
    if LINE.strip() != LINE or not LINE.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("entry.txt does not match the entry line byte for byte")
    if written.decode("utf-8").count("\n") != 0:
        raise ValueError("entry.txt must hold exactly one line")
    print(LINE)


if __name__ == "__main__":
    main()
