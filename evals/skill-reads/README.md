# One-call reads for a skill

Does a Do it run that gets its skill's usual reads in one call (`machine/skills/reads.py`, flag `skill_reads`) get a repeated
task as right as the run that reads for itself, for fewer turns and tokens?

## The set

One made-up Machine in `held-out/m1.json` (frozen in `FROZEN`; this eval refuses a set that differs): supplier
renewals. Each supplier has a renewal notice (the to-do's message) and an older mail from the owner's procurement team
filing the signed agreement, with its own notice period and price; one finance mail sets the renewal policy. Three
suppliers are the history: on every arm's fresh copy their to-dos went through Do it, a run that opened the learned
skill and made the same two searches (the filed agreement by the supplier's domain, the policy), recorded as the bridge
records them (no model), a result saved as done, and Done. The other six are held out: only the arms do them.

## Arms

- **without**: `skill_reads` off.
- **with**: on: the job message offers the skill's one-call reads.
- **control**: **without** again, unchanged: the noise between two identical runs.

The run is `evals/preparation-inline`'s: the job message `App.preparation_step` builds, PREPARATION.md and the skill
as the instructions, the `assistant_signals` tool in a loop through `App.action` with the host args the plugin adds.
Without OpenClaw's own prompt and other tools, so its tokens are a floor. Success is checked in code: the saved result
gives that supplier's own notice period.

## The bar, set before the first run

Keep it only when, on this set:

1. the with arm is right on at least as many to-dos as without, less the without/control difference;
2. its input tokens per run are lower than both without and control; and
3. it used the reads on most of the to-dos where they were offered.

## Results (2026-12-13)

GPT-6.2 Sol at low effort for every arm, one round under a 1M token cap: 4 of the 6 held-out to-dos (T3 to T6). Means
per run:

| Arm | Right | Model turns | Tool calls | Input tokens (cached) | Output tokens | Seconds |
|---|---|---|---|---|---|---|
| without | 4 of 4 | 6.00 | 5.75 | 84,981 (35,914) | 672 | 14.7 |
| with | 4 of 4 | 5.00 | 4.00 | 71,884 (29,485) | 676 | 12.9 |
| control | 4 of 4 | 5.75 | 5.50 | 81,444 (34,207) | 612 | 13.4 |

The bar holds: as many right, 15% fewer input tokens than without and 12% fewer than control, and every with run used
the reads it was offered (its first call). An earlier round with the history written straight into the tables gave
the same picture (14% and 17% fewer). The job message's "Possibly related" list already names the filed agreement by
its words, so the saving comes mostly from the policy read and from getting both bodies in one call. A first try on an
earlier draft of the set (its one repeated read was one that list already finds, and the harness's mailbox could not
hold a draft) was stopped after one to-do; the set and harness were fixed before these rounds.

## Running it

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/skill-reads/run.py --model <model> [--cap 1000000] [--todos N] [--out FILE]

It waits while the load is 6 or more, under 3 GB is free, or between 01:30 and 03:30.
