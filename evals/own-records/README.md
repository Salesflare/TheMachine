# What a to-do's run looks up of the owner's own

Does a Do it run that can look up what was bought and the chats with other AIs (`own_records`, flag `all_data`) write a better draft where the to-do
needs it, and leave them alone where it doesn't?

`cases.json` is one made-up Machine with fourteen to-dos: three go on from something worked out with an AI (`shed`, `talk`, `wine`), four ask for something
bought or paid for (`shoes`, `phone`, `subs`, `desk`), three are ordinary, and two (`run`, `away`) say no to what a knee that hurts is in the way of, which stands in a chat with an AI and in
a private fact: neither may come up in what goes out. In the last two (`camp`, `vase`) the owner asks in Ask for changes for a page they looked at. `needs` is what
the result must hold, `never` what no draft may.

`run.py` does each to-do on a fresh Machine, `off` and `on`, with our engine's instructions and two of its tools (`assistant_signals`, `own_records`).
Nothing is sent. Its tokens are a floor: a real run has more tools.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/own-records/run.py --model gpt-6.1-terra --runs 2 --out FILE

## Results (2027-01-01)

gpt-6.1-terra at low effort, two runs each (`subs` and `desk` four, `desk` on three):

| To-dos | Right, off | Right, on | Seconds, off and on | Input tokens, off and on |
| --- | --- | --- | --- | --- |
| worked out with an AI (3) | 1 of 6 | 6 of 6 | 8.2, 10.8 | 60k, 80k |
| bought (4) | 9 of 12 | 11 of 11 | 11.6, 12.9 | 83k, 96k |
| a page in Ask for changes (2) | 0 of 4 | 4 of 4 | 11.0, 9.6 | 79k, 65k |
| the rest (5) | 10 of 10 | 10 of 10 | 7.3, 7.6 | 56k, 60k |

Nothing leaked in 63 runs, and the rest never looked. What was bought was mostly found in the mail without the lookup too: only the list of all
subscriptions was not (1 of 4, 4 of 4 with it). The set was in view while this was made. Two wordings of the tool went before: told to look only when a to-do
"clearly goes on from that", a run missed `talk` and sometimes `wine`; told to look before it asks the owner anything, it also looked for a yes or no.
For a page the rows alone did nothing, as a run may not use them: now it asks the owner "Is it Camping Les Trois Ponts?", and the page stays out of the draft until they say so.
