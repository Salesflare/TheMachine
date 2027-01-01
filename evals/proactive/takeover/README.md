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
