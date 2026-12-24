# Trouble in a payment account: a to-do when the owner has to act

A failed payment or a dispute in a Stripe account the owner connected themselves got no to-do: the review read it as an
alert for the whole team. The rule (`OWN_PAYMENTS`, `TEAMMATES_PAYMENTS` in machine/fleet/shared_connectors.py) stands on each Stripe
signal: whose account it is, and when a person has to act. Does it bring the needed to-dos without needless ones?

## The sets

- **payments:** `held-out/`, four made-up Machines written by `make_set.py`, 25 items: 14 that need nothing (Stripe tries again by
  itself, a teammate or the customer settled it, a teammate's shared account, good news, a newsletter) and 11 that need a
  to-do (the last try failed, a dispute, ten small failures in one day that are one to-do, an open to-do to update, and
  ordinary mail as an anchor). Stripe signals are Stripe's own event fields, worded by `connectors/stripe.py`. The set was
  written by the author of the rule, before any run, and `FROZEN` holds its hashes.
- **second:** `second/held-out/`, three more Machines, 21 items (13 need nothing). Written after the first round's misses were
  read, and frozen before the improved rule ran.
- **noise:** the frozen look-alike mail of `evals/todo-quality`, which has no Stripe in it: does anything else change?

They run through the app's own review step, batched (as most reviews run), on our engine and on OpenClaw, with the old
rule and the new one.

## The bar, set before the first run

Keep the rule only when, on each engine and summed over the runs:
1. needless to-dos do not go up, on either set;
2. more needed to-dos are made on payments, and not fewer on noise than two runs of the same code differ;
3. the ten small failures become one to-do.
One round of improvement, then it is dropped.

## Results (2026-12-23, gpt-6-luna)

**First version, a sentence in the shared prompt: did not pass.** Five runs of each Machine. Needed to-dos on payments went
38 to 35 of 55 on our engine and 37 to 45 on OpenClaw; needless ones 16 to 14 and 14 to 17 of 70. On noise, needless ones went
19 to 17 and 18 to 23 of 100. The prompt's rule on automated mail outweighed it ("no clear owner action requested"), and the
mark on a teammate's account was too soft.

**Improved version, the rule on the signal itself: passes.** Eight runs of each Machine, no errors.

| Set | Engine | Needed made: old | new | Needless: old | new | Many small ones as one to-do: old | new |
|---|---|---|---|---|---|---|---|
| payments | own | 62/88 | 70/88 | 21/112 | 8/112 | 0/8 | 8/8 |
| payments | OpenClaw | 60/88 | 73/88 | 23/112 | 13/112 | 3/8 | 8/8 |
| second | own | 49/64 | 53/64 | 21/104 | 8/104 | 3/8 | 7/8 |
| second | OpenClaw | 45/64 | 54/64 | 21/104 | 8/104 | 1/8 | 6/8 |

Noise was not run again: without a Stripe account the review's prompt and signals are the same as before the rule.

What to know about these numbers:
- Most needless to-dos that went away were in a teammate's shared account. In the owner's own accounts they went from 30 to 27.
- One single payment that failed for good is still missed often: `p5/I1` 12 of 16 times (10 with the old rule).
- A dispute or payment a teammate already handles still gets a to-do often (`p5/I3` 12 of 16, as before).
- With either rule, an open to-do to watch a payment was mostly offered as handled when its last try failed (`p4/I1`): see below.
- Only the batched review was measured, on one model.

## News on an open to-do (2026-12-23)

A to-do that watches a payment was offered as handled, and sometimes closed by itself, when the last retry failed. The answer was
the review's own ("handled: the final retry failed"). `third/` (18 items) and `fourth/` (9) hold news on open to-dos, bad and good.

Two versions that asked the review what is left for the owner were measured, both engines together, eight runs of each Machine:

| Version | Bad news marked handled, payments | the same, third and fourth | Needed to-dos, second | Needed to-dos, noise |
|---|---|---|---|---|
| before (two rounds) | 16/16, 16/16 | 17/208, 24/208 | 111/128, 110/128 | 223/288, 220/288 |
| a paragraph in the prompt and a check | 12/16 | 3/208 | 96/128 | 202/288 |
| only a field in the answer, a check and the fixed rule | 1/16 | 7/208 | 97/128 | 217/288 |

Both made fewer needed to-dos, so neither is in the app. What is: a failed payment or a new dispute never shows a to-do done
(`Store.only_trouble`), decided by the kind of event, with the prompt as it was. It does not cover other bad news: of 19 to-dos
that closed by themselves on bad news in three rounds before it, one was about a payment.

## News about another customer (2026-12-23)

"Timo accepted Ashgrove's dispute" marked the to-do about Pinewood's dispute as handled. `fifth/` (three Machines, 16 items) has
news about another customer, often with a similar name, next to real closes that arrive another way: a colleague, a second
address of the same organization, a bank, a signing service, a courier. It was frozen before the check
(`machine/store/whose_matter.py`) was written. Eight runs of each Machine, batched, gpt-6-luna, both engines together:

| Round | Version | Someone else's to-do marked handled | Bad news marked handled | Good closes | Needed to-dos | Messages that need nothing with a new to-do |
|---|---|---|---|---|---|---|
| 1, five sets | before | 58 | 30/224 | 269/288 | 473/560 | 63/576 |
| 1, five sets | first check | 8 | 10/224 | 261/288 | 487/560 | 67/576 |
| 2, without second | before | 51 | 24/224 | 267/288 | 362/432 | 45/368 |
| 2, without second | the check as it is | 1 | 8/224 | 267/288 | 374/432 | 45/368 |

- After round 1 an equal amount at another Stripe customer stopped counting as a link (7 of the 8 left), and the refusal says that
  what is settled for someone else needs no new to-do. So round 2 is not blind for the fifth set.
- Every refusal in both rounds was read: none stopped a real close.
- The needed to-dos differ as much between two runs of the same version, so that is no gain of the check.
- Not caught: a to-do that is only about a colleague, and a wrong message named together with one that does belong to the to-do.
- The table's Needless column takes one outcome per item, and "handled" hides a to-do made next to it; the last column here
  counts the to-dos themselves.

## Run

`run.py` says how; `--table OLD NEW` prints the table.
