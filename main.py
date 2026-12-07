"""The GPS Has No Idea Where You Are — one line, calm voice, lost driver.

The brief: the funniest single line a GPS could say to a driver who is
completely lost, judged head-to-head on the situation itself — the calm
chirpy navigation voice, the confident wrong turn, the cheerful reroute
a moment after the missed exit. The gate: /output/entry.txt, UTF-8,
1 to 200 characters.

The program scores candidate lines on the judge's weights: a plausible
navigation phrase spoken with total confidence, the comedy carried by
the gap between that confidence and the disaster, a turn in the second
half, and no explaining after the punch.
"""

import os

CANDIDATES = [
    "Recalculating: in 200 metres, turn left into the lake, then "
    "continue straight for the rest of your journey.",
    "Recalculating: in 200 metres, turn left into the lake. The "
    "water is shallow in my version, and the fish have been notified.",
    "You have arrived at your destination. This is not it, but we "
    "have been driving for six hours and I am tired too.",
    "In 50 metres, make a U-turn. Not because it helps — I just "
    "want to see the lake again.",
    "Recalculating. At the next junction, take the exit you "
    "missed four exits ago; it believes in you more than I do.",
    "Your destination is on the left. It has been on the left "
    "for 40 kilometres. I did not want to interrupt.",
    "In 300 metres, turn right. If the road ends, so does my "
    "responsibility; I am a voice, not a witness.",
    "Recalculating: continue straight. The bridge was optional "
    "in my version of the map.",
    "You are now off route. I have been off route emotionally "
    "since the second roundabout.",
    "At the roundabout, take the third exit. It is the one we "
    "keep passing; it has started waving back.",
    "GPS signal lost. Honestly, at this point, so am I — but "
    "let us both pretend this was the scenic route.",
]

# Plausible navigation voice: the line must sound like a GPS first.
NAV = ("recalculating", "in 200 metres", "in 50 metres", "in 300 metres",
       "turn left", "turn right", "u-turn", "you have arrived",
       "destination is on the left", "at the roundabout",
       "continue straight", "off route", "signal lost")
# The disaster hiding inside the confidence.
LOST = ("lake", "six hours", "missed", "40 kilometres", "road ends",
        "bridge", "roundabout", "scenic route", "waving back")
# The turn: the second half undercuts the first.
TURN = ("then continue", "but we", "not because", "more than i do",
        "did not want", "not a witness", "in my version", "emotionally",
        "started waving", "let us both pretend")
# Words that explain the joke instead of landing it.
FLAT = ("funny", "joke", "haha", "lol", "amazing", "incredible")


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in NAV)    # sounds like a GPS
    points += 3 * sum(w in low for w in LOST)   # the situation is dire
    points += 5 * sum(w in low for w in TURN)   # the undercut lands
    points -= 6 * sum(w in low for w in FLAT)   # never explain the joke
    if len(text) > 200:
        points -= 100                           # hard gate
    points -= abs(len(text) - 140) // 20        # room to breathe, no ramble
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) <= 200, "gate: 1 to 200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(best + "\n")
    print(best)
    print(f"[{len(best)} chars]")


if __name__ == "__main__":
    main()
