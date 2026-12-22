# The signal review in our own engine next to OpenClaw

`reviews.py` runs the review on the frozen made-up mail of `evals/review-batch` (six Machines, 60 items, 68 or 69 messages, each
item with what a good review does with it), through the app's own step. Both sides get the same model, effort, mail and
USER.md, in the same shuffled order, three times each. Two kinds: `agent` (a review with lookups) and `batched` (one-shot
calls, which most reviews are).

## Pass marks, set before the first run

Over three rounds (180 items a side). All of them, for each kind apart:

1. **Missed to-dos** (it needed something, and nothing was done): at most 3 more than OpenClaw's.
2. **Wrong to-dos** (one where none was needed, or the wrong card or outcome): at most 3 more.
3. **Promises missed**: at most 2 more of 39.
4. **Usefulness**, by a judge that doesn't see the side: at most 0.15 of 5 lower.
5. **Left unread or not finished**: no more than OpenClaw's.
6. **Tokens**: a review with lookups at most 70% of OpenClaw's input; a batched one no more than OpenClaw's.
7. **Time**: no slower on average.

A first try of one Machine a side may be used to repair the setup or the engine, never the mail or these marks, and doesn't
count. One round of fixes; failing after it, reviews stay with OpenClaw. Each item where ours is worse in all three
rounds is reported with its cause.

## Not measured here

A first look, mail with thousands of messages behind it, GBrain (those reviews stay with OpenClaw), and any model but the one named.
