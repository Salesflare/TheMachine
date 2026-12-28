# What people ask Pages for

A made-up company and household (`world.py`) and requests in eight languages, each with its right answer. `run.py` makes each page through the
app's own way and a bigger model (gpt-6.1-terra) judges it; code checks its shape. `relay.py` holds the key and stops at a sum of money.
`plans.py` runs only the plan of a page.

| File | What | Written |
|---|---|---|
| `requests.json` | 40 | with the first version, tuned on |
| `requests-fresh*.json` | 20 each | fresh, then tuned on |
| `requests-final.json`, `requests-final-2.json` | 60 each | before one run each, then used to plan the next version |
| `requests-blind-3.json` | 60 | by a writer who saw only the made-up world and one line on what Pages is |

## The planner (99 plans of requests the small model had mostly failed)

| | gpt-6-luna | luna, medium thinking | terra, low thinking |
|---|---|---|---|
| Right plans | 51 | 58 | 72 |
| Would show something false | 2 | 5 | 3 |
| Median seconds | 4.6 | 6.8 | 2.6 |

## Version 32 on the third set, code frozen at `9d0c85fd8`, each request twice

| | Round 1 | Round 2 | Needed |
|---|---|---|---|
| Good, by the judge | 20 of 60 | 21 of 60 | 85% |
| Median seconds | 4.5 | 5.2 | |
| Pages over 10 s | 19 | 16 | |

34% in all, so version 32 was not taken. By hand, 28 of the 120 pages show something wrong: 5 a wrong number, 13 leave rows out or show the wrong ones without saying so, 10 say
that nothing is there when it is. On 9 pages the right answer can be argued with; with all of those counted as good it is 42%.

Terra planned better on requests that were known, and that did not carry over: these requests mostly ask for more than one thing, and a page that picks one ready table answers one of them.

## Looked up in steps (`run.py --look`, an experiment, off)

The main model looks things up with tools that only read, code does the sums and checks each value against its source (`machine/knowledge/page_look.py`).
`requests-look.json`: 20 requests of the second and third set, chosen by a fixed rule before the code was written: 10 that version 32 failed, 10 it did well. One run each, code
frozen at `43b43c387`. The failures of the third set were known when it was built, so this is no blind score.

| | Version 32 | In steps | Needed |
|---|---|---|---|
| Good, by the judge | 9 of 20 | 13 of 20 | 16 |
| Good, by hand (after the judge's marks were seen) | 12 of 20 | 16 of 20 | |
| Numbers marked wrong or incomplete by the judge | 6 | 2 | 0 |
| Median seconds, slowest | 7.8, 14.2 | 7.9, 14.4 | under 40 |
| Median tokens | 7,652 | 15,517 | |
| Dollars a page, dearest | 0.007, 0.013 | 0.016, 0.031 | under 0.10 |

A ready table was handed in without looking 5 times and was the wrong one twice (645, 657). Not enough to go on with, by the rule set beforehand.

### The second 20, chosen before the faults were fixed

`requests-look-2.json`. The rule: leave out the first 20 and the five whose right answer can be argued with (608, 610, 612, 646, 654). Of the twenty left in the third set that
version 32 failed both times, in order, every other one: 604, 611, 621, 624, 631, 640, 643, 648, 653, 659. Of those it did well both times, every other one, the first five: 603, 618, 623, 632, 636. Of
the second set's that version 32 did well, the same: 403, 425, 436, 448, 456. Each runs twice, both ways; one is good only when the judge finds it good both times.
Needed: 16 of 20, no wrong number, median under 40 seconds, under $0.10 a page.

Code frozen at `a61595fc1`, after the faults were fixed. The present way ran on the same code, so it has the calendar and date fixes too. Good only when both runs are. The marks by
hand were made before the judge's were seen, on shuffled pages without labels.

| | Present way | In steps | Needed |
|---|---|---|---|
| Good both times, by the judge (each run) | 9 of 20 (10, 9) | 11 of 20 (13, 13) | 16 |
| Good both times, by hand (each run) | 11 of 20 (12, 11) | 14 of 20 (15, 14) | |
| Pages with a number marked wrong or incomplete, of 40 | 4 | 4 | 0 |
| Median seconds, slowest | 6.2, 19.7 | 7.3, 14.3 | under 40 |
| Median tokens | 8,984 | 15,334 | |
| Dollars a page, dearest | 0.008, 0.015 | 0.017, 0.044 | under 0.10 |

Not enough, so there was no fourth blind set. Five requests failed both times. Three were a ready table handed in without looking (425, 624, 640): the shortcut was taken for 5 requests and
wrong for 3. 448 has a typing mistake and nothing was found; 611 shows the last five weeks and doesn't say that there are more.

The value check turned down none of the 514 values looked up in this round and the tries before it. Put wrong on purpose, 87 of 90 were caught; the other three are another date in the same message.

## Written as queries (`run_queries.py`, an experiment, off)

The model writes read-only SELECTs over a few documented views in memory (`machine/knowledge/page_query.py`), and hands in a page that names results; code fills in the values.

### Which requests, chosen before the code was written (2026-12-28)

`requests-queries.json`. The rule: of the third set, leave out the 30 in `requests-look.json` and `requests-look-2.json` and the five whose right answer can be argued with (608, 610, 612, 646, 654);
25 are left. Of those that version 32 failed at least once, the first 15 by number; of those it did well both times, the first 5. That is harder than the set they come from (75% failed before, 66% there).
The 40 of the two look sets, and what is left of the third set, are for trying things out; these 20 are not run before the code is frozen. Their right answers were read for the paper test, so this is no blind score.
Needed: 16 of 20 good in both runs by the judge, no wrong number, median under 25 seconds, under $0.10 a page.

### Paper test

Of 110 requests that failed at least once in the last rounds, 81 can be answered from the views alone, 24 need what messages say (`find`, then `write_down`), 5 can't be known. 24 were written out as SQL by hand (`sql.py`).
657 (whom they were in touch with on LinkedIn in December): by its plain meaning the nine who only sent birthday wishes there on 3 December belong in it, so 20 people. Its right answer has 11 and allows the nine apart; it stays as it was, and the judge's mark is given as it is.

### The 20 requests, twice (gpt-6.1-terra at low effort, code of f8326446f)

| | needed | got |
|---|---|---|
| good in both runs | 16 | 13 (14 in each run) |
| wrong numbers | none | 2 requests, in both runs (641, 649) |
| median time | under 25 s | 22 s (slowest 48 s; 16 of 40 over 25 s) |
| cost of a page | under $0.10 | $0.031 on average, $0.081 at most |

Not passed, so no blind set was run. What went wrong:
- 641, both runs: “my resellers: company, country, last contact” gave the last contact with the company, not with the person tagged reseller. The check of the page against the request let it pass.
- 649, both runs: “my companies by country” had the 12 companies, right, and 26 or 28 more without a country, most of them only the sender of one mail or a line in a LinkedIn profile.
- 638, both runs, and 615 once: “not found” named things nobody asked for. 639 once: it named a second person of that name.
- 644, both runs: didn't say that the birthdays of six others aren't known. The six it had are right.
- 614, both runs: didn't say what earlier talks were about, and the judge calls the mails it shows made up; they are in the made-up world.

### After the one improvement round (code of d9eb1570d)

Changed: companies they deal with are marked (`organization.known`), a value next to a person is that person's own, the check at the end gets each column's words next to its query, and "not found" has only what was asked for, plus one line for what may miss.
These 20 were known by then, and the changes were made after reading their failures, so this is less than a blind score.

| | needed | got |
|---|---|---|
| good in both runs | 16 | 15 (15 and 18) |
| wrong numbers | none | 1 page of 40 marked by the judge (630, once) |
| median time | under 25 s | 21 s (slowest 58 s; 14 of 40 over 25 s) |
| cost of a page | under $0.10 | $0.033 on average, $0.083 at most |

Not passed, so no blind set was written or run. 641, 649, 639 and 644 were good both times. Still wrong:
- 614, both runs: says that earlier talks aren't known, not that the agenda and the details of the proposal aren't.
- 630, both runs: says that nobody knows whether the runs were done, not that progress can't be judged. The number marked wrong is "5 coming runs": the calendar has 5, but it ends on 26 December and the page doesn't say so.
- 615 once: said that not every quote tells whether appliances are included. The judge wanted that left out here; in 602 it wants it.
- 625 once: the line "for some contacts the country of the firm isn't known" was marked wrong; in the other run a line that says the same was good.
- 638 once: gave only the goal, not the one studio that was won. A real miss.

After these runs two guards were added to `page_query.py` (nothing can be written while a query runs; a query begins with SELECT or WITH). They were checked with `sql.py`, not with the model.
What keeps SQL written by the model safe: `docs/development.md`, "SQL written by the model".

### The blind set, rules fixed before it was written

`requests-blind-4.json`: 60 requests with their right answers, by a writer who sees only the made-up world and one line on what Pages is: a normal mix as people ask, not a hard selection. The code is frozen at 7fb0737c5. Each runs twice.
The judge follows the rule for "not found" (`BY_RULE` in `run_queries.py`, `--by-rule`): what was asked for by name or kind and isn't there, and one line on what may be incomplete; more or less than that is a fault only when it is untrue.
Needed: 51 of 60 (85%) good in both runs, and no wrong number that a reader would act on. A true number without its limits is a fault, not a wrong number. No more tuning after it.

### The blind set, twice (code of 7fb0737c5, unchanged)

| | needed | got |
|---|---|---|
| good in both runs | 51 of 60 | 49 (82%; 54 and 52 in each run) |
| wrong number a reader would act on | none | none by the judge; by hand one page of 120 (726, once) |
| median time | | 11 s (slowest 44 s; 11 of 120 over 25 s) |
| cost of a page | | $0.022 on average, $0.066 at most |

Not passed, two short. The writer's copy of `world.py` had `truth()` in it, which it read before writing: its subjects overlap with the earlier sets. It saw no earlier requests, results or code. Take `truth()` out next time.
All 120 pages were read next to their right answers after the judge's marks were known.
- 726 once: the German mail of one subscription wasn't found, so the total was €35.99 a month and not €74.99. The page says "from 2 messages, others may be missing", so the judge didn't call it a wrong number. Somebody would still act on it.
- 739 once: "customer mails I haven't answered" had six mails and left out the two complaints and four more, without a word on it. The most harmful one.
- 747 both runs: the wishes per channel were right, without the total they asked for. 749 once: four meetings, right, without saying that the calendar starts on 19 October. 754 once: that being on schedule isn't known, without the runs per week that the other run had.
- The judge can be argued with on 705 (both runs: Robin isn't in the list of who comes), 711 (both: "last contact" doesn't say it was their mail), 717, 733, 752 and 759 (once each: nearly the same page was good in the other run). These count as failed.

### Where messages were lost, and search by meaning (2026-12-28, no model needed)

`need.py` has, by hand, which messages each known request needs; `recall.py` asks every stored search again. In 89 stored runs with a search, 83 had all of them.

| Request | Asked | Lost where |
|---|---|---|
| 617 and 726 (once each), 660 (twice): subscriptions, fixed costs | words in English, Dutch, French; "Abo" | words and language: the German "Mitgliedschaft" mail (415) has none of them. Not the limit, not the days |
| 739 (once): unanswered customer mails | everything from Gmail in the two weeks, 31 messages, all there | after the search: the query kept only `organization.known=1`, and small customers aren't |
| 636 | | nothing lost: the message was found and shown without being written down |

All needed messages back, before and after search by meaning (`meaning.py` serves the release's own small model to the evals): stored searches 90 and 101 of 101; one search with only the typed sentence 18 and 72 of 89.

### The second blind set, a new world and a new writer (code of 7bc8aa39f), run once

`requests-blind-5.json` with `world-5/world.py`: 60 requests over new subjects, by a writer who saw no requests, results, code or right answers of before. **40 of 60 good; 51 were needed in both runs, so the second run was not done.** Median 16 s, $0.057 a page. On the sets known by then nearly the same code had 46 of 53 and 36 of 40.
The set is harder than the one before (more mails that look alike, more languages, stages after "Signed", the same person twice). What went wrong:
- 825, 826: a wrong number. "Open" was read as "not in the last stage", and here Lost comes after Signed: two signed deals counted as open, €108,900 and not €83,700. Real boards look like this.
- 814, 823, 857: messages missed. A search by meaning doesn't see that something is an invitation or a complaint, and 300 messages with the same few words filled its places. "This autumn" was read as until 30 November.
- 838, 849, 811: one person is there twice, by mail and by WhatsApp, and only one of the two was read.
- 834, 831, 858, 846: the period, where the data begins, or how it went over time wasn't said.
- 845 was right: `run.py` gave the judge only the last eight values of a chart. 805, 841, 850 and 851 can be argued with. Counted as failed.

### After it: every message read (known requests, so no proof)

A search now lets the small model read the messages of the period (the newest 1,200, and the closest of each month when there are more), 80 at a time side by side, and gives back those that fit. With only the typed sentence as the search it brought all needed messages for 26 of 26 known requests; with only 60 allowed to be read whole, 25 of 26. That costs $0.0003 a search and takes 2 to 5 s.
Stages that mean "over" are read by name, a person who is there twice is taken as one, and a period is named with its days.
Of the 20 failed requests 13 were good in their last run, and of 20 good ones that were run again 19 stayed good; the other 20 weren't run again. One number is still wrong: 838 gives 22 November as the last contact of the person who is there twice, and it was the 30th. Median 17 s, $0.04 a page.

### A third world, twice 20 requests before a new blind set (2026-12-28)

Rule set before: only at 18 of 20 good on requests seen for the first time does the new blind set run. Judge and maker as before; the judge now gets every value of every chart.

| | requests | good, first time seen | median, slowest | first part on screen |
|---|---|---|---|---|
| `requests-dev-6.json` | 20, new world and writer | 15 | about 22 s, four pages at once | 2.6 to 10 s |
| `requests-dev-6b.json`, after fixes (code of 8796d66ef) | 20, same world, new writer | **11** | 16 s, 38 s (4 over 25 s) | 2 to 11 s, half within 4.4 s |

**Not passed, and the blind set was not run.** $0.037 a page with the judge. The second 20 were asked of the world the fixes were made in, so 11 is, if anything, flattering.
What went wrong in the second 20:
- Left out though it is there (927, 932, 936, 938): the shared document and a birthday before a meeting, which promises are late, the to-do that is the boat's next step, that no distances are kept.
- A word taken over without its day or its limit (921, 926, 929): "this week" from an older message, "at most" and "about" lost from a budget, a house shown as free without saying as of when.
- 931 was good for the judge and failed only on the shape check in code (parts of a cell joined). 935 can be argued with: "before 20 December" shown as due on the 20th. Both counted as failed.

After fixes for these causes, the nine failed ones once more (known by then, so no proof): 4 good (926, 929, 932, 935). Still bad: 921 (the same "this week"), 927 (the document again), 936 (the to-do again), 931 (shape), and 938 with a **wrong number**: 0 swims in the week of 19 October where there were 2, as it counted from the day the goal was set.

Read together: each round fixes what it saw and the next fresh set finds other things left out. Counting and adding up by the database holds; choosing what belongs on the page doesn't get to 85% this way.

### A fourth world with GPT-6.2 Sol, and the end of this (2026-12-28)

`requests-dev-8.json` with `world-8/world.py`: 20 requests over new subjects, by a writer who saw nothing of before. Code of 626378ff8, written before the requests and not changed between the runs. Sol goes over a ChatGPT plan, the small model and the judge over the API. Rule set before: 18 of 20 and no wrong number, then the blind set of 60 once; if neither Sol setup gets there, stop.

New in that code: a week or month that is counted only in part says from or until when (938, with tests/test_page_query.py); a second look at the page by the same model, with two questions (what was asked, is in the data and isn't here; which date, limit or "about" was dropped) and one repair; after a page came back only what changes is handed in.

| | good | wrong number by the judge | median, 18th of 20, slowest | under 30 s | first part, median |
|---|---|---|---|---|---|
| Sol low, with the second look | 12 | 0 | 54, 69, 85 s | 5 | 9 s |
| Sol low, without | 16 | 1 | 46, 73, 94 s | 6 | 8 s |
| Sol medium, with the second look | 15 | 1 | 68, 115, 121 s | 3 | 10 s |
| Sol medium, without | **17** | 0 | 62, 100, 136 s | 4 | 11 s |
| Terra medium, with the second look | 12 | 1 | 31, 47, 62 s | 10 | 5 s |

**Not passed; the blind set of 60 (world 7) was never opened.** Each setup ran once, two to four pages at once, so a difference of one or two pages says little.
- The second look made pages worse, by 4 and by 2 of 20: it brings in things nobody asked for (promises next to to-dos, guests of another meeting), and each repair is another chance for a fault. It is off now (`twice`).
- By hand, Sol medium without it is 17 as well, but not the same 17. 1105 was marked good with two of the four unanswered enquiries (in Sol low and medium with the second look too), and 1111 has a promise the wrong way round (Robin asked Sam to take Mira, the page says Robin promised it). 1108 and 1109 only failed on the word "recorded" in a column head, which run.py takes for jargon.
- 1117 failed in four of the five setups. In three of them, and in both setups of Sol medium, that was the new line on months counted in part: it said that January's sales, which stand in a monthly report, count only from the first day there are messages. Fixed after the runs, with a test. That would have made 18 at most, on requests that are known now, so it proves nothing.
- Wrong numbers that the judge didn't call so: an average of 2.6 to-dos a week that is 3 (1112, all three setups with the second look). 1114: €4,750 "net after the grant", where €4,000 is what was paid less the grant.
- Speed: Sol writes some 40 tokens a second and a page takes 1,500 to 4,000 of them. The aim, a whole page within 30 s for 9 of 10 and a first part within 5 s, is out of reach this way: 4 of 20, and 2 of 20.

What held in all rounds: the counting, adding up and periods by the database, the values by reference, the safety of the queries. What never got to 85% on unseen requests: which rows belong on the page, what a message means for whom, and what is said to be missing.

## The comparison with today's Pages (rules written before the set was opened)

`requests-blind-7.json`: 60 requests nobody who worked on this has read, over a world of their own (`world-7/world.py`). Both sides make each page once, two at a time.

- New: `machine/knowledge/page_query.py` as in 44f881512, GPT-6.2 Sol at medium, without the second look (`run_queries.py --unjudged`).
- Today's: the app at bbbb8bea5 with its own engine and search by meaning, as it runs on a ChatGPT plan with GPT-6.2 Sol: GPT-6 Luna shapes and fills a page, the main model reads for the blocks that
  still wait (`today.py`).
- The judge (`judge_mixed.py`) gets all pages in one shuffled heap and isn't told that there are sides. Three votes a page, the majority counts, for a wrong number too. Harmless wording is no fault, also not
  for the check in code of column heads; something asked for that is left out without a word is. Every page the votes disagree on, and every failure, is read by hand; both counts are given.
- A page is made again only when the way to the model was down. Any other failure is a bad page.
- On, for the owner only, with at least 12 more good pages than today's, no more wrong numbers, a median of at most 15 s to the first part and at most 75 s to done. No change to the code after opening.

On the 20 known requests of `requests-dev-8.json` with these rules: today's 5 good, the new way 18 (its pages of before; the first judge, one vote and stricter on wording, gave the same pages 17, then 13).

### The result (each side once, code frozen at 1cf0f4ce7, 120 pages judged in one heap)

| | New way | Today's | Needed |
|---|---|---|---|
| Good, by the judge (majority of three) | 45 of 60 (75%) | 17 of 60 (28%) | 12 more than today's |
| Good, read by hand | 52 (87%) | 20 (33%) | |
| Wrong numbers, by the judge / by hand | 2 / 0 | 3 / 2 | no more than today's |
| Something asked for left out, or something untrue said about what is there, by the judge | 13 | 42 | |
| Median to the first part | 8.8 s | 9.2 s | 15 s |
| Median to done (one in ten takes longer than) | 46 s (90 s) | 9 s (17 s) | 75 s |

By hand: every page that failed or split the votes on both sides, and 16 of the new way's 41 unanimous good ones, picked at random: none of those was wrong. Today's good ones and the other 25 were not read.

- Still bad in the new way: an applicant who wrote on LinkedIn is missing (1005), the price of a stove without its fitting (1007), one of four requests on LinkedIn (1021), a language said not to be confirmed
  that a message has (1023), that an invoice is still open (1031), the totals asked for per stage (1035), a signed renewal not named next to the goal (1052), the times routines run (1053).
- Marked bad and good by hand: names in one cell where there are none (1010, 1042: the check in code), groups that do add up to all 318 people (1028), founders without managing directors, which the
  answer allows (1029), a promise about a charging rack that is one (1049), a last measurement that is the last one (1057), the day a quote was sent (1058). On the other side 1014, 1027 and 1028.
- Both wrong numbers of the new way are such readings (1028, 1057). Today's: meetings this week 0 hours for 6 (1045), climbed 15 times for 10 (1046).
- Seven pages took over 90 s. Five of those had nothing handed in by then (1010, 1042, 1050, 1058, 1060), so a limit of 90 s would give them today's page: by hand 48 good then, by the judge 44.

### After the blind set: two changes, not measured on unread requests

1005 and 1021 weren't missed by the search: both messages were found and on the first draft, and the second reading had them taken off without a word. Now the second reading is told that what nearly fits may stand apart, and code
sends a page back once when it drops a part that has rows without saying so. The opened set again, with this code, read by hand and not judged: 1005 and 1021 twice, both messages there each time. 1049, the only other page where a part was
taken off, twice, and 1010, 1020, 1030, 1040, 1050 and 1060 once: no wrong number seen. 1030 got worse: the last contact with each organization instead of with the person, as the second reading asked for it. The code that sends a page back wasn't
needed in these runs; a test covers it. The 45 and 52 of 60 are of the code before this.

### After that: the column rule, and a fresh 20 (once, code of 7cd5593ae)

The second reading may add, and may not change what a column means: its prompt says so, and code sends a page back once when a column is gone by name and by values after it. 1030 again, four times: the person's own last contact each time.
The nine others once: no wrong number seen; the code sent back 3 of the 13 pages. 1021 left out an offer again without saying so, this time by the first reading.

`requests-blind-9.json`: 20 requests by a separate writer over a new world (`world-9/world.py`), about what an owner asks in a working week. The bar, set before: 14 good by the judge and no wrong number.
**Not reached: 9 of 20 good by the judge, 11 read by hand, wrong numbers on 2 pages by the judge.**

- One vote a page, not three: there was no money left for more. All 20 were read by hand next to the right answers.
- The sign-in of the plan ran out halfway: 15 requests got no page and were made again on the same code, before anyone had read a page or an answer.
- Marked bad and good by hand: 1210 (a refund called late whose date is an estimate), 1211 ("nobody with you" at a child's appointment).
- Wrong numbers: 1205 is real, a last contact of 16 October for someone who wrote on 11 December. In 1202 the number is true and in the wrong place: "5 days late" stands next to the date of a call, and belongs to the promise.
- The same person in two apps: 1205; 1208 (answered by mail, shown as unanswered on LinkedIn, with two others who had been answered).
- What happened afterwards isn't said: 1207 (two testers who came back shown as gone back or stopped), 1204 (a promise that was kept, shown as open, as the second reading asked for).
- Who belongs in the list: 1202 (someone who waits for nothing), 1218 (the person who is leaving named as the one to nudge), 1219 (the jury of the prize among the people to thank, and someone already thanked).
- A period read to the letter: 1201 ("this week" on a Monday morning gives 0 moves and not a word about last week). Left out without a word: 1220 (the private items in the calendar).
- Median to done 102 s, to the first part 16 s; one page took 180 s. On average 102,000 tokens in (54,000 cached), 3,100 out, 8.6 calls.

These 20 are harder than the 60 before (more of them ask who waits for whom, and what is still open) and the code isn't the same, so the two results don't show which of the two made the difference.

### One more round, and the end of this way (code frozen at 82651a641, 2026-12-28)

What changed: one person across apps is one row (`folk`), what happened after an event (`wrote_after`, `stage_now`), last week next to "this week" on a Monday morning, private calendar items said in one line,
two names allowed in a cell. The known 20: 17 good, before 13. Then `requests-blind-10.json`: 20 requests by a new writer over a new world (`world-10/world.py`), each made once per side, three votes a page.
The bar, set before: 14 good and no wrong number. **Not reached: 11 of 20 good by the judge, 13 read by hand, a wrong number on 2 pages by the judge and on 1 or 2 by hand. This way stops here.**

| | New way | Today's (app bbbb8bea5) |
|---|---|---|
| Good, by the judge | 11 | 1 |
| Pages with something wrong stated, by the judge | 1406, 1413 | 1405, 1407 |
| Median to the first part | 7.8 s | 9.0 s |
| Median to done, slowest | 116 s, 246 s | 9 s, 46 s |

- By hand: all 20 of the new way read next to the right answers; of today's only the start of each page, so no count by hand there. No page of either side was hit by a refusal of the plan.
- Wrong: 1406 gives 09:00 as the confirmed start of a move, when that is what someone still asks. 1413 puts the payouts at the month they were paid, not the month they are for, so best and worst month shift too;
  it calls the column "Payment month", which the answer allows when it is said, but doesn't say what it means for the question.
- Left out without a word: 1404 (what happened before the call: the drifting map and the tour taken out), 1411 (three who wait for an answer; it also lists some who don't).
- In the wrong place: 1402 (two testers who wait stand apart from the others who wait), 1419 (a to-do about an aquarium in Porto, which is a tester, in the plans for a trip to Porto).
- Marked bad and good by hand: 1405 (it does say that six minutes was too long and they weren't convinced), 1407 (a refund without the word sorry), 1414 (split votes; "before" for "by" 29 January).
- Marked good and bad by hand: 1417 (five people without an answer are missing, those who ordered nothing or were still to say).
- Two of the general causes of this round came back in another form: who belongs in a list (1402, 1411, 1417, 1419), and what is left out isn't said (1404, 1411).
- Time: the model wrote for most of it (about 50 of 65 s on the known set, more turns here). 14 of 20 took over 75 s. On average 104,000 tokens in (53,000 cached), 2,800 out, 8.3 calls.
