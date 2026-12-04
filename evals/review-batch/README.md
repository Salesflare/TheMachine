# Batched signal review

Does a signal review as batched, structured calls (machine/app/batch_review.py, always on since 2026-12) decide as well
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
- **batched**: review_step as it runs: the same run, as batched calls (the agent arm turns them off in its App).
- **control**: the batched arm again, unchanged: the noise between two identical runs.

The same model and effort for every arm. A judge (another model) rates each to-do against what the item says would be
useful, blind to the arm.

## The bar, set before the first run

Keep the batched review only when, on this set:

1. its agreement with the expected outcomes is at least the agent's, less the control's noise;
2. its to-do usefulness is at least the agent's, less the control's noise; and
3. tokens per message or seconds per message are clearly lower (a third or more).

Otherwise one improvement round, then a fail: `batch` stays off.

## Results (2026-11-29)

All six Machines (60 items, 68 messages), GPT-6.2 Sol at low effort for every arm, GPT-6.1 Sol as the judge, in two
rounds (four Machines, then two; 1.38M tokens in all):

| Arm | Agreement | Usefulness (0-5) | Promises | Work/Personal | Tokens per message | Seconds per message |
|---|---|---|---|---|---|---|
| agent | 51 of 60 (0.85) | 3.61 | 10 of 13 | all right | 17,710 (9,042 uncached) | 2.9 |
| batched | 52 of 60 (0.87) | 3.94 | 11 of 13 | all right | 1,114 | 1.0 |
| control | 53 of 60 (0.88) | 4.00 | 11 of 13 | all right | 1,112 | 1.1 |

Passes the bar: quality at least the agent's (the control differs from the batched arm by 1 item and 0.06), about a
sixteenth of the tokens and a third of the time. Both arms miss the same kind of item: "the owner sent what was asked"
read as handled instead of waiting, and one or two notices that need nothing. The agent arm leaves out OpenClaw's own
system prompt, so its real tokens are higher.

These results were produced on the set as first frozen, and on seeding that set snoozed and done to-dos' status
directly. After the run, for the US English check, three words with a UK spelling changed without changing what an
item means: two French words became "brochures" (m1, 3 times) and "planning" (m5), and an expected-outcome note now
says "canceled" (m4). FROZEN was updated to match. Snoozed and done to-dos are now seeded through
Store.decide, as the owner's own snooze or done, with no note.

### The batched arm again, after the review fixes (2026-11-29)

The batched prompt then gained refunds, done_check, roles and the meeting notes rule, with the left-out signals, a
cap on calls and a run deadline. Only the batched arm ran again, on the set as it is now (the words above changed),
same models, 90,551 tokens:

| Arm | Agreement | Usefulness (0-5) | Promises | Work/Personal | Tokens per message | Seconds per message |
|---|---|---|---|---|---|---|
| batched, after the fixes | 51 of 60 (0.85) | 3.94 | 11 of 13 | all right | 1,204 | 1.1 |

Still at the agent's quality (51 of 60, 3.61) and within the control's noise of the first batched run (one item), at
about 8% more tokens than that run for the longer prompt. The misses are the same kinds: waiting read as handled,
and notices that need nothing.

### The owner's USER.md in batched calls (2026-12-04)

Batched calls had no USER.md, which an agent review always gets. The **owner** arm is the batched arm with a USER.md
(`user_md`: who they are, what matters, what to leave alone: newsletters, marketing and notices that only confirm).
Every arm now gets its own workspace in its throwaway folder, never this computer's. gpt-6.2-sol at low effort,
gpt-6.1-sol as the judge, all six Machines, 182,181 tokens:

| Arm | Agreement | Usefulness (0-5) | Promises | Work/Personal | Tokens per message | Seconds per message |
|---|---|---|---|---|---|---|
| batched | 55 of 60 (0.92) | 3.87 | 12 of 13 | all right | 1,079 | 1.0 |
| owner | 54 of 60 (0.90) | 3.90 | 11 of 13 | all right | 1,346 | 1.1 |

Within the control's noise (one item): both miss the same waiting-read-as-handled items, and each makes a to-do for
one or two small-talk messages. The set has no item that needs USER.md, so it shows no harm, not the gain. A probe
on m1 with one more Leave alone line ("Anything from Katrin Vogt: I answer her myself, never a to-do") did: twice
each, the batched arm made that to-do both times and the owner arm made none, as the rule says (33,281 tokens). More
calls (11 against 9) put the owner arm's tokens up more than its short USER.md does.

## Run

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/review-batch/run.py --model <model> [--judge <model>] [--cap 1000000]

`--cap` is a hard token cap for the round: no Machine starts once the next would pass it. `--arms batched` reruns one
arm. `--cache-key fresh|stable` sends the batched calls a prompt cache key: a new one per call, or one per arm and
Machine for the round (model_direct.cache_key, as a Machine on the sign-in service sends it).
