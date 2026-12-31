# What a purchase mail says

Does the reader of `machine/admin` (flag `admin`) find the orders, invoices, receipts, refunds, parcels, subscriptions and
utilities in a mail, are the amounts and days right, and do the mails of one purchase come together and no others?

## The sets

- `cases.json`: 48 made-up mails in 13 languages, 8 of them nothing to keep (offers, a review request, a colleague's
  question, a bank list, a booking, an own sale). `want` is what a right reading holds, `row` which mails are one purchase.
- `cases-fresh.json`: 24 more in 14 languages, 5 of them nothing to keep, written before any result of the first set was seen, to
  try a change on mail it wasn't made for.

- `cases-third.json`: 24 more in 17 languages, 16 of which neither other set has; 2 are nothing to keep, 10 are near misses (the same shop, amount or
  days, but another purchase, invoice or meter). It was run once per model on the code of `79e17fb5`, before anything was changed for it. Its bar: 9 in 10 papers found, no wrong amount or day, no mixed rows, none paid without proof.

- `cases-fourth.json`: 95 in 35 languages, 71 papers and 24 that are none, 52 of them near misses. Written by someone who had seen neither the code
  nor the other sets, frozen, and run once per model on the code of `32fc2b4b`, with nothing in `machine/` changed after: **this is the number that
  counts**, against the same bar. An order that says it was paid is marked `paid` here, so it counts as proof of payment.

All were written before a model read them. `FROZEN` has their checksums, and `run.py` stops when one differs. The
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
| Terra, after the review | cases | 40/40 | 87/87 | 207/210 | 0 | 3 | 420 |
| the same | fresh | 19/19 | 39/39 | 96/97 | 0 | 0 | 407 |
| Luna, after the review | cases | 40/40 | 88/88 | 208/210 | 0 | 1 | 502 |
| the same | fresh | 19/19 | 39/39 | 95/97 | 0 | 0 | 523 |
| **Luna, once** | **third** | **10/22** | 26/26 | 54/124 | 0 | 0 | 472 |
| **Terra, once** | **third** | **10/22** | 28/28 | 56/125 | 0 | 0 | 422 |
| Luna, mail chosen in any language | third | 22/22 | 57/57 | 122/124 | 0 | 0 | 449 |
| Terra, the same | third | 22/22 | 59/59 | 125/125 | 0 | 0 | 383 |
| **Luna, once** | **fourth** | **70/71** | 164/164 | 393/418 | 0 | 0 | 573 |
| **Terra, once** | **fourth** | **70/71** | 167/167 | 396/418 | 0 | 0 | 468 |

What each step lost and let through on the fourth set (`machine/admin/sieve.py`):

| step | papers lost | of the 24 that are none, still in |
|---|---|---|
| plain rules, no model | 0 of 71 | 23 |
| the first question (Luna, about 150 tokens a mail, asked once for both runs) | 1 of 71 | 1 |
| the reader, either model | 0 of 70 | 0 |

- **The fourth set meets its bar.** Left out rather than wrong: 5 (Terra) or 6 (Luna) of 50 totals, 4 of them in Arabic, Persian, Thai and Georgian. Nine order
  mails that say they were paid are read as receipts.
- The question said yes to all 81 papers of the first three sets and no to the 15 others, but those sets were there when it was made.
- **The third set misses its bar with the first sieve**, which went by lists of words. All 12 lost mails were lost before a model saw them: it had none that fit
  for Estonian, Latvian, Lithuanian, Slovenian, Icelandic, Romanian and Bulgarian (11 mails), and too few for Finnish (1). Of the 10 mails the models
  were given, they found all 10. Seven of the ten near misses are among the lost, so those say nothing yet about mixing up purchases.
- The sieve here has no help from the review and the first pass, which name receipts in any language on a real Machine. How much
  that helps isn't measured.
- The two lines after it are the same mails with the sieve made for them: no proof any more.
- The four "after the review" lines are on mail the code was made with. They are scored again after one more fix ("3.420 kWh"), from the same replies.
- A sign that stands for several currencies ("$", "kr") kept as written is counted apart, neither right nor wrong.
- The improvement: an amount and its currency in one field, more words in the sieve (receipts, price changes), a carrier's
  notice on the phone, and three clearer lines in the prompt.
- The fresh set found what the first one didn't: three of its four replies called the mails "MAIL 18" instead of "18", and the
  reader dropped each such reply whole. The last lines score the same replies after that fix, without a new call: the fresh
  set is no longer untouched, so 19/19 is not a second independent result.
- "Paid without proof" is by its label only: a Swedish, a Korean and a Chinese order mail that name the amount paid.
- Open: a colleague's question about an invoice is kept as an invoice in most runs.
- Small sets: one mail is 2.5% of the first and 5% of the second. Made-up mails are shorter and cleaner than real ones.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/admin-papers/run.py --model gpt-6-luna
    python3 evals/admin-papers/run.py --price

Replies kept with `--out` can be scored again (`--again`) as long as the sieve and the prompt are the same: another
sieve puts other mails in a call.

## After the fourth set

Currencies written as a word (`machine/admin/currency_names.json`) were added after that run, for the totals it left empty, so the
fourth set says nothing new about them. Without a new call, all kept replies of the four sets (501 papers) were parsed before and
after: eight empty totals of the fourth set got their amount and currency, four on each model and all as wanted, the prices beside
three of the four came along, and no other field changed. A name that several currencies share ("ریال", "درهم" alone) stays empty.

## The first question by sender (2026-12-28)

Asking about each mail costs more than reading may cost in all on a large mailbox. `machine/admin/sieve.py` now asks about a sender: a few of
its subjects and how those mails start, each subject once whatever its numbers. `mailbox.py` measures that on a made-up mailbox of
59,744 messages over thirteen months: the purchase mails of the four frozen sets, sent once to fifty times with other numbers, among
the offers of those same sellers, 420 shops that only advertise, 500 newsletters, 90 tools, 1,500 customers with a signature, colleagues, and invoices that people
send as a PDF. Bar, set before: at most 3 in 100 purchases missed against asking about everything, and all of it within 3.5 million tokens.

| | asked about | tokens for the question | read | purchases missed |
|---|---|---|---|---|
| each mail (one call in four was asked, 11,940 mails; tokens for all) | 47,743 mails | about 3,620,000 | about 1,900 | 0 of 340 mails |
| **by sender** | **12,850 subjects** | **621,000** | **1,665** | **1 of 1,112** |
| by sender, worst case, no model | 13,983 subjects | about 750,000 | 1,848 | 17 of 1,430 |

- Reading 1,665 mails takes 0.9 million tokens for these short ones, 2.2 million at the 1,300 a mail that the app counts with. With the question that is 1.6 to 2.8 million, 7 to 12 days at
  250,000 a day.
- The four frozen sets asked this way (Luna, 152 papers and 39 that are none): no paper lost, and none of the others let through. The sets were there when the question was made, so that is no proof by itself.
- The worst case (`make DIR hard`, answered from what was written): every seller sends its offers from the address of its orders, all with an amount and a
  number, and no order has a number in its subject. What is missed there is an order among many offers of a seller with no other order.
- The mailbox is made up, and so is its mix. Its purchase mails were written before this question existed, its offers and newsletters for it. A real
  mailbox has senders nobody thought of here.

## Vouchers, inspections, certificates and terms (2026-12-28, the fifth set)

36 made-up mails in 12 languages: gift cards and store credit, inspections, certificates and permits, insurance and contracts that say "12 months, one month's
notice", energy bills with the contracted power, and 8 near misses (discount codes, a friend's certificate, a course on offer, tickets). Frozen
before the prompt knew any of it, then run once (Luna, $0.005):

| papers found | amounts and days right | all fields | near misses kept | rows mixed |
|---|---|---|---|---|
| **27/28** | 69/71 | 159/166 | 0 of 8 | 0 |

- The two wrong totals are how the set writes them ("5000", read as "5000.00").
- The one lost never reached a model: a car test certificate whose number stands in groups of four. The plain rules count such a number since, so the set says nothing more about that.
- A length of time counts when its number stands in the mail, or the words the model copied for it do ("twee maanden", "un mes"). What follows from it is worked out by plain code and says so.
- The four older sets, asked again with this prompt: 40/40, 19/19, 22/22 and 71/71 papers, amounts and days 100%, 100%, 100% and 99.4%, no rows mixed.

## The second look

`second.py` runs `machine/admin/second.py` on the mailbox of thirteen months (`mailbox.py`, 59,744 messages, 14,638 of them handled) with the
fifth set's 36 mails put in it as handled before vouchers, inspections, certificates and terms were known. Half of the rest got a later
day in its text, as offers and newsletters have; without that only 39 subjects are left to ask about.

| | |
| --- | --- |
| subjects asked about | 4,836 in 49 questions, 257,299 tokens |
| mail read after a yes | 115, 37,804 tokens |
| all together | 295,103 tokens (the most it may use: 500,000) |
| of the 28 that add something | 24 found |
| kept of mail that adds nothing | 0 |

One run, made-up mail. The four it missed: a store credit and a green card for a car, and two bills with only their power or terms new.

For it, the reader names a voucher, an inspection or a certificate in one field instead of two (`about`), which it had filled in wrongly in two of the
answers. All five sets were read again: 28/28, 39/40, 19/19, 22/22 and 69/71 papers; amounts 97.2, 100, 100, 100 and 100%; no two purchases mixed.

## One order, one row

`same.py` (its header has the commands) checks `machine/admin/same.py`: marketplaces, sellers, payment services and parcel companies write about one order, and
two like orders stay two. The bar: 95% of the orders on one row, no row that mixes two.

| set | orders and look-alike pairs | one row before | plain code | with the question | mixed |
| --- | --- | --- | --- | --- | --- |
| `cases-same.json`, written by hand, 8 languages | 44 and 26 | 38.6% | 86.4% | 100% | 0 |
| `cases-same-fresh.json`, written by hand, 11 languages | 22 and 12 | 40.9% | 90.9% | 95.5% | 0 |
| `cases-same-written.json`, worded by a model, 8 languages | 40 and 25 | 42.5% | 82.5% | 95.0% | 0 |
| `cases-same-last.json`, worded by a model, 8 languages | 40 and 25 | 40.0% | 70.0% | **95.0%** | 0 |

- **Only the last row is a first run on mail the code had never seen.** It was frozen and scored once, and nothing was changed after it.
- The three others are after changes made because of them. Their first runs: the second set 19 of 22 with one wrong join, the third 32 of 40 with none.
- 38 of 40 is exactly the bar, and small sets are uncertain: one order more or less is 2.5%. The two written sets share their kinds of cases, so the last one tests new shops, things, words and mostly new languages, not new situations.
- The two missed in the last set are faults of the set: the model that worded it named another thing in the marketplace's "delivered" notice than in the order (paint, then a hat). Staying apart is right there; the set is frozen, so the score stays as it is.
- Known weak spot, from the third set: a marketplace's "delivered" notice with neither a number nor the thing's name, when more than one order fits. It stays a row of its own, and the page asks "Same order?".
- The questions cost 5,800 to 20,800 tokens for a set. When the model isn't sure, the owner is asked: 1, 0, 11 and 6 pairs.

## Did it arrive? (2026-12-28)

`cases-came.json`: 28 orders in 12 languages, read on 2026-06-20. 12 came, 6 of them with no message that says so; 10 are really open (a delay, a
pickup point, damage, two parcels of one company of which one came); 6 never are a parcel. `came.py` scores it. The bar: nothing that is open
may leave On its way. This first set was written by the one who wrote the code and knew its rules, so it shows that they do what they are for, not how often real
mail is like this. Frozen before the first run, read once by Luna (15,013 tokens in, 9,519 out), nothing in `machine/` changed for it.

| code | came, and gone from On its way | open, and still there | never a parcel, and not there |
|---|---|---|---|
| before (`9bde917b`) | 4/12 | 10/10 | 4/6 |
| after | 12/12 | 10/10 | 5/6 |

The one left is a meal that comes that evening: it is there until the day is over. That a parcel probably came a week after its day (`ARRIVED_DAYS`)
is a choice, not a measurement: one that is later than a week without a word from anyone leaves the list too early.

### By someone who knew neither the rules nor the code

Two more sets, `cases-came-blind.json` (66 orders, 22 languages) and `cases-came-blind2.json` (67, 24 languages), each frozen and read once by Luna on code
committed before the set was opened. A parcel a week past its day now stands under Probably arrived, one press from On its way, instead of leaving. The bar:
no open parcel marked as arrived, none gone from sight.

| first run | really | on its way | probably arrived | marked as arrived | not shown |
|---|---|---|---|---|---|
| first set (`176f5352`) | open, 29 | 23 | 3 | **2** | **1** |
| | came, 26 | 1 | 13 | 12 | 0 |
| | never a parcel, 11 | 1 | 1 | 0 | 9 |
| second set (`d8a52e90`) | open, 29 | 24 | 4 | 0 | **1** |
| | came, 29 | 6 | 11 | 12 | 0 |
| | never a parcel, 9 | 0 | 0 | 0 | 9 |

- **The bar was missed both times**: by three, then, after changes made because of the first set, by one. The one in the second set was a parcel that never
  came, went back to the shop and was to be sent again: "returned" counted as done. It was fixed after that run, with a test, and no third set was written. So
  the code as it is now meets the bar only on sets it was changed for.
- The first set's three: a delivery without a number was given to a parcel sent days later; one mail that names two parcels was read as one; a span of days
  was not read as a day. The reader's question changed for the last two; the sets above it stayed at 40/40 and 71/71 papers.
- The changed question has a price in `cases-came.json`, read again with it: still 12/12 came and 10/10 open, but 3 of the 6 that never are a parcel now
  stand under On its way (the meal, a service visit, groceries for the next day), where it was 1. Not fixed.
- The four open ones under Probably arrived in the second set can't be told from their mails, says the one who wrote them.

## Does it belong on the list, and what is it called? (2026-12-29)

`cases-sorted.json`: 55 mails about 36 things in 16 languages, read on 2026-06-20. Plans billed by an app store or a payment service, one product under
several legal names, two plans of one product, one that stopped, loose invoices and top-ups, three mails that aren't what they say, seven vouchers of which
three are to spend, and purchases with and without a named thing. `sorted.py` scores it. Written by who wrote the rules, so it shows that they do what they
are for, not how often real mail is like this. Frozen before the first run; the papers read once by Luna, the lines asked about once
(1,714 tokens in, 3,164 out for 22 lines).

| code | things that are right | subscriptions there, once | with the name people use | mail that isn't what it says, left out |
|---|---|---|---|---|
| before (`2bfabb4f`) | 22/36 | 12/13 | 2/13 | 2/3 |
| after, first run | 32/36 | 12/13 | 10/13 | 3/3 |
| after one fix | 33/36 | 12/13 | 10/13 | 3/3 |

- The fix after the first run: a purchase without a named thing got the shop's name as if it were one.
- Still wrong: a weekly box paid three times that the reader calls three purchases; two lines called by their company alone, where the set asks for the
  shorter name or the kind of insurance.
- Seen while reading the question, before its answer came: a fake in a real company's name would have taken that company's own mail along. Only what the
  doubtful sender sent goes now.
- A thing named in the mail and missed by the reader: 2 of 173 purchase papers over this set and the three of "Did it arrive?"; 8 more have no name because
  the mail has none.

## What kind of cost a line is

`kinds.py`: 28 made-up lines in nine languages, asked the question of `machine/admin/names.py`: five payouts and commissions, three bills of a payment service for
the payments it handled, five things the law asks, two products that write under two companies' names, and 14 ordinary subscriptions and insurances, some of the same companies.
Written by who wrote the question. gpt-6-luna, 2026-12-29, three runs: every kind right each time, both pairs seen as one (the script counts one of them wrong in two
runs, where the answer points from the brand to the company instead of back), about 2,500 tokens in and 2,000 to 2,700 out for the 28 lines.

**Yearly lines (2026-12-30).** 20 more in seven languages, all invoices a year apart: nine dues that have to be paid (three health funds whose bill calls it a
membership, taxes, social security) beside eleven yearly plans, extra insurances and memberships one can end. Written by who wrote the question; three runs before and after its wording said that such a
contribution counts too:

| gpt-6-luna | health funds seen as law | other dues | yearly plans called law | the 28 lines above |
| --- | --- | --- | --- | --- |
| before | 0 of 9 | 17 of 18 | 0 of 33 | 27, 27, 27 |
| after | 8 of 9 | 17 of 18 | 0 of 33 | 27, 26, 28 |

The three misses came in single runs. Of the 28, the misses are the pairs of two companies' names again, as before.

## Amounts without a currency, and of nothing

Twelve made-up receipts and invoices, in six languages, whose total has no currency (seven with an address, a VAT number or a bank account that says the country, two with
nothing), is 0.00, or has "0.00 left to pay" under it. Written by who wrote the change, three runs of gpt-6-luna on 2026-12-30: right for 2 of 12 before it and 11 of 12
after, each time. The miss is a total without decimals and without a currency, which stays without an amount. The first set (`cases.json`), one run each: 40 of 40 papers
before and after, amounts and days 86 of 86 and 88 of 88, 535 and 572 tokens a mail.

## Bills with several amounts

`cases-two-amounts.json`: 13 made-up bills in seven languages with two amounts: a yearly bill beside the advance it sets, what the advances left to pay beside the new advance, a total and
the part already paid, an older bill still open, the old and the new monthly amount, an amount beside what was used, and two where nothing says which is which. Written by who wrote
the change, which was also mended after seeing its answers, so no proof on mail of others.

A yearly bill that says only what is left to pay got no amount: the wording asks for what the whole year cost, never for the rest. And the checks refused an amount in a row with a
second one when the currency stood elsewhere, which they now take for a utility only. The first new wording explained several amounts at the total. It got all 13 right (Claude Haiku), and made the fourth set worse: a wrong
amount in each of two runs. So the total's wording is as it was, and what is left is a field of its own, for a utility only. gpt-6-luna, 2026-12-31, through the ChatGPT plan:

| set | before, two runs: amounts and days right, all fields | first wording, two runs | as it is now, one run |
| --- | --- | --- | --- |
| cases | 84/84, 202/210 and 87/87, 206/210 | 88/88, 208/210 and 87/87, 205/210 | 88/88, 206/210 |
| fresh | 37/37, 94/97, twice | 37/37, 94/97 and 36/36, 93/97 | 37/37, 94/97 |
| third | 58/58, 123/125, twice | 58/58, 124/125 and 58/58, 122/125 | 58/58, 124/125 |
| fourth | 165/165, 378/419 and 162/162, 374/420 | **164/165**, 375/420 and **168/169**, 379/420 | 168/168, 384/420 |
| two amounts | not run on this model | not run on this model | 28/28, 43/43 |

One yearly renewal in the third set has its price as the total before, and since as a new price that the checks then leave out. The four sets were looked at for this, so they are no longer untouched.

## Someone who isn't one person with one mailbox (2026-12-31)

`others.py` has three made-up mailboxes in Dutch and English, with GPT-6 Luna's answers, one run each. They were made by who made the change, so they show faults, not how often those happen.

| Mailbox | Messages (of others) | Lines of others, before and after | The owner's own found, before and after |
| --- | --- | --- | --- |
| A web shop: its customers' orders, payments, parcels and returns | 66 (55) | 0, 0 | 6, 6 of 6 |
| An accountant: six clients' invoices, forwarded and straight from suppliers | 45 (36) | 0, 0 | 4, 4 of 5 |
| A company billed under a legal name nothing knows, a partner, a colleague | 10 (0) | 0, 0 | 4, 8 of 8 |

- The one the accountant misses: his own energy bill, from the same sender and with the same subject as his clients' bills. The first question asks once per sender and subject.
- Nothing of a client came as far as `machine/admin/whose.py` here, because the first question says no to it. `tests/test_admin_whose.py` has that part.
- The new words of both questions on the five frozen sets (Luna, one run): 165 of 165 papers found, no wrong amount, currency or day; fields as wanted 206 of 210, 97 of 97, 125 of 125, 399 of 418 and 41 of 43. In the first set two were called paid without proof (one with the words before) and one line mixes two purchases (also before).
- The reads alone on Claude Haiku 5.5, without thinking, on four of the sets: 143 of 143 found, one wrong among 332 amounts, currencies and days (the fourth set), one called paid without proof.
- Through OpenRouter, the reads of two sets (32 papers): GPT-6 Luna and Claude Haiku 5.5 each found all 32, with no wrong amount, currency or day.
