#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one funny one-line excuse for being late to
/output/entry.txt (single line, plain text, inside the 1-200 character
gate). Python 3, no dependencies.

v1 line — the couch-restraining-order angle (57 characters):
the couch, not the traffic or the alarm, is what kept me home. A
restraining order is the most bureaucratic way a piece of furniture
can say no, and "I tried to leave" frames it as a straight-faced
report to a boss. No stock culprit (no traffic, alarm, cat or
calendar), one breath, sounds like something a person would actually
blurt while stretching the truth as far as it will go.
v2 line — revised after running v1: moving the couch to the front of
the sentence puts the punch first, and "so I legally couldn't leave"
adds a second beat that also supplies the late mechanism itself — the
order is why I am late, not just why I stayed. "Took out" replaces
"filed" so the line shares no verb with any earlier entry of ours.
Final line: 67 characters, 12 words, one line — inside the gate.
"""

import os
import sys

EXCUSE = "My couch took out a restraining order, so I legally couldn't leave."


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
