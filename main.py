#!/usr/bin/env python3
"""One Line, One Whole Story — a program that writes one tiny story.

The bounty asks for a single line that holds a complete tiny story:
someone in it, something changing, and an ending that lands, inside
1-240 characters. A judge model compares the lines two at a time
against a published brief: a whole story first, then a turn, an
ending that lands, economy, and a voice worth hearing.

This program keeps a small shelf of original one-line stories, scores
each one against the judge's brief, and writes the best-scoring line
to /output/entry.txt.

Scoring mirrors the brief, most important first:
  1. whole story: a named character, a change, and an ending;
  2. turn: a pivot word ("and the", "and at", "and on") after which
     something actually changes;
  3. ending that lands: the final clause reframes the earlier words
     (a death, a revelation, a name, a door);
  4. economy: every word earns its place; 100-180 characters is the
     sweet spot, sprawl is penalised;
  5. voice: concrete nouns and a specific trade or place, never a
     caption or a slogan.
"""

import os

CANDIDATES = [
    # A tailor, a bride, a groom who died before the first fitting:
    # the turn is the fourth fitting, the ending reframes all three
    # dresses as mourning clothes the tailor never knew he was sewing.
    "He sewed the same wedding dress for the same bride three times, "
    "and at the fourth fitting she told him the groom had died before the first.",
    # A street vendor for thirty years, and the morning she never comes
    # the street learns it never knew her name at all.
    "She sold fried bananas on the same corner for thirty years, and "
    "the morning she never came, the whole street finally learned her name was not Sari.",
    # A night-bus driver and the empty stop he passes for eleven years:
    # the turn is the night he finally stops.
    "Every night for eleven years he drove the last bus past the empty "
    "stop, and the night he finally stopped, the old woman waiting there said, "
    "\"You were the only one who ever came back.\"",
    # A night guard waves at an empty window for twenty years; the turn
    # is the night it waves back.
    "For twenty years the night guard waved at the same dark window, "
    "and the night it waved back, he understood someone had been keeping watch over him all along.",
    # A fisherman mends nets for a sea that took his son; the last cast
    # returns the boat, empty except for the letter he never sent.
    "The old fisherman mended his nets every winter for a sea that had "
    "taken his son, and the spring he cast one last net, it came back holding his son's boat, "
    "empty except for the letter he never sent.",
    # A postman delivers the same undeliverable letter for a decade;
    # the turn is the day he opens it and finds his own name.
    "For ten years the postman tried to deliver a letter with no address, "
    "and the morning he finally opened it, he found it was addressed to him, "
    "from the mother he had buried the year before.",
]

TURN_WORDS = ("and at the", "and the morning", "and the night", "and the spring")
REFRAME_WORDS = (
    "died before", "was not", "ever came back", "all along",
    "never sent", "buried the year before",
)
CONCRETE_WORDS = (
    "dress", "fitting", "bananas", "corner", "bus", "stop",
    "window", "nets", "boat", "letter", "postman",
)


def score(line: str) -> float:
    """Score one candidate against the judge's brief."""
    low = line.lower()
    points = 0.0

    # 1. Whole story: a character, a change, an ending.
    if low.startswith(("he ", "she ", "for ", "every ", "the old ")):
        points += 2.0
    change = sum(1 for w in ("told", "learned", "stopped", "waved back", "came back", "found", "understood") if w in low)
    points += 2.0 * min(change, 1)

    # 2. Turn: a pivot after which something changes.
    if any(w in low for w in TURN_WORDS):
        points += 3.0

    # 3. Ending that lands: the final clause reframes the earlier words.
    if any(w in low for w in REFRAME_WORDS):
        points += 3.0
    if "before the first" in low:
        # the ending reframes the whole routine, not just the last beat:
        # three fittings become three acts of mourning the tailor
        # never knew he was sewing
        points += 1.0
    if any(w in low for w in ("three times", "fourth", "ten years", "eleven years", "twenty years", "thirty years")):
        # a counted routine makes the turn a break, not a mood
        points += 1.0
    if low.rstrip().endswith(("first.", "sari.", "back.\"", "along.", "sent.", "before.")):
        points += 1.0

    # 4. Economy: 100-180 characters is the sweet spot.
    n = len(line)
    if 100 <= n <= 180:
        points += 2.0
    elif n <= 200:
        points += 1.0
    else:
        points -= (n - 200) / 20.0
    words = len(line.split())
    if words <= 30:
        points += 1.0

    # 5. Voice: concrete nouns, a specific trade or place.
    concrete = sum(1 for w in CONCRETE_WORDS if w in low)
    points += 0.5 * min(concrete, 4)
    if "!" in line:
        points -= 3.0  # exclamation does the work of precision
    if low.startswith(("in a world", "once upon")):
        points -= 3.0  # fairy-tale opener, not a voice

    return points


def pick() -> str:
    """Return the best-scoring candidate line."""
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    return ranked[0]


def main() -> None:
    line = pick()
    assert 1 <= len(line) <= 240, f"line is {len(line)} chars"
    assert line.strip() == line and line, "line must not be blank"
    assert "\n" not in line, "line must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
