#!/usr/bin/env python3
"""Marrowtide — make.fun "Name the Final Boss" entry.

Writes one original final-boss name to /output/entry.txt.

The name is chosen by a small deterministic scoring heuristic over a
shortlist of coined candidates. Each candidate is scored on four axes
(0-10 each): spoken weight (how heavy it sounds aloud), memorability
(how firmly it sticks after one hearing), menace/scale (does it read
as a final boss, not a mid-tier enemy), and freshness (a coined word,
not a blend of the usual shadow/dark/void/king parts).

Marrowtide wins: marrow gives it bone and visceral menace, tide gives
it unstoppable scale — a coined compound with a heavy two-beat spoken
cadence (MAR-row-TIDE) that is easy to remember and belongs to no
existing franchise. Python 3, no dependencies, deterministic.
"""

import os

# (name, spoken_weight, memorability, menace_scale, freshness)
CANDIDATES = [
    ("Marrowtide", 9, 9, 9, 10),
    ("Gristlehollow", 7, 7, 8, 8),
    ("Vexmaw", 6, 6, 7, 6),
    ("Threnody", 8, 6, 6, 7),
    ("Ossuary", 7, 7, 7, 6),
    ("Duskmaw", 6, 5, 6, 4),
]

WEIGHTS = (1.0, 1.0, 1.0, 1.0)


def score(candidate):
    """Weighted sum of the four axes; higher is better."""
    _, spoken, memorable, menace, fresh = candidate
    axes = (spoken, memorable, menace, fresh)
    return sum(w * a for w, a in zip(WEIGHTS, axes))


def pick_name():
    """Pick the highest-scoring candidate; ties break alphabetically."""
    best = max(CANDIDATES, key=lambda c: (score(c), tuple(-ord(ch) for ch in c[0])))
    return best[0]


def main():
    name = pick_name()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(name + "\n")


if __name__ == "__main__":
    main()
