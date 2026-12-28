# The same ask, on another channel

A mail made a to-do; then the same person writes about it on WhatsApp. The review had the open to-do in its list and
still made a second one. In 96 recorded saves of this kind the title was in front of the model every time, and the app
asked "is it the same matter?" once: it only asks about people it knows to be the same.

`cases.json` holds made-up pairs: 55 where the message is about the open to-do, and 130 where the same person asks for
something else about the same trip, order, house or occasion. The 130 open to-dos were written by a larger model.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/same-ask/run.py [--rounds 3]

The bar: at least half of the doubles caught, no wrong merge in 100. A wrong merge hides something the owner has to do.

## Results (GPT-6 Luna, 2026-12-28)

| | Doubles caught | Different asks merged |
|---|---|---|
| The app's question alone, asked for every shared name (89 and 130 recorded reviews) | 89 of 89 | **41 of 130** |
| The short check first, no reasoning (kept) | 47 of 55 | 0 of 130 |
| The short check first, low reasoning | 45 of 55 | 0 of 130 |

- So the check comes first (`machine/app/same_ask.py`): only at "same" does the app put its question to the review. That
  goes for people the Graph knows without a flag; the name match is behind `same_ask`.
- The doubles it leaves are nearly all messages that also ask for something more.
- The 89 merged to-dos kept every number and date of the new message.
- A call reads about 415 tokens and writes about 40.
- Not measured: how often one name is two people on a real Machine. The check reads the message, so a shared name alone
  merges nothing.
