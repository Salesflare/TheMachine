# The morning digest as a story

Can a model tell someone's day as a short story: what matters and why, what moved, what is coming, with nothing in it that isn't so?
`run.py` makes one area's story as `machine/app/morning_story.py` does (`tell` in `machine/prompts/morning_story.py`): GPT-6.1 Terra at low
thinking writes, plain code checks numbers, times, names and links, GPT-6 Luna without thinking checks each sentence against the items it
cites. Everything is made up: a busy work day and a quiet one in English, Dutch, German, French and Korean, ten mornings per file.

- `cases.json`: the first look. One title in it gives the model an order.
- `unseen.json`: the first measurement, which led to the changes below.
- `final.json`: written after them, for the last measurement.
- `planted.json` with `planted.py`: sentences wrong on purpose among true ones, for the check alone.

## Results (2026-12-29)

| | First try | In all | Tokens read and written, a story | Median, slowest |
| --- | --- | --- | --- | --- |
| `unseen`, 3 rounds, first wording | 24 of 30 | 28 of 30 | 1,478 and 215 | 3.6 s, 8.0 s |
| `final`, 3 rounds, second wording | 29 of 30 | 30 of 30 | 1,490 and 377 | 4.2 s, 12.8 s |
| Korean of `final` again, after the last change | 5 of 6 | 6 of 6 | 1,639 and 364 | 5.7 s, 6.1 s |

First try: it stood without a rewrite, with one sentence dropped at most. At list price a story costs about $0.002.

Every sentence of the `final` stories was read against its items by the agent that built this, not by a person: none was untrue. One story
read worse after a sentence was dropped ("Since then" with nothing before it).

The first wording refused true sentences, 44 of 184. The second has the check write down what the items and the sentence say before it
judges: 6 of 276 true ones refused, 81 of 84 wrong ones caught. The three it missed are one sentence, three times: "Hannah wants a screen" for "she
asks if the stand needs a screen". The last change asks for one polite form in Korean.

An earlier version gave a small model the titles only and held it to word lists per language. It read as titles strung together.
