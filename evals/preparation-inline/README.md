# Short messages in a to-do's job message

Does a Do it run that gets its to-do's short messages and newer messages in its job message
(`machine/app/prep_reads.py` `inline_block`) do as well as the run that reads them itself, for fewer turns and tokens?

## The set

The open to-dos of the six made-up Machines in `evals/review-batch/held-out/` (frozen there; this eval refuses a set
that differs). Each to-do is done (Do it) on a fresh copy of its Machine, with its earlier messages and the new
messages synced, so several have newer messages in their threads.

## Arms

- **before**: the job message without the block (the run reads those messages itself).
- **after**: the job message as shipped.
- **control**: **before** again, unchanged: the noise between two identical runs.

Each run is the job message `App.preparation_step` builds, PREPARATION.md as the instructions and the
`assistant_signals` tool in a loop, each call through `App.action` with the host args the plugin adds. Without
OpenClaw's own system prompt and other tools, so its tokens are a floor. A judge (another model) rates each to-do's
three results 0-5, blind and in shuffled order, and says which pairs come to the same outcome and substance.

## The bar, set before the first run

Keep the block only when, on this set:

1. the after arm's mean score is at least the before arm's, less the before/control difference;
2. after/before agree on outcome and substance at least as often as before/control do, less one to-do; and
3. status and events calls per run go down.

## Results (2026-12-04)

GPT-6.2 Sol at low effort for every arm, GPT-6.1 Sol as the judge, one round under a 1M token cap: 3 to-dos
(811k tokens). Means per run:

| Arm | Score (0-5) | Model turns | Tool calls | status + events calls | Input tokens (uncached) | Seconds |
|---|---|---|---|---|---|---|
| before | 4.67 | 7.0 | 6.3 | 4.0 | 161,333 (91,945) | 16.9 |
| after | 4.33 | 5.7 | 5.7 | 3.0 | 131,301 (76,117) | 14.2 |
| control | 4.33 | 6.7 | 6.3 | 4.0 | 156,678 (89,430) | 17.7 |

Same outcome and substance: after/before 3 of 3, before/control 3 of 3. Every after run had its messages inline and
none read an inlined message again; each still read status itself, as the rules say, and its other events calls were
searches the other arms made too. The score gap equals the before/control gap, so it passes the bar on this small
set. An earlier round that also inlined status saved more (2.0 status + events calls, 103k input tokens) but put
unmarked card text in the job message; status is now the run's own read. The set's messages are all short, so the
path over `INLINE_CHARS` is covered by the tests, not here.

## Running it

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/preparation-inline/run.py \
        --model <model> --judge <model> [--cap 1000000] [--todos N] [--out FILE]

It waits while the load is 6 or more, under 3 GB is free, or between 01:30 and 03:30.
