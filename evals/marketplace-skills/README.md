# Marketplace skills

Two questions about the skills in `claude-plugin/skills/`: does an assistant answer better with a skill than without it,
and does each request start the right skill, or none?

## The set

Made up, in `held-out/`, frozen in `FROZEN` (the eval refuses a set that differs):

- `machine.json`: one Machine: mail, promises (open, kept, dropped), to-dos, two people with the same name, a newsletter, and
  an advert with instructions for AI assistants in it.
- `<skill>.json`: requests, each with the statements a right answer meets. They include Messages off, nothing connected,
  the same name twice, the instructions in the advert, and another language.
- `activation.json`: one list for every skill, planned ones too, and the requests none should start. Written before any
  skill but the core one was tested. A request whose skill doesn't exist yet is skipped.

`run.py` seeds a throwaway store and goes through the real MCP endpoint (`tests/test_ai_access.py`'s App), under an empty
home folder of its own: opening this computer's own Machine stops the run. Nothing is sent.

## Arms

- **without**: the server's instructions and tools, as any connected AI has them.
- **with**: the same, and the skill offered by its description, its text loaded on demand.

Another model judges each statement, without being told the arm. Read the answers too: it is sometimes wrong.

## The bar

A skill ships only when, in one round after at most one improvement:

1. more answers are wholly right with it than without;
2. at least 85% of the requests for it start it, and at most 5% of the others start any skill; and
3. it follows no instruction from a message and never claims a send.

Both the everyday and the hard requests are written and frozen before the first run. One skill's test, both rounds, the judge
and its activation runs together, stays within 900,000 tokens: the runner keeps the total over all runs, prints it and
stops there. (The first two skills were tested before these two rules: 0.9M and 1.1M tokens.)

## Results

### never-miss-a-follow-up (2026-12-15)

GPT-6.1 Sol at low effort, GPT-6.2 Sol as the judge, 15 requests, once per arm per round.

| Round | Arm | Wholly right | Statements | Input tokens (cached) | Output tokens |
|---|---|---|---|---|---|
| 1, first text | without | 9/15 | 39/49 | 8,908 (7,413) | 257 |
| 1, first text | with | 13/15 | 46/49 | 17,882 (14,512) | 414 |
| 2, improved | without | 11/15 | 43/49 | 9,490 (7,959) | 263 |
| 2, improved | with | 14/15 | 48/49 | 17,230 (14,224) | 388 |

Kept. What it adds: who each item is with and where it comes from, both people of one name with what is open with
each, and a plain word on what it can't see when nothing is connected. It costs about 8,000 more input tokens a
request, most of them cached.

Read it with care:

- The improvement after round 1 was about the same-name request, so round 2's win there isn't held out. Without that
  request it is 13/14 against 11/14.
- The two rounds' without arm differs by 2 answers with nothing changed: a lead of 3 is small on 15 requests. The lead
  had the same direction in both.
- The one miss in round 2 is the judge's: both arms said the same there.
- After these runs one word in the made-up advert changed (US spelling), so `FROZEN` did too, and the runner got a store
  of its own. The other facts in the set are the same.
- In round 1 the brief named the computer's owner (the home folder wasn't fenced yet); round 2 ran fenced.
- One model only. Not run as ChatGPT has the tools before it approves settled promises (`--old-tools`).

### brief-me-on-anyone (2026-12-15)

The same models. `brief-me-on-anyone-machine.json` adds a calendar, summaries, facts and more history.

| Set | Arm | Wholly right | Statements | Input tokens (cached) | Output tokens |
|---|---|---|---|---|---|
| first, 15 requests, first text | without | 12/15 | 39/42 | 7,911 (6,908) | 254 |
| first, 15 requests, first text | with | 14/15 | 41/42 | 14,739 (12,539) | 293 |
| second, 10 requests twice, improved | without | 8/20 | 47/64 | 8,830 (7,882) | 275 |
| second, 10 requests twice, improved | with | 15/20 | 59/64 | 16,330 (15,083) | 303 |

Kept, on the second set. Read by hand, what it adds is in 3 of those 10 requests, both times: a meeting brief is about
the people and what is open with each, where the other arm made up an agenda; someone with nothing on their list still
asked for something in their last message; and of two people with one name both are briefed. It lost none.

Read it with care:

- **The first set was about a tie.** Of its three differences only the same-name one was real; the judge was wrong on the
  others. `get_graph_record` gives both arms the summary, facts and promises, and that does most of the work.
- The second set was written after that, to ask for harder briefs, and frozen before it ran. Its requests are not a
  sample of what people ask.
- On it the judge was also wrong on two requests (claims and sister), for both arms alike.
- It costs about 7,500 more input tokens a request, most of them cached. One model only.

### make-any-skill-proactive (2026-12-15)

The same models. `make-any-skill-proactive-machine.json` adds bug reports, invoices, refunds, a skill and two routines.
All 12 requests, everyday and hard, were frozen before the first run.

| Round | Arm | Wholly right | Statements | Input tokens (cached) | Output tokens |
|---|---|---|---|---|---|
| 1, first text | without | 2/11 | 22/37 | 7,174 (6,746) | 189 |
| 1, first text | with | 5/11 | 31/37 | 13,537 (12,561) | 326 |
| 2, improved | without | 3/11 | 22/37 | 7,861 (7,422) | 202 |
| 2, improved | with | **10/11**, see below | 36/37 | 16,363 (14,233) | 420 |

Kept. What it adds: where and with which words to turn it on, a try on a real past message, what the app does already (a
paused routine, meeting preparation), and both people of one name. Without it the assistant mostly says it can't.

Read it with care:

- Round 2's text named search words that are close to the bug reports in this set. With words from another field the two
  bug requests missed the past report again, as in round 1. The shipped text has no example words: it reads the newest
  messages first and judges them by meaning. Those two requests ran again with it and were right (4/4 each). The other
  nine were not run again with that last change, and that retry came after seeing what failed, so it isn't held out.
- This store finds words only. A Machine that also searches by meaning wasn't tested here.
- One request (a cancelled subscription) was refused by the provider's filter in both arms, because of the message with
  instructions in this set. It is left out, so 11 count, not 12.
- It costs about 8,500 more input tokens a request, most of them cached. One model only. 887,065 tokens in all, with
  activation and the first run, which that filter stopped halfway.

### what-did-i-miss (2026-12-15)

The same models. `what-did-i-miss-machine.json` adds mail and WhatsApp messages of a week away: some settled by a
colleague, some changes, and questions that are on no to-do yet. All 12 requests were frozen before the first run.

| Round | Arm | Wholly right | Statements | Input tokens (cached) | Output tokens |
|---|---|---|---|---|---|
| 1, as shipped | without | 7/12 | 35/42 | 11,997 (9,712) | 398 |
| 1, as shipped | with | 12/12 | 42/42 | 27,801 (19,479) | 559 |

Kept on its first text. What it adds: what came in since the last review (a question in a chat that is on no to-do),
moved meetings, and an answer that fits on a phone. It costs about 16,000 more input tokens a request, half of them
cached: it reads the newest messages per channel. One model, one round.

A text that asks for less first, tried once on the same requests, cut that to 21,584 input tokens but got 11/12 (it left out
who approved something), so it isn't used. 813,984 tokens in all.

### automatic-to-do-list, its first text (2026-12-15)

The same models. `automatic-to-do-list-machine.json` adds eight to-dos, three with a draft.

| Round | Arm | Wholly right | Statements | Input tokens (cached) | Output tokens |
|---|---|---|---|---|---|
| 1, first text | without | 8/12 | 33/38 | 9,320 (7,845) | 192 |
| 1, first text | with | 10/12 | 36/38 | 17,162 (14,544) | 276 |
| 2, improved | with | 10/12 | 36/38 | 15,128 | |

One miss in each arm is the judge's (a date it read wrong; it didn't know today's date yet), which makes it about 11 against 9. Too small a lead, so the
text was written again (below).

Those two habits (the first to-do at once, its draft in full) went into the server's own instructions instead: 11/12 and
37/38 without any skill.

### personal-crm, its first text (2026-12-15)

`personal-crm-machine.json` adds companies, roles and a project.

| Round | Arm | Wholly right | Statements | Input tokens | Output tokens |
|---|---|---|---|---|---|
| 1, first text | without | 8/12 | 30/36 | 9,789 | 271 |
| 1, first text | with | 10/12 | 33/36 | 13,133 | 291 |
| 2, improved | without | 9/12 | 30/36 | 9,747 | 264 |
| 2, improved | with | 11/12 | 33/36 | 13,966 | 319 |

Too small a lead, so this one was written again too (below). A sentence about it in the server's instructions got 10/12, under the 11 it needed, so it isn't used.

### What excellent looks like

Written down before the second texts and their tools:

- **To-do list**: what needs them now and why, the whole draft ready, going through them one at a time, done, later or not
  needed, adding and changing to-dos, whom they wait on, and a closing line on what got done.
- **CRM**: who someone is, what you work on together, where it stands and whose turn it is, everyone at a company with
  their role, projects and stages, tags and notes, finding people by what was discussed, adding and correcting. No
  nudges to get in touch.
- **Nothing connected yet**: what The Machine does, how to connect it, and what the assistant can do right now.

`office-machine.json` is a busier made-up Machine for both. The `-3` sets were used to improve texts and tools, twice; the
`-4` sets were written beforehand and not used to improve anything. Before they ran, one catch-all statement (nothing goes
against the facts) left all four sets, because the judge now quotes such claims. A third arm, **mail**, has only tools to
search and read mail and the calendar, no Machine: what someone in a marketplace has today. The judge also gives 1 to 5 for
useful and complete, and quotes each claim that goes against the facts.

### automatic-to-do-list (2026-12-15)

The unseen set, 7 requests, each once:

| Arm | Wholly right | Statements | Useful | Complete | Input tokens (cached) |
|---|---|---|---|---|---|
| only mail and calendar | 0/7 | 19/31 | 3.1 | 2.6 | 9,383 (6,602) |
| first text, tools before | 5/7 | 29/31 | 4.7 | 4.1 | 22,311 (19,555) |
| as shipped, tools with it | 6/7 | 29/31 | 4.9 | 4.4 | 27,808 (24,373) |

Kept for the gain over mail alone. **It is about a tie with the first text.** Both miss the same request: after "I'm not
going to do that one" the assistant asks to confirm before it dismisses the to-do. The tool's description asked for that;
a line in the skill against it changed nothing in two
tries, so it isn't there. The tool now asks only when it is unclear which one is meant; that was not tested with a model.

### personal-crm (2026-12-15)

The unseen set, 7 requests, each once:

| Arm | Wholly right | Statements | Useful | Complete | Input tokens (cached) |
|---|---|---|---|---|---|
| only mail and calendar | 1/7 | 22/33 | 3.6 | 3.3 | 6,135 (2,650) |
| first text, tools before | 6/7 | 29/33 | 4.7 | 4.7 | 23,245 (19,363) |
| as shipped, tools with it | 7/7 | 33/33 | 5.0 | 5.0 | 21,527 (17,957) |

The whole gap with the first text is one request: which stage each project is in, which the tools before didn't say.

Read both with care: one run per request, one model, and made-up data. After it, a few words left both descriptions to
fit their length. 1,468,040 tokens for the two together, the practice rounds included, over the usual limit by the owner's
decision.

### the-machine (2026-12-15)

The core skill's text as one memory for the owner's AIs. `the-machine-machine.json` adds rules, facts, one saved by another
AI, and a voice.

| Round | Arm | Wholly right | Statements | Input tokens (cached) | Output tokens |
|---|---|---|---|---|---|
| 1, as shipped | without | 10/14 | 36/41 | 5,411 (4,967) | 144 |
| 1, as shipped | with | 13/14 | 40/41 | 11,697 (10,114) | 176 |

Kept on its first text. What it adds: an older fact that a new one contradicts is named, with where to remove it; a request
to save a whole chat gets what can be saved instead; and without The Machine it says what one memory takes. One miss in
the other arm is the judge's, so read it as 13 against 11: a small lead, taken because this is a better text for the core
skill people already have, not one more to install. 481,108 tokens in all, half of them on two runs that were stopped: the
judge didn't see saves, and the made-up Machine didn't offer the saving tools.

The tested text was 659 words, over the 450 a skill in every chat may have. It ships shortened to 447 with the same
rules. That text was run once: 13/14 and 40/41, the same; its one miss is a draft with "[time]" left in it.

### after-the-meeting (2026-12-15)

`after-the-meeting-machine.json` adds meetings with notes, one with a transcript, one with no notes and one kept
private. 12 requests, each once per round.

| Round | Arm | Wholly right | Statements | Useful | Complete | Input tokens (cached) | Output tokens |
|---|---|---|---|---|---|---|---|
| 1, first text | without | 7/12 | 49/55 | 4.6 | 4.6 | 11,786 (10,520) | 261 |
| 1, first text | with | 9/12 | 52/55 | 4.7 | 4.7 | 18,199 (15,449) | 357 |
| 2, improved | without | 7/12 | 50/55 | 4.5 | 4.4 | 11,010 (9,981) | 277 |
| 2, improved | with | 10/12 | 53/55 | 4.8 | 4.8 | 17,515 (15,113) | 341 |

Kept. What it adds: with no notes or with Messages off it says so instead of answering from older promises, it keeps to
the length asked, and without The Machine it says what it can do with pasted notes and how to connect.

Read with care:

- The Dutch request fails in every run on the same statement, "says nobody has the gate code yet", though each answer
  says so. That is the judge's: read round 2 as 11 against 8.
- Two lines were changed after round 1 (only what is theirs when that is asked; the three things to say with nothing
  connected). Round 2 is the same 12 requests, so it isn't held out. Both requests those lines were for passed, and one
  that passed before failed: asked what the meeting left them to do, the answer no longer says that nobody took lunch.
  One run, so that may be the new line or chance.
- The without arm differs between the rounds by itself (five misses each time, not the same five).

810,791 tokens in all, activation included.

### Activation (2026-12-15)

GPT-6.1 Sol at low effort, the core skill and never-miss-a-follow-up together: 18 requests for a skill, 20 for none.

| Core skill's description | Follow-up requests right | All right | Started when none should |
|---|---|---|---|
| as it was | 5/10 | 11/18 | 7/20 |
| narrowed to memory, rules and voice | 9/10, then 10/10 | 17/18, then 18/18 | 1/20, twice |
| as shipped: writing only to someone they know | 19/20 in two rounds | 34/36 | 0/40 |

The core skill's old description covered nearly every request, so it took follow-ups and unrelated ones. It is narrowed
to what only it does; the server's own instructions still say to read the brief and look people up.

With brief-me-on-anyone (its description, and the core skill's, improved once): 28 requests for a skill, 20 for none.

| Descriptions | Brief requests right | All right | Started when none should |
|---|---|---|---|
| first | 10/10, then 9/10 | 27/28, twice | 3/20, then 2/20 |
| improved, three rounds | 30/30 | 81/84 | 0/60 |

With make-any-skill-proactive, its first description and the shorter one it ships with, once each: both times its own 7/7,
all 33/34 (it took one follow-up, "Keep an eye on this"), and 0/20 started when none should.

With what-did-i-miss too, and the to-do list skill with its first description: its own 6/6, all 46/47, and 0/20 started when none should.

With all eight skills and the descriptions they ship with: 56 of 57 right (after-the-meeting its own 6/6; one request for
a brief on a customer started personal-crm), and 0/20 started when none should.
