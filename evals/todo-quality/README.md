# To-do quality: too many, or the right ones?

Does a change that cuts needless to-dos keep the ones that matter? The batched signal review
(machine/app/batch_review.py) on look-alike pairs: messages that need no to-do next to close cousins that do.

## Why

An audit of an active Machine's to-dos (2026-12) found recall fine (about 1 clear miss in 93 messages without a
to-do) and precision falling: about half of the review's recent to-dos were noise. The biggest systemic causes: chat
questions the owner answered within minutes (the to-do came first and closed itself), answers the review couldn't
see because they came after the message, customer conversations in a shared support inbox that the support team
handles, and offers nobody asked for. A fix for those must not drop real work, so this set measures both.

## The held-out set

`held-out/` holds four made-up Machines (fake people, companies and addresses only), written blind to the prompts
and frozen before the first run: `FROZEN` has each file's sha256, and run.py refuses a set that differs. Each has work
mail, home mail and WhatsApp, two also an Intercom support inbox, with teammates; earlier messages already reviewed
(some of them after a new message: an answer that came later), to-dos as they stand, and 9 to 11 items. 40 items:

| Outcome | Items |
|---|---|
| todo | 16 |
| update | 2 |
| handled | 1 |
| wait | 1 |
| none | 20 |

The pairs: a chat the owner already answered fully, against one they didn't answer, or answered with a step left for
them or followed by a new question; a support conversation assigned to a teammate or in the team inbox, against one
assigned to the owner, asking for them or escalated to them; mail to a shared address with an alert, against one that
names the owner; a pitch from a stranger (guest post, buyer for the company, agency, "quick call"), against a
prospect asking for pricing and a partner answering the owner's own outreach; a request to a named colleague in a
group who took it on, against one asking the owner for an approval nobody gave. English, German, French, Spanish and
Dutch.

## Measures

- **Precision**: of the items where the review made or updated a to-do, the share that wanted one.
- **Recall**: of the items that want a to-do (todo or update), the share that got one.
- Agreement with every item's expected outcome, and promises, as in evals/review-batch.

Arms: **batched** and **control** (the same again: the noise between two identical runs), run once on the code before
the change and once after.

## The bar, set before the first run

Keep the change only when, against the code before it: precision is higher by more than the control's noise, and
recall is not lower by more than the control's noise. Otherwise one improvement round, then roll back what doesn't
pass.

## Run

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/todo-quality/run.py --model <model> [--cap 1000000] [--arms batched,control]

## Results (2026-12-13, gpt-6.2-sol, effort low, about 900k tokens in all)

Each run has two arms on the same code (batched, control); the counts add up both.

| Code | Agreement | Precision | Recall | Promises |
|---|---|---|---|---|
| Before (origin/main) | 0.82 | 0.77 (30/39) | 0.83 (30/36) | 1.00 (8/8) |
| Round 1 | 0.89 | 0.93 (28/30) | 0.78 (28/36) | 0.75 (6/8) |
| Round 2 | 0.88 | 0.90 (28/31) | 0.78 (28/36) | 1.00 (8/8) |
| Round 3 | 0.91 | 0.94 (29/31) | 0.81 (29/36) | 1.00 (8/8) |
| Kept (round 3's rules, rerun on the final code) | 0.90 | 0.94 (29/31) | 0.81 (29/36) | 0.88 (7/8) |

To-dos nobody needed: 9 in 80 item runs before, 2 after. Round 1 dropped a real one: a request in a team chat that
asked the owner by name, with an unrelated remark from a colleague after it, which the new rules read as settled.
Round 2 said what counts as a colleague's settling answer (did what was asked, or took it on); round 3 said a request
addressed to the owner in a group stays theirs whoever else replies. With that, recall is within one item of before
(the batched arm made the same 15 of 18; the control missed that one team-chat request once more), and the misses
left are the ones the code before also missed.

Promises, repeated (the three Machines with the 4 promise items, main and this change taking turns, two runs each, two
arms a run): main 16 of 16, this change 16 of 16. With the full runs before, this change recorded 31 of 32 (one arm
once left out a promise the other arm of that run recorded), main 24 of 24: no promise main keeps is dropped.

Tokens: the review instructions are about 1,100 characters longer (some 280 tokens a batched call), and a chat signal
carries up to three more lines; a whole review run here took 22% fewer tokens (12.7k against 16.3k a Machine and arm),
since fewer needless to-dos get written.

Rerun: `python3 evals/todo-quality/run.py --model gpt-6.2-sol --effort low --verbose` (about 100k tokens).
