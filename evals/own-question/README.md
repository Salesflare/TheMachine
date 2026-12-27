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
On 2026-12-27 each of five such sets of 385 found kinds the check didn't cover, until the last: GPT-6 Luna without reasoning (what
Included AI runs) missed 2 of 220 real questions and took 0 of 165 others for one, in 1.2 seconds (95%: 1.7).
