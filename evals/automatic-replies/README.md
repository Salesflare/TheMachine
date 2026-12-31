# Automatic replies

Does the app (`machine/people/departures.py`) tell someone who left their organization from someone who is only away? Made-up replies in four sets:

- `replies.json`: 44 in 12 languages, written with the first prompt.
- `replies-fresh.json`: 120 in 15 languages, most of those who didn't leave near misses. By someone who had seen neither the code nor the prompt.
- `replies-messy.json`: 60 as mailboxes really send them, mostly plain holidays, with signatures, legal footers, quoted mail and system notices.
- `replies-edge.json`: 26 about a contract, post or assignment that ended, written after the prompt's last change to see whether it goes too far.

Bar, set before the first run: 97% of what is called "left" is right, and 90% of those who left are found.

December 31, 2026, gpt-6-luna, three runs of each set added up:

| Set | Called left, right | Found | Wrongly called left | Last day right | Who to write to, right |
|---|---|---|---|---|---|
| `replies.json` | 62 of 62 | 62 of 63 | 0 of 69 | 59 of 62 | 59 of 59 |
| `replies-fresh.json` | 143 of 143 | 143 of 150 | 0 of 210 | 143 of 143 | 124 of 127 |
| `replies-messy.json` | 57 of 57 | 57 of 60 | 0 of 120 | 51 of 57 | 51 of 51 |
| `replies-edge.json` | 27 of 27 | 27 of 27 | 0 of 51 | 24 of 27 | 24 of 24 |

- **Why the prompt changed that day:** with the question what the sentence says they leave (`leaves`), "I retired" and "my contract ended" counted as unclear, so
  only 44 of 50 and 17 of 20 were found. They count now. `replies-fresh.json` and `replies-messy.json` were read before that change, so only `replies-edge.json` is unseen.
- **Wrong days** are one day off: "no longer here since April 1" read as a last day of April 1.
- **Away or something else** (the two newest sets) is mixed up more often, 141 of 171 right. It matters little: neither shows anything, but only "away" takes an earlier "left" back.
- About 250 tokens a reply. The replies are made up: 0 of 150 different ones says that a rate above 2% is unlikely, not that it never happens.

    python3 evals/automatic-replies/run.py --model gpt-6-luna --cases evals/automatic-replies/replies-fresh.json
