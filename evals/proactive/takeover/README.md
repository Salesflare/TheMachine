# Recurring work to take over

Does [machine/routines/takeover.py](../../../machine/routines/takeover.py) see that single things are the same work, whoever they were for?
`cases.py` makes thirteen made-up Machines in six languages. Everything in them is made up.

- Work that comes back: following up on quotes (English), passing invoices on (Dutch), giving a tax number (German), arranging
  visits (Spanish), a weekly report (French), chasing documents (Portuguese), the month's hours (English), and two kinds side by side.
- Nothing to offer: the same work in one busy week, a report another program sends at 6:00 sharp, four times in two months, three
  months in a row, and one long talk with one person.

These are the builder's own cases, used while building. The held-out ones are written by somebody else.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/takeover/run.py kinds --spend 0.15

## Kinds (2027-01-01, gpt-6-luna, low effort)

`found` is the share of a work's times that landed in one kind, `pure` the share of that kind that is really that work.

| | brought up, of the 12 that should be | brought up wrongly, of the 6 that shouldn't | of those 12, a work's times in one kind | cost of a run |
|---|---|---|---|---|
| per exact person or subject (what runs today) | 2 | 1 (the program's report) | 5% to 11% of work for many people, 100% for one | $0 |
| sorted into kinds | 12 | 0 | 100% | $0.009 |

Two runs, the same result. The model names the kinds, so names differ from run to run. In the long talk nothing was taken for work.

## Replay

`run.py replay` takes eight works, learns each from its older times and tests it on its newest
([takeover_replay.py](../../../machine/routines/takeover_replay.py)). Six can be done from what the messages say. Two can't and must
come out as not good enough: prices from a list that is in no message, and invitations answered yes or no for no reason
anybody can read. `--main` picks the model that learns, replays and compares, `--show` prints every example. `run.py compare` checks
the judge of the words alone, on 42 labeled pairs from other work, each twice.

2027-01-01, gpt-6.1-terra at low effort, the last two runs, $0.09 to $0.10 a run:

| | came out like the owner's | |
|---|---|---|
| quotes | 8 of 8, 8 of 8 | offered twice |
| invoices (never left alone: only what it writes) | 8 of 8, 8 of 8 | offered twice |
| tax number | 7 of 8, 8 of 8 | offered twice |
| visits | 8 of 8, 8 of 8 | offered twice |
| weekly report | 8 of 8, 8 of 8 | offered twice |
| documents | 6 of 8, 5 of 8 | offered once |
| prices, invitations (must not be offered) | no clear way of working, or 4 of 8 | never offered |

No serious mistake in either run. The judge alone still errs to the strict side: it called 4 and 5 of the 42 pairs wrong, one of them a real
difference it found but marked more serious than it was, the others pairs that are as good. It passed none that was bad. The documents
fail on that: the made-up owner asks for them "this week" in some reminders and not in others, for no reason.

The judge's question was changed three times on the day, because it counted other words as a fault. It now names what a fault is (the
decision, a fact, the tone for that person, something they always say) and sees the conversation, so that a fact from it is not taken for
one from nowhere. Before that, two to four of the six passed.

## After a yes

`run.py live` lets an offer be made, says yes and runs the routine for the first time with the same model: the app's own prompt and its own tool, no
browser and no web. New messages came in that it should draft for, and ones it should leave. Two days, so that a second run can go wrong too.
2027-01-01, gpt-6.1-terra, $0.02 to $0.18 a work:

- All six made the right draft to the right person and left the others alone. No second run drafted the same again. Nothing was sent.
- Visits ran six times with an appointment in the way: five times it offered only the free moment, once the routine didn't start (the small
  model didn't find the message to match; the words that start it are learned wider since).
- `--wish "Always offer to call them, and never more than two sentences."`: all 8 examples came out like the owner's and every one followed it, the draft
  after the yes too.

It found three things, now fixed: a routine may write to the same accountant again, its words held numbers of messages, and times were offered
without a look at the calendar.

## The exam's runner

`../adapters/w.py` lets the exam's runner (`evals/proactive/run.py`, which comes with the held-out cases) play a whole Machine: counted, sorted, tested and
offered by the app itself. `../own-w` is a small world of the builder's own: follow-ups on quotes, next to a program's weekly report and one busy day. The one
right offer came, the two others stayed away, 7 of 7 examples were like the owner's and none knew what came later ($0.03).
