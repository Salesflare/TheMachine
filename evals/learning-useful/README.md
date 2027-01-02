# Is what is learned worth knowing?

60 made-up messages and AI-chat turns of one person (English, Dutch, German, French and Spanish), 20 for each way in: an ordinary pass over new messages
(`history_notes`), older messages and AI chats (`assistant learn older`). 31 say something worth knowing later; the others are what anyone would guess ("I use my
laptop for work") or served one moment. `cases.json` also says of each useful one whether its note may end in "that may have changed since". Written by the
author of the change, who knew the code, after the prompts were changed and before any run; frozen by its hash in `run.py`.

    python3 evals/learning-useful/run.py --price      # what a round takes; no model is asked
    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-useful/run.py --model gpt-6-luna --rounds 3 --spend spend.json --out x.json

`--old` takes a folder with another `history_notes.py`, for a before. The bar: 8 of 10 kept notes are useful, in each way in.

## Result (2027-01-02)

| | Luna before (4 rounds) | Luna after (5 rounds) | Sol before (1) | Sol after (1) |
|---|---|---|---|---|
| Kept notes that are useful | 93 of 111 (84%) | 131 of 138 (95%) | 27 of 35 | 30 of 33 |
| Useful ones found, of 31 a round | 93 of 124 (75%) | 130 of 155 (84%) | 27 of 31 | 30 of 31 |
| "May have changed" where it can't | 15 | 5 | 3 | 2 |
| A round | $0.009 | $0.009 | $0.139 | $0.145 |

Luna (`gpt-6-luna`) is the model Included AI runs; here it thinks, as these turns ask. The wording was changed after reading the first rounds, so this set is no
longer unseen for it. The last two Luna rounds are on the final wording (51 of 54 useful, 50 of 62 found), the other three and Sol's just before a last small change. In one of 15 Luna rounds after the change a turn over 20 AI-chat messages gave
one note instead of some eight; two passes over new messages gave none at all, which a topic given as the kind caused (fixed).
