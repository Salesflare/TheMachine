# Answer times in Slack

How long does a question to The Machine in Slack take, and what does it wait for? `run.py` puts made-up questions through the real tool
loop (`machine/owner_tools.py`) and Ask beside it, on a made-up Machine of [ask-questions](../ask-questions/README.md) with six to-dos:
new questions, ones that go on from an earlier answer, and ones about the to-do list. Every turn is streamed, so it also says when
the answer's first words were there. Slack, the cloud and the Machine's own network are not in it.

2026-12-28, GPT-6.2 Sol at low thinking, graded by GPT-6.1 Terra. Middle times:

| Questions | Before | Ask beside the first turn also after an earlier question |
| --- | --- | --- |
| Going on from an earlier answer | 5.7 s, right 6 of 8 | 3.5 s, right 14 of 16 |
| New | 2.9 s, right 4 of 4 | unchanged |
| About the list | 3.6 s, right 3 of 3 | unchanged |

Showing the answer while it is written would bring its first words only 0.2 to 0.6 s sooner: answers are short, and each turn takes about
a second before its first word. Without the second look, when the first finds nothing, it was 3.4 s and right 6 of 8. What counts is how many turns wait for each other. A ChatGPT sign-in's turns take longer than these.
