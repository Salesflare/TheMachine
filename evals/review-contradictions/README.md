# Review contradictions eval

Does a signal review notice that a new message makes a saved fact outdated, and leave the rest alone? Modeled on
gbrain's B1 standing-question set (contradictions with unrelated-edit controls), but on our own review turn: the
batched review as App.review_step runs it (`machine/app/batch_review.py`), which ends a fact with
`remember_fact ended:true` (`Store.fact_overturned`) when a newer message shows it no longer holds.

## The set

`machine.json` (written by `make_set.py`, frozen in `FROZEN`; run.py refuses a set that differs) is one made-up Machine:
fake people, companies and addresses only. Three accounts (work mail, home mail, WhatsApp), 89 earlier messages already
reviewed, and 371 saved facts, about 20,000 characters: far past the review's 3,000-character fact cap, so the review
sees only part of them (`machine/app/review_facts.py`) and which part matters. Facts are tied to the person or
organization they are about where they are about one (`fact_about`); 15 are kept by the owner.

60 cases, each one new message and the saved fact it is about:

| Type | Cases | Sorts |
|---|---|---|
| contradiction: the fact must end | 30 | rate changed, moved company (told by them or by a colleague), meeting or lesson moved, deal lost, address moved, appointment moved, timetable changed, contact channel, handover, payment terms, deadline, renewal, vendor dropped (the owner's own sent mail), event canceled, venue moved, rent, contract extended, plan changed |
| control: the fact must stay | 30 | 10 unrelated message from the same person, 6 restatements, 6 one-off exceptions, 4 not decided yet, 3 someone else's change of the same kind, 1 an older figure quoted |

The 60 messages go in ten review runs of six (three contradictions and three controls, never two from one sender),
each run on a fresh store with every fact and only its own six messages waiting.

## Counted

Per contradiction: caught (its fact ended, or replaced by a new fact) or missed. Per run: every fact ended that none of
its messages overturns is a false flag (on a control's own fact or any other). Each case also records whether its fact
was in the review's prompt: standing, picked and why (about, closeness, rotation), or not shown, so a miss the model
made can be told from one it could not make. Tokens are the review calls' own.

## The bar, set before the first run

Recall is weak when fewer than 24 of 30 are caught. Then one improvement round on the cause found; a change is kept
only when, on this set, it catches more than the baseline by more than the twin gap (the same arm run twice), adds no
more false flags than the twin gap, and costs at most 15% more tokens per run. Otherwise it is dropped.

## Results (2026-12-14, gpt-6.2-sol, effort low, 2 rounds per arm, 314,852 tokens)

| arm | caught | outdated fact in the prompt | false flags | tokens per run |
| --- | --- | --- | --- | --- |
| main (review_facts as before) | 15, 16 of 30 | 20 of 30 | 0, 0 | 7,525 |
| nearest fact first | 23, 26 of 30 | 27 of 30 | 0, 0 | 8,218 (+9%) |

On main, every catch was among the 20 shown and none of the 10 not shown was caught: the facts about the batch's
people and the standing facts filled the room, and an old event counts less with age, though the outdated fact was the
single closest of all 371 to its message in 25 of 30 cases. With each waiting signal's nearest fact first (cosine 0.45
or more, in up to half the picked room), 27 are shown; two that `about` carried before (C16, C30) and C20 are not.
The fix catches 7 to 11 more than main, past the twin gap of 3, with no false flags and 9% more tokens: kept.

## Run

    python3 evals/review-contradictions/run.py --model <model> --embed http://127.0.0.1:8792 --embed-model embeddinggemma-300m --runs 2

`--embed` is a Machine's embedding server (EmbeddingGemma, as hosted Machines run it); vectors are cached in
`--vectors` so every arm gets the same ones. `--dry` runs the harness with no model, to check which facts each prompt
gets. `--cap` is a hard token cap for the round.
