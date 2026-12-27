# Did the voice ask this yes's own question?

A yes in Talk counts only for the draft's or step's own question, which the voice asks in its own words and in the owner's
language. The words settle most drafts (`talk_live.Talk.own_question`); what they leave open goes to the small model
(`machine/prompts/own_question.py`, `TalkSteps.talk_asked_it`). No answer is no yes: the question is asked again.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/own-question/check.py [--rounds 3]

`cases.json` is made up, for a reply by email, a WhatsApp message, a calendar event and a Linear issue, in the 11 languages Talk
speaks. The bar for drafts: under 3% of the real questions missed, and none of the others taken for one.

The model only fills in a checklist (`FITS`); code decides. It also writes the question in English, and that may hold only words from
one closed list (`WORDS`), so a kind of change nobody thought of still means "ask again". Never add a word there that can change when,
how, what or to whom.

Tune on the cases, then judge on sentences nobody tuned on: have them written anew (`--write`, or by hand) and add them afterwards.
On 2026-12-27 set after set of 385 from new writers found kinds the check didn't cover. On the last two, before they were tuned on,
GPT-6 Luna without reasoning (what Included AI runs) missed 30 and 33 of 220 real questions and took 0 and 1 of 165 others for one,
in 1.3 seconds (95%: 2.0). That is harder than life: of 57 times the real voice asked to send a draft in our recorded test rounds
(English, Dutch, French), 54 were recognized before a spoken email address was, and all 57 since; 44 by the words alone.

A draft in the prompt made the model write down the action instead of what was said ("Thursday morning" was gone, 3 of 165), so what
a question repeats of the draft is recognized by code (`_left_out`): a whole phrase of its subject or text, never one with a time,
an order, a form or a person in it.

Claude Haiku through Claude Code, one answer each: on three sets of 220 real questions it missed 12, 19 and 26, and took 0 of 605 others for one (2026-12-27).
