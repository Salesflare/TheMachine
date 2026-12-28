# Booking mail in Russian, Japanese, Korean and Chinese

Which mails does a trip's reading get? Plain code picks them by word lists (`bookings.looks_booked`); with `trip_line` on, the small
model of the first pass, which reads every automated mail anyway, names them too (`first_pass.KEYS['booked']`).

The set: 100 made-up mails, 20 each in Russian, Japanese, Korean, Simplified and Traditional Chinese, 15 of them a booking and 5
close to one, by a writer who had seen neither the lists nor the prompt. Frozen before any model run. The first pass gets them in its own batches of 40, mixed
with the 132 mails from schools of `evals/school-days`, of which only a ticket to something would be a booking.

The bar, set before the first run: at least 90% of the bookings named, in no language under 80%; at most 5% of the other mails
named; and what the first pass sets aside changes no more than between two runs of the same prompt.

## Results (2026-12-28), GPT-6 Luna, low effort, one run

| | By words | Named by the first pass |
|---|---|---|
| Russian | 3 of 15 | 15 of 15 |
| Japanese | 8 of 15 | 15 of 15 |
| Korean | 8 of 15 | 15 of 15 |
| Simplified Chinese | 9 of 15 | 15 of 15 |
| Traditional Chinese | 3 of 15 | 15 of 15 |
| Other mails named | 0 of 25 (the school mails not counted) | 0 of 157 |

What it set aside: 19 and 18 mails in two runs of the old prompt, 3 different; 17 with the new one, 4 and 3 different from those. So
one mail over the bar against the first run and level with the second. No booking was set aside. About 85 tokens more in for a call of 40 mails.

Not measured: the seven other languages, real mail, and whether the reading of the bookings gets each of these mails right. The first
pass sees automated mail only: a small guesthouse that answers from its own address still depends on the words.
