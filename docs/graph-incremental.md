# An incremental Graph build (design)

Status: design, revision 5. It follows four review rounds and a memory profile. The tables at the end answer every
finding. Each step is its own pull request, measured against main at 60k and 240k history rows.

## Targets

- **Peak memory:** a rebuild peaks under 500 MB RSS at both 60k and 240k history rows, so peak memory stays roughly
  flat as history grows.
- **Decryptions:** a build opens no more sealed values than today: about 255k at 240k.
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

Scope: history rows (`history=1`) within the window `max(graph_history.since, horizon)`. History is bounded by the
400-day horizon too, so the win is largest right after a backfill or a move; after 13 months of sync the window is
mostly signals, and step (2) carries that. Every temporary table has a `history` bit so step (2) feeds signals through
the same tables instead of a second path. Order: (1a), (1b), then step (2). Nothing is kept between builds.

### (1a) The build's snapshot can write temporary tables (#2587)

Today the unlocked build sets `PRAGMA query_only=ON`, which also refuses `CREATE TEMP TABLE`.

- An allowlist authorizer replaces it: reads, read-only pragmas, and writes to `temp` only. Writing pragmas,
  `BEGIN`/`COMMIT`, attach and any write to `main` are refused. A refusal is `SQLITE_AUTH`, matched by error code, and
  raises `Outdated`; a truly read-only file propagates.
- The build's mark keeps the events counter from before the signals were read; the history read moves inside the
  snapshot.
- Work removal advances `graph_edits` in its deleting transaction, so a build computing from before it (even the first
  one, with no node yet to remove) never publishes removed work back.

### (1b) History streamed once into numeric temporary tables

Inside the snapshot, `graph_history.rows` is streamed once, in today's order, with no opened-metadata cache
(`graph_history.KEEP` goes; in-process repeat builds open history again, as the child does). Each row is opened once
and turned by today's functions into numeric rows in temporary tables. Python holds no per-row history state.

- **Interned:** identifiers, names and account ids through Python maps (5–15k entries).
- **Hashed, not interned:** message-ids and thread keys are 128-bit keyed BLAKE2b with a per-build random key, so no
  per-row map; `sides` hashes the few `share_threads` keys with the same key.
- **Numbers only** in the tables, so nothing readable reaches a temporary file.

| Temporary table | One row per | Columns |
|---|---|---|
| `fold_events` | history row in the window, including rows with no touches | `event_id`, `history`, `account`, `kind` code, `at_ts` (UTC instant), `at_iso` id (today's `parse_time(...).isoformat()`, for output), `day` (stored offset), `local_day`, `msgid` hash, `thread` hash, `thread_exact`, `from_ident`, `verified`, `gated`, `mass_why`, `listed`, `unsubscribe`, `cal_created`, `cal_updated` |
| `fold_touches` | candidate touch, in `touches` order | `event_id`, `pos`, `ident`, `name`, `weight`, `role`, `is_sender`, `is_list` (exact List-Id match), `needs_wrote` (kept only when the sender is in `wrote_to`) |
| `fold_sent` | recipient of sent mail, spam and trash and more than 20 recipients included | `event_id`, `ident` |
| `fold_appears` | CRM contact hint, `crm_account`, Stripe or Intercom name, headline, X screen name (about 2% of rows) | `event_id`, `ident`, `field` code, `value` id |

**`wrote_to` is resolved after the whole stream** (Codex rev 4 #2). The fold stores the candidate touches a gated mail
would have if its sender were someone the owner wrote to, flagged `needs_wrote`; the build keeps them only when
`from_ident` is in the final `wrote_to` (signals plus `fold_sent`, without unsubscribes). An old Promotions mail whose
sender gets a reply later in the same import, or a live reply, then counts as today. `from_ident` (the actual sender)
and `is_sender` stay apart from the first touch left after filtering.

**Each pass takes its history from SQL**, joined to the signals' rows where today's code combines them:

- **Window and time.** The window on the exact `occurred_at` text, as `graph_history.rows` does. Instants (`at_ts`)
  for `<= current`, ages, first-seen, `next_meeting` and `wrote`. Output times use today's normalized `isoformat()`.
- **Duplicates.** Message-id winners by `ROW_NUMBER()` over the hash, signals first, then today's order.
- **Order-sensitive votes stay in Python, streamed.** Name and organization votes, `paying_names` (first wins),
  `crm_names`, `x_names` and headlines (last wins) and `Hidden` get a numeric stream: signals first, then history in
  `(occurred_at, event_id, pos)` encounter order. Today's `Counter`, name-vote and shared-address code runs on it
  unchanged; state is per identifier.
- **Filters.** A flag per identifier and per name (`room_like` is address or name), into small temporary tables:
  warm-up, rooms, `people_kept`, forgotten, owner's own, bulk. `owner_kept` by identifier and by event id. Owner names
  at build time.
- **`graph_joins.Keys`.** `lists` from `is_list` touches; `carried` from distinct (identifier, plain name); `agree` and
  `project_weights` from SQL over shared events and threads (exact and not), scoped by account. Same-name groups over
  history and signals together, by account, exact thread and plain name, emitted in today's `together()` order (message
  groups by first encounter, then thread groups, then plain name, then email first), so `Union` keeps today's roots.
- **Strength.** Day weights per node before `DAY_CAP`. Pairs: SQL self-join over distinct nodes (2 to 8), node indexes
  in sorted node-id order, streamed by pair; all signal days of a pair are added before the 0.5 cap and the floor test.
  `info['history']` and `org_live` count distinct events per node. A history event in `suggestions` or `event_projects`
  gets its `direct_people` by a small lookup.
- **`chat_proof`** (Codex rev 4 #3). `_known_before` keeps its existing all-mail query, not the window. The fold serves
  the earlier-meeting check and candidate discovery. Guest counts are over all guests before the candidate filter; the
  recurring-meeting exclusion and the booking-link body reads stay; headline text is last-wins.
- **`entities` and `lookalike`.** Minimum event id, and minimum instant per identifier, then per surviving node.
- **`graph_history_events`.** `INSERT ... SELECT` from the touches and the node map straight into #2582's staged diff.
- **Timeout.** A child over its time budget raises `Stopped` and keeps the previous Graph, instead of the same build
  running again in the server.

Expected: the 373 MB floor plus the temporary tables' page cache and per-node and per-pair totals. Decryptions as
today in the child. It lands only if end-to-end RSS, decryptions and wall time beat main for a cold child and an
in-process build, on history-heavy and busy group-mail stores.

### Keeping the fold between builds: not planned

Both reviewers found that nearly every remaining privacy and upkeep risk lives in a stored fold (sealed dictionaries,
forget and unforget, work removal, copies, `advance()`). Builds already skip when unchanged and run in a child. If
(1b) and step (2) still show decryption time matters, the answer is a disposable cache in its own regenerable file,
wiped on any delete, forget, removal, restore or owner, time zone, code or key change, designed then on its own.

## Step (2): signal-heavy stores

Profile 240k signals with no history (1416 s and 2362 MB on main) and take the measured bottleneck. Where it is
per-row state, signals go through (1b)'s tables with `history=0`. Not designed further yet.

## Equality tests (every step)

The Graph tables equal today's full build's after each of these. 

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
- **Time and order:** `Z` and mixed-offset timestamps; equal name votes between a signal and a history row; an old
  Promotions mail answered later in the same import; a List-Id address on a group mail; chat proof with two-way mail
  older than the window.

## Benchmarks (every step)

Compared with main at 60k and 240k rows, on history-heavy, signal-heavy, chat-heavy and merged-heavy stores. Measured:
peak RSS (child and in-process), wall time, decryptions, SQLite temporary space, distinct pairs, and write-lock time.
A cold child and an in-process build are measured separately, with a busy group-mail store.

## Answers to the reviews

Revision 4 (Codex and Antigravity):

| Finding | Answer |
|---|---|
| Codex 1: a build publishes removed work back | (1a): work removal advances `graph_edits` in its transaction; tested with a build already running. |
| Codex 2: `wrote_to` needs mail later in the import | Candidate touches stored with `needs_wrote`, resolved after the whole stream. |
| Codex 3, Antigravity 7.6: `chat_proof` beyond the window | `_known_before` keeps its all-mail query; guest counts before the candidate filter; booking-link reads kept. |
| Codex 4, Antigravity 7.2–7.3, 7.5: order, votes, instants, List-Id, thread scope | Votes streamed in today's order to today's code; instants for comparisons, normalized output; `is_list` per touch; account-scoped joins; hashed raw thread key for sides. |
| Codex 5, Antigravity 1, 4, 6: a stored fold | Not planned; a disposable cache file only if measurements demand it, designed then. |
| Codex 6, Antigravity 2: memory unproven; maps per row; `KEEP` | Message-ids and threads hashed, not interned; `KEEP` goes; landing gated on cold child and in-process numbers with a group-mail store. |
| Antigravity 3: `Keys.lists`, `carried`, `agree`, `project_weights` | Each from the temporary tables (see `graph_joins.Keys`). |
| Antigravity 5: `DatabaseError` | (1a) matches `SQLITE_AUTH` by error code. |
| Antigravity 7.1, 7.7, 7.8: appears ident, pair floor, small lookups, account codes | `ident` on `fold_appears`; all signal days before the floor, sorted node indexes; `direct_people` lookup; accounts interned. |
| Antigravity 8: timeout fallback | A child over budget raises `Stopped` in (1b). |
| Antigravity 9: step (2) before a stored fold | Order is (1a), (1b), step (2). |

Revision 3 (Codex and Antigravity). The stored fold these rows call (1c) is no longer planned; they stand as
requirements for any future cache.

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
