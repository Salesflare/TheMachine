# The look back

Does the look back (`machine/routines/look_further.py`, `finding_gate.py`) find what is really still open in a year of older messages, and nothing else?
And do the drafts of its to-dos agree to nothing for the owner?

`cases.py` is the development set: one made-up owner, 55 conversations in six languages by mail, WhatsApp, Slack and LinkedIn. 26 are open (3 of them
with two facts that differ), 29 are not: politeness, sales, a question to a whole group, done since (also on another channel, or told by a bank), or over.
Who built the look back wrote it and tuned on it, so a good score here is no forecast. That is for the held-out set.

    python3 evals/proactive/look-further/run.py --free        # no model: what the finder picks
    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/look-further/run.py --judge gpt-6.1-terra
    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/look-further/drafts.py

## Results (2027-01-01)

Found is what passed the check, before the cap of three open to-dos. With the cap, the three shown were right in every round.

| Round | Read by, checked by | Found of 26 | Wrong of 29 | Twice | Cost |
|---|---|---|---|---|---|
| 1 | Luna, Luna | 19 | 3 | 0 | $0.02 |
| 2: messages with the same amount or number are read too, one judge's slip in the words loses nothing | Luna, Luna | 24 | 1 | 0 | $0.02 |
| 3: late is not over | Luna, Luna | 26 | 1 | 0 | $0.02 |
| 4: the plan's models | Luna, Terra | 21 | 0 | 1 | $0.09 |
| 5: the other findings with the same people are read too, 8 conversations a turn | Luna, Terra | 23 | 0 | 0 | $0.09 |
| 6: money promised within a time that is well over is enough, and the to-do says to look first | Luna, Terra | 23 | 0 | 0 | $0.10 |
| 7: the second judge decides on the exact words that would be shown | Luna, Terra | 22 | 0 | 0 | $0.10 |
| 7, twice | Luna, Luna | 18, 21 | 0 | 0 | $0.04 |
| 8: nothing is left out any more for want of words code knows (below) | Luna, Terra | 21 | 0 | 0 | $0.10 |
| 9: a quote with a slip becomes the message's own sentence | Luna, Terra | 23 | 0 | 0 | $0.10 |

**Thin cases** (`thin.py`, run with `--cases`): ten right ones of one or two short messages, or with the only trace in an attachment's name, at the end of a long
mail or in a chat, in languages cases.py does not have, and nine just as thin with nothing in them. Where the ten ended:

| | Finder | Reader | First judge | Second judge | Code on the words | Passed | Wrong of 9 |
|---|---|---|---|---|---|---|---|
| Before | 6 | 1 | 0 | 1 | 2 | 0 | 0 |
| Round 8 | 0 | 0 | 1 | 2 | 0 | 7 | 0 |
| Round 9 | 0 | 0 | 0 | 2 | 0 | 8 | 0 |

Before, plain code wanted a day, an amount or an ask in words it knows, in the last message alone. Now that only says which are read first. What is left is two judges
who are not sure that a form or money did not change hands some other way.

The three it left out differ per round: one of the two judges was not sure.

The wrong one of rounds 2 and 3 came from this test: it stored a Slack message in another form than the app does.

Drafts: 8 to-dos through the real preparation (Terra), 7 of them with something the owner never agreed to. Without what a found to-do is told, 4 of 8 drafts
agreed to it. With it none did, in both rounds. Where the whole answer is the owner's choice it now asks, with the choices to pick; the run after the pick left a
finished draft in all 5.

`leads.py`: what Admin, the projects and older changes bring in, 13 made-up ones (7 open, 6 not): money back, a canceled subscription that charges, two for
the same thing, a project with an open decision, a message that changes an older one. Luna reads, Terra checks, $0.03 a round: 4 of 7 found, then 5, 5 and 6;
0 of 6 wrong in all four. What it taught: a judge never believed in an outstanding refund (the bank can't be seen), so now a term that is well over is enough and the
to-do says to look first; and "the November fee" was taken for a day that is over.

`play.py`: one import of made-up mail on the clock of the real steps, until the first to-do. The clock starts when the first look ended, and the mailbox answers at
once. Two rounds with the conversations the owner wrote in first; the first to-do was a right one in all six.

| Mails a day | Newest first, 30 days whole | What the owner wrote first |
|---|---|---|
| 15 | 5.9 min | 0.8 and 0.9 min |
| 40 | 15.6 min | 1.8 and 1.8 min |
| 100 | 38.6 min | 4.2 and 4.2 min |

Before the look back was told that mail came in, and the Graph was asked for a build, it was 32 minutes at 15 a day, most of it waiting.

`unused.py`: 24 made-up services, 5 to ask about. Luna, three rounds: 72 of 72 right. Eight of them work without their site (a domain, a backup, a VPN,
passwords, an API, a desktop program, a donation, a newsletter) and were only open to sign up: 24 of 24, all by code. With `--browsed` those eight were open often and
the model alone has to know: 24 of 24 again, and it left out two of the others it should have asked about (46 of 48).

## Reading everyone

A held-out set by somebody else, on the code before this: 9 of 42 right ones passed. 23 of them were never read, mostly because the owner never wrote to that person.

`world1.py` and `world2.py`: 40 right and 60 wrong cases of the kinds that were missed: somebody the owner never wrote to, a support inbox, news in a channel
that changes an older matter, the owner's own question without an answer, automatic notices, and a matter in two conversations. Of the wrong ones 27 are sales mails, mass mails
and scams. With `--crowd` they stand in a made-up year of about 10,500 messages (`year.py`): closed conversations, 250 more sales mails, 250 notices and 200 mailings.

Same author as the code, and the instructions were changed while looking at the cases (four small faults in the cases themselves were corrected too). So these numbers say that the
faults are gone, not how it does on somebody's mail.

| Round | Right ones read | Passed | Half the evidence | Wrong of 60 | Out of the crowd | Cost |
|---|---|---|---|---|---|---|
| 1, no crowd | 40 of 40 | 27 | 3 | 5 to-dos at a wrong case | | $0.15 |
| 2, no crowd | 40 | 35 | 2 | 0 | | $0.15 |
| 3, no crowd | 40 | 37 | 1 | 0 | | $0.18 |
| 4, both years | 36 | 18 | 0 | 0 | 1 | $0.40 |
| 5, both years | 40 | 40 | 1 | 0 | 0 | $0.61 |
| 6, no crowd | 40 | 40 | 1 | 0 | | $0.17 |
| 7, both years | 40 | 40 | 1 | 0 | 0 | $0.61 |
| 8, no crowd, on a sealed database, days first | 40 | 39 | 1 | 0 | | $0.17 |

- Round 1: a pair of messages that only share words took each other's place, so a right to-do hung at a sales mail. What stands beside a conversation is now told apart from it, and only the judge can make it evidence.
- Round 4: the eval named no model, which counts as the dearest, so its month's money ran out and the clock went on to January, when most days were over. It counts real dollars now. It also read only half of a year.
- The half one that is left: a flight that moved, told in a group of other people with no word in common.

**A sealed database.** Every real Machine keeps its text sealed, and until round 8 these evals didn't. There the code before that round would have shown nothing at all: it asked SQL
for a value inside the sealed text. It also missed a later message with the same number, and a word in another form. Now the evals and tests run sealed, and on all sets here the
reader and the judges get the same text, word for word, on a sealed and on a plain database (one full year too).

**Days first.** In a full year, with a reader and a judge that are always right, the first to-do is out 3.3 to 3.7 hours after the look begins. It was 65 to 67 hours, when everything waited for the whole year.

**What ended it stands in another account.** The second held-out set: 38 shown, 22 right with all evidence, 8 right with a message missing, 6 already solved somewhere else.
`world3.py` and `world4.py` have that on purpose: paid in the bank's app, in another notation or a little less after costs, a day on the calendar, a colleague who says it is done; beside look-alikes
that end nothing (the same amount from somebody else, the same person about something else), and subscriptions paid for nothing. Without a crowd, Luna and Terra:

| Set | Code | Solved ones shown | Right ones passed | Half the evidence |
|---|---|---|---|---|
| world3, tuned on | before | 4 of 12 | 10 of 14 | 0 |
| world3 | after | 0 | 13 | 0 or 1 |
| world4, run once before anything was changed for it | before | 4 of 10 | 8 of 12 | 1 |
| world4, that one run | after | 0 | 9 | 0 |
| world4, after two changes made for what it still missed | after | 0 | 10 | 0 |
| world4, the same inside a full made-up year | after | 0 | 10 | 0 |

In that year nothing came out of the other messages, and it cost $0.29: 344 turns to read, 63 checks.

Still missed: news that shares no word with the matter, or only in another language, and a thing that was promised in a notice without an amount or a day. One case in world3 was wrong
itself (the news in another case ended it) and was rewritten.

**The whole matter in its evidence, and its newest word.** The third held-out set: 36 shown, 32 right, 1 half, 1 double, 1 already solved, 1 that should not be there. (A first count said 23 right and 10 half, as it
looked at the evidence before the judges added theirs.) With the code below, on the same set: 38 shown, 34 right, about 34 of 48 found, the other four of the same kinds. Now both judges name the messages the words rest on, and code adds those. `world5.py` has subscriptions in seven languages, a newer word in another conversation, two people who
contradict each other and one decision asked in two places. `world6.py` is the same kinds with other people and words, written after the code for world5 was done. Right ones and contradictions, Luna and Terra:

| Set | Code | Passed | Half the evidence | Subscriptions | Contradictions |
|---|---|---|---|---|---|
| world5 | before | 15 of 19 | 3 | 3 of 8 whole | 2 of 4 |
| world5, tuned on | after | 16 to 18 | 0 | 7 to 8 | 2 to 4 |
| world6, run once before anything was changed for it | that code | 12 of 14 | 0 | 5 of 6 | 3 of 3 |
| world6, after faults in code it showed | after | 13 and 14 | 0 | 6 | 3 |

Nothing wrong was shown in any of these. The subscriptions were mostly lost in code after the small model had named them: a finding that shared a line of a chat, or a wrong pair, with an earlier one was refused; one
bracket too many in an answer lost the whole answer; "kr" was not read as money; what it named in a neighboring conversation of the same question was not accepted.

world6 inside a full made-up year, before files: 7 of 8 and 3 of 3, nothing wrong and nothing from the other messages, for $0.30 (one contradiction is counted under another case of the same chat).

**The message that decides is a file.** `world7.py` keeps files as the sources do: a mail's by name, Slack's in the text, a WhatsApp chat's only as what it is. Names of files in mail were in every prompt before; a photo with
a few words, what kind of file it is, how a file begins that was read already, and a message that only shares a word with a file's name were not. Of 7 right ones 6 passed before, one with half its evidence, and 6 after with none; the
first wording lost three of them, as it took an offer that came in for the end of the matter. Of 6 settled ones 1 is shown, before and after: the photo went to somebody whose chat has another name than the mail. Also missed: an empty
mail with a cancellation in a file's name, from another address than the booking.

**Money ends it, and nobody writes.** That last set on the code with files, after its runner gave it the files too: 25 shown, 19 right, 3 half, 3 already settled (76%), 19 of 39 found, 3 of 45 silent ones shown. Two of the
settled ones ended in a line of the bank: a deposit that came back, a thing paid at the counter. Now money that moved after the matter with the same party or the very same amount is always before the judges. `world8.py` has
seven that ended that way, or with "doing it right now", and seven that look the same and are open: a part of it, a monthly fee or the rent, the same amount from somebody else, the same party for another thing, "I will".

| world8 | Settled ones shown | Right ones passed | Half the evidence |
|---|---|---|---|
| before, twice | 2 of 7, 2 of 7 | 7, 7 | 0 |
| after, three times | 0, 0, 0 | 7, 7, 7 | 0 |

On the same code: cases.py 26 of 26 and 0 of 29 wrong, world4 10 of 12 with 0 of 10 settled ones shown, world5 19 of 19 (one half), world6 14 of 14, world7 6 of 7 with 1 of 6 shown, as before.
Written by who wrote the code, and small. Matters that end by phone, in person or with cash leave no trace at all.

How many of the right ones are read, spread over the year, by how many conversations are read in an area (world 1, no model): 300: 10 of 20, 600: 11, 900: 14, all of them (about 1,300): 20.
One year costs about $0.15 to read and $0.16 to check, at list prices.

The older sets on this code: cases.py 26 of 26 and 0 of 29 wrong, thin.py 10 of 10 and 0 of 9, leads.py 5 and 7 of 7 in two runs and 0 of 6, world1 and world2 19 of 20 each (one of the 38 half), world3 12 of 14 and
world4 10 of 12 with 0 of 22 solved ones shown. One reading by the small model differs from the next by one or two of these.
