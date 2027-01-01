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
