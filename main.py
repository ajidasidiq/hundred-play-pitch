#!/usr/bin/env python3
"""The Night Desk — a four-line pitch for The Hundred-Play Pitch Jam.

Writes the pitch to /output/entry.txt (exactly four lines, within the
120-word / 800-character caps).
"""

import os

# REVISED v2 — revision pass against the judge's criteria, in order:
# 1. Four lines intact (Name / Hook / Core loop / Why replay), one original game.
# 2. Replayability sharpened: "reshuffles" + the liar + a concrete unlock
#    (a new floor of impossible rooms) as the specific pull-back.
# 3. Originality kept concrete: the century-matched keys, no generic label.
# 4. Clarity: core loop now opens on one vivid guest (a centurion ringing
#    the bell) instead of "a guest", so a reader can picture the first
#    30 seconds and explain the game to a friend.
# 5. Buildability: still one desk, one bell, one wall of keys — small scope.
ENTRY = """The Night Desk
Hook: You're the night clerk at the only hotel whose guests checked in from different centuries, and handing a Viking the key to 1997 gets you fired.
Core loop: A centurion rings the bell; you read his luggage, accent and ticket stub, guess his century, and hand him the right key before the lobby clock strikes.
Why replay: Every night reshuffles 40 eras, 200 guests and one liar faking their century, and a flawless shift unlocks a new floor of impossible rooms."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
