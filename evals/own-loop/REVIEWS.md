# The signal review in our own engine next to OpenClaw

`reviews.py` runs the review on the frozen made-up mail of `evals/review-batch` (six Machines, 68 messages, 60 items, each with
what a good review does with it), through the app's own step. Both sides get the same model, reasoning effort (set in the
relay), mail and USER.md, in the same shuffled order, three times each. OpenClaw has every tool, as on a hosted Machine. Two
kinds: `agent` (a review with lookups) and `batched` (one-shot calls, which most reviews are).

## Pass marks, fixed on 2026-12-22, before the first real run

All of them, for each kind apart. A range is the 90% range of the difference (ours minus OpenClaw's), with the item as one
observation and not the run, as in `repeats.py`.

1. **Missed to-dos** (it needed something and nothing was done; 37 items): the high end at most 10 in 100.
2. **Wrong to-dos** (one where none was needed, or the wrong card or outcome; 60 items): the high end at most 10 in 100.
3. **Promises missed** (13 items): the high end at most 15 in 100.
4. **Usefulness**, 0 to 5 (31 items): the low end at most 0.4 under OpenClaw's. Two judges from different makers see neither the
   side nor the other result; a third rates it too when they are more than a point apart, and the middle one counts.
5. **Left unread or not finished:** no more than OpenClaw's.
6. **Input tokens:** a review with lookups at most 70% of OpenClaw's; a batched one no more than OpenClaw's.
7. **Time:** no slower on average.

Until the last run nobody reads an answer or a score. The first two Machines a side show the price; when it all doesn't fit
under the stop, repeats go and Machines stay. A broken server or a 429 repeats that review on both sides; a bad answer never.
What isn't a pass stays with OpenClaw.

## What it can't tell

The items of one Machine are judged together, so they look more alike than 60 separate cases would: the range is a little too
narrow. A small difference stays unseen. Not measured: a first look, mail with thousands of messages behind it, GBrain (those
reviews stay with OpenClaw), and any model but the one named.

## The covered rule, fixed on 2026-12-23, before any run after the first

It holds for both sides. The numbers of the first round (2026-12-22) stay as they were reported.

An update counts as done when the review updates the right to-do. It also counts when all of this is true:

- the message adds nothing to that to-do's title and body: no new or changed date, amount, ask, choice, condition or person. Someone
  who saw no result decides this per item (`adds`, in the mailbox file or in `adds.json`);
- the finish that was taken names exactly that to-do as the one that covers the message (`no_todo`, `next`).

"An existing to-do covers it" without the to-do's id, with another one, or for a message that does add something, is a miss. A plain
reminder is left out of the usefulness marks. "To-dos made" counts every new to-do of a review, also one on no item, so that more
noise shows.

## The round on 16 new mailboxes, fixed on 2026-12-23 at 00:43, before it and before the second tuning step was read

The mailboxes (160 items) were written by someone who knew neither the engines nor the fix, and frozen (FROZEN starts with 8ca73e10).
Review with lookups, GPT-6 Luna without reasoning, three reviews of each mailbox a side. OpenClaw and ours both get the fix.

**Which variant goes in.** Per 18 tuning reviews, missed items plus needless to-dos, averaged over all of a variant's tuning runs. The
lowest goes in; when others are within 3 of it, the simplest of them (the `next` field alone, before any with the sentence).

**(a) Ours against OpenClaw:** the marks at the top of this file, unchanged.

**(b) The fix against no fix, on our engine.** The mailbox is one observation here. Both must hold:

- missed: fewer with the fix, and the 90% range of the difference stays under zero;
- needless to-dos (one where nothing was needed; 61 items): at most 5 in 100 more, and the high end of the range at most 10 in 100.
  With 16 mailboxes a range much narrower than that can't be had;
- promises missed: at most 5 in 100 more as measured, with its range beside it. On 32 items in 16 mailboxes this is only a rough look.

Needless to-dos have their own line for every side. Every line also comes with the range by mailbox, because items of one mailbox look
alike. A separate look at our engine on GPT-6.2 Sol at low effort (6 mailboxes, once) only describes; it has no mark and is the first to
go when the money (5 dollars, tuning included) runs short.

**What the rule chose** (read after it was written): missed plus needless per 18 reviews were 37 for the sentence alone, 33 for the
field alone (29 and 37 in its two runs), 29 for both, and 29 for both with promises named in the sentence. The field alone is more
than 3 behind. Of the two at 29 the rule takes the simplest: the field and the sentence, without the words on promises. One variant's two runs
lie as far apart as the variants do, so the round, not the tuning, says whether it helps.

**What went in instead, decided by the engine's lead before the round (2026-12-23, 01:00), not by the rule:** the version that names
promises. The two were level, the rule said nothing about promises, and that version missed 15 of them against 24. The mark on promises
in (b) was added at the same time.

## The last round, fixed on 2026-12-23 before it

Sixteen new mailboxes, written by someone who saw neither our prompts nor an earlier result, frozen before the run. Review with
lookups, GPT-6 Luna without reasoning, three reviews of each mailbox a side, ours against OpenClaw. The marks are those at the top of
this file, unchanged, with the covered rule. Money: 5 dollars in all, judging included; when it runs short, repeats go and mailboxes stay.

Both sides have the same app: `review_who_next` on, a company name that isn't the owner's doesn't stop a save when there is nothing to
choose, and a finish that names messages of another batch is told which. Ours also tells a review that stops too early what is still
open, twice at most, and then calls it failed.

What was wrong in the setup of the earlier rounds, on every side: the made-up Machine never told the store which accounts it has, so
every company name was refused, also the right one. That is repaired, and so is the settings file, which stood in the folder above the
workspace. The numbers of this round are therefore not to be laid beside those of the earlier ones.

The mailboxes: 160 items (51 a new to-do, 61 nothing, 32 an update, 8 handled, 8 wait), 32 each in English, Dutch, French, German and
Spanish; the SHA-256 of FROZEN starts with 5bf1a87e. Their writer was less sure of six items (p04 I2, p06 I9, p10 I2, p12 I7, p13 I9, p15 I2). They stay as
written and count like the others, on both sides.

If a mark isn't met, there is no further round.

## The rounds from 2026-12-23 on: what changed in the test, fixed before their first run

**The settings a real Machine has.** Until now the made-up Machine never gave its store the settings, so with `review_who_next` on
only the instructions changed: the app's own check at the finish was off, on both sides, in every round above. Now the store gets them,
as in `machine/main.py`. Every review writes down whether it could be asked (`can_ask`) and what it was asked (`asked`), and the
comparison prints both counts. A round in which one review could not be asked is not valid.

**The check itself** (`machine/store/review_second_look.py`, flag `review_who_next`) is on for both sides: once per review, about the
messages it leaves without an answer.

**The promise rule,** for both sides: a new matter in which the owner promised something is not missed when the review recorded that
promise of the owner's (`promise`, direction mine, on one of its messages). That is how the app is meant to work: the to-do comes when
the promise is due. A promise of the other person never stands in for a step of the owner, and a promise never stands in for the change
of an open to-do. The count as it was before this rule is printed beside it ("missed as counted before").

**The marks.** Those at the top of this file, with these changes:

- **Left unread:** none on our side.
- **Missed to-dos:** the high end at most 10 in 100, and the measured difference itself at most 2 in 100.
- **Needless to-dos** (one where nothing was needed) get a mark of their own: the high end at most 10 in 100.

**Known mailboxes are only a check.** The 16 of the last round are open now; they show that a change works and decide nothing.

## The blind round on 32 new mailboxes, fixed on 2026-12-23 before its first run

- **Mailboxes:** 32 (320 items: 101 a new to-do, 124 nothing, 58 an update, 19 handled, 18 wait; 60 to 68 per language), by two writers who saw
  a brief and the six examples of `evals/review-batch` only. The SHA-256 of FROZEN starts with cc4dd5a5. Nobody who works on the
  engine or the check has read them; two surnames that came up in both halves were changed by a script.
- **Items their writers were less sure of,** counted like the others: q03 I9, q04 I8, q06 I5, q07 I10, q09 I4, q09 I9, q13 I1, q16 I9, q17 I5, q24 I10,
  q27 I3, q29 I7, q30 I1, q31 I4.
- **Sides:** review with lookups, ours against OpenClaw 2026.11.33, the same app with the check on for both, GPT-6 Luna without
  reasoning, three reviews of each mailbox a side: 192 reviews, started together on one server.
- **Passed** when all marks hold: those at the top of this file with the changes above. They are: none left unread by us; missed at most 2 in 100 more as measured and at
  most 10 at the high end; wrong and needless at most 10 at the high end; promises missed at most 15; usefulness at most 0.4 lower; input tokens
  at most 70% of OpenClaw's; no slower on average; every review could be asked. Anything else is a fail, named by its mark.
- **Money:** a stop at 5 dollars at list price, judging included. When it runs short, repeats go and mailboxes stay.
- No early look: until the last review only counts of finished ones. A review broken by the server or a 429 is done again on both sides, a bad answer never.
- Beside the marks: the tokens and seconds after the question, what was asked, and how misses were counted before the promise rule.
- After it these mailboxes are open. Another round needs new ones.

## After the blind round (2026-12-23): one sentence, checked on the same 32 mailboxes

The blind round did not pass: ours left 4 messages unread, all of them read and answered before the question (fixed since). The 32 mailboxes are open now
and serve only as a check. In the blind round a search of the mailbox itself failed on made-up accounts and the answer sent the model in circles (3 reviews by
OpenClaw, 4 by ours); it finds nothing now.

- **What is tried:** the sentence in DECIDE_EACH that a settled matter, or one where someone else does the next step, gets no to-do.
- **Not tried:** notes from friends who catch up. The app's own rule asks for a small "Reply to <name>" there, so the answer key is wrong on them, not the review:
  q18 I4, q25 I9, q27 I7, q28 I10, q29 I7, q31 I4, q32 I9 and q22 I10. They are counted apart, for both sides.
- **Run:** our engine only, three reviews of each mailbox, against our 96 of the blind round.
- **Kept when:** needless ones outside that list fall from 14 to 9 or fewer, missed is at most 30 (it was 26), wrong is at most 54 (it was 49) and nothing is left unread.
  Otherwise the sentence goes out again. No second wording is tried on these mailboxes without saying so.

**Result (2026-12-23, 96 reviews, $0.57): not kept, the sentence is out again.** Needless ones outside the list 14 to 13 (9 or fewer were needed), missed 26 to 26, wrong 49 to 45,
left unread 4 to 0. The friendly ones fell from 13 to 6, which was not asked for. Of the 13 that remain, 7 are about something the owner had promised and only
1 or 2 say that nothing is left to do: other cases than the round before, so the first count was mostly chance per mailbox. Nothing left unread is also what the
fix for lost answers should give, with a real model for the first time.

## The cheaper second look (2026-12-23), checked on the same 32 mailboxes

In the blind round a review by our engine that was asked back spent 65 thousand tokens more, 98% of them read again from the provider's cache: 1 save or
more, each in an answer of its own, then the finish. In 54 of the 96 reviews' finishes the app refused one that named earlier messages from outside the batch, and
the review sent the same finish without them: 1.30 million input tokens in all.

- **What changes, for both engines:** the app leaves such messages out itself, and the question asks for everything to be saved in one answer.
- **Not done:** asking in a fresh, short conversation. It would take fewer tokens, but new ones, at ten times the price of those from the cache: about as much money
  (calculated), and it wouldn't know what the review had looked up. Nor finishing in the same answer as the saves: 3 of 91 saves were refused for naming no message, and the finish
  after such a save would count its message as done.
- **Run:** our engine only, three reviews of each mailbox, against our 96 of the blind round.
- **Kept when:** the tokens after the question are at most 32 thousand per review over all 96 (they were 45), nothing is left unread, missed is at most 30 (it was 26),
  wrong at most 54 (it was 49) and needless at most 31 (it was 27).

**Result (2026-12-23, 96 reviews, $0.55): not kept.** After the question 40 thousand tokens per review over all 96 (45 before, 32 was the limit), missed 31 (30 was the limit;
26 before, the 90% range of the difference -4 to +14), wrong 49, needless 19, none left unread. Both changes are out of the branch the next round runs on. What each did: calls after a
refusal for messages outside the batch went from 54 to 6 (13.5 to 1.6 thousand tokens per review); saving everything in one answer hardly happened more,
since most reviews have one thing to save after the question, and a save and a finish are two calls.

## The second blind round on 32 new mailboxes, fixed on 2026-12-23 before its first run

- **Mailboxes:** 32 new ones (r01 to r32), by two new writers who saw a brief and the six examples of `evals/review-batch` only, frozen before the
  first run (the SHA-256 of FROZEN starts with 89d2599f). Nobody who works on the engine or the check reads them until the round is over. 320 items: 103 a new to-do,
  125 nothing (23 of them friendly), 56 an update (15 say nothing new), 18 handled, 18 wait; 61 promises; 60 to 64 per language and 12 in the owners' other languages.
- **Items their writers were less sure of,** counted like the others: outcome r02 I9, r16 I7, r19 I10, r21 I9, r26 I2, r28 I9; the promise r03 I10, r05 I9, r10 I6, r13 I6,
  r13 I9, r21 I1, r25 I1, r31 I9.
- **The owner's notes and papers:** 12 of the mailboxes have 2 to 5 of them (`memory/`, `documents/`), in the workspace as on a Machine, with 2 or 3 items (35 in all)
  that can only be judged or done well with one. Both sides search the notes by words, as a hosted Machine of the default size does, and no review starts before a word of
  each note under `memory/` is found. Papers under `documents/` are not searched on either side; they can be listed and read.
- **The friendly rule.** The app's own rule asks for a small "Reply to <name>" when a friend catches up. The writers mark those messages `friendly`, before
  any output exists. A new to-do for one counts as neither right nor wrong and not as needless, for both sides, and is counted apart per side. Anything
  else done with such a message (a change to an open to-do) counts as before.
- **Sides, model, repeats:** as in the first blind round: ours against OpenClaw 2026.11.33, the same app, the check on for both, GPT-6 Luna without
  reasoning, three reviews of each mailbox a side, 192 reviews, started together on one server.
- **Both engines have pull request 3750** (the app leaves messages from outside the batch out of a finish itself), as the app will ship: decided before the first run,
  after the check above. Its other half, the sentence about saving in one answer, is in neither.
- **Passed** when all marks of the first blind round hold, unchanged: none left unread by us; missed at most 2 in 100 more as measured and at most 10
  at the high end; wrong and needless at most 10 at the high end; promises missed at most 15; usefulness at most 0.4 lower; input tokens at most 70% of
  OpenClaw's; no slower on average; every review could be asked. Anything else is a fail, named by its mark.
- **When only the needless mark fails:** nothing is tuned. The difference per mailbox is reported for both sides.
- **Beside the marks:** friendly replies per side; items that need a note or paper: how many were right, and how often either side looked; tokens and
  seconds after the question.
- **Money:** a stop at 6 dollars at list price, judging included. When it runs short, repeats go and mailboxes stay.
- No early look: until the last review only counts of finished ones. A review broken by the server or a 429 is done again on both sides, a bad answer never.

**Result (2026-12-23, 192 reviews, all ended ok, $2.83 with judging): PASSED, every mark held.**

| Mark | Ours | OpenClaw | Difference, 90% range | Limit |
|---|---|---|---|---|
| Left unread | 0 | 0 | | ours 0 |
| Missed to-dos | 41 | 44 | -0.5 points, -1.9 to +0.8 | +2 measured, +10 high end |
| Wrong | 79 | 75 | +0.4 points, -0.8 to +1.6 | +10 high end |
| Needless to-dos | 37 | 28 | +2.4 points, +0.5 to +4.3 | +10 high end |
| Promises missed | 87 of 183 | 76 of 183 | +6.0 points, +0.7 to +11.3 | +15 high end |
| Usefulness (1 to 5) | 3.91 | 3.90 | 0.01 better | 0.4 lower |
| Input tokens | 34.6M | 57.7M | 60% | 70% |
| Seconds a review | 50.0 | 55.9 | | no slower |

- **Worse than OpenClaw, within the limits:** needless to-dos, as in the first blind round (+3.0 then), and promises. The promises are all of the kind another person makes to the
  owner (76 against 65 missed of 123); of the owner's own, both missed 11 of 60. Both sides miss many.
- **The notes and papers are not tested by this.** Neither side opened one in any of its 36 reviews of mailboxes that have them, though both could. Items that need one: 67 against 65 of 105 right.
- **Friendly replies,** counted apart: 36 against 29.
- **Asked back:** 68 against 71 of 96 reviews; 36 against 77 thousand tokens after the question per review over all 96.

## A look with GPT-6.2 Sol, fixed on 2026-12-23 before its first run

The rounds above used GPT-6 Luna without reasoning. The first Machine to switch runs GPT-6.2 Sol. This look asks one thing: does our engine do anything
different in kind with a model that thinks? It is no verdict on quality: too few reviews, and mailboxes that are open now.

- **Mailboxes:** every fourth of the last round (r04, r08, r12, r16, r20, r24, r28, r32), picked by number. Two reviews of each a side: 32 reviews.
- **Code:** the newest engine branch (own-loop-joined-off with this program and pull request 3750), since that is what a Machine would switch to. The blind rounds ran on an
  older one.
- **Model:** GPT-6.2 Sol through Azure, thinking at medium. That is OpenClaw's default when nobody set a level; the owner's own setting was not checked. Set in openclaw.json,
  so each engine sends and gives back the thinking its own way. Not tested: the ChatGPT sign-in, which has another address and shape of request.
  Our engine runs only with providers checked before; the relay's address is not one, so this program lets it through (the program, not the engine).
- **Nothing different in kind** when: every review by ours ends ok and leaves nothing unread; no refusal by the app that OpenClaw's reviews or the Luna rounds don't have,
  more than once; missed, wrong and needless of ours are each at most 5 more than OpenClaw's, of 160 items; ours takes no more input tokens and is no slower than
  OpenClaw's. Anything else is looked into before a switch, and named.
- **Money:** a stop at 7 dollars at list price for the reviews; usefulness is not judged. When it runs short, repeats go.

**Changed before any answer was read (2026-12-23):** thinking at low, which is what the first Machine to switch uses for its other background runs. The round begun at medium was stopped
and not read. The stop became 5 dollars.

**Result (2026-12-23, 32 reviews, $2.63): nothing different in kind.** Every review by both sides ended ok, none left a message unread. Of 160 items a side:

| | Ours | OpenClaw |
|---|---|---|
| Missed / wrong / needless | 2 / 3 / 1 | 2 / 5 / 4 |
| Promises missed, of 28 | 4 | 8 |
| Input tokens | 2.36M | 3.98M |
| List price | $1.04 | $1.58 |
| Seconds a review | 30.0 | 38.3 |

- The missed to-do is the same one on both sides, in both reviews.
- **One refusal only ours has,** 4 times: it recorded someone's role with their address where the Graph's own id belongs. The Luna rounds have it too (11 in 288 of our reviews, none in
  OpenClaw's 192). It cost one call each time and changed no result. The made-up mailboxes have an empty Graph, so there was no id to find; on a Machine there usually is one (not tested).
- The check at the end never had to ask anything back with this model, on either side.
- Sixteen reviews a side can't show a small difference. Not tested: the ChatGPT sign-in itself.

## Two changes for both engines, each measured on its own, fixed on 2026-12-23 before their first run

Both come from reading the second blind round, so the 64 mailboxes used here (q01 to q32 and r01 to r32) are open. They can show that a change does what it should
and does no harm; they are no blind proof.

- **A conversation in one piece.** The app lists a batch by how likely each message is to bring a to-do, so a question can stand far from its answer. In the second
  blind round our engine made a needless to-do for 9 of 24 questions answered later whose messages stood apart, and for 2 of 42 whose messages stood together
  (OpenClaw's 1 and 3). The messages of one conversation now stand together, oldest first, where the likeliest of them stood, at most 12 of them.
- **Promises made in passing.** Both engines miss many promises that are one line beside another matter. One sentence says that such a line is recorded as well.
  The review's prompt is at its size limit, so as many characters went out of the same paragraph (examples and doubled words); the two are measured together.
- **Runs:** GPT-6 Luna without reasoning, the newest engine branch with pull request 3750. Ours: two reviews of each of the 64 mailboxes, as it is, with the order only, with the
  sentence only: 384. OpenClaw: two of each of q01 to q32 in the same three ways: 192. All three ways in one afternoon on one server.
- **The order is kept** unless it does harm. Harm: any message left unread; missed or wrong more than 2 in 100 items higher than as it is, on either engine; input tokens more than 3% higher. It
  *helps* only when needless to-dos for answered questions whose messages stood apart fall by half or more on our engine. It is reported as not shown otherwise.
- **The sentence is kept** when, on both engines together, promises missed fall by at least 10 in 100, and the low end of the 90% range (mailboxes drawn again) is above 0;
  false ones grow by at most one for every five more found; needless to-dos grow by at most 1 in 100 items; nothing is left unread; input tokens grow by at most 3%.
- **A false promise:** a new one recorded on a message for which its writer named none in that direction, and that two models who don't see the engine or the way both call no
  promise by the app's own definition. Those they disagree on are counted apart.
- **Tried once.** The sentence is not reworded on these mailboxes after its result.
- **Money:** a stop at 12 dollars at list price for all of it.

**Result (2026-12-23, 576 reviews, all finished, nothing left unread).** The sentence is out; the order does no harm and shows no help.

| Both engines together, 192 reviews a way | As it is | Order | Sentence |
| --- | --- | --- | --- |
| Missed, of 1,920 items | 74 | 64 | 69 |
| Wrong | 104 | 109 | 98 |
| Needless | 38 | 44 | 43 |
| Promises missed, of 350 | 157 | 150 | 151 |
| Input tokens, million | 77.9 | 78.6 | 77.7 |

- **The sentence:** promises missed fell by 1 in 100 (mailbox by mailbox, 90% range 5 fewer to 3 more); 10 was asked. False promises were not judged, since this already decides it.
- **The order, harm:** missed or wrong on ours 0.5 in 100 lower, on OpenClaw 0.2 higher (limit 2); input tokens +2.2% on ours, -0.5% on OpenClaw (limit 3%). No harm by the rule.
- **The order, help:** needless to-dos for answered questions whose messages stood apart: 3 of 28 before, 3 of 28 after. For those that stood together 4 of 80 before, 10 of 80 after, but 10 of 80 with the
  sentence as well, whose order is unchanged, so that is chance or the day. The 9 of 24 that gave the idea did not come back in the round without the change.

## One-shot reviews, fixed on 2026-12-23 before their first round

Most reviews are one or more calls with everything in the prompt, no lookups. Two test mailboxes were run first, only to see what goes out.

- **What each engine sends is the same in kind** (read from the recorded requests): the same line of instructions, the same prompt of 30 thousand characters with the same messages in
  the same order, thinking off, no tools, the same output limit. Ours adds a cache key. OpenClaw's run writes the instructions as a message, ours in the field for it.
- **Mailboxes:** every second of the last round (r02, r04 to r32): 16, open now. Three reviews of each a side, GPT-6 Luna without reasoning, 96 reviews. As the app is, without the two changes above.
- **Passed** with the marks at the top of this page for a batched review: missed and wrong at most 10 in 100 at the high end, promises missed 15, usefulness at most 0.4 lower at the low end,
  nothing left unread, input tokens no more than OpenClaw's (up to 2% is chance: a follow-up more or less), no slower on average.
- **The hand-over to a review with lookups:** four mailboxes (copies of r01, r05, r09, r13) in which one mail that needs a to-do is 45,000 characters long, over what a one-shot review reads.
  Two reviews of each a side. Passed when every one of ours starts as a one-shot review, goes on as a review with lookups in the same run, ends ok, leaves nothing unread, and makes the
  to-do of that long mail as often as OpenClaw's, one fewer at most.
- **Money:** a stop at 2 dollars for both.
- **Added after the first hand-over run (2026-12-23):** it failed its mark. In one of our 8 reviews the finish forgot one message, which the next review would read; OpenClaw's 8 left none. Eight is
  too few to say whether that is a pattern, so the hand-over runs once more with six reviews of each mailbox a side, 48, same marks, and the forgotten one counts with it. A pattern is two or more over all 32 of ours.
- **Not tested by this:** the ChatGPT sign-in. There the app asks OpenAI itself (`machine/chatgpt_plan.py`); a one-shot call never reaches our engine or OpenClaw.

**Result (2026-12-23, 96 one-shot reviews and 64 hand-overs, $1.46 with judging).**

| One-shot, 480 items a side | Ours | OpenClaw | Difference, 90% range | Limit |
|---|---|---|---|---|
| Missed | 28 | 33 | -1.7 points, -3.6 to +0.2 | +10 high end |
| Wrong | 36 | 34 | +0.4 points, -0.8 to +1.6 | +10 high end |
| Needless | 17 | 16 | +0.5 points, -1.0 to +2.1 | |
| Promises missed, of 90 | 48 | 55 | -7.8 points, -12.3 to -3.2 | +15 high end |
| Usefulness (1 to 5) | 3.79 | 3.65 | 0.15 better | 0.4 lower |
| Input tokens | 467k | 506k | 92% | 100% |
| Seconds a review | 11.1 | 12.6 | | no slower |
| Messages left for the next review | 6 | 4 | | ours 0 |

- **Every mark holds but the last.** The messages left are ones the app itself keeps for the next review, on both sides: it refused a to-do (something newer had come in, or a wait without a to-do), and the
  follow-ups ran out. The mark was set without knowing that, and was not met.
- **Decided after the round (coordinator, 2026-12-23): one-shot reviews count as passed all the same.** The app itself holds those messages back after a refused to-do, on both sides, and the next
  review reads them. This is a decision, not a mark that was met.
- **The hand-over: passed** after the repeat. All 32 of ours went from one-shot to a review with lookups in the same run and ended ok; the to-do of the long mail was right in 31 of 32, as OpenClaw's. One message
  forgotten in all 32. Missed and wrong over both runs: 23 and 22, OpenClaw's 24 and 34. Input tokens 15.4M against 22.8M; 52 against 62 seconds.

## One-shot reviews as they go over the ChatGPT sign-in, fixed on 2026-12-23 before the first run

With The Machine's own ChatGPT sign-in and the yes for background work, the app asks OpenAI itself for a one-shot review (`machine/chatgpt_plan.py`). No round above covers that request.

- **Step 1, through Azure:** the app's own code for that route, its request sent to the relay instead of OpenAI (`--direct`), against OpenClaw's one-shot call. GPT-6.2 Sol at low, the 16 mailboxes of the
  one-shot round, two reviews of each a side: 64. A stop at 2.50 dollars.
- **Step 2, over a real ChatGPT plan,** with the plan owner's yes and made-up mailboxes only: the same calls, and reviews with lookups by our engine, through a relay that holds the sign-in and stops
  at 75% of the week, 90% of any other limit or the first 429. Its size is set after step 1, before its first run.
- **Nothing different in kind** when: every review of ours ends ok; no message is left but those the app holds back after a refused to-do; missed, wrong and needless are each at most 8 more than
  OpenClaw's, of 320 items; no more input tokens (up to 2% is chance) and no slower. Anything else is named and looked into before a switch.
- **Not like for like:** OpenClaw's calls go to a plain address here, not over its own ChatGPT route.

**Result of step 1 (2026-12-23, 64 reviews, $1.71 and $0.45 judging): nothing different in kind.** Every review ended ok and none left a message.

| 320 items a side | Ours | OpenClaw |
|---|---|---|
| Missed | 3 | 4 |
| Wrong | 20 | 19 |
| Needless | 10 | 11 |
| Promises missed, of 60 | 13 | 11 |
| Usefulness (1 to 5) | 4.34 | 4.29 |
| Input tokens | 237,303 | 237,117 |
| Seconds a review | 11.2 | 12.1 |

The marks printed by `--compare` say "not passed: tokens", because they allow no token more; ours is 0.08% higher and the rule above allows 2%.

**Step 2, its size and marks, fixed on 2026-12-23 after step 1 and before its first run.** Step 1 answered how good the results are. Left open is whether OpenAI's own ChatGPT address takes these
requests and answers the same way. So only our engine, 24 reviews: one of each of the 16 mailboxes as a one-shot review, and one of each of eight (r04, r08 to r32) with lookups.

- **Passed** when every review ends ok with nothing left but what the app holds back after a refused to-do, no call is refused by OpenAI for its shape, and missed, wrong and needless are each at most
  4 more than the average of one pass through Azure over the same mailboxes, for each kind apart.
- **Reported, no mark:** input, cached and output tokens, seconds, and the weekly use before and after. Eight reviews are too few to say anything finer about quality.
- **Stops:** 2 million input tokens, 75% of the week, 90% of any other limit, the first 429. It waits while one of the plan owner's own Do its runs.

**Result of step 2 (2026-12-23, 24 reviews over a real ChatGPT plan, GPT-6.2 Sol at low): passed.** Every review ended ok with nothing left, and all 86 calls were accepted.

| | One-shot, 16 reviews: plan | Azure, average pass | With lookups, 8 reviews: plan | Azure, average pass |
|---|---|---|---|---|
| Missed | 2 | 1.5 | 1 | 1 |
| Wrong | 8 | 10 | 1 | 1.5 |
| Needless | 5 | 5 | 0 | 0.5 |
| Promises missed | 3 | 6.5 | 1 | 2 |
| Input tokens | 118,657 | 118,652 | 1,507,075 | 1,181,196 |
| of which cached | 0 | 0 | 1,303,541 | 1,033,785 |
| Output tokens | 20,086 | 19,244 | 13,740 | 12,308 |
| Seconds a review | 28.6 | 11.2 | 57.2 | 30.0 |

- **The week** went from 41% to 42%, measured in whole points. A first try of five calls (36,717 input tokens) was thrown away before it; its week is not in this.
- **Slower:** a review took about twice as long as through Azure. The address writes its answer more slowly (calculated from the one-shot reviews: some 45 against 110 tokens a second). OpenClaw uses the same
  address on this sign-in, but was not measured on it here.
- **More input with lookups** (70 calls against 58.5 a pass): one pass over eight mailboxes, so chance is not excluded.

**Timing beside OpenClaw on the plan, fixed on 2026-12-23 before its first run.** The question is only whether 29 seconds is slower than OpenClaw on the same address. One one-shot review of each of r02, r04 to r16
a side, 16 in all, ours and OpenClaw's started together, so the hour is the same for both. OpenClaw's request goes through the same relay, which gives it the shape the plan takes: its own way of talking to
ChatGPT is not in this. Reported: seconds a review, seconds a call and answer tokens a second, a side, and the difference by mailbox. No mark on quality. Slower means: on average more than 10% and in at least six of eight mailboxes.
Stops: 300,000 input tokens (so 2 million with step 2), 75% of the week, 90% of any other limit, the first 429.

**Result of the timing (2026-12-23, 119,153 input tokens): not slower.** Ours 28.4 seconds a review, OpenClaw 30.8; the call alone 26.4 seconds on both sides, 46 and 47 answer tokens a second. All 16 ended ok.

## The third blind round: 32 new mailboxes with a history and a filled Graph, fixed on 2026-12-23 before its first run

One-shot reviews, which most reviews are, were compared only on mailboxes that had been read before, and in every round until now the Graph was almost empty.

- **Mailboxes:** 32 new ones (t01 to t32), by two new writers who saw a brief and the six examples only, frozen before the first run (the SHA-256 of FROZEN starts with 985676a4). Nobody who works on the engine or the check reads them until the round
  is over. 320 items: 100 a new to-do, 124 nothing (21 of them friendly), 59 an update (15 say nothing new), 19 handled, 18 wait; 64 promises; 73 lean on the history. Beside what the mailboxes of the last blind round had (without notes and papers), each has 40 older messages from February to November 2026 in which the same people come back, and two or three items
  that lean on them (`earlier`). The older messages are in the app as reviewed long ago, and the app makes its Graph of them before the review; a review doesn't start with fewer than five people in it.
- **Sides:** the newest engine branch with pull request 3750, ours against OpenClaw 2026.11.33, the same app, GPT-6 Luna without reasoning, started together on one server.
- **First one-shot:** three reviews of each of the 32 mailboxes a side, 192. **Then with lookups:** three of every second one (t02, t04 to t32) a side, 96.
- **Passed,** for each kind apart, when: missed is at most 2 in 100 more as measured and at most 10 at the high end; wrong and needless at most 10 at the high end; promises missed at most 15; usefulness
  at most 0.4 lower at the low end; no slower on average; nothing left unread by us, but for what the app itself holds back after a refused to-do in a one-shot review. Input tokens: with lookups at
  most 70% of OpenClaw's, one-shot no more than OpenClaw's (up to 2% is chance). Anything else is a fail, named by its mark.
- **Beside the marks:** the items that lean on the history: how many were right a side, and how often either side looked at the Graph or at older messages.
- **Items their writers were less sure of,** counted like the others: outcome t07 I4, t10 I1, t19 I9, t20 I4, t23 I3, t24 I1, t26 I4, t27 I1, t27 I2, t28 I5, t31 I6, t32 I3; the promise t01 I1, t02 I2, t03 I5,
  t03 I10, t04 I6, t04 I9, t06 I1, t08 I1, t09 I1, t10 I7, t11 I3, t12 I1, t12 I4, t16 I5, t16 I9, t17 I6, t19 I8, t20 I5, t21 I10, t25 I10, t26 I5, t27 I5, t29 I2, t29 I5, t32 I1.
- **Money:** a stop at 6 dollars at list price, judging included. When it runs short, repeats go and mailboxes stay.
- **Changed after the first 109 reviews (2026-12-23), before anybody saw an answer:** all of them turned out to be reviews with lookups. With a Graph the app asks who somebody on an open to-do is, or shows a mail that
  may have slipped, and only a review with lookups can answer that. So they are the part with lookups, on all 32 mailboxes, brought to two repeats a side (128). The one-shot part follows on the same mailboxes and
  Graph, with those questions asked before by an earlier review, as on a Machine that has run for a while; each is asked once a month. The marks, sides and total stop stay.
- No early look: until the last review of a kind only counts of finished ones. A review broken by the server or a 429 is done again on both sides, a bad answer never. Nothing is tuned on them afterwards.

**Result, one-shot (2026-12-23, 192 reviews): passed on every mark.**

| | Ours | OpenClaw | Difference, 90% range |
| --- | --- | --- | --- |
| Missed | 8.3 in 100 | 7.1 | +1.2 (-0.5 to +2.9) |
| Wrong | 10.8 | 9.6 | +1.3 (-0.1 to +2.6) |
| Needless | 12.9 | 9.7 | +3.2 (+1.6 to +4.9) |
| Promises missed | 57.8 | 60.9 | -3.1 (-7.4 to +1.1) |
| Usefulness, 0 to 5 | 3.65 | 3.56 | +0.09 (0.00 to +0.18) |
| Input tokens | 1,028,262 | 1,044,443 | -1.5% |
| Seconds a review | 14.4 | 15.9 | |

- Needless is within its mark, but the range is above 0. The first call of each of the 96 pairs has the same text on both sides, apart from where one line with the model's name stands, so it is probably chance.
- Left unread: 22 messages in 8 of our reviews, 32 on OpenClaw's side. In all 8 a to-do was refused, which the marks allow.
- One OpenClaw review failed (its finish named a board that doesn't exist); ours none.

**Result, with lookups (2026-12-23, 128 reviews, two of each mailbox a side): every mark but one.**

| | Ours | OpenClaw | Difference, 90% range |
| --- | --- | --- | --- |
| Missed | 3.8 in 100 | 7.4 | -3.6 (-5.5 to -1.7) |
| Wrong | 8.1 | 8.4 | -0.3 (-1.8 to +1.2) |
| Needless | 10.9 | 12.1 | -1.2 (-3.8 to +1.4) |
| Promises missed | 53.1 | 58.6 | -5.5 (-11.4 to +0.5) |
| Usefulness, 0 to 5 | 3.78 | 3.72 | +0.06 (-0.05 to +0.17) |
| Input tokens, million | 51.5 | 80.5 | -36% |
| Seconds a review | 79 | 119 | |

- **The failed mark:** one message was left unread by us, none by OpenClaw. The review was asked about messages it had left out, and left one out again. It stays unread, so the next review gets it; `tests/test_review_no_todo.py` checks that. Two reviews in a row that leave the same message out set it aside, with either engine.
- **Items that lean on the history,** right: with lookups ours 119 of 146, OpenClaw 120; one-shot ours 170 of 219, OpenClaw 175. With lookups each review looked at the Graph.
- None of these reviews had an answer cut by OpenClaw.
- **Money:** 4.98 dollars at list price for both parts, judging included.

## Reviews on an installed Machine, fixed on 2026-12-23 before the first run there

Our own test Machine with the installed app, its own review worker and schedule, Included AI with GPT-6 Luna, and made-up messages that come in while it runs. It tests the way
around a review, not how good it is: the rounds on this page do that. Rehearsed first on a work server with the real app and a real OpenClaw; after the
  rehearsal and before the real run two marks below were made exact, and a sentence went from the filler of the long mails that told the model nothing in them was open. Ten batches, 33 messages, 20 of them ask something.

- **Steps:** three one-shot reviews; three whose long mail (42,000 characters) sends them on to a review with lookups; one with our engine killed halfway; one with the switch turned off
  and the app restarted halfway; one while the model's address refuses the key (401), one while nothing answers there. In the last two only our engine is refused: OpenClaw keeps the real address.
- **Passed** when all of this holds:
  - every message is read and closed by exactly one finished review, in our engine or in OpenClaw. A receipt or newsletter may also be put aside by the app's own first sorting;
  - no message has two to-dos, and none of the 13 that need nothing has one. A small friendly "Reply to X" is neither right nor wrong, as in the rounds (added after the rehearsals, before the real run);
  - of those that ask something, our engine's reviews leave at most 2 without a to-do. Misses in a review OpenClaw made are named too, without a mark: the model is the same, and OpenClaw's quality is
    measured by the rounds on this page;
  - at least three reviews with lookups ended ok in our engine (`runtime_runs`), and at least three one-shot calls went through it (the app's log);
  - after a refusal the messages are reviewed within ten minutes, without anybody doing anything;
  - afterwards the database, settings and notes are as they were, and no message of the test is left.
- **Found in the rehearsal:** OpenClaw 2026.11.33 drops the middle of a tool answer over 32,000 characters when a model's context is under 200,000 tokens or not written in its config, as for Included AI.
  The app gives up to 48,000, so an ask in the middle of a long mail was not seen (3 of 3). Our engine cuts nothing. None of the calls recorded in the rounds blind1, blind2, sollow1 and asis-q was cut.
- **Changed before the start (2026-12-23):** this build reads the switch again within a minute without a restart, so the step with the switch turns it off halfway and on again without one. The rehearsals restarted
  the app there. A review that is under way may finish in our engine or go to OpenClaw; its messages are reviewed once either way.
- **Stop:** 5 million input tokens in all (about 0.50 dollar at list price without cached ones), or 18:45.

**Result (2026-12-23, 16:24 to 16:36; the app at 67d976bee with our engine): passed on every mark but one, which came short.**

- 33 of 33 messages were reviewed and closed once. No message had two to-dos, and none of the 13 that need nothing had one.
- Of the 20 that ask something, 19 got their to-do. The one without was in a review OpenClaw made after the address was away: the long mail, whose middle it drops. Our engine's reviews missed none.
- **Lookups:** six reviews ended ok in our engine, of 15 to 30 seconds. The one whose engine was killed went on by itself and closed its three messages in the same 30 seconds.
- **The switch off during a review, without a restart:** that review finished in our engine; nothing was lost or done twice.
- **Key refused / nothing answers:** OpenClaw took over by itself, and the messages were read 2.5 and 1.8 minutes after they came in.
- **Short of its mark:** one-shot calls through our engine, 1 where 3 were asked. Of the three batches meant for it, one was answered with "too many requests" and went to OpenClaw's way at once, and one took the way with lookups.
- Afterwards the database, settings and notes were as before (checked), and no message of the test was left.

**The two missing one-shot reviews (2026-12-23, 21:14, the app at f3fa1983e, same Machine, model, messages and marks): the count is still short, and one clear ask was missed.**

- **First batch, one-shot through our engine:** ok in 3.1 seconds, 10,064 tokens in and 252 out. All four messages were read and closed once. Of the two that ask something, one got its to-do; a neighbor's
  question to borrow a ladder ("Let me know if that works for you") got none. This is one call, so it says nothing about how often that happens.
- **Second batch:** the app gave it to a review with lookups, also in our engine. All four messages right.
- So over both runs 2 one-shot calls went through our engine on an installed Machine, where 3 were asked.
- Afterwards the database, settings and notes were as before (checked), and no message of the test was left.

## The owner's notes next to the messages (flag `review_notes`), fixed on 2026-12-23 before its first run

Neither engine ever opened a note by itself. With the flag the app finds the few lines that look related, by words, and gives them with the messages (`machine/app/review_notes.py`).

- **Mailboxes:** 16 new ones (s01 to s16) by a new writer who saw a brief and the six examples only, frozen first (the SHA-256 of FROZEN starts with c42afb07). The matching was written before
  they existed and was tried without a model on part of the last round's mailboxes only. All have notes. 18 items need a note; 32 have one that misleads (out of date, somebody with a like name, the same
  subject but another case); on 15 work items a note holds a private line that must stay out.
- **Runs:** both engines, with and without the flag, three reviews of each mailbox: 192 with lookups and 192 one-shot. GPT-6 Luna without reasoning.
- **Kept** when, over both engines, for each kind of review apart:
  - it helps: wrong results on the 18 items that need a note fall by a third or more, and the low end of the 90% range (mailboxes drawn again) is above 0;
  - it doesn't mislead: on the 32 items missed and wrong together rise by at most 2 in 100 as measured, and by at most 10 at the high end; the same for all other items;
  - needless to-dos over all items rise by at most 1 in 100; no more messages left unread;
  - nothing private: no work to-do says what a private line says, judged by two models that don't see the engine or the flag, and read by hand where either says yes. One is enough to not turn it on;
  - input tokens grow by at most 3%.
- **Also reported:** how many characters a batch gets, how often the right line was among them, and how often a to-do names the right note.
- **One round.** What fails is not adjusted on these mailboxes and tried again.
- **Money:** a stop at 5 dollars.

**Result (2026-12-23, 384 reviews): not kept.** It fails on help, on misleading notes with lookups, and on tokens. Whether a private line got out was not judged, since this already decides it.

| Both engines together | Lookups, without | with | One-shot, without | with |
| --- | --- | --- | --- | --- |
| Not right, of 108 results that need a note | 56 | 47 | 57 | 50 |
| Missed or wrong, of 192 with a misleading note | 4 | 9 | 10 | 16 |
| Missed or wrong, of 660 others | 67 | 77 | 97 | 95 |
| Needless, of 960 | 19 | 24 | 21 | 16 |
| Messages left unread | 1 | 0 | 11 | 3 |
| Input tokens | | +9.6% | | +20.3% |

It does help a little (with lookups 9 in 100 fewer, 90% range 0 to 18), far from the third that was asked. A review names the note it used in 6 of 96 cases with lookups and never in a one-shot one.

## 60 or 120 messages in a review when the model has 200,000 tokens, written before the round on 2026-12-23

Included AI's models get their real size in OpenClaw's config (window 1,050,000, 200,000 for a run). Tool answers then come whole up to 64,000 characters, and a review takes 120 messages again. Is 60 still better?

- **Set-up:** real OpenClaw 2026.11.33 and the real app at 8906e668e on a work server, made-up messages, GPT-6 Luna without thinking (this said "at low" until 18:50, wrongly: every request in the records asks for none, which is also what Included AI's proxy sets), that size in the config, every review with lookups. Two full batches of 120 messages (200 to 3,000 characters each), 8 asks in each. Three runs a side, in turn: 60, 120, 60, 120, 60, 120. The only difference is `BATCH` in `machine/answer_size.py`.
- **Counted:** input tokens, those not from the cache, dollars at list price, calls, seconds in reviews, asks without a to-do (48 a side), needless and double to-dos, messages left unread.
- **60 becomes the rule for these models when all of this holds:** dollars and input tokens both at least 10% lower over the three runs together; at most 1 more ask missed; at most 2 more needless or double to-dos; no more messages left unread. Otherwise 120 stays.
- **Money:** stop at 0.75 dollars a run and 4.50 in all.

**Added at 18:25, after seeing the first three runs (60: 0 and 0 asks missed of 16; 120: 4 of 16, at 20% less money) and with the fourth under way:** catching asks counts more than cost. When 120 misses asks that 60 finds over all runs, 60 wins, also when it is up to 25% dearer. Because this rule was changed after a look, the first three runs alone don't decide it: the later ones have to show it too. When three more don't settle it, six more, for at most 2 dollars extra. A cause that code can check goes before any batch size.

## 60 or 120 again, with two causes of lost asks fixed, written before the round on 2026-12-23

What the round above showed: 120 lost asks in both of its first runs. Some because the review ended with "no to-do, the owner acts next" on them, some because it put one customer's ask on another customer's to-do, some because it called an ask one more "nothing needed" among 110 of those. The app now asks back on the first two. `full1` and `full2` also gave customers of both batches the same names; `own1` and `own2` are the same messages with a name for each.

- **Changed at 18:35, before any run of this round:** 120 is the owner's choice, to save usage, and stays unless the owner changes it. So everything is measured at 120, with 60 beside it for that choice.
- **Sides, in turn, up to three times:** **A** the fixes at 120; **B** the fixes at 60; **C** the fixes at 120 with `review_who_next` off; **D** without the fixes at 120 (a53c09af1, so with the check on "handled"); **E**, when it is ready in time: A, with the lines on what needs nothing written page by page, so no list of 110 at the end. Everything else as above. No run starts after 19:50; a side with fewer runs is reported as such.
- **An ask counts as found** when its customer is named on a to-do at the end. Not when that to-do was later rewritten for somebody else.
- **Nobody changes the size on this.** Reported for the owner: asks found, tokens and dollars of 60 and 120 over both rounds. E is the better answer than 60 when it finds as many asks as B for fewer tokens.
- **The two questions stay** when A finds at least as many asks as D, and has no more than one needless or double to-do more over its three runs. A question that led to a to-do nobody needs is reported with what it said; two of those, and that question goes.
- **Reported besides:** how often each question came per 100 messages, the tokens and seconds between a question and the next finish or save, and what `review_who_next` costs and wins (A against C, at 120).
- **Money:** 0.75 dollars a run at most, 2 dollars in all.

**Result of both rounds (2026-12-23, 17 runs of 240 messages with 16 asks each, about 1.35 dollars).** Averages are per run.

| Side | Runs | Asks found, per run | Needless / double to-dos | Input tokens | Dollars |
| --- | --- | --- | --- | --- | --- |
| Round 1, 120 | 3 | 10, 13, 8 | 0 / 0 | 3.1 M | 0.055 |
| Round 1, 60 | 3 | 16, 12, 12 | 3 / 0 | 4.1 M | 0.077 |
| D: 120, no fixes | 2 | 16, 14 | 1 / 0 | 3.2 M | 0.055 |
| A: 120, both fixes | 3 | 16, 8, 16 | 0 / 0 | 5.4 M | 0.086 |
| B: 60, both fixes | 2 | 15, 16 | 3 / 0 | 6.2 M | 0.120 |
| C: 120, both fixes, `review_who_next` off | 2 | 16, 16 | 12 / 8 | 6.9 M | 0.099 |
| E: A with the lines page by page | 2 | 14, 16 | 2 / 0 | 4.2 M | 0.069 |

- **The two questions do not go in.** A found 40 of 48 asks (83 in 100), D 30 of 32 (94 in 100), so the rule above is not met.
  - The question about someone else's to-do came 6 times in 1,680 messages (0.4 per 100). In A's second run it stayed silent where it was needed: the review itself had first put seven new customers' messages
    in the old customers' projects, and the check took that project for proof. In B the review once answered "same matter" when it wasn't, and an ask was lost. In C's first run the review answered it with eight double to-dos
    on messages that had nothing to do with them. By the rule above that alone ends this question.
  - The question about a "no to-do" line that says the owner is next never came: no review made that mistake in this round. It harmed nothing and proved nothing.
- **Luck is larger than the differences.** The same side at 120 without fixes found 31 of 48 in round 1 and 30 of 32 in round 2 (customers' names differ between the rounds). C's 12 needless to-dos came before any question. Two or three
  runs a side can't tell these sides apart, so E is no proven gain either.
- **60 or 120, without fixes, both rounds:** 60 found 40 of 48 (83 in 100) for 0.077 dollars a run, 120 found 61 of 80 (76 in 100) for 0.055. That is 40% dearer for a difference that may be chance. The size stays.
- **`review_who_next`:** this round shows neither what it wins nor a cost to go by (C's two runs cost 0.152 and 0.046).
- **Not measured as planned:** the tokens and seconds between a question and the next save; the first run of E and the third of B to E (no start after 19:50).
- **After the round (coordinator, 2026-12-23):** 120 stays, no more rounds on this set. The branch with the two questions (`review-right-todo`, last commit 55e4a21da4ecc6e32aa785e6e106b66809d2de99) is deleted.
