# Search by meaning: does it find the message with the answer?

7,036 made-up messages and 1,536 questions in eight languages (384 small stories, each asked four ways), all written by a
model for this test. No real message is in it.

- `ask`: a question in the language of the message, in other words.
- `cross`: the same question in another language.
- `words`: a few words from the message, as people type them.
- `related`: no question; which message goes on about the same matter as this one.

A third of the stories (`dev`) was used to choose `WORDS_WEIGH`. The rest (`heldout`) was scored once after that, and is kept
frozen: don't choose anything by it.

```
python embed_set.py . gemma http http://127.0.0.1:8792/v1/embeddings embeddinggemma-300m   # about half an hour
python score.py . gemma --split heldout --check --by-lang
```

Held out, EmbeddingGemma 300M at 8 bits, 256 dimensions, through the app's own search. Share of the 768 typed questions
(`ask`, `cross` and `words`) with the answer first, in the first 3 and in the first 10:

| | First | First 3 | First 10 |
| --- | --- | --- | --- |
| Words only (no search by meaning) | 32% | 52% | 62% |
| `closeness_ranking` off | 44% | 71% (68 to 75) | 89% |
| `closeness_ranking` on | 63% | 84% (81 to 87) | 92% |

In brackets: 95% of 2,000 redraws of the stories. In the first 3 by language, off and on: German 78 and 85%, English 75 and
83%, Spanish 69 and 86%, French 67 and 80%, Italian 79 and 91%, Japanese 64 and 80%, Dutch 66 and 80%, Portuguese 75 and 86%.

What it doesn't show: how people search their own mail. `related` doesn't use the setting and stays weak (7% in the first 3).

## The first five rows of a list

`first5.py`: of the first five messages the owner's own search lists for a few typed words (`words`), how many belong to the
question's own story, and is the right one still there? `gone` is the same search with that story taken out, so every row is wrong.
`ABOUT_SHARE` and `ABOUT_CLOSE` (`embeddings.weak`) were chosen on `dev`; `heldout` was scored once after that.

```
python first5.py . gemma --split heldout
```

| Held out, before / now | Right one in the first 5 | Rows shown | About it | Rows shown when gone |
| --- | --- | --- | --- | --- |
| Words only | 92 / 93% | 4.7 / 3.3 | 56 / 70% | 4.4 / 1.8 |
| Meaning and words | 89 / 96% | 5.0 / 3.6 | 49 / 67% | 4.9 / 2.1 |
| `closeness_ranking` on | 98 / 98% | 5.0 / 3.6 | 56 / 71% | 4.9 / 2.1 |

A sentence keeps every row (`ask`, `cross`: the same numbers before and now), as the same minimum would drop the right one for one
question in five; there the answer's turn says which messages are about it (`search_ask.ABOUT`).
