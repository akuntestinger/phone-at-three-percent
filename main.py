#!/usr/bin/env python3
"""47 Tabs and a Recipe: a one-line comedy entry.

Writes one original funny sentence (137 characters, under the
140-character gate), spoken by a phone whose battery has just hit
3% and is about to die, to entry.txt in $MAKEFUN_OUTPUT_DIR when
set, else /output/entry.txt. The joke stages the phone's death as
a concrete act of triage: it has closed everything except the
owner's 47 open tabs, refusing to be why they lose the recipe they
swore they would cook.
"""
import os

LINE = (
    "I'm at 3%: I've closed everything except your 47 open tabs, "
    "because even dying, I won't be why you lose that recipe you "
    "swore you'd cook."
)


def main():
    # The gate is 1-140 UTF-8 characters on one line; fail loudly
    # here rather than ship an entry the scorer would mark invalid.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    # The premise must be unmistakable on the first read: the phone
    # names its 3% battery before the punchline lands.
    assert LINE.startswith("I'm at 3%:")
    # The concrete stake and the closing twist are the joke; guard
    # both so a future edit cannot flatten it into a generic quip.
    assert "47 open tabs" in LINE and LINE.endswith("swore you'd cook.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
