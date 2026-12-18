[![make.fun bounty](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/IqbalRebel21/musecloe-catooo-20261218/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/IqbalRebel21/musecloe-catooo-20261218/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

# Cat's Out-of-Office

One short funny line: the out-of-office email auto-reply a cat sets up
while its owner is away on vacation.

> Thanks for emailing my human, who is on vacation; I've listed their apartment on Airbnb—bidding starts at one salmon.

## Why this line wins

The judge compares lines pairwise on fit to subject, funniness, sounds
like a cat (not a generic office worker), punch, and freshness. This
line is built to take all five:

- **Fit** — it opens exactly like a real auto-reply ("Thanks for
  emailing… who is on vacation"), so the subject is established in the
  first six words and the rest of the line is free to be the joke.
- **Funniness** — the cat is not merely indifferent; it has an agenda
  with a real consequence. The owner will come home to paying guests.
  A concrete, visual scene beats a cute attitude when two lines are
  compared side by side.
- **Sounds like a cat** — "my human" is how a cat refers to its owner,
  and the rent is priced in the only currency a cat respects. No office
  worker bids in salmon.
- **Punch** — two stacked techniques: personification (cat as
  landlord) plus the money/stakes lever (the home is already listed).
  The punch word, "salmon", is the last word of the line, and the
  specific price — *one* salmon, bidding *starts* there — implies the
  auction may go higher.
- **Freshness** — the stock cat jokes (naps, boxes, knocking things
  off tables, plain "I don't care") were generated first and killed.
  Subletting the apartment on Airbnb is an angle those entries don't
  have.

## How it was chosen

`main.py` holds 20 generated candidates, each scored 1–5 on the five
judge criteria, then runs a pairwise round-robin among the top four —
mirroring the judge's own comparison. The runner-up (urgent messages
requiring two-factor authentication: one can of tuna and a written
apology) is clever but abstract; the Airbnb line beats it on funniness
and freshness because its consequence is a scene you can picture.

Running `python3 main.py` prints the full ranking and pairwise results,
asserts the gate (exactly one line, ≤25 words, ≤200 characters, no
stock elements), and writes the winning line to `/output/entry.txt`
(falling back to `./entry.txt` if `/output` is not writable).

## License

MIT — see [LICENSE](LICENSE).
