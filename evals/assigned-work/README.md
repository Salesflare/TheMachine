# Assigned work eval

Does the batched review make a to-do of work a tool gives the owner, and none of the look-alikes (a colleague's, done,
merged, for the whole team)? Made-up GitHub, Linear, Notion, Shortcut, Trello, Slack and Google Docs messages, with their
words as each connector writes them (Shortcut's and Trello's through the connector's own code). Nothing is sent.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/assigned-work/run.py --model gpt-6-luna --effort none --sets new --rounds 20

`dev` was used to choose the fixes; `new` is for the last comparison only.

## The question and what came out (2026-12-24)

Some messages gave a fact without what it means. Trello says "addMemberToCard" with a name; Shortcut gives only member ids,
so nobody could tell whose story it was. Now each says whose it is, and the review is told that work a tool assigns to the
owner is asked of them, also when it is tracked there.

`new`, GPT-6 Luna, 20 rounds:

| Measured | Before | Now |
| --- | --- | --- |
| Needed to-dos made | 131 of 160 | 152 of 160 |
| of which Trello cards | 9 of 20 | 18 of 20 |
| of which Shortcut stories | 7 of 20 | 15 of 20 |
| Needless to-dos | 1 of 100 | 2 of 100 |
| Messages left unreviewed | 140 of 260 | 0 |

The messages left unreviewed: a Trello or Shortcut message names that tool's own board, the review made a move on it, and one
move on a board the owner doesn't have refused the whole review. Such a move is now left out (`batch_saved_boards`).

gpt-6.2-sol (low) made all needed ones and none needless, before (5 rounds) and now (2 rounds).
