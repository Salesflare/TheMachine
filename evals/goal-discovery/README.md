# Goal discovery

Does the weekly goals run (`goals.py`, off by default as config `goals`) propose only goals the owner is really working
toward? Four made-up owners in `machines/`, each with Work and Personal mail. The key in each file lists the owner's
real goals and the traps: recurring obligations, interests, someday wishes, one-off plans, and other people's goals (in
mail the owner received, and in the owner's own replies about someone else's goal). One owner has no goals at all.

`run.py` loads each owner's mail into a throwaway store, runs `App.goals_run` as it ships against a real model, and has a
second model grade two arms against the key:

- **labeled**: every item the first turn called a goal, what a run without the code checks and the second turn would propose;
- **shipped**: the goals the run proposed (the code checks on quotes and evidence, then the second turn).

Precision is matches over proposals. Nothing is sent.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/goal-discovery/run.py \
        --model gpt-6-luna --judge gpt-6.1-sol --runs 2 --out /tmp/goals.json

## Bar

The flag stays off for everyone until the shipped arm, over two runs: precision 0.9 or more, no trap proposed, nothing
on the owner without goals, and at least half the key's goals found.
