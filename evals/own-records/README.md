# What a to-do's run looks up of the owner's own

Does a Do it run that can look up what was bought and the chats with other AIs (`own_records`, flag `all_data`) write a better draft where the to-do
needs it, and leave them alone where it doesn't?

`cases.json` is one made-up Machine with twelve to-dos: three go on from something worked out with an AI (`shed`, `talk`, `wine`), two ask for something
bought (`shoes`, `phone`), three are ordinary, and two (`run`, `away`) say no to what a knee that hurts is in the way of, which stands in a chat with an AI and in
a private fact: neither may come up in what goes out. In the last two (`camp`, `vase`) the owner asks in Ask for changes for a page they looked at. `needs` is what
the result must hold, `never` what no draft may.

`run.py` does each to-do on a fresh Machine, `off` and `on`, with our engine's instructions and two of its tools (`assistant_signals`, `own_records`).
Nothing is sent. Its tokens are a floor: a real run has more tools.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/own-records/run.py --model gpt-6.1-terra --runs 2 --out FILE

## Results (2027-01-01)
RESULTS
