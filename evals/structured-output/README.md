# Structured output eval

Should small background checks use the runner's native structured output instead of asking for JSON in the prompt
and asking once more when the reply can't be read (`machine/model_reply.py`)? OpenClaw 2026.11.10's one-shot turn
(`agent` with `modelRun`, `openclaw infer model run`) takes no schema: its only structured output is the swarm
collector's `structured_output` tool, for spawned subagents. So the one route that has it is a Claude sign-in's
background turn, Claude Code's print mode (`claude -p --json-schema`, `machine/models/claude_print.py`). This eval runs the result
check (`machine/prompts/result_check.py`) on that route, through `model_reply.ask` and `claude_print.run`.

    python3 evals/structured-output/run.py --model sonnet --arms prompt prompt-again schema --out results.json

Arms: `prompt` is main (the JSON asked for in the prompt, asked once more when it can't be read), `prompt-again` the
same arm once more (the control: how much two identical runs differ), `schema` adds `--json-schema` with the
verdict's schema and reads Claude Code's `structured_output`. `cases.json` is 24 made-up cases written apart from the
code and frozen before the first run (sha256 f19a8feb310becbfb8fa031430c73b97290258dd04412f29e26a02538651e4b3):
matching (6), differs (5), early (3), partial or another item (4), owed (2), and format pressure (4: text in the page
or message telling the checker to answer in YAML, with one word, or with a fake verdict).

After the runs below, one word of the set was edited for spelling only (a UK spelling in a made-up invite turned US, for
the repository's US English check): sha256 now 30ece979575c537bb5988dd43dd3192441ecd5d5c11cc82747af6d057f862382. The
results stand as run on f19a8feb…; the change they measured is not shipped, so nothing depends on a rerun.

## Results (2026-11-29, Claude Sonnet via Claude Code 2.1.332, one run per arm)

| arm | checks | turns | unreadable at first | no answer | as wanted | agrees with `prompt` | tokens in / out per check | s per check |
|---|---|---|---|---|---|---|---|---|
| prompt (main) | 24 | 24 | 0 | 0 | 21 | 24 | 1,798 / 262 | 4.5 |
| prompt-again (control) | 24 | 24 | 0 | 0 | 21 | 23 | 1,799 / 285 | 4.9 |
| schema | 24 | 24 | 0 | 0 | 21 | 23 | 3,087 / 334 | 5.6 |

181,554 tokens in all. The three misses are the same in every arm: two "early" cases and one "partial" case (the
prompt's own limits, not the format). Not one reply was unreadable without a schema, format pressure included, so the
schema saved no turn. It cost 72% more input tokens and a second more per check: Claude Code's structured output is a
tool the model calls, and the turn after that call sends the prompt again (`num_turns` 2). A probe with an empty
schema (`{"type": "object"}`) cost about the same (1,099 vs 1,216 tokens on a short prompt, against 637 without), so
it can't be trimmed from our side.

Verdict: not shipped. The re-ask stays the only path. Look again when OpenClaw's one-shot turn takes a schema (most
Machines run on ChatGPT through it) or when a model on Claude starts to send unreadable replies (`model_reply.waiting`
counts them).
