"""The app's half of The Machine's own agent loop for a to-do's run (`own_loop` in config.json, off). The loop itself is
engine/ (Rust): one program the app starts and keeps, spoken to over its stdin and stdout.

- `route.py`: which model, at which address, with which key (read from openclaw.json, never written);
- `kinds/`: the kinds of runs, as descriptions: tools, limits, prompt parts, how one ends;
- `tools/`: which tools a kind has and the one way to call one; `gate.py` checks, journals and does assistant_signals;
- `machine/store/runtime_items.py`: a session's own items, so the next run in the same to-do continues from them;
- `host.py`: the program and its lines;
- `runner.py`: start, status and stop, with the receipts helpers/preparation-run.mjs gives, so the app's own steps
  (App.preparation_step) stay as they are."""
LAYER = 3
