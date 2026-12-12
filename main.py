#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Three original candidates drafted in-session; only the sharpest is printed:

1. CHOSEN: "★☆☆☆☆ 2:47 a.m., fourth night straight, eaten from the pot
   over the sink while he refreshed a bank app at $11.38 — I arrived
   with a flavour packet and a three-minute plan, which is two more
   plans than he's had all year."
   Why: the most vivid single scene (time, pot, sink, exact balance), the
   noodles speak as the reviewer, and the twist is earned by the packet
   and the three-minute cooking plan before the punchline lands last.
2. REJECTED: "★☆☆☆☆ He has eaten me 19 nights running, calls it 'meal
   prep' to his mother, and just spent $47 on a gym he hasn't visited —
   I am 39 cents of noodles, and I'm still the only investment here
   that's ever paid off."
   Why rejected: strong specifics, but the closing investment pun is a
   more familiar joke shape and the scene is reported rather than seen.
3. REJECTED: "★☆☆☆☆ He bought me in a 24-pack 'for emergencies,' then
   declared an emergency every night this month, including the night he
   ordered $63 of sushi to celebrate saving money — five stars for
   confidence, one for arithmetic."
   Why rejected: the sushi contradiction is funny, but two star verdicts
   blur the one-star Yelp voice and the arithmetic tag is less surprising.

The program is deterministic and standard-library only. It prints the
entry and, when MAKEFUN_OUTPUT_DIR is set, writes the same bytes plus a
trailing newline to entry.txt inside that directory.
"""

import os
import sys

ENTRY = (
    "★☆☆☆☆ 2:47 a.m., fourth night straight, eaten from the pot over "
    "the sink while he refreshed a bank app at $11.38 — I arrived "
    "with a flavour packet and a three-minute plan, which is two "
    "more plans than he's had all year."
)

# Pinned shape of the chosen line: 42 words, 219 characters, one line.
EXPECTED_WORDS = 42
EXPECTED_CHARS = 219

# Concrete beats that must survive any future edit, in order.
REQUIRED_BEATS = (
    "★☆☆☆☆",
    "2:47 a.m.",
    "fourth night straight",
    "pot over the sink",
    "$11.38",
    "flavour packet",
    "three-minute plan",
    "two more plans than he's had all year.",
)

# Generic phrasing that would flatten the review into a summary.
BANNED_PHRASES = (
    "life choices",
    "instant noodles",
    "delicious",
    "tasty",
    "would not recommend",
    "at the end of the day",
)


def validate(entry: str) -> None:
    assert "\n" not in entry, "entry must be one line"
    assert len(entry.split()) == EXPECTED_WORDS, len(entry.split())
    assert len(entry) == EXPECTED_CHARS, len(entry)
    pos = -1
    for beat in REQUIRED_BEATS:
        found = entry.find(beat)
        assert found > pos, f"beat missing or out of order: {beat!r}"
        pos = found
    lowered = entry.lower()
    for phrase in BANNED_PHRASES:
        assert phrase not in lowered, f"banned phrase present: {phrase!r}"


def main() -> int:
    validate(ENTRY)
    payload = (ENTRY + "\n").encode("utf-8")
    sys.stdout.buffer.write(payload)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        # The grader may run from "/" or a read-only cwd; only the
        # designated output directory is ever written to, and a
        # failure there must not change the printed entry or exit code.
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "wb") as fh:
                fh.write(payload)
            with open(path, "rb") as fh:
                assert fh.read() == payload, "entry.txt read-back mismatch"
        except (OSError, AssertionError):
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
