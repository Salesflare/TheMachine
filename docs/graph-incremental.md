# An incremental Graph build (design)

Status: design, revision 3. It follows two review rounds and a memory profile. The table at the end answers every
finding from both rounds. Each step is its own pull request, measured against main at 60k and 240k history rows.

## Targets

- **Peak memory:** a rebuild peaks under 500 MB RSS at both 60k and 240k history rows, so peak memory stays roughly
  flat as history grows.
- **Decryptions:** a build opens no more sealed values than today. Today every build opens every history row, about
  255k at 240k. An unchanged history row is never opened again.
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
2. **Never add or subtract.** Nothing is kept as a running total. Per-identifier totals are computed again, whole, for
   the identifiers a change touched.
3. **Fold once, at the one decryption.** A history row is opened when it first comes in, or when it changes. What the
   build needs from it is written then as numeric rows. It is not opened again.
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

## Step (1): history folded once, read as totals

Scope: history rows (`history=1`), the part that grows without bound as backfill and moves add years.

Signals stay on today's path. They are bounded by the 400-day window, and a signal-heavy store has a different
bottleneck: 240k signals and no history took 1416 s and 2362 MB on main. That gets its own profile and step, (2). The
first revision's reason for covering signals too, that a year of sync is all signals, is true. But its cost is time in
other passes, not this memory.

### Tables

In a new module, `machine/store/history_fold.py` (not `graph_fold.py`, which merges records). All are
regenerable and listed in `inventory` as such.

| Table | One row per | Columns |
|---|---|---|
| `history_fold_events` | history row, including rows with no touches | `event_id` (key), `seq` (the queue token it was folded from), `account`, `kind` code, `at` (exact text), `at_ts` (UTC epoch), `day` (the date in the stored offset, as `strength` uses for pairs), `local_day` (owner time zone), `msgid_hash`, `thread_hash`, `thread_exact`, `unsubscribe` (an owner's unsubscribe, subject checked at fold), `automated`, `listed_hash`, `facts_id` |
| `history_fold_touches` | history row and position in `touches` order | `event_id`, `pos` (the key with `event_id`), `ident`, `name`, `weight`, `role`, `weight_wrote`, `role_wrote`, `gated` |
| `history_fold_sent` | address on mail the owner sent, including mail with more than 20 recipients | `event_id`, `ident` (`at` and `history` come from `history_fold_events`) |
| `history_fold_idents` | distinct identifier (about 5–15k) | `id`, `ident_hash` (unique), `identifier` (sealed) |
| `history_fold_names` | distinct name | `id`, `name_hash` (unique), `name` (sealed) |
| `history_fold_facts` | the few rows carrying a headline, `crm_account`, contacts, a Stripe or Intercom name, a verified sender, or calendar created and updated times (about 2%) | `id`, `facts` (sealed JSON) |
| `history_fold_totals` | identifier | its history totals, worked out whole from its touch rows (see "Build") |
| `graph_dirty` | queued row | `event_id` (key), `seq` |
| `history_fold_state` | one row | `ready`, and the fingerprints of the code, seal key, owner addresses and names, and time zone |

Why this shape:

- **Decryptions.** Only `history_fold_idents`, `history_fold_names` and `history_fold_facts` are sealed: about 30k small
  values against 255k today. Touch rows are numeric. Thread and list keys are keyed digests (`Sealer.digest`; unkeyed
  BLAKE2b with an empty fingerprint when the store has no sealer), never sealed text.
- **Position and duplicates.** `pos` keeps `found[0]`, Counter tie order and duplicate identifiers (To and Cc).
- **Zero-touch rows.** One `history_fold_events` row per event keeps rows that matter with no touches: Stripe
  `billing@`, CRM rows with more than 5 contacts, `listed` from spam, message-id duplicates.

### Upkeep

- **Queue with tokens.** Triggers on `events` upsert `graph_dirty(event_id, seq)` with a fresh `seq` on insert, on an
  update that changes `metadata`, `title`, `kind`, `account_id`, `occurred_at`, `history` or `deleted`, and on delete.
  - The `WHEN` guards compare old and new values, and browsing kinds are skipped.
  - An update that leaves `version` unchanged still gets a new token.
  - `deleted` going from 1 to 0 queues the row again.
- **Folding.** The Graph worker's child folds queued history rows in chunks of 2,000, before its build. It opens each
  row once and writes its fold rows. A chunk's write, in one short transaction:
  - checks that each row's `seq` is still the one it read, and that the identifier is not forgotten;
  - otherwise writes nothing for that row, and the row stays queued.

  A delete or forget during a chunk therefore never brings a row back.
- **Deletion.** The delete trigger and the `deleted` and `history` triggers remove the row's fold rows in the same
  transaction. Nothing was added, so nothing needs subtracting. The row's identifiers are marked dirty for their totals.
- **Forget.** `history_fold.forget(db, identifiers)` is called from `graph.delete_person`. In its transaction it:
  - deletes the person's ident, name links, touch rows and sent rows;
  - queues every event that had them, so facts on surviving group rows are folded again without the person;
  - is tested in `test_deletion_reach` with a shared event.

  `deletion_reach` cannot match sealed or digest columns, so the tables are registered as own regenerable tables
  with this helper.
- **Owner changes.** A new owner address or name can change the raw touches: it drops a recipient and changes a
  sender's role (`graph.py:465`). A changed owner fingerprint queues the rows that touch the affected identifiers,
  found by index, and they are folded again from the message. That is the evidence that reruns it, and only those rows
  are opened.
- **Time zone change.** `local_day` is computed again from `at` in a pass that decrypts nothing.
- **Code or seal key change, or a restore that replays forgotten people.** `ready` is cleared and every row is queued.
- **Removal.**
  - `work_removal.purge` empties the fold tables and clears `ready`.
  - Export (`moving.py`) and backup copies (`backup.py`) call one `history_fold.discard(db)`. It drops the `events`
    triggers first and then the tables, so a later `UPDATE events` on the copy cannot fail on a missing table.
  - An export archive test and a backup test find none of the tables.

### Build

When `ready` is clear, or in an in-process build (`apart=False`) that finds work still queued, the build takes today's
path with the step-(0) wins. It never publishes from a half-folded store, so `work_removal` cannot publish an empty
Graph. Otherwise:

- **Windows.** The window is applied in every query: `graph_history.since` and the 400-day horizon, on
  `history_fold_events.at_ts`. Moving either window needs no event write.
- **Filters per identifier (small).** Python opens `history_fold_idents` and `history_fold_names` once and computes a flag
  per identifier into a temporary table: warm-up, rooms (`room_like` with the name), `people_kept`, forgotten,
  `owner_kept`, owner's own, and bulk. These are today's functions, run on today's inputs.
- **Duplicates and `wrote_to`.**
  - Message-id winners come from SQL, with `ROW_NUMBER()` over `msgid_hash` ordered by history, `at` and `event_id`,
    which is `graph_history.rows`' order. Signals still go first.
  - `wrote_to` is the signals' set plus `history_fold_sent` in the window, without unsubscribes.
  - Each touch takes `weight` or `weight_wrote` by whether its sender is in `wrote_to`.
- **`mass_mail` (`Hidden`).** It needs the sender's rows in time order. It is folded in Python from a numeric stream
  (sender, `at_ts`, flags), holding state per sender, not per row.
- **Totals per identifier, worked out again only when dirty.** `history_fold_totals` holds, per identifier, its history:
  - day weights by `local_day` (before `DAY_CAP`, which applies per node after aliases are summed);
  - roles, last day and accounts;
  - name votes with the position each was first seen at (today's Counter order);
  - organization votes, `appears`, `x_names`, `wrote` and `senders`.

  An identifier is dirty when one of its touch rows changed, or a filter or `wrote_to` change reached it. Its row is
  computed again whole from its touch rows, never adjusted. The build reads totals for all identifiers: memory is per
  identifier, not per row.
- **Pairs.** SQL self-join of `history_fold_touches` on `event_id`, through a temporary identifier-to-node table the
  union writes. It keeps events with 2 to 8 distinct nodes after the filters, and groups by node pair and `day` with
  the 0.5 cap. Python holds per-pair totals only.
- **Same name.**
  - In one message: a SQL self-join on `event_id` and `name`, with different identities.
  - In one exact thread: `GROUP BY` on `thread_hash` and `name`, having two or more identities.

  The pairs come out in `together()`'s order (message first, then thread) and go to the union as today.
- **Other readers.** Each gets what it reads from SQL, without per-event Python state.
  - `chat_proof`: chats and single-guest meetings (kind and role filters, `created` and `updated` from facts).
  - `sides`: `share_threads.thread` digested on read and matched to `thread_hash`.
  - `Keys.agree`: identifier-to-event and identifier-to-thread overlaps.
  - `entities`: minimum event id per identifier.
  - `lookalike`: minimum `at` per domain.
- **`graph_history_events`.** Worked out in SQL each build: surviving touches joined to the node map, with direct
  meaning any role other than `seen`. They go into a temporary table and are diffed as in (0c). No previous map is
  stored, and every window move, `wrote_to`, `owner_kept` or message-id winner change, tombstone or merge is covered,
  because nothing is tracked.

### Publish and concurrency

- **Snapshot.** Signals and the fold tables are read inside the build's snapshot.
- **One fence.** `history_fold_rev` in `data_stamps` is bumped by deletes, `deleted` and `history` flips, forget, purge
  and key changes. Under the publish lock, if it or `_edits` changed, the build raises `Outdated` and the existing
  retry runs.
- **Locked builds** (`locked=True`) never fold. They read what is folded, or take today's path when `ready` is clear.
- **The worker's timeout fallback** (`graph_apart`) takes today's path.

### What it saves

The build then holds, for history:

- per-identifier flags and totals: 5–15k rows;
- per-node and per-pair totals;
- one fold chunk.

That is the 373 MB floor plus about 50–100 MB, under the target at both sizes. Decryptions per build fall from 255k to
about 30k, plus the rows that changed. Wall time remains a linear scan, but it scans SQL rows without decrypting.

## Step (2): signal-heavy stores

Profile 240k signals with no history (1416 s and 2362 MB on main) and take the measured bottleneck. This is not
designed yet.

## Equality tests (every step)

The Graph tables equal today's full build's after each of these:

- **Rows:** a new history row; a changed row with the same `version`; a deleted row; an unchanged row revoked
  mid-build; `graph_history.advance`; the horizon moving with no event write; a future meeting crossing now.
- **Removal:** `work_removal` (no empty Graph is published), source exclusion and tombstones, an export copy, a backup
  copy, a restore replaying forgotten people.
- **Forget:** a forgotten person on a group message whose facts name them, checked right after, after a refold, and
  during a chunk.
- **Merges:** merge, split, undo, `graph_fold` after a merge, a node crossing the floor.
- **wrote_to:** a first reply, the last sent mail ageing out, bulk-gated mail whose sender becomes someone the owner
  wrote to, more than 20 recipients, an unsubscribe to a relay address.
- **Duplicates:** an older backfilled copy with a higher id, a spam copy of a message-id, an unsubscribe in a duplicate
  slot.
- **Zero touches:** Stripe `billing@`, CRM with more than 5 contacts, `listed` from spam.
- **Owner and global:** a new owner address or name, a room or warm-up change, "Show as a person", a time zone change
  across DST, an account's side.
- **Rebuilds:** code or key change, an interrupted fold that resumes, two builds at once, a locked build, the worker's
  timeout fallback.

## Benchmarks (every step)

Compared with main at 60k and 240k rows, on history-heavy, signal-heavy and merged-heavy stores.

Measured: peak RSS, wall time, decryptions, write-lock time, sync throughput with the triggers, and cold fold peak and
time.

## Answers to the reviews

| Finding | Answer |
|---|---|
| Rev 1: history-only scope; signals never turn into history | Covered: step (1) is history, which grows without bound. Signals are bounded by the window, and their measured bottleneck is a different pass (step 2). |
| Rev 1: deletion before the registry, revocations, tombstones | Triggers remove fold rows on every path; nothing is subtracted; `graph_history_events` is worked out from what survives. |
| Rev 1: forget re-stores, double counts, no lookup | Forgotten ids are checked at every fold write; `history_fold.forget` deletes by ident and refolds shared events. Totals are computed whole. |
| Rev 1: minimum, maximum, latest and set fields | Computed whole per identifier, never adjusted. |
| Rev 1: deletion mid-build; two builds at once | One fence plus the `Outdated` retry. A second publish recomputes the same rows. |
| Rev 1: `UPDATE node_id` collisions, `graph_fold` | `graph_history_events` is worked out in SQL from the current union each build and diffed. |
| Rev 1: scoring rules (aliases, pair cap, fades) | Day weights per identifier, capped per node after summing aliases; pairs grouped by node and the stored-offset day. |
| Rev 1: duplicate order, `wrote_to`, more than 20 recipients | `ROW_NUMBER()` in today's order; `history_fold_sent` keeps every recipient; both weights stored. |
| Rev 1: `owner_kept`, rooms, warm-up, forgotten | Per-identifier flags from today's functions on decrypted identifiers and names (small tables). |
| Rev 1: `mc_words`, keys, export | Keyed digests of whole values; key fingerprint; `discard` for export and backup. |
| Rev 1: shadow cache before it helps | Step (1) lands with its readers and its measured target. |
| Codex rev 2 #1: `(id, version)` loses edits | `graph_dirty.seq`, a fresh token per change, checked at fold write. |
| Codex rev 2 #2: the cutoff moves without event writes | Both windows applied in every query on `at_ts`. |
| Codex rev 2 #3: owner edits change raw touches | The owner fingerprint queues the affected rows, which are folded again from the message. |
| Codex rev 2 #4: backups; facts naming a forgotten person | One `discard` for export and backup; forget refolds the shared events. |
| Codex rev 2: set a measured target | Under 500 MB at 60k and 240k, no more decryptions, no slower; profile above. |
| Antigravity rev 2 B1: 4–6× more decryptions, O(N) memory | Only small lookup tables are sealed (~30k values); no per-event Python state for history. |
| Antigravity rev 2 B2: chunk commits without a fence | Per-row `seq` and forgotten checks in each chunk's write transaction. |
| Antigravity rev 2 B3: `setup.prepare`, projects, Owner | Those read signals, which keep today's path. Owner changes go through the fingerprint. |
| Antigravity rev 2 B4: `work_removal` publishes an empty Graph | `ready` is cleared; until ready, builds take today's path. |
| Antigravity rev 2 B5: export crashes on orphaned triggers | `discard` drops triggers first. |
| Antigravity rev 2 H6: zero-touch events | One `history_fold_events` row per event. |
| Antigravity rev 2 H7: queue tokens | As Codex #1. |
| Antigravity rev 2 H8: `graph_agg_state` holds identifiers | Gone: no previous map is stored. |
| Antigravity rev 2 H9: SQL can't filter sealed, mass mail, DST | Filters per identifier in Python into a temporary table; `mass_mail` folded per sender; `local_day` stored, recomputed on a time zone change. |
| Antigravity rev 2 H10: `pos`, duplicate idents, sent-to window | Touches keyed by `(event_id, pos)`; sent rows take `at` and `history` from their event; unsubscribes are flagged at fold. |
| Antigravity rev 2 H11: affected-event tracking misses cases; `graph_events` | No tracking: worked out in SQL each build. `graph_events` is diffed in SQL in (0c). |
| Antigravity rev 2 S12: step (0) scope | Done in (0a) and (0b). |
| Antigravity rev 2 S13: hashed thread and list keys | `thread_exact` stored; `share_threads` digested on read; list match computed per touch at fold. |
| Antigravity rev 2 S14: `deletion_reach`, restore, `plain_columns`, no sealer | A `forget` helper tested in `test_deletion_reach`; a restore with forgotten people clears `ready`; columns named `*_hash` and codes listed; unkeyed digest without a sealer. |
| Antigravity rev 2 S15: trigger guards, locked builds, timeout fallback | `WHEN` guards and browsing skipped; locked builds never fold; the fallback takes today's path. |
