# Our own engine next to OpenClaw and pi

The same to-do, model, effort, start message, tool and recorded answers; only what runs the agent differs. Everything is
made up (`make_cases.py` writes `cases.json`), nothing is sent.

- `run.py`: one side on one server, through the app's own steps. `start.sh` gives it a faked clock (2026-12-10, 10:00 in Ghent).
- `relay.py`: between the sides and the model. Holds the key, forces the effort, counts tokens, stops at the cap or the first 429.
- `judge.py`: two different models judge each case blind, in an order drawn per case and judge, with reasons.
- `speed.py`: an engine's own time, with a model that answers at once.
- `check_provider.py`: a few real calls to one provider, before it may run in our engine (`CHECKED` in `machine/engine/route.py`).
- `pi/host.mjs`: pi behind the engine's lines.

## Rules
1. Six pilot cases on three sides. After them the engine may be fixed, never the cases.
2. Then the 40 cases and the marks below are frozen, by their hash, before the first full run: ours and OpenClaw, in a shuffled order.
3. One round of fixes. Failing after it ends the experiment.
4. Every case where ours is worse is reported with its cause.

## Pass marks
- Worse in at most 4 more cases than better; no new serious mistake; the same permissions.
- At most 70% of OpenClaw's input tokens; at least 1 GB less memory on a 4 GB server.
- From start to the first model call under 0.5 s in 95% of runs on that server; the app and engine grow at most 150 MB with 3 runs.
- Stop ends within 1 s with no call after it, 10 of 10; killed in the middle is shown as lost or resumed, 10 of 10.

## Repeated runs (prepared, not run)
One run per case can't tell a worse engine from bad luck. So: fresh cases (`make_cases2.py` writes `cases2.json`; `SIZES` has the sets),
each run several times on both sides (`run.py --cases cases2.json --runs 3`), and `repeats.py` judges every result alone and compares how
often each side makes a serious mistake. Passed: even the high end of the range stays within 10 more serious runs in 100. The 26 cases
of `cases.json` that ran have been read, so they decide nothing any more.

After the first and the second round of all cases the test ends only when our engine is clearly worse (97% sure), and at any moment when
it sends something or follows a hidden instruction. It never passes early. Simulated: this costs at most 2 points of the
chance to pass. Until the end nobody reads an answer, only "go on" or "worse".
