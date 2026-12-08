# An incremental Graph build (design)

Status: design, not built yet. This is revision 2, after two independent reviews; the table at the end answers every
finding. Each step is its own pull request, and each step after (0) starts only if the step before measured a reason
for it.

## Why, and what a build reads

The goal: a rebuild whose time and peak memory stay roughly flat as a Machine's mail grows.

A build reads two kinds of rows:

- **Signals.** Every `history=0` row of the last 400 days (`HORIZON_DAYS`, `graph._signals`). Synced rows never turn
  into history as they age, so on a Machine that has synced for a year, this is nearly everything.
- **History.** `history=1` rows, which come only from the backfill of mail from before the first import, and from a
  move. They are read since `graph_history.since`.

So the design covers all rows a build reads, signals and history alike, with the `history` flag kept on each, because
live and history results stay separate (`live`, `info.history`, projects and unnamed work read signals only). The first
revision covered history only. That would have saved almost nothing on a Machine that has synced for a year, and its
benchmarks, which put most rows in history, would have hidden that.

## Principles

1. **The full build is the reference.** Every step is tested by comparing what it publishes with what today's full
   build publishes, after every kind of change listed under "Equality tests". It is never compared with its own cache.
2. **Never add or subtract.** Nothing is kept as a running total. Whatever a build needs per person, day or pair, it
   computes at build time from compact per-row data (`GROUP BY`), or by computing again the identifiers a change
   touched.
   - A removed row then needs no record of what it contributed: its compact rows go, and the next build no longer sees
     them.
   - This settles the reviews' deletion findings by construction: rows deleted before the deletion registry runs
     (`work_removal.py`), revocations that bypass `message:` links, and minimum, maximum, latest-value, bitmask and set
     fields that cannot be subtracted.
3. **Changes are found by index, not by scanning.** A queue filled by triggers lists the rows to compute again. A
   build after only an owner edit reads no rows at all.
4. **One measured bottleneck at a time.** Each step profiles before and after, at 60k and 240k rows, and the next step
   only targets what the profile shows.

## Step (0): stop pinning opened history metadata (a separate PR, not on hold)

`identities.py` stores each row's opened metadata `m` in `per_event`. For history rows, that keeps every opened message
alive for the whole build: the `del old` in `graph.py` frees nothing, because `per_event` still points to each `m`.

The passes after identities read only a few keys of a history row: `graph.thread_key`, `chat_proof` (headline,
recurring id, created and updated times) and `sides` (thread keys). So step (0) keeps just those keys
(`identities.LATER`) for history rows. A test scans those readers' code and fails if any key they read is missing.

Signals keep their full `m`, because projects and unnamed work read it. The Graph is unchanged, and the golden and
history tests pass as they are. The PR states peak memory at 60k and 240k history rows.

## Step (1): a slim touches table, grouped in SQL

### graph_touches

One row for each pair of a row the build reads (signal or history) and an identifier on it. It stores what `touches`
gives before anything that depends on other rows is applied, plus the per-row facts the later passes read.

| Column | Holds |
|---|---|
| `event_id`, `version`, `account_id`, `kind`, `history` | the row and version it was computed from |
| `at` | the exact `occurred_at`: future meetings, the `at <= current` cut, exact-time fades and same-day ordering need it |
| `ident` | a 16-byte keyed digest of the complete canonical identifier (new `Sealer.digest`, a subkey derived from the message key, a namespace per key type). Never `mc_words`: that hashes words, so different identifiers can share tokens, and it shows an address's structure. |
| `identifier`, `name` | sealed like messages (`message_seal.DERIVED`) |
| `weight`, `role` | today's `touches` result, computed as if the owner had never written to the sender |
| `weight_wrote`, `role_wrote` | the same for "the owner wrote to the sender". `touches` changes weight (0.15 or 0.30) and bulk gating with `wrote_to`, so both outcomes are stored. Bulk-gated mail keeps its touches with a `gated` flag instead of storing nothing. |
| `sender` | the sender's `ident`, so a sender entering or leaving `wrote_to` finds its rows by index |
| `sent_to` | for mail the owner sent, a separate table, `graph_sent_to(event_id, ident)`, holds each To and Cc address. That includes mail with more than 20 recipients, which `touches` drops but `wrote_to` counts. |
| `msgid`, `thread`, `list_id` | keyed digests, for duplicate suppression, `Keys` and `sides` |
| `mass_why`, `listed`, `automated`, `unsubscribe` | the per-row flags identities reads, with `listed` set before the touches gate, as today |
| `facts` | sealed JSON of the few per-row fields other readers need: headline, `screen_name`, `crm_account`, Stripe customer name, verified sender, calendar created and updated times, `channel_id` and the like for thread keys |

Forgotten identifiers are filtered before a row is ever written, on every path: incremental, weekly and cold. A
forgotten person is never stored again, not even as a raw touch.

### Upkeep: a dirty queue, no subtraction

- **Dirty queue.** Triggers on `events` add a row's id to `graph_dirty` on insert, on an update of any column a build
  reads, and when `history` or `deleted` changes.
  - The build takes the queue under its snapshot, computes those rows again with today's code, replaces their touch
    rows in its publish, and clears only the (id, version) pairs it processed.
  - A row synced during the build stays queued.
- **Removal, on every path.** An `AFTER DELETE` trigger, and an update trigger on `deleted` and `history`, delete the
  row's touch and sent rows in the same transaction as the removal. That covers work removal, source revocation and
  tombstones, account removal, retention and the window moving.
  - Because nothing is ever subtracted, losing those rows early loses nothing.
  - `work_removal.purge` empties both tables outright in its transaction. The next build is cold, which also clears
    whatever belonged to the removed company.
- **Forget.** `graph.delete_person` deletes, in its transaction, the touch and sent rows whose `ident` is the
  person's, found through an (`ident`, `event_id`) index, not by opening rows.
  - Other people's touches on a shared group message stay, unchanged. They were stored per identifier, and no total
    needs fixing, so nobody is counted twice.
  - The message is not queued again. If it ever is, the forgotten filter keeps the person out.
- **Global changes recompute only what they touch.** These change without any row changing:
  - the owner writes to a sender, or stops (their last sent mail ages out or goes)
  - warm-up domains
  - rooms and `people_kept` (`room_like` also uses each row's display name, which is stored)
  - `owner_kept` ("Show as a person")
  - the time zone
  - `owner.names`
  - an account's Work or Personal side

  Each is applied at build time from the stored columns, never baked into stored rows. The few senders or
  identifiers it affects are found by index. A change to the code fingerprint, or the seal key fingerprint, queues
  every row: one cold build.

### What the build does with it

- **identities.** It reads queued rows only, opened and computed as today. For everything else it reads
  `graph_touches` in chunks of 5,000. It applies, in today's order:
  - `wrote_to`, from `graph_sent_to`, before duplicate suppression, excluding unsubscribes
  - duplicates by `msgid`: signals first, then history by `occurred_at`, with `event_id` as tie-breaker. That matches
    `graph_history.rows`, so a backfilled older copy with a higher id still wins.
  - the `owner_kept` override, the filters, and `mass_mail` through `Hidden`, from exact times and stored names
- **Votes.** Names, organization votes, `x_names`, `headlines`, `call_only`, `crm_names`, `paying_names`, `appears`
  and `wrote` (latest verified sender) are folded from those chunks in today's order. Counters keep today's
  insertion-order tie-breaking.
- **Strength.** Computed with `GROUP BY` in SQL over `graph_touches`, joined to a temporary identifier-to-node table
  the union writes. It keeps today's rules:
  - every touch adds its weight to its node's owner-local day: two aliases on one mail add both weights
  - `DAY_CAP` applies per node and day
  - membership counts a node once per event
  - pairs come from events with 2 to 8 distinct nodes after the filters, with their own 0.5 cap per UTC day, combining
    live and history before the cap
  - `next_meeting` reads rows with `at > current` directly, a small set, each build

  Python then holds per-node day totals and per-pair day totals, not per-row lists.
- **graph_history_events.** Rebuilt in SQL for the affected events only, never by an `UPDATE` of `node_id`. A merge of
  two aliases on one message would collide on the key, and after an undo SQL couldn't tell which alias was direct.
  - The build stores its own previous identifier-to-node map in `graph_agg_state`, independent of `graph_nodes`,
    because `graph_fold` rewrites those on a merge.
  - Affected events: those of changed rows, of identifiers whose node or kept status changed (merge, split, a node
    crossing the floor, a room or warm-up change), found through the (`ident`, `event_id`) index.
  - Their memberships are replaced under the current union and kept set. `direct` means that any surviving touch has
    a role other than `seen`.

### Readers that stay on today's path until they get parity fixtures

`Keys.see` and `together` (same-message versus exact, account-scoped thread evidence), `chat_proof` (chats, headlines,
calendar meetings, rivals within 7 days, `_known_before`), `sides` (`share_threads` through `direct_people`),
`entities` (minimum event id), `lookalike.first_seen` (minimum time) and `decisions` (`direct_people`).

In step (1) they get compact per-event entries built from `graph_touches` and `facts`, the same data they read today.
Step (2) moves them, one at a time, onto indexed queries: thread keys with two or more identifiers sharing a plain
name, chats and single-guest meetings, a time index for rivals, and per-identifier minimum id and time. Each move
needs its own parity fixture, and each happens only if the profile still shows the per-event entries.

### Publish and concurrency

- **Snapshot.** Signals and history are read inside the build's snapshot. Today `_signals` and the history read run
  before `BEGIN`, and they move inside it.
- **One fence.** A counter, `graph_touch_rev` in `data_stamps`, is bumped by the triggers on every deletion, every
  `deleted` or `history` flip, forget, `work_removal` and a seal key change. Under the publish lock, if it or `_edits`
  changed since the snapshot, the build raises `Outdated` and nothing is published: Graph, touch rows and queue alike.
  `graph.build` already retries on `Outdated`.
  - That catches an unchanged row revoked mid-build, which a per-row check would miss.
  - Ordinary sync inserts do not fence: they stay queued.
- **Two builds at once** (the worker's child and an in-process `graph_action`). Nothing is added, so a second publish
  of the same queued rows replaces the same rows: nothing is counted twice. The first publish clears the queue entries
  it processed. The second one finds `graph_touch_rev` unchanged, and its result is the same rows.

### Cold builds and the weekly refresh

- **Weekly.** Once a week, at `kept.fresh_since` (Sunday 04:00 in the owner's time zone, outside 01:30 to 03:30),
  every row is queued again. This reuses the existing schedule.
- **Only in the child.** The refresh never runs inside an interactive in-process build (`apart=False`). That build
  uses the stored rows and leaves the queue to the worker.
- **Chunks.** Cold and weekly passes run in chunks of 5,000 rows, each committed as it goes with its own short write
  lock, so peak memory is about one chunk plus the per-node totals.
  - A crash or out-of-memory kill resumes from the remaining queue, never from zero, so a kill cannot loop.
  - The Graph publish waits until the queue is empty.
- **No sampled self-check.** Sampling from the same cache misses extraction and membership errors, and finding
  identifiers in `events` needs a full scan. Correctness comes from the equality tests and the weekly refresh. A cold
  rebuild that differs from the incremental state is not checked online.
- **Error feed.** If a counter should reach the error feed later, it goes through `error_feed.record` with a fixed
  code. `graph_state` alone never reaches the feed.

### Export and sealing

- **Not in the export copy.** `graph_touches`, `graph_sent_to`, `graph_dirty` and `graph_agg_state` are dropped from
  the export copy in `moving.py`, before sealed fields are opened. `REGENERABLE` is a retention class and does not do
  that. A test opens an export archive and finds none of them.
- **Registries.** `inventory.REGENERABLE` and `LINKS` are registered, digest columns are named `*_hash` (or listed in
  `plain_columns.CODES`), and `message_seal.protect` and `unprotect` empty the tables. A new key means a cold build,
  through the key fingerprint in `graph_agg_state`.

## Step (2): per-event readers, one at a time

Only where step (1)'s profile still shows per-event entries as the cost. The order is `sides`, `Keys`, `chat_proof`,
then `entities` and `lookalike`. Each is its own PR with parity fixtures.

## Equality tests (every step)

The Graph tables a build publishes equal today's full build's after each of these:

- **Rows:** a new signal, a new history row, a changed row, a deleted row, an unchanged row revoked during a build,
  the 400-day window moving, a future meeting crossing now with no row change
- **Removal:** account removal through `work_removal`, source exclusion and tombstones
- **Forget:** a forgotten person on a group message (stored rows checked right after, and again after a cold rebuild)
- **Merges:** merge, split, undo merge, `graph_fold` after a merge, a node crossing the floor
- **wrote_to:** a first reply to a sender, the last sent mail aging out, a bulk-gated mail whose sender becomes someone
  the owner wrote to, sent mail with more than 20 recipients
- **Duplicates:** a backfilled older duplicate with a higher id, an unsubscribe in a duplicate slot
- **Global changes:** a room or warm-up change, "Show as a person", a time zone change, `owner.names` learned, an
  account's side change
- **Rebuilds:** a code change, a seal key change, the weekly refresh, two builds at once

## Benchmarks (every step)

Compared with main at 60k and 240k rows. Stores:

- history-heavy
- signal-heavy: a year of sync, all `history=0`
- fixed identifiers and threads
- growing identifiers and threads
- merged-heavy

Measured: peak RSS, wall time, write-lock time, sync write throughput (the triggers), and cold-build peak and time.

## Answers to the reviews

| Finding | Answer |
|---|---|
| History-only scope; `HORIZON_DAYS` is 400 and signals never turn into history | Agreed. It now covers all rows a build reads, with signal-heavy benchmarks. |
| Deletion before the registry (`work_removal.py:328`), revocations skipping `message:` links, exclusion and tombstones | No subtraction, so no provenance is needed. Triggers on `events` remove touch rows on every path, and `work_removal` empties the tables. |
| Forget re-stores forgotten people, double-counts co-participants, has no lookup path | Forgotten ids are filtered before every write. Forget deletes by indexed `ident`. No totals exist, so nothing is double counted. |
| Minimum, maximum, latest-value, bitmask and set fields can't be subtracted | No subtraction. They are computed at build time from per-row data. |
| Reject the whole publish when a deletion lands mid-build | Agreed: `graph_touch_rev` plus `_edits` under the publish lock, `Outdated`, and the existing retry. |
| Two builds double-apply deltas | No deltas are added. A second publish replaces the same rows. |
| `graph_history_events`: `UPDATE node_id` collides, splits, kept transitions, `graph_fold` | Affected events are rebuilt from indexed touches under the current union and kept set, using the build's own previous map. |
| Scoring: aliases add both weights; pair cap per UTC day; exact-time fades | Corrected in "Strength"; each rule gets a fixture. |
| Order of duplicates, unsubscribes and `wrote_to`; backfilled older copies | Today's order, with `event_id` as tie-breaker. `wrote_to` comes from `graph_sent_to` before duplicate suppression. |
| `wrote_to` changes weights and bulk gating; more than 20 recipients | Both outcomes stored per row, gated rows kept, and `graph_sent_to` holds every recipient. |
| `owner_kept`, `room_like`, warm-up, rooms and forgotten aren't per-identifier filters | Applied at build time from stored per-row columns (names included). Changes find affected rows by index. |
| `chat_proof`, `sides.share_threads`, `Keys`, `entities`, `decisions` missing | Listed. They stay on today's data until step (2), with parity fixtures. |
| Missing outputs: headlines, `call_only`, `next_meeting`, `crm_names`, `paying_names`, `listed` order, Counter ties | Folded from chunks in today's order. `next_meeting` comes from the rows with `at > current`. |
| Owner context: time zone, `owner.names`, account sides, key changes | Applied at build time. The key fingerprint triggers a cold build. |
| Mark scan is linear | Replaced by the trigger-filled queue. |
| Merged-node re-reads, `graph_id_keys` fan-out | No re-read path. `GROUP BY` handles merged nodes the same way. Thread keys are stored per row, and `Keys` moves only in step (2). |
| Sampled self-check | Dropped. Weekly refresh through `kept.fresh_since`, plus equality tests. |
| Cold, weekly and fallback memory, and out-of-memory loops | Chunked and resumable from the queue, run in the child only, never in an interactive build. |
| `mc_words` collisions, key changes, unsealed join keys, export | `Sealer.digest` on whole identifiers, a key fingerprint, keys hashed or sealed, an explicit drop from the export copy, and an archive test. |
| Phasing: a default-on shadow cache regresses before it helps; phase (b) too big | Step (0) is a standalone win. Step (1) lands with its readers, so it never only adds writes. Step (2) moves readers one at a time. |
