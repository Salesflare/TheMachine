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
