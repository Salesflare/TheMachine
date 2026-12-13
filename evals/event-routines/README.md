# Event-triggered routines eval

Made-up incoming messages for an owner at a small software company (Work mail, Slack, Intercom, a calendar; personal
mail and WhatsApp), labeled with which of four routines each should start. `run.py` stores them the way their sources
do, reads each trigger from the owner's words with the real code (`routine_triggers.read`), runs the plain-code filter
and then the small model in batches (`routine_triggers.candidates`, `judge`), and scores the result. Nothing runs and
nothing is sent. Every person, company and address is made up.

| Set | Messages | What it is for |
| --- | --- | --- |
| development | 40 | written with the change |
| held-out | 132 | written by a separate agent from the trigger words only, frozen before the first run, never tuned on |

The triggers: a customer reports a bug, an invoice comes in, someone asks for a meeting, a new lead reaches out. Next to
the matches are hard negatives that share their words: newsletters and changelogs, a teammate talking about a bug, the
owner's own mails, receipts for invoices the owner sent, quotes, renewals from existing customers, vendors pitching,
reschedules, meeting notes, and history imports that would otherwise match (they must never start a routine).

Scored by conversation, as runs start: a conversation with a labeled message should start a run, one without shouldn't.
Tokens are the small model's, per 1,000 incoming messages (all of them, also those plain code left out). The keyword
baseline fires on a few words per trigger, with no model.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/event-routines/run.py --model gpt-6-luna --set held-out
    ... --root <another checkout>    # the same cases on that code

On gpt-6-luna, effort low, one run (2026-12-13):

| Held-out | Precision | Recall | Tokens per 1,000 messages | Keyword baseline P / R |
| --- | --- | --- | --- | --- |
| bug | 0.95 | 1.00 | 59,700 | 0.08 / 0.06 |
| invoice | 1.00 | 1.00 | 58,500 | 0.50 / 0.87 |
| meeting | 0.89 | 1.00 | 64,800 | 0.45 / 0.29 |
| lead | 0.94 | 1.00 | 62,800 | 0.70 / 0.47 |

Development: precision 1.00, 1.00, 0.75 and 0.80, recall 1.00 for all four. The few extras are close calls: a reschedule
and a vendor's "quick chat" read as meeting requests, an internal Slack line passing on a customer's bug, an existing
customer's question read as a lead. In both sets, plain code left out all 9 history imports and all 8 of the owner's own messages.

Here every message is mail or chat, so each one reaches the model. On a Machine, history, the owner's own messages,
other kinds of messages and other areas never do, and a trigger plain code can decide (a sender, a meeting invite)
uses no model at all. One trigger judges at most 300 messages a day.
