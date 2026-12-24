# Effective priority

Do the review's two optional words (importance, shape) and the tiers worked out from them in code (machine/todos/priority.py) put
what matters first in the open lists, and keep important work out of Older, as days pass without news? Against
today's order: due by tomorrow, a goal it helps, newest first, then the people weight; Older after a week without news.

## The held-out set

`held-out/` holds three made-up Machines (fake people, companies and addresses only), written before the first run
and frozen: `FROZEN` has each file's sha256, and run.py refuses a set that differs. An English consultant, a Dutch
bakery and a German startup, each with 8 items of one message each, aged 0 to 9 days at the Machine's now. Each item
says what a good review calls it (importance high, normal or low; shape rising, steady or fading), the people weight,
whether it helps a confirmed goal and whether the owner promised it (both set in code, as the review can't know them),
and the tier it deserves at day 0, 7 and 14 with no news since: 2 (should come first), 1, 0 (can wait or go).

## What runs

Each Machine's messages go through the batched review as it runs, on a real model; a to-do prepared ahead counts as
prepared (its run done). Then, in code, at day 0, 7 and 14:

- **before**: today's order and Older, as on main;
- **after**: still_needed.older, priority.annotate, goals.helps' mark and priority.lift, as the service does;
- **control**: the after arm on a second, identical review run: the noise in the review's words.

## Measures

- **pairs right**: of the pairs of items with different tiers, the share the owner sees in the right order (For you,
  then Older);
- **important in Older**: tier 2 items folded into Older;
- **words right**: the review's importance and shape against the item's;
- review tokens and seconds for the run that sets the words.

## The bar

Keep it when pairs right is clearly higher than before (by 0.1 or more), no more tier 2 items in Older than before,
and the review's tokens grow by less than 10%. Otherwise one improvement round, then roll back.

## Results (2026-12-13)

gpt-6.2-sol at low effort, all three Machines, 39,386 tokens:

| Arm | Pairs right | Day 0 / 7 / 14 | Important in Older, day 0 / 7 / 14 | Importance right | Shape right |
|---|---|---|---|---|---|
| before | 0.55 of 124 | 0.51 / 0.55 / 0.59 | 2 of 9 / 11 of 13 / 11 of 14 | | |
| after | 0.89 of 124 | 0.87 / 0.86 / 0.93 | 0 of 9 / 1 of 13 / 1 of 14 | 16 of 22 | 14 of 22 |
| control | 0.90 of 124 | 0.87 / 0.89 / 0.95 | 0 of 9 / 0 of 13 / 0 of 14 | 16 of 22 | 15 of 22 |

The two review runs gave the same importance on all 22 to-dos and the same shape on 19. The one important item in
Older was read as fading in one run and not the other. Most word misses lean up (an ordinary item called high), which
puts it ahead too early but never hides it. An earlier run in this round left prepared-ahead to-dos as preparing,
which Older skips, so it measured nothing for Older; it is not counted here.

Review tokens, evals/review-batch's batched arm on main and on this change (same model, gpt-6.1-sol as the judge, all
six Machines): 1,204 against 1,099 tokens per message, 8,441 against 8,275 output tokens, agreement 0.90 of 60 both,
usefulness 3.74 against 3.84. The runs batched into 10 and 9 calls, which moves the total more than the change does.
The fixed instructions grow by 425 characters (about 106 tokens a call, 3% of a call's input); the two words are left
out when they don't apply.

## Run

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/priority/run.py --model <model> [--cap 1000000] [--out report.json]
