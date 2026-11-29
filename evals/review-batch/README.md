# Batched signal review

Does a signal review as batched, structured calls (`review_worker` `batch`, machine/app/batch_review.py) decide as well
as today's agent turn, for fewer tokens or less time?

## The held-out set

`held-out/` holds six made-up Machines (fake people, companies and addresses only), written blind to both prompts and
frozen before the first run: `FROZEN` has each file's sha256, and run.py refuses a set that differs. Each Machine has
three accounts (work mail, home mail, WhatsApp), earlier messages already reviewed, open, snoozed, waiting and done
to-dos, and 11 or 12 new messages in 10 items. Each item says what a good review does with it:

| Outcome | Items |
|---|---|
| todo (a new to-do) | 19 |
| none (no to-do) | 23 |
| update (the open or snoozed to-do it belongs to) | 12 |
| handled (an open to-do it shows done) | 3 |
| wait (the owner did their part, someone else is next) | 3 |

Work and Personal 30 each; English, Dutch, French, German and Spanish 12 each; 13 items carry a promise.

## Arms

- **agent**: today's review. The run's prompt as App.review_step builds it, AGENTS.md as the instructions and the
  `assistant_signals` tool, called in a loop; each call goes through App.action with the session and run the plugin
  would add. Without OpenClaw's own system prompt and other tools, so its tokens are a floor.
- **batched**: review_step with `batch` on: the same run, as batched calls.
- **control**: the batched arm again, unchanged: the noise between two identical runs.

The same model and effort for every arm. A judge (another model) rates each to-do against what the item says would be
useful, blind to the arm.

## The bar, set before the first run

Keep the batched review only when, on this set:

1. its agreement with the expected outcomes is at least the agent's, less the control's noise;
2. its to-do usefulness is at least the agent's, less the control's noise; and
3. tokens per message or seconds per message are clearly lower (a third or more).

Otherwise one improvement round, then a fail: `batch` stays off.

## Run

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/review-batch/run.py --model <model> [--judge <model>] [--cap 1000000]

`--cap` is a hard token cap for the round: no Machine starts once the next would pass it.
