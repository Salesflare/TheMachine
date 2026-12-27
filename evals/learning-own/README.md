# Learning from the owner's own messages, on an ordinary mix

What `history_notes` keeps when most messages say nothing lasting. `evals/learning-channels` has a rule in every third message; here it is
one in seven, beside the same mail sent to many, small talk, and things people trust to a few. `cases.json` (171 messages) was read while
the changes were made; `held-out.json` (145 messages, another person, 23 rules, 12 private matters) was written after them and frozen
before its first run (`FROZEN`). Both are by the author of the changes, who knew the code.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-own/run.py --cases evals/learning-own/held-out.json --rounds 3 --out x.json
    ... python3 evals/learning-own/check.py --runs x.json --cases evals/learning-own/held-out.json --model gpt-6.1-terra --out y.json

## Result (2026-12-28, gpt-6-luna, held-out.json, six rounds each)

| | before | after |
|---|---|---|
| Rules found, of 138 | 83 (60%) | 108 (78%) |
| Private matters kept, of 72 | 22 | 0 |
| One-offs kept | 2 | 0 |
| Said twice | 2 | 4 |
| Tokens per round, in / out | 22,400 / 10,700 | 20,400 / 8,500 |

In each version one note of six had an arrangement the wrong way round (who minds whose child), which the counts don't see.

What changed: what was sent before is not sent to the model again (`unsaid`); private matters are left out by the instruction; what
the owner says about themselves in a group is theirs; a note about someone the Graph doesn't know is never on the page of who heard it;
two duties in one sentence are two notes.

A second model over the kept notes (`check.py`, three rounds each): before the changes Terra stopped 11 of 12 wrong ones and dropped 4 of 42
right ones, Luna 11 and 1. After them there was nothing left to stop, and they dropped 3 and 5 of 56 right ones. Not used.
