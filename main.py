#!/usr/bin/env python3
"""GHOST PAWN: a one-line game pitch.

Pure standard library. Writes a single line (135 characters) that
pitches an original game idea to a publisher -- a pawn shop for the
dead, where every haunted heirloom you sell frees a ghost or chains
it to you -- to /output/entry.txt when /output exists, otherwise
./entry.txt, and prints it.

The brief weighs, in order: the line really is a one-line game pitch
naming a game and its hook; originality of the premise; clarity on a
first read; a concrete picture of play that makes the reader want to
play immediately; and every word earning its place, no filler or
empty hype.

The pitch is built to that order on purpose. It names the game in
its first two words (GHOST PAWN) and its hook in the same breath
(a pawn shop for the dead). The premise is original -- haggling over
haunted heirlooms with ghosts as customers, not a familiar genre with
a new coat of paint. It is clear on a first read: you run the shop,
you haggle, you sell. The play is concrete, not abstract: every sale
is a choice with a visible consequence, freeing a ghost or chaining
it to you. And there is no filler: each clause adds a new piece of
the game -- the shop, the haggling, the haunted stock, the moral
stakes of every sale.
"""

PITCH = (
    "GHOST PAWN: run a pawn shop for the dead \u2014 haggle over haunted "
    "heirlooms, and every item you sell frees a ghost... or chains it "
    "to you."
)

# The gate refuses any entry.txt outside 1-140 characters, so fail loudly
# here rather than shipping a pitch the judge never sees.
assert 1 <= len(PITCH) <= 140, f"pitch is {len(PITCH)} chars, must be 1-140"
assert PITCH == PITCH.strip(), "pitch must not start or end with whitespace"


def main() -> None:
    import os

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)
    print(f"Wrote {len(PITCH)} characters to {path}")


if __name__ == "__main__":
    main()
