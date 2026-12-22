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
