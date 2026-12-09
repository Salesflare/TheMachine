# An incremental Graph build (design)

Status: design, revision 6. Revisions 1 to 5 kept the full rebuild and made it cheaper. The owner decided on a fully
incremental Graph instead: stored totals, updated from new, changed and deleted rows, in phases. This revision replaces
"never add or subtract" with that. Each phase is one pull request, measured against main and kept only if it wins.

## Why

A Graph build runs in a child process (`graph_apart.py`) every half hour and after edits. The child keeps nothing, so
every build opens and parses all history and walks every row again, even when one mail came in. Measured on main
(synthetic stores, child build, `~/.cache/graph-incr/bench`):

| Store | Build | Opening history (setup) | Identities pass | Strength | People | Peak |
|---|---|---|---|---|---|---|
| h: 240k history rows, one-to-one mail | 38–44 s | 14–17 s | 14–15 s | 2–2.5 s | 0.3 s | 388 MB |
| g: 240k rows, busy group mail | 88–98 s | 17–21 s | 31–36 s | 11 s | 0.8 s | 734 MB |
| p: 30k rows, many distinct pairs | 77 s | 5 s | 20 s | 6 s | 11 s | 979 MB |

Two earlier tries cut only the opening. #2565 saved sealed per-row records and #2617 kept a numeric fold per build.
Both were closed: the passes after the opening still walked every row, so repeat builds won 10–15% at best. Opening
plus the identities pass is 65–75% of the time, and memory grows with history because every pass holds an entry per row.
Only stored totals fix both.

## Targets

- **Repeat build** (a daily delta, about 1% of rows): at least 5× faster than main's child build on h, g and p at
  240k, and its peak does not grow with history: within 50 MB of a store with no history.
- **Cold build** (first build, weekly recompute, fold version change): no slower than main beyond noise (10%).
- **Equality:** after every incremental build, every `graph_*` table and `mail_hidden` equals a full rebuild's,
  value for value.

## Principles

1. **The full rebuild is the reference.** It stays in the code. Every phase is tested against it, and production
   compares the two weekly.
2. **Totals are stored, and a changed key is recomputed, never patched by adding or subtracting.** The fine-grained
   contributions are stored, for example one row per event and identifier. A total that a change touches is
   recomputed from that key's stored contributions, in a fixed order. The exception is integer counts, which can be
   incremented safely. Floats are never summed in a different order than the full rebuild sums them, so the results
   are equal to the bit, not just close.
3. **The full rebuild uses the same formulas.** Where a formula changes so that totals can be stored, for example
   decay factored out of a sum, the full rebuild switches to it first, in its own PR, with the Graph compared before
   and after. The incremental path never has a formula of its own.
4. **Work follows what changed.** A build reads its dirty set, which holds changed events, changed identifiers,
   merges and owner edits. It recomputes the keys those reach and publishes the rows that changed. No pass loops over
   all history.
5. **Sealed like messages.** Anything stored that names a person is sealed. Lookups use keyed digests.

## The change feed

- **`graph_dirty(seq, event_id)`** is filled by triggers on `events`: insert, delete, and update of `metadata`,
  `occurred_at`, `account_id`, `kind`, `history` and `deleted`. It holds ids only. This is the pattern of
  `embeddings.CHANGE_TRIGGERS`. Every writer is covered, including paths written later, so no rows are compared by
  hash.
- **Owner and setting changes** already move `graph_edits` (#2587). Merges, splits, names, manual people, forget,
  rooms, warm-up, owner addresses and other setting changes each go to a small `graph_dirty_keys(seq, kind, key)` from
  the writers that `graph_edits` already lists. An architecture test fails when a table the build reads has no feed.
- **A build** reads both feeds up to their highest `seq` inside its snapshot. It publishes the totals and the Graph
  in one transaction, then deletes the rows it consumed. A crash leaves the feed as it was, and the next build redoes
  the work.
- **Bounded:** if the feed passes 50,000 rows, the build stops working off the feed and does a full recompute.

## What is stored, per stage

Every table has `history` (0 = signal, 1 = history) so step 2 feeds signals through the same tables. Identifiers,
names and thread keys are interned in `graph_ids(id INTEGER, digest BLOB UNIQUE, value TEXT sealed)`. The digest is a
keyed BLAKE2b, with a key derived from the store's seal key. Every other column is a number.

| Stage | Stored contributions (per event, from its one opening) | Stored totals (per key) | Recomputed when |
|---|---|---|---|
| Fold | `fold_events`: account, kind, instant, owner-local day, message-id and thread digests, sender id, gated, mailing reason, listed, unsubscribe-like. `fold_touches`: event, position, identifier, name, weight, role, sender, list, `needs_wrote`. `fold_sent`: the owner's recipients. `fold_appears`: CRM, Stripe, Intercom, headline. | none | the event is in `graph_dirty` |
| Mailing-sender rule | as the fold | `wrote_to(ident, sent_events)` as an integer count. `hidden(ident, mails, last_at, name, why, raw)` with raw = the weights times `2^(day/HL)` (decay below) | a sent mail is added or removed. When an identifier enters or leaves `wrote_to`, the gated events from that sender are re-resolved from the fold, without opening them |
| Duplicates | message-id digest per event | `msgid_winner(digest, event)`: signals first, then today's order | an event with that digest changes |
| Name votes | the touches' names | `votes(ident, name, n, first)`: integer counts, plus the first encounter (signals first, then `(occurred_at, event, pos)`) for today's `most_common` ties. `orgs_said(domain, org, n, first)` the same way. Last-wins facts (CRM name, X name, headline) as `(ident, field, value, at, event)` with the winner by order | an event touching that identifier changes |
| Identity joins | name groups per message and per (account, thread, plain name), with their first encounter | `join_edges(a, b, why, rank)` for every source (owner merges, directory, manual, `together()`, profile, signature, LeadDelta, names, chat proof) in `together()`'s order | a group's members change, or a source table moves its feed |
| People (membership) | none | `member(ident, node)` | after the joins: the union is rebuilt from `join_edges` each build (edges, not rows: 5–15k), and nodes whose members changed become dirty |
| Closeness | per touch, the weight | `node_day(node, day, w, live_w)`: per event the node's weight is the maximum over its identifiers, summed per day, before `DAY_CAP`. `node_raw(node, raw, live_raw, last_day, roles, accounts, counts, first_at, next_meeting)` | a dirty node, from its own touches through an index on `fold_touches(ident)` |
| Pairs | none | `pair_day(a, b, day, w)` (2–8 nodes per event, `min(0.5, sum)`), `pair_raw(a, b, raw)` | an event with that pair changes, or a node in it is dirty |
| Projects | signals only (projects never count history) | `graph_probable` (#2555) as today | the signal or its candidates change: unchanged until step 2 |
| Rows | none | `graph_events` and `graph_history_events` as today | written per dirty event and node, never re-staged in full |

## Closeness fading with time

Today a node's strength is `Σ_day min(DAY_CAP, w_day) · 0.5^(age(day) / HL)`. Every term fades over time, so every
node changes on every build. Factored out:

`strength(now) = 2^(−(now − E) / HL) · raw`, where `raw = Σ_day min(DAY_CAP, w_day) · 2^((noon(day) − E) / HL)`

- `E` is a fixed epoch, stored with the totals. `raw` changes only when one of the node's days changes, so time
  passing touches no node.
- **Readers** get `strength` from `raw` and the build's factor in SQL (`graph_history.live()`, `node_view`,
  `closeness`). Order between nodes doesn't change with time, because every person node shares the factor.
- **Floor:** a node below `FLOOR` drops out. The node is not deleted; readers filter on
  `raw >= FLOOR · 2^((now − E)/HL)`, with an index on `raw`.
- **Pairs and mailing senders** work the same way, with their own half-lives (`pair` 45, `person` 60).
- **Range:** `2^(days/HL)` stays a normal float for 40 years at HL = 21. The weekly recompute moves `E` forward to keep
  the numbers small.
- **Equality:** the full rebuild switches to the same factored formula first (principle 3), summing each node's days
  in day order, which is also how the incremental path recomputes a dirty node.
- **Future meetings** (`at > now`) count from the day they pass. `graph_future(event, at)` lists them, and a build
  treats the ones that passed since the last build as changed events: a few a day.
- **The 400-day horizon:** the rows that left the window since the last build are treated as deletions, found by a
  range read on the instant: a day's worth per build.

## How each change updates the totals

| Change | What the build does |
|---|---|
| New row | Open it once and fold it. Update the message-id winner, the votes (counts up, first encounter if earlier), `wrote_to` if sent. Its identifiers' nodes and its pairs become dirty. |
| Changed row | Treated as a delete of the old fold rows, then a new row. The old contributions come from the stored fold, not from reopening. |
| Deleted row, or no longer history | Delete its fold rows. Counts go down. A key whose first encounter or winner was that row recomputes its first or winner from the remaining fold rows for that key (indexed). Nodes and pairs become dirty. |
| Forget a person | In the forget transaction: delete every fold row, vote, fact, edge and total that names the identifier, plus its `graph_ids` entry. Events it was on, and its co-members' nodes, become dirty. The `gone` filter stays at read as a second guard, so nothing brings the person back. |
| Account removal | All of the account's events go through the feed as deletions (the `events` triggers). Work removal keeps its `graph_edits` fence (#2587). |
| Merge, split, undo, "not the same" | Feeds `graph_dirty_keys`. The union is rebuilt from `join_edges` (cheap). Nodes whose membership changed, under their old and new ids, become dirty, and their closeness, pairs and rows are recomputed from their identifiers' touches. |
| Owner address, name or domain; time zone; rooms or warm-up lists | Changes which touches count, or the owner-local day. A full recompute, which is rare. |
| Code change to the fold (`FOLD_VERSION`) | A full recompute. A test pins a hash of the fold's functions and fails until `FOLD_VERSION` is bumped, so a release without fold changes keeps the totals. |
| Restore, move to a new device, key change | `moving.py`, `backup.py` and the key rotation clear the tables, and the next build is a full recompute. |

A full recompute is today's full rebuild that also writes the totals. It runs in the child like any build.

## Downstream passes on dirty nodes only

Passes after closeness work node by node: people (names, organization, side, roles), organizations, lookalikes, same
person, organization nodes, relations and rows. Each one runs for dirty nodes plus the nodes that read them:

- the organization of a dirty person;
- lookalike pairs on a dirty domain;
- same-person candidates sharing a name or event with a dirty node.

Each pass states its "reads" set in code, and a test checks that set against the full rebuild on the mutation cases
below. A pass whose reads cannot be bounded stays full until a phase makes it incremental. It is then listed as full
in the phase table, and its time is measured.

## Equality (every phase)

A harness (`tests/graph_incremental.py`) applies each change to a store and builds incrementally. It then builds a copy
from scratch and compares every `graph_*` table, `mail_hidden` and every stored total, value for value. The cases:

- **Rows:** a new row; an edit in place; a delete; un-delete; a row leaving history; `graph_history.advance`; the
  horizon passing a row; a future meeting passing; a non-UTC offset at the cutoff; a DST change in the owner's zone.
- **Mailing senders and duplicates:** an old Promotions mail answered later; the reply deleted; a live copy taking
  over a message-id; the winner deleted; sent mail in trash; more than 20 recipients.
- **Votes:** a tie between a signal and a history row; the first encounter deleted; one name written two ways.
- **Joins:** a name group gaining and losing a member; a thread across history and signals; merge, split, undo, "not
  the same"; chat proof gained and lost.
- **Closeness:** pairs on one day in history and signals; an eight-person event; a node crossing the floor by time
  only; a node crossing it by a delete.
- **Owner and lifecycle:** forget, then a new mail from the forgotten address; account removal; an owner address
  added; time zone changed; `FOLD_VERSION` bumped; restore.
- **Concurrency:** a delete while a build computes; two builds at once; a locked build.

Each case runs on small synthetic stores in CI. The g, h and p stores run once per phase, locally.

## Fallbacks in production

- **Sampled self-check:** each build recomputes 20 random nodes, plus every node it touched, from their stored
  contributions and compares them with the stored totals. A mismatch logs `graph_check mismatch=<n>` (no identifiers)
  to the error feed and turns the next build into a full recompute.
- **Weekly full recompute:** Sunday 04:00 in the owner's time (`kept.REFRESH_*`). It runs outside 01:30–03:30, and in
  the child like any build. It rebuilds from opened rows, compares the totals with what was stored, logs the
  difference count, and replaces the stored totals.
- **A full recompute takes over** when the feed is too long, after a restore, a key change, a fold version change, an
  owner change, or a failed check.

## Privacy, export, deletion

- **Sealed:** names, identifiers and thread keys are sealed in `graph_ids.value` with the store's seal key
  (`message_seal.DERIVED`). Lookups use the keyed digest. Every other column is a number. A copy of the file without
  the key shows counts and dates, never who.
- **Export:** the tables are in `inventory.REGENERABLE`. They are not exported, and they are rebuilt on import.
- **Deletion:** `deletion_reach` and `inventory.LINKS` list them, so a deleted message or account reaches them, which
  the triggers also do. Forget deletes in its own transaction (above).
- **Backups** copy them sealed. A restore clears them.
- **Lasting knowledge:** none is lost. The totals are derived and regenerable from the kept evidence (the events).

## Phases

Each phase is one PR. It keeps the full rebuild as the reference and passes the equality harness for its stages. It
is measured on h, g and p at 240k (cold child, repeat child with a 1% delta, peak RSS). A phase is kept only if repeat
builds are clearly faster, memory is flat or lower, and cold builds don't regress beyond noise. It gets one
improvement round, after which it is dropped.

| Phase | Stages | Why in this order | Expected on repeat builds |
|---|---|---|---|
| 1 | Change feed. Fold stored. Mailing senders, duplicates and name votes as totals. The identities pass reads totals and the dirty events only | Opening plus identities is 28–57 s of 40–98 s (65–75%), the largest share on every store | Opening goes to the dirty rows; identities to the dirty identifiers. Strength reads touches from the fold (numbers), not opened rows |
| 2 | Closeness and pairs as totals. Factored decay in the full rebuild and in readers | Strength is 2–11 s, the next largest; it is also what makes memory grow per row | Strength only for dirty nodes |
| 3 | Joins from stored edges; membership; downstream passes for dirty nodes | People is 11 s on p; the rest is small but per node | The build touches dirty nodes only |
| 4 | Signals through the same tables (`history=0`): step 2 | 240k signals took 1416 s on main | The same for signal-heavy stores |

Phase 1 alone cannot meet the 5× target, because strength and the passes after it still walk every node. It must
still win on its own: no reopening, and no per-row Python loop in identities.

## What earlier revisions decided, and what changed

- **Kept:** step (0) (#2572, #2577, #2581, #2582) and (1a) (#2587): the snapshot authorizer, the publish fence, owner
  checks before the commit. The equality-first rule. Signals keep `setup.prepare`.
- **Dropped:**
  - "Never add or subtract". Replaced by principle 2: stored contributions, keys recomputed, integer counts only
    incremented.
  - "No stored fold". Replaced by sealed numeric tables with a change feed.
  - (1b) as a per-build fold (#2617, closed).
- **Answers from revision 3 that hold again** for stored tables: sealed values and keyed digests; forget deleting rows
  that name the person; restores emptying the tables; work removal fenced; pairs capped after history and signals are
  combined; windows on exact instants.
