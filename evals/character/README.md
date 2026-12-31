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
