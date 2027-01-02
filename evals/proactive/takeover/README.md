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

## Facts from elsewhere, several people, irregular weeks

`run.py real` has five Machines made after a held-out round offered nothing: work where a price, a count or a file comes from outside the
messages, the same mail to several people each week, skipped weeks and uneven gaps. Ten right ones and ten that must stay silent: an answer
or advice that differs for no reason, and mails that nothing starts and that keep no rhythm. The German and the Spanish Machine (`fresh`) were
written later. Their first run offered 3 of 4: the German cash round left even the names open, which led to the last fix, so after that only
the Spanish one is work nothing was tuned on.

2027-01-02, gpt-6-luna and gpt-6.1-terra, $0.18 to $0.19 a run of all five:

| | right ones offered | wrong ones offered |
|---|---|---|
| before, the first three Machines, two runs | 0 of 6, 0 of 6 | 0 of 6, 0 of 6 |
| after, all five, two runs | 9 of 10, 9 of 10 | 0 of 10, 0 of 10 |

Another one missed each time, by one example: a reminder two days late, and a place left out. In between, one wording of the question made things worse (it
learned the names of earlier customers as the only ones to remind); who gets one on a round is now read by plain code.

The other sets on the way: `small` 13 of 14 right ones and none of the wrong ones (before that last fix), `replay` 7 of 7 and none of the 2 wrong
ones after it. `run.py live --only price-list` ran the routine a yes makes: one draft with [price] and [weeks] left open and named, nothing for
somebody who no longer needed a price, nothing sent. `run.py compare` with seven pairs about gaps, three times: all seven right.

What made the difference: a fact the messages don't hold is named as missing and left as a gap, instead of making the whole work unclear;
in the test a gap where the owner wrote such a fact is no difference and a made-up number is a serious one; and a rhythm is read per
person, with skipped weeks.

## What a message is made of

`run.py forms` has Machines for what a held-out round showed: a price that is the same every time and the sum made with it, a price that went up once, a part that is only there when there is something to
tell, a quiet week said as such, several sources for one message, people who sign with their last name first, and files ("here it is" with a spreadsheet, a scan without a word). Nine right ones and five
that must stay silent. `--fresh` adds four right ones written after the first version of the code, which showed three more causes (a sum with a fixed part on top, a price per thing, two messages that are both
needed), and four written when all was settled, with three wrong ones. Those last ones were run once and nothing was changed for them.

2027-01-02, gpt-6-luna and gpt-6.1-terra, about $0.02 a kind:

| | right ones offered | wrong ones offered |
|---|---|---|
| the nine, before | 2 of 9 | 0 of 5 |
| the nine, after, two runs | 9 of 9, 9 of 9 | 0 of 5, 0 of 5 |
| the four written after the first version, their first run and after the changes | 1 of 4, then 4 of 4 | 0 of 2, 0 of 2 |
| the last four, one run | 3 of 4 | 0 of 3 |

The one missed: a week's sales from a system's mail and how the shop did from a colleague.

The judge of the words now answers what the owner would do with the draft: send it after a glance, after one small change, or rather write it themselves. A small change counts as good. Of the labeled pairs it calls
5 wrong, four of them too strict. A draft with every fact open is not good any more: the kinds where that is so (`price-list`, `saldo`, and three in `real.py`) have to stay silent now, and were labeled as right before.

## Work that starts somewhere else

`run.py far` has made-up Machines where the start is never in the conversation itself: a colleague's chat message, a mail from a shop's system, a bank or a supplier, a file, a meeting, one chat message that makes
two mails, a question whose answer a colleague gives in chat. Around them 300 to 400 other messages from the same people. `--fresh` adds three harder ones, written after the questions had their wording:
facts in two places, another supplier in other words each time, a shared channel, a day in between, junk from the same form. Twelve right ones, and seven that must stay silent: decisions that differ for no
reason, mails nothing starts, work that starts in a Personal chat, and visits that are followed up now and then for no reason that shows.

2027-01-02, gpt-6-luna and gpt-6.1-terra, $0.25 a run of all seven:

| | right ones offered | wrong ones offered |
|---|---|---|
| before, the first four Machines | 2 of 7 | 0 of 5 |
| after, the three harder ones, their first run | 5 of 5 | 0 of 2 |
| after, all seven, two runs | 11 of 12, 10 of 12 | 0 of 7, 0 of 7 |

The ones missed: the mail before a visit, when the sorting had put another work in the same kind or the meeting it belonged to was mixed up with the next one (fixed since), and once the supplier's delay, where
the helper left two alone as the supplier named the day it leaves and not the day it comes. Silence, in each case.

A test of one kind reads 8,000 to 24,000 tokens and costs $0.01 to $0.025; at most two a week. What plain code does for it takes about a second with 12,000 messages in two months.

`real` went from 9 of 10 to 8 and then 10 of 10 in the last run, with none of the wrong ones. The run between those two did offer one: weekly reports with ten loose mails sorted into the same kind.
Now a kind where much has no rhythm is not tested. `small` 13 of 14, `replay` 7 of 7, none wrong. `run.py live --only far-en` started the routine from a chat message: one draft to the customer with the right facts, nothing for the one who still doubted, nothing sent.

## Small kinds, the whole way

Most real work comes back six to nine times, not twenty. `small.py` has six Machines in six languages for that (and `small-slow`, below), written from counts only: two right kinds on each, done 6 to 9
times and left alone 0 to 3 times, and four tempting wrong ones (one long talk, a program, one busy day, four times only, over since ten weeks, or an answer that
differs each time for a reason in no message), in a mailbox with about twenty one-offs. `run.py small` lets the app sort, test and offer until nothing is left.

2027-01-02, gpt-6-luna and gpt-6.1-terra, $0.14 to $0.15 a run:

| | right ones offered, of 12 | wrong ones offered, of 24 |
|---|---|---|
| before: nine times at least, and two left alone | 0 | 0 |
| six times, the newest three all right, two runs | 11, 10 | 0, 0 |

The invoices in Portuguese failed both times: the draft used the informal form of address where the owner doesn't. The learner now has to note it, and after that only days differed
(they remind after 5 to 7 days). Since that change only the German and Portuguese Machines were run, twice: 3 and 2 of 4, none wrong. The eight works under Replay: five of the
six right ones offered, the tax number refused once for a serious mistake and 8 of 8 when run again; the cause wasn't kept.

An earlier state the same day offered 8 once, when a kind had got a poor name from its first message and collected others. So each kind is now read as one before it
is tested. Single runs differ by a kind or two; what is not offered this week can be the next.

`small-slow` is a seventh Machine, for work that comes back every two to three weeks: two right ones, a busy spell that ended two months ago and six things that only look
alike. Run with the German and Portuguese ones: 5 and 5 of 6 right ones offered, both slow ones each time, none of the 10 wrong ones ($0.07 a run). Two runs before that gave 3 of 6: a
first message and its reminder were sorted as one work, and what an example was about was learned as a limit. Both are fixed since.

`run.py missed` looks at the sorting alone. With three in ten times set aside on purpose, 49 of 87 were in their kind; the second look over what was set aside brought that to 85. By
itself it also pulls odd messages into a kind (one was 47% pure); reading each kind as one puts them out again.

## Replay

`run.py replay` takes nine works, learns each from its older times and tests it on its newest
([takeover_replay.py](../../../machine/routines/takeover_replay.py)). Six can be done from what the messages say. `price-list` can be done but for the
price and the weeks, which are in no message. A draft that leaves every fact open no longer counts as good, so since 2027-01-02 it stays silent too (its table below is from before). Two must come out as not good enough: the same
prices with some of the questions left alone, and invitations answered yes or no, both for no reason anybody can read. `--main` picks the model that learns, replays and compares, `--show` prints every example. `run.py compare` checks
the judge of the words alone, on 49 labeled pairs from other work, each twice.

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

`run.py skill` says yes to an offer and then does a Do it on another such message, once with the skill that yes made and once without, through the app's own start, prompt and tool.
2027-01-02, the VAT number, learned by gpt-6.1-terra and done by gpt-6-luna: the skill was found, read and followed and the draft was right. Without it the draft was right too, as the number is
in earlier replies, so this shows that the skill works, not that it helps.

Every made-up Machine's messages are sealed, as on a real one. The same 28 Machines without sealing gave the same counts, questions, tests, offers, routines and skills, line by line.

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

## What ends it

`run.py ends --main gpt-6.1-terra`: seven made-up kinds of answering. Three have one change that ends the questions (a tax number on the invoice, parking in the
confirmation, a link in the welcome mail), four have none (prices, dates, applicants, problems). 2027-01-01, three runs in a row: 21 of 21 right, $0.007 a run. Asking the
model to give the numbers of the messages in one go found one of the three at best; a word per message found all.

## The exam's runner

`../adapters/w.py` lets the exam's runner (`evals/proactive/run.py`, which comes with the held-out cases) play a whole Machine: counted, sorted, tested and
offered by the app itself. `../own-w` is a small world of the builder's own: follow-ups on quotes, next to a program's weekly report and one busy day. The one
right offer came, the two others stayed away, 7 of 7 examples were like the owner's and none knew what came later ($0.03).
