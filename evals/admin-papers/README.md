# What a purchase mail says

Does the reader of `machine/admin` (flag `admin`) find the orders, invoices, receipts, refunds, parcels, subscriptions and
utilities in a mail, are the amounts and days right, and do the mails of one purchase come together and no others?

## The sets

- `cases.json`: 48 made-up mails in 13 languages, 8 of them nothing to keep (offers, a review request, a colleague's
  question, a bank list, a booking, an own sale). `want` is what a right reading holds, `row` which mails are one purchase.
- `cases-fresh.json`: 24 more in 14 languages, 5 of them nothing to keep, written before any result of the first set was seen, to
  try a change on mail it wasn't made for.

Both were written before a model read them. `FROZEN` has their checksums, and `run.py` stops when one differs. The
checksums of `cases.json` were written down while its first run was going; the file is from before that run's prompts.

## The bar, set before the first run

90% of the papers found; 97% of the amounts, currencies and days that are given are right; at most 1% of the rows mix two
purchases; none is called paid without proof.

## Results (2026-12-27)

| run | set | found | given amounts and days right | all fields | mixed rows | paid without proof | tokens a mail |
|---|---|---|---|---|---|---|---|
| GPT-6 Luna, first version | cases | 35/40 | 68/69 | 177/217 | 0 | 1 | 446 |
| the same again | cases | 36/40 | 81/81 | 192/217 | 0 | 1 | 494 |
| Luna, after one improvement | cases | 40/40 | 91/91 | 211/217 | 0 | 1 | 480 |
| the same | fresh | **5/19** | 13/13 | 26/98 | 0 | 0 | 496 |
| those same replies, form fixed | fresh | 19/19 | 40/40 | 96/98 | 0 | 0 | 496 |
| those same replies, form fixed | cases | 40/40 | 94/94 | 214/217 | 0 | 1 | 480 |
| GPT-6.1 Terra, final version | cases | 38/40 | 85/85 | 199/217 | 0 | 1 | 409 |

- The improvement: an amount and its currency in one field, more words in the sieve (receipts, price changes), a carrier's
  notice on the phone, and three clearer lines in the prompt.
- The fresh set found what the first one didn't: three of its four replies called the mails "MAIL 18" instead of "18", and the
  reader dropped each such reply whole. The last lines score the same replies after that fix, without a new call: the fresh
  set is no longer untouched, so 19/19 is not a second independent result.
- "Paid without proof" is one mail by its label only: an order confirmation that says it was paid by card.
- Open: Terra leaves the currency out when a mail writes only "$" or "kr", and an amount without a currency isn't kept (4
  of the 28 totals). A colleague's question about an invoice is kept as an invoice in three of the four scored runs.
- Small sets: one mail is 2.5% of the first and 5% of the second. Made-up mails are shorter and cleaner than real ones.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/admin-papers/run.py --model gpt-6-luna
    python3 evals/admin-papers/run.py --price

Replies kept with `--out` can be scored again (`--again`) as long as the sieve and the prompt are the same: another
sieve puts other mails in a call.
