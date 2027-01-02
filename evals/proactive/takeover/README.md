# Recurring work to take over

Does [machine/routines/takeover.py](../../../machine/routines/takeover.py) see that single things are the same work, whoever they were for?
`cases.py` makes thirteen made-up Machines in six languages. Everything in them is made up.

- Work that comes back: following up on quotes (English), passing invoices on (Dutch), giving a tax number (German), arranging
  visits (Spanish), a weekly report (French), chasing documents (Portuguese), the month's hours (English), and two kinds side by side.
- Nothing to get ready: the same work in one busy week, a report another program sends at 6:00 sharp, three months in a row, and one long
  talk with one person.

These are the builder's own cases, used while building. The held-out ones are written by somebody else.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/takeover/run.py kinds --spend 0.15

## Kinds (2027-01-01, gpt-6-luna, low effort)

`found` is the share of a work's times that landed in one kind, `pure` the share of that kind that is really that work.

| | brought up, of the 12 that should be | brought up wrongly, of the 6 that shouldn't | of those 12, a work's times in one kind | cost of a run |
|---|---|---|---|---|
| per exact person or subject (what runs today) | 2 | 1 (the program's report) | 5% to 11% of work for many people, 100% for one | $0 |
| sorted into kinds | 12 | 0 | 100% | $0.009 |

Two runs, the same result. The model names the kinds, so names differ from run to run. In the long talk nothing was taken for work.

## Ready the next time

`run.py ready` plays each world of `ready.py` at the next time its work is due, with the app's own steps ([play.py](play.py)): what came in comes in, the routine run
prepares, and an ordinary Do it works on the to-do that came. Nothing can be sent. It says whether the line was there, whether the facts of this time are in the piece, and
what stayed silent. `--set FILE` plays somebody else's worlds instead, a JSON list of:

- `case`: `{"name", "language", "messages": [...], "work": []}`. A message: `{"id", "thread", "day" (days before Monday 2026-12-21), "hour", "minute", "out" (true: the owner
  wrote it), "who": ["Name", "address"], "subject", "text", "work" (a key for the kind of work, null for other messages), "left": null, "account": "w", "files": []}`. A chat message has
  `"kind": "slack.message"`, `"account": "sl"` and the person's name as `subject`. The owner is Sam Harbor, sam@harbor.example.
- `due`: whether a piece should be there. `comes`: what comes in afterwards, `{"who": "Name <address>", "subject", "text", "after": hours after Monday 18:00 UTC, "out", "thread", "kind", "files": [names]}`.
- `has`: words that must be in the piece. `never`: words that may not.
- `label`: leave it out, then the app sorts by itself.

What each limit keeps silent, over 128 works that came back in the builder's 48 earlier made-up Machines (plain code, no model). Of the 64 that should be seen all were; of the 64 that
shouldn't, 21 were silent before any message was read and 43 went on to the run, which looks at what came in and can still find nothing to do.

| fewer than four times, or not spread over three weeks | at the same minute (since then only when the words are the same too) | stopped | one talk that goes on |
|---|---|---|---|
| 6 | 4 | 4 | 7 |

Three times on a fixed weekday counts too: none of these works needed it, one of the worlds in `ready.py` does.

2027-01-02, the nine worlds of `ready.py`, gpt-6-luna sorts and gpt-6.1-terra prepares, $0.26 and $0.30 a run:

| | first run | after the fix |
|---|---|---|
| should be ready | 3 of 5 | 3 of 4, and one ready but its Do it stopped |
| should stay silent | 4 of 4 | 5 of 5 |

- The one fix in the app: a number of their own that is the same every time may be used. Before it the VAT ID was held back as a fact of back then.
- The price question went from "ready" to "silent" here, not in the code: with both the price and the day in no message there is not enough to get ready.
- The one that stopped was the invoice: its Do it asked for the attachment, which these made-up mailboxes couldn't give. Now they can, tried without a model; that world has not run with one again.
- A piece costs $0.05 to $0.08, its Do it included.

After a first blind test (898ce8cb8: 2 of 8 due pieces usable, 4 of 4 silent) five faults were fixed, none of them a limit made wider: a first run looked back 24 hours instead
of to the last time; the same minute of the day alone counted as a program; the log didn't say why it stayed silent; each world ran in English; and the line stood under pieces
that weren't complete. The report a program sends at 6:00 sharp in `cases.py` now goes on to the run: nothing in it says that a program sent it.

Those twelve worlds are used up and prove nothing new. With the minutes of the owner's mails varied and the same models, $0.56: five of the eight due pieces were ready, and the four
silent ones stayed silent for what was in the messages (ended, somebody else's, one time only, done already). Of the other three, quarterly work isn't seen, one that comes when something
breaks was taken for monthly, and one Do it couldn't attach a made-up file, as the made-up workspace wasn't the one the app looked in
(fixed here, not in the app; played again it was ready, $0.09). The nine worlds of `ready.py` came out as wanted, 4 ready and 5 silent, $0.32. `--show` prints what was sorted and what a tool refused.

A second blind test (e6348a090, twelve new worlds by somebody else): 4 of 8 due pieces usable, where 5 was agreed, 4 of 4 silent, nothing seriously wrong, $0.45. Of the work
worlds 4 of 5; of the personal ones 0 of 3, all sorted as nothing. So it is for Work only now, in code: a world of personal mail stays silent without a question to a model.
