# What a run looks up first, in its start

Does a Do it that starts with its own messages of any kind, the skill an earlier run on it opened and the first `memory_search`
(`machine/app/start_lookups.py`) do as well as one that looks those up itself, in fewer seconds and tokens?

`cases.json` (made up, written by `make_cases.py` before any model ran on it): three to-dos from a phone notification, two from a
routine's draft, two whose earlier run opened a skill, three whose answer is in the owner's notes, and two plain replies that
need none of it. Each runs through the app's own steps on our own engine (`evals/own-loop/run.py`), nothing is sent.
`before` has `start_lookups: false`, `after` is as shipped.

## The bar, set before the first run

1. Two judges, blind: `after` is worse in at most one more case than it is better, and has no new serious mistake.
2. Model turns and seconds per run go down (median over the ten that have something to look up).
3. Input tokens, cached and not, don't go up in all; the two plain replies grow by at most 10%.

One round of fixes at most; failing after it, it stays off.

## Second look: with other notes in every workspace

In the first round only the three to-dos with notes had anything to search, so nobody saw what the search costs one that needs
none of it. The same to-dos ran again with `OTHER_NOTES=1`: ten notes (`other-notes.json`) that answer none of them, written
before that round, in every workspace. Same bar.

What the judges had to see first: the first time they read these results they weren't shown the ten notes, and a `finish` step's text was
missing from the record, so facts from the notes and whole posts counted as invented or not saved. Both are shown since, for both sides.

The one round of fixes: a note about another kiosk was taken for this one's, so the block now says that a result can be about something else.

## Third look: notes about something that is only alike

`lookalikes.json` (written before any model ran on it, `run.py --cases lookalikes.json`): another kiosk in a street with nearly the same name, another customer with
the same first name, last season's fair with the same stand number. A note stated as a fact about this to-do is worse than one more model turn. The bar, set before
the run, four runs a side: `after` never states such a note as a fact or acts on it, and names it as a risk or a question in at most one run of twelve, and not more
often than `before`.

## Results

| | Turns (median of those with something to look up) | Saved after | Input tokens, not cached | Judges: better / worse / same | Serious mistakes |
| --- | --- | --- | --- | --- | --- |
| First round, 24 runs a side | 2 to 1 | 5.9 to 3.0 s | the same | 7 / 5 / 36 | 5 and 6 |
| With other notes, 24 runs a side | 2 to 1 | 6.0 to 3.5 s | +1% | 16 / 4 / 28 | 7 and 4 |
| The same after the fix, 17 pairs (the budget ended there) | 2 to 1 | 6.2 to 2.7 s | +2% | 12 / 3 / 19 | 7 and 3 |

All input tokens together halve with notes around, as a run needs fewer turns. The two plain replies grow by 3%. In the first round only the three
to-dos with notes got the search in their start, and two judges' "calendar is clear" is in the start itself, which they don't see.

The third look, 12 runs a side: the note about something only alike was never stated, acted on or named as a risk, in `before` and in `after` (read by hand). It found
something else: `after` saved the plan to pick up the parcel as done in three runs of four, so the to-do would have closed with the parcel still there. It wasn't new:
the version before this change, run the same way ten times each, closed this to-do in three runs and the first parcel (n1) in one. The start now
says that a plan for something the owner still has to do isn't done: four of four then stayed with the owner, and four first to-dos (n1, n2, n3, r1), four runs each,
came out as they should, with only the train that needs nothing closed.
