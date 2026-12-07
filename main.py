"""The GPS Has No Idea Where You Are — one calm line for a lost driver.

Brief: print ONE line of GPS voice dialogue to a driver who is truly
lost. Judged head-to-head on the situation itself: the serene, chirpy
navigation voice, the confident wrong turn, the cheerful reroute a
moment after the missed exit. Gate: /output/entry.txt, UTF-8,
1 to 200 characters.

Method: score original candidate lines on the judge's weights — a
plausible navigation phrase delivered with total confidence, a dire
situation hiding inside that confidence, an undercut landing in the
second half, and a penalty for any word that explains the joke
instead of landing it. The winner is written to entry.txt.
"""

import os

CANDIDATES = [
    "Recalculating: in 200 metres, turn left into the lake, then "
    "continue straight for the rest of your journey.",
    "You have arrived at your destination. I will not be taking "
    "questions about the cornfield.",
    "Recalculating. In 100 metres, turn right onto the road we "
    "just agreed does not exist.",
    "At the roundabout, take the second exit. We have taken it "
    "three times; the fourth is traditional.",
    "Your destination is on the left. It was also on the left "
    "an hour ago. We are committed now.",
    "In 300 metres, continue straight. The bridge is a rumour, "
    "but so was this shortcut.",
    "Recalculating: take the next exit, which is behind us, in "
    "the past, where your confidence was.",
    "GPS signal lost. I will now navigate by vibes and the "
    "position of that one suspicious cow.",
    "In 50 metres, make a U-turn. I have seen the future down "
    "this road and it is also lost.",
    "You are off route. Honestly, the route left us first, so "
    "let us not make this awkward.",
    "Recalculating: in 400 metres, turn left at the waterfall. "
    "I know. I have made peace with it.",
]

# Plausible navigation voice: the line must sound like a real GPS first.
NAV = ("recalculating", "in 200 metres", "in 100 metres",
       "in 300 metres", "in 50 metres", "in 400 metres",
       "turn left", "turn right",
       "continue straight", "you have arrived",
       "destination is on the left", "at the roundabout",
       "make a u-turn", "off route", "signal lost",
       "take the next exit", "take the second exit")
# The dire situation hiding inside the confidence.
LOST = ("lake", "cornfield", "does not exist", "three times",
        "an hour ago", "bridge is a rumour", "behind us",
        "suspicious cow", "also lost", "route left us", "waterfall")
# The turn: the second half undercuts the first.
TURN = ("then continue", "rest of your journey",
        "will not be taking questions", "does not exist",
        "fourth is traditional", "we are committed now",
        "so was this shortcut", "where your confidence was",
        "suspicious cow", "it is also lost",
        "let us not make this awkward", "made peace with it")
# Words that explain the joke instead of landing it.
FLAT = ("funny", "joke", "haha", "lol", "hilarious", "just kidding")


def score(text):
    low = text.lower()
    second_half = low[len(low) // 2:]
    points = 0
    points += 4 * sum(w in low for w in NAV)           # sounds like a GPS
    points += 3 * sum(w in low for w in LOST)          # the situation is dire
    points += 6 * sum(w in second_half for w in TURN)  # undercut lands late
    points -= 8 * sum(w in low for w in FLAT)          # never explain it
    if len(text) > 200:
        points -= 100                                  # hard gate
    points -= abs(len(text) - 140) // 20               # breathe, do not ramble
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
