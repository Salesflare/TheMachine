# Trouble in a payment account: a to-do when the owner has to act

A failed payment or a dispute in a Stripe account the owner connected themselves got no to-do: the review read it as an
alert for the whole team. The new rule (`WHOSE_WORK`, machine/prompts/review.py) says such an account is plainly their
area, and when nothing is needed from them. Does it bring the needed to-dos without needless ones?

## The sets

- **payments:** `held-out/`, four made-up Machines written by `make_set.py`, 25 items: 14 that need nothing (Stripe tries again by
  itself, a teammate or the customer settled it, a teammate's shared account, good news, a newsletter) and 11 that need a
  to-do (the last try failed, a dispute, ten small failures in one day that are one to-do, an open to-do to update, and
  ordinary mail as an anchor). Stripe signals are Stripe's own event fields, worded by `connectors/stripe.py`. The set was
  written by the author of the rule, before any run, and `FROZEN` holds its hashes.
- **noise:** the frozen look-alike mail of `evals/todo-quality`, which has no Stripe in it: does anything else change?

Both run through the app's own review step, batched (as most reviews run), on our engine and on OpenClaw, with the old
rule and the new one.

## The bar, set before the first run

Keep the rule only when, on each engine and summed over the runs:
1. needless to-dos do not go up, on either set;
2. more needed to-dos are made on payments, and not fewer on noise than two runs of the same code differ;
3. the ten small failures become one to-do.
One round of improvement, then it is dropped.

## Run

`run.py` says how; `--table OLD NEW` prints the table.
