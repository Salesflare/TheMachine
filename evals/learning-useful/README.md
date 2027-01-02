# Is what is learned worth knowing?

60 made-up messages and AI-chat turns of one person (English, Dutch, German, French and Spanish), 20 for each way in: an ordinary pass over new messages
(`history_notes`), older messages and AI chats (`assistant learn older`). 31 say something worth knowing later; the others are what anyone would guess ("I use my
laptop for work") or served one moment. `cases.json` also says of each useful one whether its note may end in "that may have changed since". Written by the
author of the change, who knew the code, after the prompts were changed and before any run; frozen by its hash in `run.py`.

    python3 evals/learning-useful/run.py --price      # what a round takes; no model is asked
    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-useful/run.py --model gpt-6-luna --rounds 3 --spend spend.json --out x.json

`--old` takes a folder with another `history_notes.py`, for a before. The bar: 8 of 10 kept notes are useful, in each way in.

## Result

Not run with a model yet.
