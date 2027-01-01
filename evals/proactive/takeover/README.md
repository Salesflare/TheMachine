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
the judge of the words alone, on 16 labeled pairs from other work.

2027-01-01, gpt-6.1-terra at low effort, one run of each version, $0.06 to $0.07 a run:

| | came out like the owner's, first judge | with the sharper judge |
|---|---|---|
| visits | 8 of 8, offered | 6 of 8, offered |
| weekly report | 5 of 5, offered | 5 of 5, offered |
| quotes | 5 of 8 | 5 of 8 |
| tax number | 5 of 8 | 5 of 8 |
| documents | 2 of 8 | no clear way of working found |
| invoices | not tested: never left alone | the same |
| prices, invitations (must not be offered) | no clear way of working found | the same |
| the judge alone: 10 real differences, 6 pairs that are the same | 10 and 3 right | 10 and 4 right, twice |

So nothing was offered that shouldn't be and nothing serious happened, but only two of the six that could be done pass. The person was right each
time. What fails is words: the made-up owner picks one of a few sentences at random, and another one of them counts as a difference.
