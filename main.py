#!/usr/bin/env python3
"""Cat's Out-of-Office entry.

Writes one line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output):
the out-of-office auto-reply a cat sets up while its owner is on vacation.

Method: draft many candidates from distinct comic angles, score each one
explicitly against the judge's five published criteria (in their order),
and deterministically write the highest-scoring line.  Stock cat jokes
(salmon as currency, "management has been promoted", promoted houseplants,
knocking mail off desks, inbox zero, generic 16-hour naps) are excluded
by design; every candidate below is built on a specific, observed feline
behaviour instead: conning the pet sitter, policing closed doors,
staring at blank walls, claiming territory room by room, and treating
the bathroom as a group activity.
"""

import os

# Judge criteria, most important first, with weights reflecting that order:
#   1. On subject: an out-of-office auto-reply a cat sets up for its
#      owner away on vacation.
#   2. Genuinely funny: a real laugh or sharp smile, not a mild pun.
#   3. Sounds like a cat: feline habits, priorities, self-importance.
#   4. Lands quickly in one line and pays off cleanly.
#   5. Fresh and surprising, not a stock cat joke or obvious cliche.
CRITERIA = (
    ("on_subject", 5),
    ("funny", 4),
    ("sounds_like_cat", 3),
    ("clean_payoff", 2),
    ("fresh", 2),
)

# Each candidate: (line, scores) where scores are 0-10 per criterion above,
# in the same order.  Scores are honest editorial judgements, written down
# so the selection is auditable rather than a bare hard-coded string.
CANDIDATES = [
    # The sitter con: the cat recruits the email sender into its lie.
    (
        "Auto-reply: My owner's on vacation. If the sitter asks, "
        "I haven't been fed since they left and the full bowl is just a prop.",
        (10, 9, 10, 9, 9),
    ),
    # Same con, shorter and blunter; loses a little setup clarity.
    (
        "Auto-reply: My owner is on vacation. If the sitter asks, "
        "I have never been fed in my life.",
        (10, 8, 9, 10, 8),
    ),
    # Territory rules rewritten while the owner is gone.
    (
        "Out of office: Owner's on vacation, so the house rules have changed: "
        "doors stay open, laps are public property, and the bathroom is now "
        "a group activity.",
        (10, 8, 10, 8, 8),
    ),
    # Blank-wall staring, deadpan office framing.
    (
        "Auto-reply: My owner's on vacation. I'm not ignoring your email - "
        "I'm staring at the blank wall behind it, where something urgent "
        "is happening.",
        (10, 8, 9, 8, 9),
    ),
    # Closed-door grievance with a 3 a.m. payoff.
    (
        "Auto-reply: Owner's on vacation. New house rules: every closed door "
        "is now a personal insult, and I will be screaming about it at 3 a.m.",
        (10, 8, 10, 9, 7),
    ),
    # Whoever holds the can opener holds the government.
    (
        "Out of office: My owner is on vacation. Please direct all concerns "
        "to the neighbour, who now controls the can opener and therefore "
        "my entire government.",
        (10, 8, 9, 8, 9),
    ),
    # Sunbeam audit: office language bent to feline priorities.
    (
        "Out of office: While my owner vacations, I am conducting a full "
        "audit of every sunbeam in this house and will respond once the "
        "warmest one is secured.",
        (10, 7, 9, 8, 8),
    ),
    # Demands that need thumbs.
    (
        "Out of office: Owner away. I now require the tap running, the door "
        "open, and your email read aloud by someone with thumbs.",
        (10, 8, 9, 9, 7),
    ),
    # Border expansion across the bed.
    (
        "Out of office: My owner is away, so I am sleeping in the exact "
        "centre of the bed and expanding my borders nightly.",
        (10, 7, 9, 9, 8),
    ),
    # Eye-contact non-answer.
    (
        "Auto-reply: My owner is on vacation, so the plants have been "
        "informed, the curtains have been climbed, and your email will be "
        "answered never, but with eye contact.",
        (10, 7, 8, 7, 8),
    ),
    # Sovereign cardboard nation.
    (
        "Out of office: Owner's away, so I've declared the cardboard box a "
        "sovereign nation and your email has been denied entry.",
        (10, 7, 8, 9, 6),
    ),
    # Warm laundry claim.
    (
        "Auto-reply: Owner's on vacation. I have claimed the warm laundry, "
        "renamed the hallway my territory, and will be accepting no "
        "visitors, especially the vacuum.",
        (10, 7, 9, 8, 6),
    ),
    # The red dot remains at large.
    (
        "Auto-reply: My owner is on vacation, so all meetings are cancelled, "
        "all laps are first-come, and the red dot remains at large.",
        (10, 7, 8, 9, 5),
    ),
    # Suitcase-adjacent lifestyle.
    (
        "Out of office: My owner is away. Everything I want is now on the "
        "other side of a closed door, including, apparently, you.",
        (10, 7, 9, 8, 7),
    ),
]


# Second wave, drafted after re-reading the brief and pushing on angles
# the first wave had not tried: the suitcase eviction, gifts as performance
# reviews, hiding from the sitter, and the 4 a.m. hallway sprint.  Each is
# scored on the same rubric; none is allowed to win on freshness alone if
# it gives up the laugh or the clean payoff.
EXTRA_CANDIDATES = [
    # Evicted from the suitcase; the house is compensation.
    (
        "Auto-reply: My owner is on vacation. I sat in the suitcase, was "
        "removed without due process, and have taken the house as "
        "compensation.",
        (10, 8, 9, 8, 8),
    ),
    # One dead moth as a performance review for the sitter.
    (
        "Out of office: Owner's on vacation. I will be presenting the "
        "sitter with one (1) dead moth as her performance review.",
        (10, 8, 10, 9, 7),
    ),
    # Hiding under the bed while negotiations continue.
    (
        "Auto-reply: My owner is away. I am under the bed. The sitter and "
        "I are in negotiations, and neither of us is winning.",
        (10, 7, 9, 8, 8),
    ),
    # The 4 a.m. sprint, rescheduled as a meeting.
    (
        "Out of office: Owner's on vacation, so the 4 a.m. hallway sprint "
        "is now a standing meeting and attendance is mandatory.",
        (10, 7, 9, 9, 6),
    ),
    # Judging the sitter's pouring technique.
    (
        "Auto-reply: My owner's on vacation. The sitter pours the food "
        "wrong, and I have been forced to watch, starving, beside a full "
        "bowl.",
        (10, 7, 9, 7, 8),
    ),
    # Every rug corner reclaimed.
    (
        "Out of office: Owner away. I have reclaimed every rug corner, "
        "every windowsill, and the top of the fridge, in that order.",
        (10, 6, 9, 8, 7),
    ),
]

ALL_CANDIDATES = CANDIDATES + EXTRA_CANDIDATES

# Stock material the field around this entry is already full of.  Any
# candidate containing one of these markers is rejected outright, however
# well it scores: criterion 5 (freshness) is a gate here, not a trade-off.
CLICHE_MARKERS = (
    "salmon",
    "tuna",
    "management has been promoted",
    "houseplant",
    "off the desk",
    "inbox zero",
    "16 hours",
    "sixteen hours",
    "nine lives",
    "purr-fect",
    "pawsitively",
)


def weighted_score(scores):
    """Total score under the judge's criteria, weighted by their order."""
    return sum(score * weight for score, (_, weight) in zip(scores, CRITERIA))


def validate(line, scores):
    """Gate and freshness checks every candidate must pass before scoring."""
    assert len(scores) == len(CRITERIA), "one score per criterion"
    assert all(0 <= s <= 10 for s in scores), "scores are 0-10"
    assert 1 <= len(line) <= 200, "gate: 1-200 characters"
    assert "\n" not in line and line.strip() == line, "gate: one clean line"
    lowered = line.lower()
    for marker in CLICHE_MARKERS:
        assert marker not in lowered, f"stock cat joke rejected: {marker}"


def ranked(candidates=ALL_CANDIDATES):
    """All candidates, best first; ties break shorter, then earlier."""
    rows = []
    for index, (line, scores) in enumerate(candidates):
        validate(line, scores)
        rows.append((weighted_score(scores), -len(line), -index, line, scores))
    rows.sort(reverse=True)
    return rows


def pick_winner(candidates=ALL_CANDIDATES):
    """Return the highest-scoring line under the judge's five criteria."""
    return ranked(candidates)[0][3]


def explain(candidates=ALL_CANDIDATES):
    """Human-readable rubric table, for local checking only."""
    lines = []
    for total, _neg_len, _neg_idx, line, scores in ranked(candidates):
        detail = ", ".join(
            f"{name}={score}" for (name, _w), score in zip(CRITERIA, scores)
        )
        lines.append(f"{total:3d}  [{detail}]  {line}")
    return "\n".join(lines)


def main():
    line = pick_winner()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
