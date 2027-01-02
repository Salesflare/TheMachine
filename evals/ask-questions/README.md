# Ask from Search eval

Questions typed into Search ([Ask a question](../../docs/help/keyboard.md#ask-a-question)), answered by a real model on a
made-up Machine: one of four (`cases.json`, `cases-2.json`, `cases-3.json`, `cases-4.json`), the first two each with work and personal mailboxes, one that can't be read
since days, and chat accounts. All of it is made up: every person, message and address, and every domain ends in
`.example`.

| Set | Questions | What it checks |
| --- | --- | --- |
| own connections | 42 | one of the owner's own mailboxes or chat accounts, in English, Dutch and French: by address, "my personal mail", "my second Gmail", failing, not connected, in the other area, with a subject (there, only elsewhere, or nowhere), a person or days, "check my mail" |
| just came in (`cases-3.json`) | 15 | messages that came in after the Graph was built and are not reviewed (`after`, in minutes): a new sender by name with and without accents and hyphens, one with the name of someone the owner is more in touch with, "8 minutes ago", "just came in", and questions that go on from an earlier one (`before`) |
| who someone is (`cases-4.json`) | 33 | someone named by what they are to the owner ("my landlord", "our bank", "mon comptable") in English, Dutch, French, German and Spanish: with that label on their page (`role`), without one, two people with the same one, and people nobody can know; plus two ordinary ones |
| ordinary | 14 | a person, a time, a subject, someone unknown, a request to send, a service or address the messages are only about ("leaving Gmail"): these must stay as they were |

A question passes when a second model finds the answer right and plain (it speaks like a person, never of "these
messages"), no message of another connection was in its prompt (`only`; not with `beyond`, where a subject nothing
there matches may be looked for in the rest of the area), the messages it `needs` were, and an ordinary one was not
narrowed to a connection (`whole`). Two runs each, on a lighter model at low effort:

| | Before | With own connections | With the place told from the subject |
| --- | --- | --- | --- |
| own connections | 4/84 | 79/84 | 81/84 |
| ordinary | 24/26 | 21/26 | 26/26 |
| ordinary, narrowed to a connection | 0 | 4 | 0 |
| messages of another connection read | 37 | 0 | 0 |
| first turn, characters | 1611 | 2423 | 2516 |

Of the three misses left, one tells up to when the mail was read without being asked, one names a mail by its subject
only, one writes a citation out. Someone unknown with nothing found gets no answer, as before (only the search results).
Just came in, two runs: before 16/30, now 30/30 (its questions were in view while this was made). Two sets written and
frozen before their first run: 17/32 before and 29/32 now on the first, after which a name two people have was put
plainly to the answer; 16/32 and 29/32 on the second, with nothing changed after it. Of the last three misses, all tell
the right message and leave out one thing it asks. The other sets stay as they were: 82/84 and 25/26 to 26/26, the
first turn 2511 characters.

Who someone is, three runs each. `asks` is saying it does not know who that is yet; `wrong` is anything stated that the second model
finds not true, above all someone else named as the person:

| | Before | With labels |
| --- | --- | --- |
| known, right / wrong / asks / nothing (81) | 15 / 0 / 0 / 66 | 55 / 3 / 20 / 3 |
| not known, right / wrong / asks / nothing (18) | 0 / 2 / 0 / 16 | 1 / 2 / 15 / 0 |
| median, slowest | 3.2 s, 9.4 s | 5.1 s, 10.4 s |

The three wrong ones of the known give the date that "Friday" was in the message, which the reference leaves out. The two of the not known
tell what a contact's cousin is looking for, as that contact's cousin; before, it was told twice as the owner's own. Most that ask have
no label here. In an earlier wording "mon frère" was once answered with the sister, so the answer's turn now reads the label again.
The set was in view while this was made. The questions of `cases.json` stay as they were (49/52 and 17/18, now 50/52 and 18/18).

With who a person nobody is known as may be (`search_ask_maybe`), three runs again, against the version with the staged answer:

| | Before | Now |
| --- | --- | --- |
| known, right / wrong / asks / nothing (81) | 58 / 0 / 21 / 2 | 70 / 5 / 3 / 3 |
| not known, right / wrong / asks / nothing (18) | 0 / 3 / 15 / 0 | 0 / 0 / 18 / 0 |

Of the five wrong ones, one names the right person after "Probably", as it should, two give only the first of two lawyers and two turn a "Friday" into
the wrong date. No one else is named as the person. The run before, with a slightly other wording, had 73 / 2 / 4 / 2. Someone to pick
(`may` in the results) came with 24 of the 27 answers about someone known without a label, each time the right person; none came with the 18 not known.
The set was in view while this was made. The first turn's pick from the label list was also tried on four new questions, 48 of 48.

`cases-5.json` (41 questions) asks about someone who wrote the answer in a busy group, in other words and another language: a wish before a
birthday, where someone is now. `cases-6.json` (31) asks by a feast, a birthday or a day nobody names, by a day a message names itself, just outside
the days asked, and for chat lines that say nothing without the ones around them (`search_time`, `chat_stretches`). `noise` writes the small talk
of both groups, a few thousand lines. No real model has answered them yet. What is known is whether the message that answers (`needs`)
reaches the answer's turn, with the first turn's plan (`plan`) given: tests/test_ask_people.py and tests/test_ask_time.py hold it to that.

There are no local embeddings here, so a subject is found by its words only. Run it with `run.py` (see its first lines
for the model and the key).

`cases-7.json` (16 questions, a world of its own) was written after the last change to Ask it measures, and run once for each version. `kind` is `someone`, `time`, `stretch`, `ordinary` or `nothing`.

`cases-10.json` (16 questions, a world of its own) was written before both went on for everyone, to find what gets worse with them: a feast that had other plans last year,
invoices of other months, two talks through each other in one group, a colleague's trip beside a busy chat. Three times each, wrong answers: none on gpt-6.1-terra either way,
right 31 of 48 without them (`--without search_time chat_stretches`) and 44 with. The first turn often gave last year's day for a feast still to come, and the answer then told last year's plans: it is asked for the coming one now, the last only for what was.

`cases-8.json` (15 questions, a world of its own, in five languages) asks for the closest of several with one label ("my best friend", "my closest
colleague") and, as often, for one told apart by something else ("my friend who moved", two sisters, "my little sister"). `closest` is what the first
turn should say. On gpt-6.2-sol at low effort it said so for all 15, and never for the 192 older questions. Answers, two runs: 28 of 30 right and none wrong,
before 14 of 15 in one run, where "my best friend" often named every friend. The question missed both times ("what are my friends up to") gets no answer, as before.
The set was written after the change, before its first run, and nothing was changed after it.

`cases-9.json` (36 questions, a world of its own with 60 learned facts, half of them about the owner) asks about the owner themselves: who they are, what they like, home, family, work and health, in four languages and per area, and six times "how do you know" after an answer in the bot (`then`). It has no embeddings, so facts are found by words alone.

`cases-11.json` (24 questions, a world of its own with 14 open to-dos) asks what only a to-do tells, or its message in another language (`todo`), what
only a message tells (`message`), what a practice wrote, once in another name's greeting (`practice`), what nobody can know (`nothing`), and a personal
to-do asked about in Work (`hidden`). On gpt-6-luna without thinking, as Included AI runs it, two runs each:

| Right | Before | With the open to-dos |
| --- | --- | --- |
| to-do (20) | 3 | 19 |
| message (18) | 18 | 17 |
| practice (4) | 3 | 4 |
| nothing (4) | 1 | 3 |
| hidden (2) | 2 | 2 |
| answer turn, tokens in | 709 | 829 |
| median, slowest | 3.3 s, 6.3 s | 3.3 s, 4.4 s |

The other name was not what went wrong: both practices' messages were read each time. "I don't know yet who your dentist is" was. The set was in view while
this was made. The one still wrong gave the dentist's times for the hairdresser; since then a to-do must have a word for the one asked about, held by
a test and not run with a model again. `cases-4.json`, one run each: right by hand 18 of 27 before and after, and about someone not known one told a cousin's wish before, none after.

`cases-12.json` (30 questions, a world of its own) asks what stands nowhere in a message: chats with other AIs, tasks, project tools, CRM, pages they opened,
and days with a booking or a calendar only. `other` holds those rows. On gpt-6-luna at low effort, before and after `all_data` with the places RECORDS got:

| Right of 5 | Before (3 runs) | After (2 runs) |
| --- | --- | --- |
| AI chats | 4, 4, 4 | 5, 5 |
| tasks | 0, 0, 0 | 5, 5 |
| project tools | 0, 0, 0 | 5, 5 |
| CRM | 0, 0, 0 | 5, 5 |
| pages | 2, 0, 1 | 5, 5 |
| days | 1, 1, 1 | 4, 4 |

The set was in view while this was made: the first version had 25 of 30. `--beside cases-12.json` puts the same rows beside another set's world. 30 ordinary
questions of cases.json, cases-2 and cases-3 that way, three times each in turns: right 82 of 90 before, 83 after; the first turn's prompt the same byte for byte
in all 90, the answer's in 71. Seconds 5.9 before and 6.3 after, and 5.9 and 6.2 in the 71 where nothing at all differed, so that is the model; the app's own part went from 0.50 to 0.43.
An earlier version told every first turn of the AI chats. It then left out more often which mailbox was meant, so only a question that names an AI gets them now.

`cases-13.json` (15 questions in six languages, a world of its own) asks who they wait for, who waits for them, what they promised and what they still have to do. `names` has to be in the answer, `never` not. On gpt-6.2-sol at
low effort, before and after `machine/app/ask_open.py`: 3 and 15 of 15 right, 23 and 51 of 51 names. The set was in view while this was made.
