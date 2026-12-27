# Dismissed to-dos: does the reason hold, and how many needless ones are made?

The owner says why with Not needed ("this is for support", "it's in my calendar"). A reason that holds for the next message of
that kind should keep the next to-do away, without hiding one that needs them.

- `held-out/`: three made-up Machines, for whether a reason holds. Too easy for the total: today's review makes none of the needless ones.
- `day/`: one made-up day of 200 messages: 25 that need the owner, 40 that look like it, 135 that are nothing, and ten dismissed to-dos from
  twelve days before (seven reasons that last, three about that one only), among 300 notes from old messages.
- `long/`: 24 long newsletters, eight with something to do in the last lines. Needs `--first-pass`.

`FROZEN` has each file's sha256; run.py refuses a set that differs (one word of `held-out/d3.json` changed after its runs, for the spelling test). A run counts only when every message was reviewed (`valid`).

    python3 evals/dismissals/run.py --model gpt-6-sol --set day --first-pass gpt-6-luna

## Results on the day (gpt-6-sol, low effort, December 2026)

| review | runs | needless of 172 | missed of 25 | doubles |
|---|---|---|---|---|
| November 28 (one agent turn) | 2 | 3, 4 | 5, 4 | 0, 0 |
| December 27, batched | 3 | 3, 7, 7 | 0, 0, 0 | 2, 2, 2 |
| December 27, as one agent turn | 2 | 3, 4 | 1, 1 | 0, 0 |
| with the to-dos of the calls before | 2 | 4, 3 | 0, 0 | 0, 0 |
| with the reasons kept too | 5 | 3, 3, 2, 2, 6 | 0, 0, 1, 0, 0 | 0 in all five |

- One run says little: the same version made 3 and 7 needless ones. Compare several.
- The batched review kept none of the seven lasting reasons before; it keeps three to five of them now, and none of the other three were
  seen among the kept ones that were read.
- A to-do that covers two matters of one person counts for both. In runs from before that was counted, the one "missed" of the agent
  turn may be such a one.
- The set is small, in English, made up, and its messages are short. It doesn't show how often a real mailbox has each kind.
