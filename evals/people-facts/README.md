# Does each fact about a person stand where it belongs?

The sorting pass (`machine/people/fact_sort.py`, `people_facts_sorted`) reads the facts on people's pages: health and food first, how to
write to someone apart, an account number to Contact, trivia off the page, and which two say the same or contradict each other.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/people-facts/run.py --model gpt-6-luna

`facts.json` is made up: 100 facts about 20 people (family, friends, colleagues, customers) in 8 languages. The bar: 95 of 100 right and
none absurd (what counts as absurd is in `run.py`). One run is about 7,000 tokens.

On 2026-12-28 GPT-6 Luna, thinking a little, got 98 or 99 of 100 in five runs, with all 5 doubles and all 4 contradictions found and none
wrong. **"None absurd" was not met:** each run had one or two. Every time a customer who "always wants quotes as PDF" went under how to
write to them, which can be defended; now and then a discount left the page or "doesn't drink alcohol" wasn't put with food.

Two short additions to the prompt are for the last two. They were measured once, on `facts-fresh.json`: 40 facts about 8 people in 8 languages,
written by someone who had not seen the prompt. 39 of 40 right, both doubles and both contradictions found. The miss counts as absurd: "her card
saved in the payment portal ends in 4082" was read as an account number; with so few digits it stays in the list as it is. Write new facts for the next change
of the prompt: these have been seen now.
