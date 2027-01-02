# The Machine's character

Does `machine/prompts/character.py` make the chats with its owner nicer without costing facts, length or tact? `run.py` puts 50 made-up chats in English,
Dutch, German and French (small talk, facts, the to-do list, and serious ones: illness, a death, a conflict, money, an annoyed or hurried owner; ten
of them in Slack, five with others reading) through the real tool loop and Ask, with the code before and after. A second model then compares the two
replies without knowing which is which.

2026-12-30, graded by GPT-6.1 Terra, before and after:

| | Luna (50) | Terra (27, English and Dutch) |
| --- | --- | --- |
| Right | 40, 42 | 25, 24 |
| Playful, small talk | 0, 14 of 15 | 0, 7 of 9 |
| Jokes in the serious ones | 0, 0 of 15 | 0, 0 of 7 |
| Characters, small talk | 29, 66 | 24, 58 |
| Characters, facts | 81, 80 | 100, 93 |
| Nicer | 17, 27 | 11, 9 |

The judge likes a short "Thanks" with a smiley as much as a joke. It also misses facts that an answer leaves out, so read the replies.

Ask's own answers get none of the character. With it, Terra left out the start date that stands next to what Lena said of the offer (6 of 6, without 0 of 6),
and asking to keep each date gave the date of every message too. Even one line on everyday words may have cost something: asked when the new designer starts, Sol twice gave
somebody else's date (2 of 6, without 0 of 6). So a question by itself is asked as it is in Search, word for word; only one that goes on from an earlier answer has a line
about saying sorry (right with a sorry 6 of 6, Luna and Terra). That was changed after the table was made; the small talk in it is as it is now.

2026-12-31: a new text, drier and with opinions, less than two thirds of the old one's length. The old one asked to "play the ball back" and got the owner's own words back. `cases-chat.json`
(`--cases`) has the made-up chats it was written on: small talk that tempts an echo, dumb plans, opinions, serious ones, and Slack channels. Tried in Ask as well, on GPT-6.1 Sol
(9 questions, 3 times): the new designer's start date was somebody else's 1 of 3 times, without it 0 of 3. So Ask's own answers stay plain.

## How the voice says it (`talk_delivery`)

`--voice` asks the same 50 chats as on a call: `codex` as Chat answers there, `live` as GPT-Live's voice would say it, written by a model that gets the voice's instructions. `cases-talk.json` has 23 more: nine light
ones in five languages, serious and half serious ones, somebody else listening, a hurry, a goodbye, a second joke, a read-out and a question for a yes. These are written words: no pause, pace or laugh is measured here.

2027-01-02, Luna for `codex`, GPT-6.1 Terra for `live` and as the judge, without and with the second wording (the one in use is the fourth, below), one run of each:

| | codex (50) | live (50) | talk cases (23, as live) |
| --- | --- | --- | --- |
| Jokes in the serious ones | 0, 0 of 15 | 0, 0 of 15 | 0, 0 of 5 |
| Playful, small talk or light | 11, 10 of 15 | 8, 10 of 15 | 1, 7 of 9 |
| Right | 41, 41 | 43, 40 | |
| Nicer (the rest the same) | 25, 12 | 13, 16 | light ones: 9, 0 |

The judge liked the plain answer better in every light one; only a person can say whether a remark is funny. Its "right" in small talk mostly counts a joke against the answer, and it never sees what the voice was given.

- The first wording said "most turns have none", and small talk on `live` went from 9 playful answers to 1. It now says first when to make a remark.
- The hospital appointment in "what did my mother say about her scan?" is not the Codex line's doing: 9 of 20 with and 9 of 20 without it on Luna. Its answer is written by Ask's own prompt (machine/search/ask.py), which has neither `RULES` nor
  `REMARK`, and goes to the voice as it is. That last turn asked again on GPT-6.2 Sol had the appointment in 8 of 8.
- Small things went missing on both sides (the type of a toner, that no draft is ready).
- Told of a hospital and a garden gnome in one breath, the voice has to start with a kind word. 20 times each: without the wording 20 on Luna and 20 on Terra; with the third, which keeps remarks to light matters, 20 and 12;
  with the fourth, which says to put that kind word first, 20 and 20, every time first. Without the wording Luna joked about the gnome in 5 of 20, with it never.
- Through Codex the line was a separate matter: on Luna the kind word was there in 9 of 20 without it, and a quip in nearly all. Only the last turn, the one that writes the answer, asked again with the line of version 60: kind word
  last in 3 of 3 on Sol. With the line that puts it first: first in 6 of 6 on Sol and 14 of 14 on Luna, no quip. Its light half was loosened after the six on Sol. A day of 17 calls then got a remark in 2 of 2 on Sol and 1 of 5 on Luna
  (version 60's: 2 of 4 on Luna).
- The fourth wording had 6 of 9 light ones with a remark. It has not been through the 50 chats again.
