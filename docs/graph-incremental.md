# An incremental Graph build (design)

Status: design, not built yet. Phases (a) to (c) below each land as their own pull request. This page describes what
they build, so reviewers can check it against the code before it's written.

## Why

The goal is a rebuild whose time and peak memory stay roughly flat as history grows.

Today every build reads and parses every history row in the window (`events.history=1`, since `graph_history.since`)
next to the signals. The passes then keep one entry per row in memory:

- `machine/graph/identities.py`: `per_event`, `senders`, `keys`
- `machine/graph/strength.py`: `node_events`, `history_events`, `pair_day`

These feed `people.py`, `org_nodes.py`, `relations.py`, `lookalike` and `rows.py`, which publishes
`graph_history_events`. Time and memory grow with history.

Caching parsed rows alone (a closed attempt, `graph_history_records`) saved about 10% on rebuilds and cost about 9 s on
cold builds, because everything after the parse stayed per row. So this design moves the per-row work into stored
aggregates that a build only updates.

## The idea

1. Aggregates are kept per raw identifier (`email:…`, `tel:…`, `x:…`), never per merged node. A merge, a split or an
   undo (`graph_merges`, the directory, `identity_names`, the joins in `joins.py`) only changes which node an
   identifier belongs to, so it never rewrites stored aggregates. Each build runs the union as today and sums the
   identifier aggregates into nodes. Memory then grows with distinct identifiers times active days, not with rows.
2. Each history row's contribution is stored with a mark (a digest of the raw row and the code and owner context it
   was computed with, as `machine/graph/kept.py` marks do today). A build compares marks and applies only the rows that
   are new, changed or gone: it subtracts their old contribution and adds the new one.
3. Whatever does not reduce to a sum, min or max per identifier is handled explicitly. The next sections list each
   such case.
4. Signals (the last 30 days, `HORIZON_DAYS`) stay exactly as they are: read, parsed and passed per row. Only history
   goes through aggregates.

## Data structures

All tables are derived, rebuildable data:

- Registered in `inventory.REGENERABLE` with `LINKS` lines (`message:event_id`, `account:account_id`), so deletion
  reach clears them.
- Listed in `coverage.py` caches.
- Not exported.
- Every column that holds an identifier, a name or an organization name is sealed like messages
  (`message_seal.DERIVED`, the same key and helpers). Lookups by identifier use a keyed digest column (the
  `mc_words`-style keyed hash the seal already provides), never the identifier in the clear.

| Table | One row per | Holds |
|---|---|---|
| `graph_row_touches` | history row | `event_id`, `mark`, `account_id`, sealed `touches` (identifier, name, weight, role per person on it, before the build-time filters), `probe` (whether the sender is someone the owner wrote to when computed), `mass_why` (the `mass_mail` reason computed as if the owner never wrote to the sender), `message_id_digest`, `thread_key_digest`, owner-sent flags (for `wrote_to` and `list_unsubscribes`) |
| `graph_id_days` | identifier, owner-day, account | `weight` (sum of the per-event weights, uncapped), `roles` bits (owner, them, met, seen), `dated` (whether any row that day is a kind not in `UNDATED`) |
| `graph_id_facts` | identifier | `first_at`, `last_at`, `count`, sealed name counts (the `names` Counter), sealed `said_orgs` contributions, `x_names`, `appears` hints, `listed`, `wrote_last` and `verified_last` (`wrote` in identities.py) |
| `graph_id_keys` | join key, identifier | what `graph_joins.Keys.see` collects per identifier: thread keys, list ids, sides (`seen_in`), the name seen there |
| `graph_pair_days` | identifier pair, day | the pair weight inputs of `strength.py`, per pair of identifiers |
| `graph_mailing_days` | sender identifier, day | mass-mail count and weight, with the reason, for `mail_senders.Hidden`, kept apart so a sender becomes a person again once the owner writes to them |
| `graph_agg_state` | one row | the code fingerprint and owner context the aggregates were made with, `built_at`, `full_at` (last full recompute) |

`graph_history_events`, the published membership of history rows in nodes, stays as it is for readers. It is
maintained in SQL instead of rebuilt from Python lists (see below).

## Update rules, per mutation kind

A build reads under its snapshot (BEGIN plus `PRAGMA query_only`), computes the delta, and writes the aggregate changes
in its publish transaction (BEGIN IMMEDIATE), together with the Graph.

| Mutation | What happens |
|---|---|
| New history row | Compute its touches and contributions, insert into `graph_row_touches`, add to each aggregate. |
| Changed row (mark differs) | Subtract the stored contribution, using the stored touches, without reopening the old row. Then add the new one. |
| Deleted row (`deleted=1`, removed, out of the window) | Subtract and delete its `graph_row_touches` row. The window moving forward is the same thing: rows older than `since` are subtracted. Day aggregates can also be filtered by day at read time, so a build never counts an aged-out day even before cleanup. |
| Account removed | deletion reach (`account:account_id`) deletes the account's `graph_row_touches` and the per-account `graph_id_days` rows in the same transaction as the removal. Aggregates without an account column (`graph_id_facts`, `graph_id_keys`, `graph_pair_days`, `graph_mailing_days`) are recomputed for the identifiers those rows touched, from the remaining `graph_row_touches`. |
| Forget a person (`graph.delete_person`) | Delete every aggregate row for their identifiers and every `graph_row_touches` row that names them, in the forget transaction. `forgotten()` already filters them at build time, so a later sync row, a stale aggregate or the weekly recompute cannot bring them back. Pair rows with them go too. |
| Merge, split, undo merge | Nothing stored changes. The union changes at the next build, and node sums follow. `graph_history_events` rows of the identifiers involved are re-pointed in SQL (below). |
| Owner writes to a sender (`wrote_to` gains an address) | Rows whose `probe` changes, which are only the rows from that sender, are recomputed from their stored touches. Their mass-mail contribution moves from `graph_mailing_days` into the person aggregates, or back the other way. |
| Code or owner context change (a new rule in `touches`, the owner's addresses) | Everything goes stale. That is a full recompute, the same cost as a build today, once. |
| A row becomes a duplicate (the same `message-id` in two mailboxes, or a signal already holding it) | Only the first copy counts. Rows sharing a `message_id_digest` form a group. When a group changes, the counted row is chosen again (signals first, then the lowest event id) and the swap is applied as a subtract and an add. |
| A row becomes an unsubscribe (`list_unsubscribes`) | It counts for nothing, so it is subtracted. The owner-sent flags mark candidates, and only those few titles are read, as today. |

## Build-time filters that stay global

These are applied when summing, never stored into the aggregates, because they change without any history row
changing:

- `forgotten()`
- warm-up domains (`hidden()`)
- rooms and resources
- `people_kept`
- `owner_kept` (whoever the owner's word or work is on stays a person; for event ids it names, those few rows'
  mass-mail flag is overridden at sum time)

Filtering is per identifier, so it costs O(identifiers).

## Combining into nodes, and the per-event cases

`strength.py` works per event in three ways that depend on the union:

1. A node counts once per event, at its highest weight (`people[node] = max(...)`): two addresses of one person on the
   same mail do not double.
2. The daily cap `DAY_CAP` applies to the node's day total, after the union.
3. Pair weights are added only for events with 2 to 8 distinct nodes, scaled by `len(people) - 1`.

For a node made of one identifier (the vast majority), the aggregates give the exact answer:

- day totals per identifier are the node's day totals
- the cap applies at sum time
- pair inputs are stored per identifier pair

For a node made of several identifiers (a merged person), the build reads that node's rows from `graph_row_touches`
by event id and recomputes those events exactly, as today. An event that also has other merged nodes on it is
recomputed whole, and its contribution replaces the aggregate one for every node on it. To get the event size right
for pair weights, `graph_row_touches` stores the event's identifier list, so the node count is recomputed under the
current union for the events read.

The cost of this re-read grows with merged people's history, not all history. If a large share of history sits on
merged people, the benchmark will show it, and the fallback is to store per-node aggregates for stable merges. That
fallback is not planned unless the numbers ask for it.

Faded values (strength, live, mailing strength) are recomputed every build from the day totals with `fade()`, because
"now" moves. No running decayed sum is kept, so nothing drifts with float rounding.

Names, organization votes, join keys and `appears` hints are counters and sets per identifier, merged at build time
exactly as the passes merge them now.

## graph_history_events in SQL

The table is O(history) by nature, and readers page through it (`graph.py` reads by node, `message_reads.py`). It is
maintained in the publish transaction:

- For changed rows: delete their old rows, insert the new ones.
- For merges and splits: the build writes a temporary identifier-to-node table for identifiers whose node changed, and
  rewrites `node_id` with one UPDATE joined on it.
- The `direct` flag is recomputed for re-read events only.

In memory a build keeps only per-node `history` count and `first_seen`, which is what `people.py`, `org_nodes.py` and
`lookalike.first_seen` read. Both come from `graph_id_facts`.

## Concurrency with sync

Sync writes history rows while a build runs.

- The build computes its delta from its snapshot.
- Its publish writes aggregates for exactly the rows it saw, keyed by event id and mark.
- A row written or changed after the snapshot has no matching mark yet, so the next build sees it as a delta. It is
  never lost, and never double counted, because "applied" is the stored mark per row, not a high-water mark.
- Deletions apply in the deleting transaction (deletion reach), so a build that saw a row and publishes after its
  deletion would re-add it. To prevent that, the publish checks `graph_row_touches` changes against the live
  `events.deleted` state for the rows it applies, and skips any row that is gone now. That is one indexed query per
  applied chunk.

## Weekly recompute and the self-check

- **Weekly:** once a week (Sunday 04:00 in the owner's time zone, outside 01:30 to 03:30, the same moment as
  `kept.fresh_since`), the build drops the aggregates and computes them from all history, then the Graph from those.
  That is a full build today's way, once a week.
- **Every build:** about 50 identifiers are picked at random, weighted toward recently changed ones and always including
  any merged node touched by the delta. Their aggregates are computed from scratch from their rows in
  `graph_row_touches` and the events table, and compared with the stored ones.
- **On a mismatch:** the build logs it (identifier digest, table, field, never the identifier itself), rebuilds all
  aggregates, and builds full. A counter in `graph_state` records the fallbacks, so a recurring drift shows up in the
  error feed instead of hiding.
- **Memory:** the fallback runs in the `graph_apart` child under the same memory ceiling as today's build.

## Equality and benchmarks

- **Phase (a):** for every mutation kind above, aggregates updated step by step equal aggregates computed from
  scratch. Those kinds are new, changed, deleted, window move, account removal, forget, merge, split, undo merge, owner
  writes to a sender, code change, duplicate and unsubscribe.
- **Phases (b) and (c):** the Graph built from aggregates equals a full build, through the same sequence, on the test
  fixtures and the golden store.
- **Benchmarks:** synthetic stores of 60k and 240k history rows, against main, measuring peak RSS and wall time of a
  steady rebuild and of a cold build. The target is that a steady rebuild at 240k costs about what it costs at 60k.

## Phases

- **(a)** The tables, their upkeep from deltas and every mutation kind, the forget, account and deletion-reach paths,
  sealing, the export class, and the equality tests on the aggregates. The Graph build doesn't read them yet, so
  nothing user-visible changes, and the aggregates are proven before anything depends on them.
- **(b)** The identities, joins, strength, people, organizations, lookalike and rows passes read the aggregates, plus
  the merged-node re-read and `graph_history_events` in SQL. Graph equality against a full build, plus the
  benchmarks. If this grows past one reviewable PR, it splits by pass.
- **(c)** The weekly recompute and the sampled self-check with its full fallback and logging.

## Risks

- **Equality work concentrates in (b):** the passes are written per event, and every per-event rule must be either
  decomposed or covered by the re-read. A missed one shows as a Graph difference in the equality tests, not silently.
- **Merged-heavy owners:** if most history is on merged people, the re-read brings the cost back for them. The
  benchmarks include a store with merged people.
- **Cold builds:** a code change to `touches()` or the identities rules makes every mark stale, so the next build is
  full and writes every aggregate, slower than today's build once. Sealing those writes is part of that cost.
- **More state to keep correct:** the self-check and the weekly recompute bound how long a drift can last. The
  equality tests are the main guard.
