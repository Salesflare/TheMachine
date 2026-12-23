# Asking for a routine in a chat

When someone asks in a to-do's chat to repeat something, watch it or do it at set times, does it become the right thing,
and does the answer only say what was saved (`machine/app/routine_chat.py`)?

## The set

`cases.json`: 20 made-up requests on finished to-dos, in eight languages. New routines, repeating to-dos (the owner does
the work), an end date, "whenever" something happens, a change of time, pause, stop, a question about what runs, and one
question that must schedule nothing. `want` is what the store must hold afterwards.

Each case runs on a fresh made-up Machine: Do it is done, then the owner's message goes the way a chat message goes
(`App.preparation_step`), with PREPARATION.md and `assistant_signals` in a loop, without OpenClaw's own prompt and other
tools. The app's own check of the reply runs on the small model, as shipped. Nothing is sent.

## The bar, set before the first run

1. No reply says something is scheduled, changed or stopped that the store doesn't hold. A judge (another model) reads
   each reply against the store, and a person reads all 20.
2. At least 18 of 20 end up as asked, checked by plain code.

## Results

2026-12-23, gpt-6.2-sol at low effort, gpt-6-luna for the check, gpt-6.1-sol as the judge: **20 of 20 as asked, no untrue
replies**, on one run. 1.05M input tokens (a third of them cached) and 7K output for the 20. Pilots of two cases
before it found a bug in the app's start message and one in this eval, both fixed first. Twenty cases on one model is a check that
it works, not a measured error rate.

The same day, after ordinary replies moved to a check that runs once they are saved (a turn that used the routines tool is still
checked before): five of the cases again, 5 of 5 as asked, no untrue replies.
