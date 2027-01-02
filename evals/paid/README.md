# What did they pay?

Forty questions about a made-up Admin (`admin.json`: 30 suppliers, 14 months, three currencies), in five languages, half typed and half as speech is
written down, eleven of them misheard. They were written by someone who saw only `admin.json`. Code checks the amount and the companies; every
answer was also read by hand. Half of the questions run with `answer_parts` on, half with it off.

    python3 evals/paid/run.py --fixed    # the sums, without a model

## January 2, 2027, gpt-6.1-terra, effort low

| | `answer_parts` on | off | together |
|---|---|---|---|
| First time, right when read by hand | 19 of 20 | 16 of 20 | 35 of 40 |
| Seconds, median | 5.2 | 5.4 | |
| Under 6 seconds | 15 | 13 | 28 |
| Slowest | 10.4 s | 12.8 s | |

The check of that day said 32 of 40: it wanted the total where "which cost the most" was asked (7, 23, 27), and didn't read the amounts in a chart (35).
It passed one that wasn't right: 8 left out a company.

Wrong the first time, and what was changed in `add_up_payments`:

- 4 and 28: companies that were only possible came without their amounts.
- 8: a long answer lost its last companies on the way to the model.
- 18: "this year", asked on January 2, gave nothing, and messages were searched for the misheard word.
- 38: a misheard word was looked up as a name. The first eight questions ran before this was changed, the other 32 after.

After that 30 of the 40 were asked again, these five among them: 30 right. These questions were known by then, so that says nothing got worse, not how well
new ones go. The other ten weren't asked again. All runs together cost $1.91.
