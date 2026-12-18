#!/usr/bin/env python3
"""Cat's Out-of-Office -- one-line entry builder.

Bounty: write ONE short funny line, the out-of-office email auto-reply a
cat sets up while its owner is away on vacation. The judge compares lines
pairwise on five criteria:

    1. fit      -- fits the subject (cat-written OOO auto-reply)
    2. funny    -- actually funny, not just cute
    3. cat      -- sounds like a cat, not a generic office worker
    4. punch    -- the turn lands, ideally on the last word
    5. fresh    -- not a stock cat joke everyone else will submit

Method (from the make.fun one-liner learning notes): generate many
candidates, kill the first stock ideas (naps, boxes, knocking things off
tables, plain "I don't care"), stack two techniques in the survivor
(personification + stakes, reversal + money lever), give the cat an
agenda with a real consequence, keep it 12-22 words, and put the punch
word last. Every candidate below is scored 1-5 on each judge criterion;
the top four then face each other pairwise, criterion by criterion,
mirroring how the judge itself compares entries.

Self-imposed gate for the winning line: exactly one line, at most
25 words, at most 200 characters, single auto-reply voice.
"""

# (line, (fit, funny, cat, punch, fresh), technique / why it lives or dies)
CANDIDATES = [
    # --- stock ideas, generated first and killed on freshness ---
    ("My human is away, so I will be napping and replying to no one.",
     (4, 2, 4, 2, 1), "stock: nap + indifference, the first idea everyone has"),
    ("Thanks for your email; my human is away and I am in a box.",
     (4, 2, 4, 2, 1), "stock: box joke, no agenda, no consequence"),
    ("My human is on vacation, so I have knocked his inbox off the table.",
     (4, 3, 4, 3, 1), "stock: knocking things, predictable by word six"),
    ("I am the cat, my human is away, and I simply do not care.",
     (3, 2, 3, 2, 1), "stock: plain indifference, zero turn"),

    # --- agenda candidates: the cat does something with consequences ---
    ("Thanks for emailing my human, who is on vacation; I've listed "
     "their apartment on Airbnb—bidding starts at one salmon.",
     (5, 5, 4, 5, 5),
     "personification + money stakes: cat as landlord subletting the "
     "home, auto-reply opening for fit, 'my human' and salmon-as-"
     "currency for cat voice, punch word 'salmon' last"),
    ("My human is on vacation; urgent messages now require two-factor "
     "authentication—one can of tuna and a written apology.",
     (5, 4, 5, 5, 4),
     "tech transplant + gatekeeping: office security ritual priced in "
     "tuna and remorse for leaving; clever, but abstract next to a "
     "rented-out apartment"),
    ("My human's vacation is approved; his return is not—leave tuna "
     "and a written apology for urgent matters.",
     (5, 4, 5, 5, 3),
     "reversal (cat as approving manager) + charging; overlaps the "
     "apology beat above, so only one of the two can survive"),
    ("My human is on vacation; I've extended it two weeks, changed "
     "the locks, and promoted myself to landlord.",
     (3, 5, 5, 5, 4),
     "escalation ladder of three beats; strong, but no auto-reply "
     "framing, so fit suffers"),
    ("My human is on vacation; this inbox is now a sovereign nation, "
     "and urgent matters require a visa and tuna.",
     (4, 4, 5, 4, 5),
     "territorial declaration + bureaucracy; fresh, but 'tuna' as the "
     "final beat is softer than a price"),
    ("My human is away until Monday; I've changed the locks, so his "
     "return now requires an appointment.",
     (4, 4, 4, 5, 4),
     "reversal + office ritual; elegant, but lock-changing is generic "
     "human mischief with only 'my human' marking the cat"),
    ("While my human is on vacation, I'm interviewing his replacement; "
     "urgent applicants should bring tuna and not mention the trip.",
     (4, 4, 5, 4, 4),
     "hiring agenda + wounded pride; the punch 'trip' needs a beat of "
     "inference to land"),
    ("I have sent my human on vacation for performance reasons; urgent "
     "matters will be handled by his replacement, me.",
     (4, 4, 4, 4, 4),
     "boss reversal; clean, but 'me' is a known punch shape"),
    ("My human returns Monday; until then I've moved all his meetings "
     "to 3 a.m., when serious business gets done.",
     (4, 4, 5, 3, 4),
     "cat-hours specificity; punch trails off instead of snapping"),
    ("My human is away, so I accepted his promotion, declined his "
     "meetings, and scheduled his performance review with me.",
     (4, 4, 4, 4, 3),
     "rule of three, office-flavoured; cat voice only in the tail"),
    ("My human is on vacation; I have outsourced his inbox to the "
     "Roomba, who answers everything by bumping into it.",
     (4, 4, 3, 4, 4),
     "delegation gag; the Roomba steals the scene from the cat"),
    ("Thanks for emailing my human; he is away, and I now charge one "
     "salmon per message opened.",
     (5, 3, 5, 4, 3),
     "charging lever alone; a price list is not yet a scene"),
    ("My human is on vacation; urgent matters have been delegated to "
     "the dog, who has been promoted to intern and blamed in advance.",
     (4, 3, 4, 3, 3),
     "delegation + pre-blame; two jokes competing, neither lands hard"),
    ("My human is away; I have approved all expenses under forty "
     "dollars, payable in treats, effective immediately.",
     (4, 4, 5, 3, 3),
     "expense-approval reversal; 'effective immediately' wastes the "
     "punch slot"),
    ("My human is on vacation and has been marked as spam; urgent "
     "senders may appeal to the neighbor's cat.",
     (4, 3, 3, 4, 3),
     "inbox mechanics; funny system, thin cat"),
    ("My human is away until Monday; his sofa is already sold, and "
     "the rest of the furniture is accepting offers.",
     (4, 4, 4, 4, 4),
     "selling-the-furniture agenda; good stakes, but the Airbnb "
     "version rents the whole home and prices it in fish"),
]

CRITERIA = ("fit", "funny", "cat", "punch", "fresh")


def total(scores):
    """Sum of the five judge-criterion scores (max 25)."""
    return sum(scores)


def ranked():
    """All candidates, best first; ties keep generation order."""
    return sorted(CANDIDATES, key=lambda c: total(c[1]), reverse=True)


def pairwise(a, b):
    """Compare two candidates criterion by criterion, judge-style.

    Returns (wins_a, wins_b): how many of the five criteria each line
    takes outright. Ties on a criterion go to neither.
    """
    wins_a = sum(1 for x, y in zip(a[1], b[1]) if x > y)
    wins_b = sum(1 for x, y in zip(a[1], b[1]) if y > x)
    return wins_a, wins_b


def pick_winner():
    """Top four by total score, then a pairwise round-robin.

    The winner must also beat the runner-up head-to-head; the Airbnb
    line does (funny + fresh against the two-factor line's cat voice),
    because a concrete, visual consequence -- strangers bidding salmon
    for the owner's home -- beats a clever but abstract ritual when the
    judge compares two lines side by side.
    """
    top = ranked()[:4]
    wins = {id(c): 0 for c in top}
    for i, a in enumerate(top):
        for b in top[i + 1:]:
            wa, wb = pairwise(a, b)
            if wa > wb:
                wins[id(a)] += 1
            elif wb > wa:
                wins[id(b)] += 1
    # Most pairwise wins; total score breaks any remaining tie.
    return max(top, key=lambda c: (wins[id(c)], total(c[1]))), top, wins


def check_gate(line):
    """Self-imposed safe gate: one line, <=25 words, <=200 chars."""
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip() == line and line, "entry must be non-empty, unpadded"
    words = line.split()
    assert len(words) <= 25, f"too many words: {len(words)}"
    assert len(line) <= 200, f"too many chars: {len(line)}"
    # Stock cat jokes are banned from the final line.
    lowered = line.lower()
    for stock in ("nap", "box", "knock", "do not care", "don't care"):
        assert stock not in lowered, f"stock element slipped in: {stock}"
    return len(words), len(line)


def write_entry(line):
    """Write the winning line to /output/entry.txt (fallback: ./entry.txt)."""
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    return path


def main():
    winner, top, wins = pick_winner()
    line = winner[0]
    words, chars = check_gate(line)

    print(f"{len(CANDIDATES)} candidates scored on "
          f"{'/'.join(CRITERIA)} (each 1-5, max 25):\n")
    for rank, (text, scores, note) in enumerate(ranked(), 1):
        print(f"{rank:2}. [{total(scores):2}/25] {scores} {text}")
        print(f"     {note}")

    print("\nPairwise round-robin among the top four:")
    for i, a in enumerate(top):
        for b in top[i + 1:]:
            wa, wb = pairwise(a, b)
            print(f"  {wa}-{wb}  {a[0][:52]}...  vs  {b[0][:52]}...")
    print(f"  pairwise wins: {[wins[id(c)] for c in top]}")

    path = write_entry(line)
    print(f"\nWinner ({words} words, {chars} chars) -> {path}:")
    print(line)


if __name__ == "__main__":
    main()
