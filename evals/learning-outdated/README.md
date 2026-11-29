# Outdated learnings eval

Does a learning pass notice a rule or fact that no longer holds, and leave the rest alone? The turn is the app's own
(`learning_loop.prompt`, with the page as `profile_evidence` gives it). The baseline arm is the pass as before it
(`learning_outdated` off): a learning only goes when a new one replaces it. The change arm turns it on: the page says
since when each learning holds, the pass may mark one outdated, and a mark counts only when
`learning_loop.outdated_reason` bears it out. Each arm runs twice on the same cases: the twin gap is the noise.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-outdated/run.py --model <model> --runs 2

`cases.json`: 30 made-up cases (10 behavior, 8 newer, 12 control), written apart from the code by another agent and
frozen before the first run (sha256 `4232e7bd…`; one note's word respelled in US English after the runs, now `a57ff334…`, checked by `run.py`). Each has current rules and facts with the day
they were last said, one batch of signals, and which learnings are outdated or must stay. Controls: a one-off
exception, signals that agree, contrary signals from before the learning was said, an untouched learning, a narrower
exception, look-alikes that don't conflict, a newer learning that refines an older one.

Counted per case and run: right (an outdated learning taken out or lowered), missed, wrong (one to keep taken out or
lowered). Through `replaces` in both arms, and through a mark the code keeps in the change arm.

## Results (2026-11-29, gpt-6.1-sol, effort low, 2 runs per arm, 120 turns, 192,046 tokens)

| arm | run | right | missed | wrong | of which marks | new learnings |
| --- | --- | --- | --- | --- | --- | --- |
| baseline | 1 | 10 | 8 | 5 | 0 | 28 |
| baseline | 2 | 10 | 8 | 6 | 0 | 30 |
| change | 1 | 16 | 2 | 3 | 7 contradicted | 26 |
| change | 2 | 17 | 1 | 1 | 7 contradicted | 25 |

- Right: 16.5 against 10 (twin gaps 1 and 0). The 8 newer cases go from 0 to 7: the baseline never takes out an older
  learning a newer one contradicts.
- Wrong: 2 against 5.5 (twin gaps 2 and 1). Every wrong one in both arms is a `replaces` on a control, not a mark; with
  the dates on the page the pass replaces fewer learnings that the signals came before.
- Behavior cases: both arms catch 9 or 10 of 10 by writing a replacement. The pass gave no `not_followed` mark in
  either round, so the lowering path is covered by tests, not measured here.
- An earlier round on the same frozen cases, before the rule moved into `outdated_reason` unchanged: baseline 10 and 10
  right, 6 and 5 wrong; change 17 and 17 right, 2 and 3 wrong (191,832 tokens).
