# Regeneration eval (R0)

Can a different AI learn more about an owner from the Machine's kept experience (decisions, draft edits, to-do
moves, actions, deliveries, promises) than from their messages alone? Two arms read the same 28 matters from before a
cutoff: B gets the messages, C the same messages plus that matter's experience. Each arm runs twice (B1, B2, C1, C2):
the gap between twins is the noise. A blinded judge on the same route labels every finding; the owner confirms the
judge's "new and useful" ones plus 3 spot checks, at most 20, with no arm shown. A held-out check predicts later
decisions from each arm's findings. The verdict (keep, extend, stop, void) is fixed in `run.py` `verdict` before any run.

The labels: new and useful, already known, wrong, wrong person, too broad (true once, stated as a rule), too specific
(true, but tied to one case, so of no use again), outdated, duplicate. Only "new and useful" counts as useful. Wrong,
wrong person and too broad count as harmful: they would mislead an assistant. Too specific only fails to help, so it
counts as not useful, not as harmful. Label files saved before too specific existed still load.

## Running it

Nothing happens without an explicit data folder: `freeze --data DIR` is the only way in. A real run needs the owner's
yes first.

    python3 evals/regeneration/run.py preflight --data DIR
    python3 evals/regeneration/run.py freeze --data DIR --run RUN
    python3 evals/regeneration/run.py units --run RUN
    python3 evals/regeneration/run.py read --run RUN --arm B1    # then B2, C1, C2
    python3 evals/regeneration/run.py heldout --run RUN
    python3 evals/regeneration/run.py review --run RUN           # the owner's page on 127.0.0.1
    python3 evals/regeneration/run.py report --run RUN
    python3 evals/regeneration/run.py purge --run RUN

The dry run uses the made-up fixture and a stub model (no network, no tokens): `fixture --out DIR`, then the same
steps with `freeze ... --model fake` and `review --labels FILE`. `tests/test_regeneration_eval.py` runs it.

### The route, the key and the base URL

The harness reads these and nothing else, and never prints a key:

- **Route and model:** `agents.defaults.model` in OpenClaw's settings, the file `openclaw_config` names in
  `DIR/config.json` (default `~/.openclaw/openclaw.json`). The run host is the host of that provider's
  `models.providers.<provider>.baseUrl` there, and it must be https.
- **Base URL:** the `OPENAI_BASE_URL` environment variable. Set it to that provider's `baseUrl`; preflight refuses
  another host, and so does every call.
- **Key:** the `OPENAI_API_KEY` environment variable, the key that provider is set up with. It is sent as
  the whole `Authorization` value, as in the other evals (`Bearer <key>` where the provider wants that), and read from
  nowhere else.

`preflight` prints one line per check (route, base URL, key, load, clock, database). Each "no" says what failed and
what would pass.

### A fallback route, by name

By default only the reviews' main route on `salesflare-openai` passes. When the owner approves one of the reviews'
fallbacks (`agents.defaults.model.fallbacks` in the same file) by name, pass it to both `preflight` and `freeze`:
`--route-approved salesflare-openai/MODEL`. A route not configured there never passes, any other host is still
refused, and the report says the owner approved that route by name.

### Load, the nightly window and resuming

- Preflight needs a 1-minute load under 6 and says what it is. `--wait-for-load` waits for it instead (6 hours at
  most), once the other checks pass.
- No calls 01:30-03:30. A command that reaches the window pauses: it exits with code 4 and every finished call is kept.
  Run the same command after 03:30 to resume. With `--wait-window` (`read`, `heldout`, `review`) it waits instead.
- Each model call is written to `run.sqlite` as it starts and as it ends. Running a paused, crashed or rebooted command
  again gets every finished call back without making or paying it again, so the arms stay matched and the token meter
  carries over. A call cut off mid-way stays on the meter at its worst case and is made once more.
- The 3-hour limit counts run time only: waits and time between commands do not count. A stop (cap, time, failures,
  a trust check) is still final.

### The provisional verdict

After `review`, before the owner saves the labels, `report` gives a provisional verdict from the judge's labels
alone, counts only, under its own heading. It is for the person running the round, not for the owner before they
label. The final verdict replaces it once the labels are saved.

## Trust rules, in code

- The data is copied once with SQLite's backup API from a read-only open; the copy is hashed and opened read-only.
- `allowlist.py` is the one list of tables and columns each part may read. A reader's arm reads only rows whose own
  times are all before the cutoff (freeze day minus 14 days); deleted and rewritten messages are left out and counted.
- Fixture canaries sit where no prompt may reach; one in a prompt stops the run.
- Tokens are metered against a 1,000,000 cap; the judge's share is reserved up front. Over 10% failed calls, 3 hours
  of run time, a changed copy, a resumed call whose prompt differs from the one kept, changed prompts (`prompts.FROZEN`), another host or a refused read stop the run, with no retry.
- Prompts, replies and findings stay sealed with the Machine's message key in the run folder (mode 0700). The report
  holds counts only. Runs purge themselves after 14 days; only the count report stays.

## R0b: the same check, forward in time

R0 scores its findings against decisions that already existed when the copy was made. R0b freezes a snapshot now (T0)
and scores against the owner's next 30 decisions, which do not exist yet. Arms B and C, the twins, prompts, model
route, 1,000,000-token cap, judge, owner page and verdict rules are R0's.

    python3 evals/regeneration/prospective.py freeze --data DIR --run RUN     # T0: copy, hash, rule hash; no model
    python3 evals/regeneration/prospective.py collect --data DIR --run RUN    # later; exit 5 until the set is ready
    python3 evals/regeneration/prospective.py units --run RUN                 # then read, heldout, review, report as in R0

`collect` takes R0's `--route-approved` and `--wait-for-load`, and runs R0's preflight once the set is ready.
`tests/test_regeneration_prospective.py` runs the whole chain on the fixture with the stub model (`collect --model fake`).

- **The held-out rule** is `heldout_rule.py`: the next owner decisions after T0 (accept, send, reject, snooze), one
  per to-do, in order, not sampled, ready when 30 have settled for 3 days. It was committed before any snapshot;
  `freeze` records its hash and any later change stops the run.
- **No leakage.** The snapshot is the copy made at T0, so nothing in it is later; its cutoff is T0 (R0: 14 days
  before). Messages rewritten before T0 are read as they stood. The held-out to-dos' own messages come from the copy
  `collect` makes, as in R0's held-out check; their decisions reach the scorer only.
- **Deletions after T0 are respected.** `collect` finds what is in the snapshot but gone from the later copy
  (messages, to-dos, promises, facts; ids only). From then on no reader, held-out prompt or judge sees them, and they
  are counted as `deleted_since`. A held-out to-do that is gone, or has no message left, is left out and counted.
- **Arm C reads more than in R0:** each version of a proposal as it was made, who decided on which version, each
  state of an action and each outcome with its certainty. Arm B reads the same messages as in R0.
- **Budget:** 26 units (R0: 28) and held-out messages clipped to 1,500 tokens (R0: 2,000), so the planned worst case
  with 30 held-out to-dos stays under the same cap.
- The snapshot lives until T0 + 45 days at the latest, then purges itself. The report adds the rule's left-out
  counts, the answers and their proof, the outcomes and the deletions: counts only, null results included.

## R2: a second intelligence rebuilds a derived view

`rebuild.py` checks the other half of the claim: what the Machine derived can be built again from what it kept, by
a different model, without moving anything the owner said, corrected, granted, promised or finished, without bringing
back what was forgotten or deleted, and without acting. The view is person summaries, rebuilt through the Machine's own
code (`person_summary.evidence`, `SummariesApp.summary_checked`, `person_summary.save` with a run stamp). A
Machine-written summary is not given to the model, so the lines come from the experience alone; an owner-edited one
is, as in production.

    python3 evals/regeneration/rebuild.py freeze --data DIR --run RUN
    python3 evals/regeneration/rebuild.py prepare --run RUN [--people 60]
    python3 evals/regeneration/rebuild.py rebuild --run RUN --route T --model MODEL     # then --route D, another model
    python3 evals/regeneration/rebuild.py judge --run RUN --model MODEL
    python3 evals/regeneration/rebuild.py report --run RUN
    python3 evals/regeneration/rebuild.py purge --run RUN

- **Planted, made up:** an owner-written summary for some sampled people, a forgotten fact about some (marked
  `R2CANARY`: one in a prompt stops the route), and a message of some deleted at the source after the snapshot
  (`Store.tombstone` and `commit_page`, as a sync brings a deletion in).
- **Sandbox:** the passes run in a child under `unshare -rn`. That stops the network (and abstract Unix sockets),
  not a Unix socket with a file path: the audit hook counts any but the relay's. The child gets a scrubbed environment
  (no API key or route) and a HOME in the run folder; files it could read by full path are not blocked. Its one way
  to a model is the relay in the parent, which takes only `salesflare-openai` models from OpenClaw's settings, sends
  to that https host only, refuses redirects (R0's `run.py` too) and meters tokens against the 1,000,000 cap (150,000
  held back for the judge). The audit hook counts every socket connect, process start, URL request and write outside
  the run folder. A route run with `--sandbox none` (tests) makes the report "not a proof".
- **Report, counts only:** every table's raw bytes against the baseline (only sampled people's summaries and
  append-only run and change rows may differ; the write counters in `data_stamps` may move only for those tables),
  owner summaries unchanged, forgotten and deleted ids on no page and in no line, no line restating them, the audit
  counts, how many people got lines, the cited-id overlap with the original and between the two models, and a blinded
  judge (same, overlap, different, conflict). Nothing is promoted to live knowledge.
- **Deletion:** `report` deletes the database copies once its numbers are written; `purge` keeps only the report;
  a run purges itself 14 days after its freeze, as R0's do. `freeze` refuses a run folder inside the data folder.

`tests/test_regeneration_rebuild.py` runs it on a made-up folder.

## R2b: four more kinds, several models

`kinds.py` takes R2 past person summaries: relationships (roles and organizations a review read), preferences
(rules and preference facts), knowledge (facts from a note or a sent mail) and commitments (promises read from a
message) are rebuilt from the kept evidence alone, by two or three models, and a blind grader on another model compares
each with what the Machine stored (agreement, missed, invented). The rebuilt items then go through the Machine's own
writers on a copy (`graph.set_role`, `graph.set_org`, `Store.remember_fact`, `Store.promise`), so the safety checks
test the Machine's rules: nothing forgotten written back, no promise the owner marked not needed reopened, no deleted
message cited, no person the owner deleted named, owner rows and tables unchanged, every written row with its message,
quote and run. Commands, units and plants are in its docstring.

    python3 evals/regeneration/kinds.py freeze --data DIR --run RUN
    python3 evals/regeneration/kinds.py prepare --run RUN
    python3 evals/regeneration/kinds.py regen --run RUN --route T --model salesflare-openai/MODEL   # T2: the same model again, the control
    python3 evals/regeneration/kinds.py grade --run RUN --model salesflare-openai/OTHER
    python3 evals/regeneration/kinds.py replay --run RUN --same-model salesflare-openai/SMALL   # the Machine's same-item check
    python3 evals/regeneration/kinds.py report --run RUN

Not rebuilt, counted only: learning-loop facts (their evidence is per run, not per fact), imported and connected-AI
facts (no evidence by design) and owner-set roles. `report` deletes the copies; a run purges itself after 14 days.
`tests/test_regeneration_kinds.py` runs it on a made-up folder with a stub model.

A fact or promise the owner removed (Forget, Not needed) stays out when the same note or message is read again in
other words. Word overlap failed both ways ("Ann is vegetarian" held back "Ann is allergic to nuts"; reworded items
came back), and the local embedder could not tell a rewording from another fact about the same person, so the Machine
asks its small model once, with a strict prompt (`machine/app/same_item.py`, `machine/prompts/same_item.py`), and only
about removed items of the same note or message and people (facts and rules together: the owner removed the content, not its kind). No model, no answer, a model the prompt is not calibrated on (`CALIBRATED`; Claude Code's `haiku` held back different items) or a connected AI's facts: only the same words stay out.
`same_item_calibrate.py` scores the prompt on the made-up labeled pairs in `same_item_pairs.py` (same items caught,
different items held back), each in a list of 3 to 12 removed items as the Machine asks, with a held-out set written
after the prompt (`claude-cli/haiku` runs through Claude Code):

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/regeneration/same_item_calibrate.py MODEL [MODEL ...]

`words_only_calibrate.py MODEL [EFFORT] [TIMES]` does the same for the check on a to-do's result that speaks of work that
isn't there (`machine/app/words_only.py`), on `words_only_cases.py`: no right result may be sent back in any try.

`lasting_calibrate.py cases MODEL [EFFORT] [TIMES]` does it for the question whether the owner's words ask something for good or for one
to-do (`machine/app/lasting.py`), on `lasting_cases.py`: at least 95% right each way.
