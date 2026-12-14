# result-search

Does a later to-do's preparation find what an earlier to-do's Do it run concluded, in the room it already had?

## The set

`run.py` builds a throwaway store and workspace with made-up data the same way every time: 32 earlier to-dos (Work and
Personal), each with one message and one kept result file (a report with a finding at a known place among filler
that shares common words, plus a draft the run also left), and a later to-do per earlier one that needs its finding.
Every third of the first 24 is the dev split (8), the rest held out (16). The last 8 (`fresh`) were written after the
two-shared-words floor (`result_search.MIN_SHARED`) was set on a first run, and were never tuned on. 9 later to-dos
no result is about check that nothing is shown for them.

## The paths

No model call: the measure is what the model would be given, as it ships.

- prep: the preparation's `results` block (recall `preparation`), in `prep_room` of an empty notes block (1,000
  characters, about 250 tokens). With notes it gets only what they leave, so the two never take more than notes alone.
- ask: Ask's `results` block for the later to-do's title (`ask_memory.results`, inside `MEMORY_CHARS`).

Before this change neither had any earlier result: 0 found, 0 tokens.

Scored per later to-do: the finding in the block, the right result on its first line, a draft shown, another area's
result shown, the block's size (tokens: characters / 4) and the time a search takes.

## Run

    python3 evals/result-search/run.py --split heldout
    python3 evals/result-search/run.py --split fresh

## Results

| Split | Found in prep | Right result first | Found in Ask | Prep tokens, before / after (mean, max) | Ask tokens after (mean) | Drafts or other area shown | Unrelated to-dos with a block | Median ms |
|---|---|---|---|---|---|---|---|---|
| heldout (16) | 100% | 100% | 100% | 0 / 180, 189 | 184 | 0% | 0/6 | 5 |
| fresh (8) | 50% | 62% | 62% | 0 / 114, 197 | 131 | 0% | 0/3 | 5 |

The misses in `fresh` share one word with their earlier to-do ("laptops", "Japan", "uptime"): one shared word is no
sign on its own, so it stays out unless the to-dos share a person or project record, which this set has none of.

## The bar

Found far more often than now (never), no draft and no other area's result ever, nothing for an unrelated to-do, and
no more room than the preparation's notes already had.
