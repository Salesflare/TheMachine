# Automatic replies

Does the app (`machine/people/departures.py`) tell someone who left their organization from someone who is only away? Made-up replies: `replies.json`
(44 in 11 languages, written with the prompt) and `replies-fresh.json` (120 in 15 languages, 50 who left and 70 who didn't, most of those near misses:
leaves without a return date, another role, a new address, a colleague who left, the last working day before a holiday). The second was written by
someone who had seen neither the code nor the prompt, and run once. **It is the number that counts.**

Bar, set before the first run: 97% of what is called "left" is right, and 90% of those who left are found.

| Set (December 28, 2026, gpt-6-luna) | Called left, right | Found | Last day right | Who to write to, right |
|---|---|---|---|---|
| `replies.json` | 21 of 21 | 21 of 21 | 20 of 21 | 20 of 20 |
| `replies-fresh.json` | 50 of 50 | 50 of 50 | 49 of 50 | 43 of 44 (one with the person's title before the name) |

Measured before the prompt also asked what the sentence says they leave (`leaves`: the organization, or a part of the work there). Run it again before the numbers are used.

The two wrong days: "no longer here since April 1" was read as a last day of April 1, and "ran out at the end of March" as March 31. About 240 tokens a reply. Real replies are messier than made-up
ones, so 50 of 50 doesn't say that it never goes wrong: a rate under 94% is unlikely.

    python3 evals/automatic-replies/run.py --model gpt-6-luna --cases evals/automatic-replies/replies-fresh.json
