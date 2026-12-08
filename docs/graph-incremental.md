# An incremental Graph build (design)

Status: design, revision 4. It follows three review rounds and a memory profile. The tables at the end answer every
finding. Each step is its own pull request, measured against main at 60k and 240k history rows.

## Targets

- **Peak memory:** a rebuild peaks under 500 MB RSS at both 60k and 240k history rows, so peak memory stays roughly
  flat as history grows.
- **Decryptions:** a build opens no more sealed values than today: about 255k at 240k. Later, (1c) aims to never
  open an unchanged history row again.
- **Wall time:** a rebuild is no slower than today's.

### Where the memory goes today

Measured on synthetic stores with 15k signals, realistic Gmail metadata and 60k or 240k history rows, using
`tracemalloc` per pass and RSS. At 240k rows, after step (0), the peak is at the end of the identities pass: 1041 MB of
Python heap and 1335 MB RSS.

| # | Item | MB at 240k | Removed by |
|---|---|---|---|
| 1 | Parsed history metadata held for identities (`old`) | ~425 | (0a), then (1) |
| 2 | Rows, strings and times held with it | ~60 | (1) |
| 3 | A name group per message (`Keys.named_on`) | ~136 | (0a) |
| 4 | A name group per conversation (`Keys.named_on`) | ~95 | (0b) after joins, (1) |
| 5 | Each identifier's events and threads (`Keys.signals`, `Keys.threads`) | ~88 | (1) |
| 6 | Per-event entries (`per_event` with its found lists) | ~140 | (0b) after sides, (1) |
| 7 | Strength's per-event maps | ~150 | (1) |
| 8 | Publish: per-event tables diffed as two dictionaries (transient) | ~195 | (0c) |
| 9 | Outside the Python heap: interpreter (~105), allocator leftovers, SQLite cache | ~270 | shrinks with the heap peak |

The same store built with history switched off peaks at 373 MB. So history may add at most about 125 MB, and only
something that never holds per-row history state in Python gets there.

## Principles

1. **The full build is the reference.** Every step is tested by comparing what it publishes with what today's full
   build publishes. It is never compared with its own stored data.
2. **Never add or subtract.** Nothing is kept as a running or stored total. Totals are grouped in SQL each build.
3. **Open once per build, then numbers.** A history row is opened once and turned into numeric rows; no pass holds
   per-row history state in Python.
4. **One measured bottleneck at a time.** Each step profiles before and after, and states its numbers.

## Step (0): quick wins, no new tables (separate PRs)

- **(0): history keeps only the metadata later passes read** (#2572, merged). Peak at 240k: 1608 → 1335 MB.
- **(0a): history stays text until the identities loop** (#2577).
  - `identities.history_rows` takes, at the one read, what the first two loops need: unsubscribe-like and whom the
    owner wrote to. It keeps the text, and the main loop parses it again one row at a time.
  - `Keys.see` keeps a message's name groups only when one name is on two identities.
  - Peak at 240k: 1335 → 1097 MB, with the Graph equal.
- **(0b): free per-event entries after their last reader** (#2581). `Keys.named_on` goes after joins; `per_event` and
  `signal_events` go after sides.
- **(0c): diff the per-event tables in SQL** (#2582). `graph_events` and `graph_history_events` go through a temporary table,
  so the build no longer holds the new rows and the old ones as two dictionaries at publish.

Measured together, with the Graph equal to main's: 504 → 381 MB at 60k and 1337 → 823 MB at 240k. 60k is under the
target; 240k is not, and step (1) is for that.

## Step (1): history read once per build, as numbers

Scope: history rows (`history=1`) within the 400-day horizon. History is bounded by that horizon too, so the win is
largest right after a backfill or a move, when nearly the whole window is history; after 13 months of sync the window
is mostly signals and step (2) carries the weight. So the shape below is written for both: every table has a `history`
bit, and step (2) feeds signals through the same tables instead of a second path.

Step (1) comes in three pull requests. Each is measured on its own and kept only if it beats the one before.

### (1a) The build's snapshot can write temporary tables

Today the unlocked build sets `PRAGMA query_only=ON`, which also refuses `CREATE TEMP TABLE` (checked on this SQLite).

- An authorizer replaces it: it refuses every write to `main` and allows writes to `temp`. A refusal (`not authorized`)
  raises `Outdated` as `readonly` does today. The authorizer is removed in `finally`.
- The build's temporary tables are dropped in `finally`, because request threads reuse connections.
- The build's mark is never ahead of what it read: `events_shared` is read before the signals, and if it moved before
  the snapshot opened, the mark keeps the older count, so the next build runs instead of skipping.
- `test_graph_skip` allows `temp.` writes before the publish and still refuses any other.

### (1b) History streamed once into numeric temporary tables

Inside the snapshot, `graph_history.rows` is read once, in today's order. Each row is opened once (as today: no more
decryptions) and turned, by today's functions (`touches`, `sent_to`, `unsubscribe_like`, the `mass_mail` inputs), into
numeric rows in temporary tables. Python then holds no per-row history state. Identifiers and names become small
integers through two Python maps (5–15k entries); the temporary tables hold only numbers, never text, so nothing
readable reaches a temporary file.

| Temporary table | One row per | Columns |
|---|---|---|
| `fold_events` | history row in the window, including rows with no touches | `event_id`, `history`, `account`, `kind` code, `at` (exact text), `at_ts`, `day` (stored offset), `local_day` (owner time zone), `msgid` (id of the message-id, null if none), `thread` (id of `(account, thread key)`), `thread_exact`, `from_ident`, `verified`, `gated`, `mass_why` (none, list, reply-to, company), `listed`, `unsubscribe`, `cal_created`, `cal_updated` |
| `fold_touches` | position in `touches` order | `event_id`, `pos`, `ident`, `name`, `weight`, `role`, `is_sender` |
| `fold_sent` | recipient of sent mail, spam and trash included, more than 20 recipients included | `event_id`, `ident` |
| `fold_appears` | CRM contacts (all, not only the first 5), Stripe and Intercom names, headlines, `crm_account`, X screen names: about 2% of rows | `event_id`, `field` code, `value` (id into a Python map) |

Then each pass takes its history from SQL over these tables, joined to the signals' own rows where today's code
combines them:

- **Window.** `max(graph_history.since, horizon)` compared on the exact `at` text, as `graph_history.rows` does;
  `at_ts` only for `<= current` and ages.
- **Duplicates.** Message-id winners by `ROW_NUMBER()` over `msgid`, signals first, then `at` and `event_id`.
- **`wrote_to`.** The signals' set plus `fold_sent`, without unsubscribes. `gated` and the sender weight key off the
  event's sender (`from_ident`), as `graph.py:485` does, not off each touch.
- **Filters.** Python computes a flag per identifier, and per (identifier, name) for `room_like`, into a small temporary
  table: warm-up, rooms, `people_kept`, forgotten, owner's own, bulk. `owner_kept` is checked by identifier and by event
  id (promises, suggestions). Owner names are applied here, at build time.
- **`mass_mail` (`Hidden`).** A numeric stream of (sender, name, why, `at`, weight) in `occurred_at` order after the
  signals, with today's `found[1:]` and empty-name rules, and state per sender only.
- **Identifier totals.** Grouped in SQL each build, never stored: day weights by `local_day`, roles, last day (without
  `UNDATED` kinds), next meeting, accounts, `seen_in` (future events and CRM kinds as today), name and organization
  votes in first-seen order (`at`, `event_id`, `pos`) across a domain's addresses, `call_only` (call and non-call
  flags), `crm_names` last-wins, `paying_names` first-wins. `senders` stays signals only.
- **Joins.** Same name in one message, and in one exact thread scoped by account, grouped on the plain name (a Python
  map from name id to plain-name id, owner names and names with `@` left out), over history and signal rows together.
  Groups come out in `together()`'s order, with the first eligible identifier first, so `Union` keeps today's node ids.
- **Strength.** After the union, a temporary identifier-to-node table. Day weights are summed per node before
  `DAY_CAP`. Pairs: a SQL self-join per event over distinct nodes (2 to 8), grouped by pair and day, streamed by pair;
  a pair that also has signal weight that day is summed with it before the 0.5 cap, once. Pairs under the floor (and
  not in `graph_relations`) are dropped as they stream. `info['history']` and `org_live` count distinct events per
  node.
- **`chat_proof`.** Bounded candidate queries for its few candidates: first mail per identifier, any earlier `met`,
  rivals with a role other than `seen` in the seven days before. Chats load only for fitting candidates.
- **`sides`.** `share_threads.thread` matched to thread ids, and `ev:<id>` to `event_id`.
- **`entities` and `lookalike`.** Minimum event id, and minimum `at` per identifier, then per surviving node, as today.
- **`graph_history_events`.** Surviving touches joined to the node map, diffed as in (0c).

Expected: the 373 MB floor plus the temporary tables (about 1.2M numeric rows at 240k, tens of MB) and per-node and
per-pair totals. Decryptions and wall time as today. Nothing new is stored, so nothing is added to forget, export,
backup or restore.

### (1c) Keep the fold between builds (only if it pays)

(1b) still opens every history row each build. (1c) keeps the same tables in `main`, so an unchanged row is never
opened again. It is built only if (1b) lands and its measured decryption and time cost is worth a stored copy. Rules
it must keep:

- **No triggers, no queue.** When `events_shared` moved, the child compares a raw hash of each row's still-sealed bytes
  in the horizon with the stored one (two cursors in id order, no decryptions), folds what was added or changed, and
  deletes what is gone or aged out. Each chunk commits only if the hash and a `fold_gen` counter (bumped by forget,
  purge, restore and key change) are unchanged.
- **Only in the window.** Rows older than the horizon are never folded, and are pruned as it moves.
- **Facts by event.** `fold_appears` is keyed by `event_id` and registered in `inventory` as message data, so deletion
  and `work_removal` reach it.
- **Forget in the deleting transaction.** `delete_person` removes the person's ident, touches and sent rows, every
  appears row naming them (all CRM contacts), and names no longer referenced; then it bumps `fold_gen`. Tested right
  after the delete and after a rebuild, with a surviving shared event.
- **Owner, code or key change, restore.** Clear `ready` and refold; no index lookups.
- **Use only when current.** A build reads the fold only if `ready` is set and the hash check found nothing to fold;
  otherwise it takes (1b), never stale rows, including locked builds.
- **Copies.** Export drops the tables before it opens protected columns; nightly staging and before-change snapshots
  drop them after copying; restores empty them. Pages are cleared by `VACUUM` on the copy.
- **Timeout.** A child over its budget keeps the previous Graph and resumes later, instead of falling back in-process.

## Step (2): signal-heavy stores

Profile 240k signals with no history (1416 s and 2362 MB on main) and take the measured bottleneck. Where it is
per-row state, signals go through (1b)'s tables with `history=0`. Not designed further yet.

## Equality tests (every step)

The Graph tables equal today's full build's after each of these. (1b) covers all but the last group; (1c) adds it.

- **Rows and windows:** a new history row; a deleted row; `graph_history.advance`; the horizon moving with no event
  write; a row at the cutoff with a non-UTC offset; a future meeting crossing now; a mail ageing out.
- **Duplicates and wrote_to:** an older backfilled copy with a higher id; a live copy taking over a message-id; a spam
  copy; a first reply; the last sent mail ageing out; sent mail in trash; bulk-gated mail with a Cc the owner wrote to;
  a relay sender; more than 20 recipients.
- **Filters:** a room name on one touch only; `owner_kept` by event id; a new or removed owner address, domain or name;
  more than 8 recipients with the owner among them; warm-up; "Show as a person"; a time zone change across DST.
- **Joins and scoring:** one name written two ways; the same thread key on two accounts; a thread spanning history and
  signals; pairs on one day in both; an eight-person event; a node crossing the floor; merge, split, undo.
- **Other readers:** `chat_proof` with a history rival and an earlier multi-guest meeting; `ev:<id>` sides; CRM with
  more than 5 contacts; Stripe `billing@`; `listed` from spam; lookalike first-seen on a merged node.
- **Concurrency:** a delete during a build; two builds at once; a locked build; a temp write on a reused connection.
- **(1c) only:** forget on a shared event (right after, after a rebuild, during a chunk); purge during a fold; export,
  staging, snapshot and restore copies; owner, code or key change; an interrupted fold that resumes.

## Benchmarks (every step)

Compared with main at 60k and 240k rows, on history-heavy, signal-heavy, chat-heavy and merged-heavy stores. Measured:
peak RSS (child and in-process), wall time, decryptions, SQLite temporary space, distinct pairs, and write-lock time.
(1c) adds a cold fold and a warm build separately.

## Answers to the reviews

Revision 3 (Codex and Antigravity):

| Finding | Answer |
|---|---|
| Codex 1, Antigravity B1: `query_only` refuses temporary tables; signals read before the snapshot | (1a): an authorizer refuses `main` writes only; temporary tables dropped in `finally`; the mark never runs ahead of the signals read. |
| Codex 2, Antigravity H3: thread joins cross accounts; raw names; threads across history and signals | Grouped by account, exact thread and plain name, over both together, in `together()`'s order. |
| Codex 3, Antigravity B3: forget leaves names and facts; contacts past 5; orphaned facts; restores; chunk race | (1b) stores nothing. (1c): facts keyed by event and registered in `inventory`; forget deletes appears rows naming the person and unreferenced names in its own transaction; restores empty the tables; `fold_gen` fences chunks. |
| Codex 4, Antigravity H1: owner changes and an index over filtered touches | Owner names applied at build time. In (1b) the owner is read each build. In (1c) any owner change refolds; no index. |
| Codex 5, Antigravity B4: dirty totals miss age-out, `advance`, message-id takeover; `owner_kept` by event id; text against epoch | No stored totals: grouped in SQL each build. Windows on the exact `at` text; `owner_kept` by identifier and event id. |
| Codex 6, Antigravity S2: pair cap after combining | History and signal weight summed per pair and day before the cap, once. Distinct pairs measured. |
| Codex 7, Antigravity H4: cold and chat-heavy budgets; `chat_proof` readers | Bounded candidate queries for first mail, earlier `met` and rivals; chats loaded only for candidates; chat-heavy benchmark; a child over budget keeps the previous Graph (1c). |
| Codex 8: discarded bytes in copies | (1b) stores nothing. (1c): dropped before export opens protected columns, after staging and snapshots, emptied on restore, `VACUUM` on the copy. |
| Antigravity B2: verified sender and calendar times sealed; `title` decrypted for all | Plain numbers on `fold_events`. The subject is read only for the few rows `unsubscribe_like` checks. X screen names added. |
| Antigravity H2: stale reads in locked builds; purge race | (1c) reads the fold only when ready and current; otherwise (1b). `fold_gen` fences purge. |
| Antigravity H5: `mass_mail`, `gated`, rooms, `listed` | `from_ident`, `gated`, `mass_why`, `listed` per event; `is_sender` per touch; rooms per (identifier, name); `found[1:]` and empty-name rules kept. |
| Antigravity H6: history is bounded too; fold outside the horizon | Scope restated; only the window is read or folded; a `history` bit so step (2) reuses the tables. |
| Antigravity S1: lookalike per node | Minimum `at` per identifier, then per node. |
| Antigravity S3: cutoff on text | Exact `at` text for windows and order. |
| Antigravity S4: `next_meeting`, `call_only`, history counts, `ev:<id>`, `senders`, vote ties, sent spam, `seen_in`, name order, `UNDATED` | Each listed under (1b)'s identifier totals and readers, and in the equality tests. |
| Antigravity S5: trigger guards, `GRAPH_INPUTS`, keep | No triggers. Temporary tables are skipped by the inputs check; (1c)'s tables go in `GRAPH_INPUTS`. |
| Antigravity N1–N5 | (1c) adds `Sealer.digest` with its own key, schema version and export coverage; (1b) groups in `together()`'s order, so no tie change. |
| Both, simplify: drop totals, triggers and owner index | Done. (1b) is Antigravity's streaming option with numeric temporary tables, which Codex asked to prototype first. |

Revisions 1 and 2: the rows on totals, triggers, `graph_dirty`, sealed facts and owner fingerprints are replaced by the
above. The rest stand: zero-touch rows kept (`fold_events`), `(event_id, pos)` keys, `graph_history_events` worked out
each build and diffed, signals keeping `setup.prepare` and projects, `work_removal` publishing no empty Graph.
