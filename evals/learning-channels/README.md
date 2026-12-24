# Learning from every channel

What `history_notes` keeps from the owner's own messages on Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X and
email. `cases.json`: four made-up Machines written apart by a separate writer that never saw the code, frozen before
the first run (sha256 `878baa68…58cd`): a small business on Slack, WhatsApp and email; a consultant on Teams,
LinkedIn, X and Telegram; a Dutch interior studio on WhatsApp, Signal, Slack and email; an email-only Machine as the
regression check. 114 messages, 98 of them the owner's, 34 lasting rules in the key, with one-offs, chit-chat, older
values a newer message changed, and other people's rules mixed in.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/learning-channels/run.py \
        --model gpt-6-luna --main main_history_notes.py --out result.json

Each Machine is loaded into a fresh store the way the connectors store messages, and every connection gets its first
pass through the app's own `history_notes.run`. `--main` runs main's `machine/learning/history_notes.py` on the same store.

## Result (2026-12-12, gpt-6-luna, three runs each, totals over the three)

| | kept | right | one-offs | outdated | noise | said twice | precision | key rules found | tokens in / out per run |
|---|---|---|---|---|---|---|---|---|---|
| main (email only) | 29 | 27 | 0 | 2 | 0 | 0 | 0.93 | 27 of 102 (26%) | 8,700 / 4,500 |
| every channel | 98 | 86 | 0 | 0 | 0 | 12 | 0.88 | 86 of 102 (84%) | 31,600 / 21,200 |

On the email-only Machine both keep the same (7.7 of 8 rules on average). Of the 12 said twice, 7 are a general rule
plus the same terms kept for one client (the client's own arrangement, on their Graph page, as email does), 3 are one
message that gives two people their duties (counted against one key rule), and 2 are the same rule kept twice. One
improvement round: a rule said again in a chat of the other area (a Work rule on Learning, said again in a personal
chat) now counts as said already; before it, 7 said twice in the one run.

## WhatsApp rows kept before display_text (2026-12-13, gpt-6-luna, three runs each, totals)

`--legacy` stores WhatsApp rows as every Machine kept them before the source marked DisplayText (no `display_text`
key), and adds the owner's reaction to every other WhatsApp message the way wacli gives it ("Reacted 👍 to" with the
other person's words). Main reads none of those rows; the change reads what the owner typed and never a reaction.

| | kept | right | outdated | noise | said twice | precision | key rules found | WhatsApp notes (right) | from reactions | tokens in / out per run |
|---|---|---|---|---|---|---|---|---|---|---|
| main | 73 | 67 | 3 | 0 | 3 | 0.92 | 67 of 102 (66%) | 0 | 0 | 14,900 / 10,000 |
| change | 78 | 70 | 2 | 0 | 6 | 0.90 | 70 of 102 (69%) | 5 (5) | 0 | 17,500 / 12,000 |

The cases hold only 10 of the owner's WhatsApp messages, most of them terms for a person the made-up Graph doesn't
know (no_one_to_keep_it_to), so the gain is small here; on a real Machine every WhatsApp message stored before the mark
was unread. Of the 3 more said twice, 2 are a general rule from Slack plus the same terms kept for one client from
WhatsApp (their own arrangement, as email does), and 1 is one rule kept for two clients by email (run-to-run noise:
email reads the same in both arms).

Cost: some 4,400 tokens a connection's pass on these small Machines, against a bound of 8 turns (some 12,000 in and
7,000 out) for a full one. Per 1,000 of the owner's messages that is about 540,000 here, where every pass pays its
prompt for a handful of messages; a full first pass reads up to 300 messages for at most some 19,000 tokens.
