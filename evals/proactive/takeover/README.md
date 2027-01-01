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
