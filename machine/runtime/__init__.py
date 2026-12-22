"""The Machine's own agent loop for a to-do's run (`own_loop` in config.json, off): the work OpenClaw does for a Do it,
without its Gateway, and without a browser or a shell.

- `route.py`: which model, at which address, with which key (read from openclaw.json, never written);
- `model.py`: one streamed Responses API call;
- `gate.py`: the one tool a run has, and what is checked before each call;
- `record.py`: a session's own items, so the next run in the same to-do continues from them;
- `loop.py`: model, tools, model again, until the model is done, stopped or out of rounds or time;
- `runner.py`: start, status and stop, with the receipts helpers/preparation-run.mjs gives, so the app's own steps
  (App.preparation_step) stay as they are."""
LAYER = 3
