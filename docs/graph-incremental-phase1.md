# Incremental Graph, phase 1: history events published per changed person (spec)

Status: spec for one phase of the incremental Graph build (docs/graph-incremental.md, the direction). Phase 0 made the
full rebuild's sums order-free and added the equality harness (`tests/graph_equality.py`). This phase stores one
small thing and removes one walk over all history from every repeat build.

## Why this stage

It is the one walk over all history that a repeat build can skip without changing how anything is computed. Every
build stages every node-to-history-event row in a temp table and diffs it against `graph_history_events` in SQL,
although a daily delta changes the rows of a few nodes. Measured in process on synthetic stores, a repeat build with
nothing changed:

| Store | Repeat build | Publish pass | Of it, `graph_history.publish` | History event rows |
|---|---|---|---|---|
| h: 240k history rows | 18–21 s | 1.5–1.8 s | 1.5 s | 240k |
| g: 240k rows, group mail | 39–46 s | 3.8–4.4 s | 4.2 s | 782k |
| p: 30k rows, distinct pairs | 36–38 s | 3.3–3.6 s | 1.5 s | 236k |

So the gain is modest: about a tenth of g's repeat build, less on h and p. The big walk is the identities pass
(10–22 s of a repeat build). A per-row fold of it was tried and made repeat builds slower (it kept the walk and added
a lookup per row), so it needs its own spec, after this one.

## What is stored

`graph_history_digest(node_id TEXT PRIMARY KEY, digest BLOB NOT NULL, rows INTEGER NOT NULL)`: per node, a 128-bit
BLAKE2b over its sorted `(event_id, at, direct)` rows as last published, and their count. It holds only what
`graph_history_events` already holds for that node (its id, event ids and times), so it adds no personal data.

## What a build does

1. `rows.py` builds the history rows as today. Per node it computes the digest of its rows.
2. In the publish transaction, nodes whose digest equals the stored one are skipped. For the others (changed, new, or
   with no stored digest) and for stored nodes that are gone: delete that node's `graph_history_events` rows, insert
   its new rows, and upsert or delete its digest.
3. Both tables are written in the same commit as the rest of the Graph, under the existing fence, so a racing build is
   `Outdated` as today and a crash leaves both as they were.

## Keeping the digest honest

Anything else that writes `graph_history_events` would make a stored digest describe rows that are no longer there.
Today the generic deletion sweeps do that (forget, Work Fleet removal, exclusion, `merge_account`, `forget_copied`,
browsing cleanup), through `inventory.LINKS` (`person:node_id`, `message:event_id`). Rather than finding every path:

- Triggers on `graph_history_events` (insert, update, delete) delete the digest of the node they touch. Publish writes
  its rows first and its digests after, so its own writes don't clear what it just stored. An `INSERT OR REPLACE`
  fires no delete trigger unless recursive triggers are on, but its insert trigger clears the same node's digest.
- A missing digest is a changed node, so the worst a missed path can do is one full write of that node.
- `graph_history_digest` is in `inventory` next to `graph_history_events` (`LINKS person:node_id`), so deletion reach
  and its tests cover it. Forget, removal and source deletions therefore remove a node's digest in the same
  transaction as its rows, and leave nothing about a deleted message: the digest goes with the rows it summarized.
- It is a derived table. It is not a build input (`setup.GRAPH_INPUTS`): whatever clears a digest also changes
  `graph_history_events`, which is one. It is left out of exports next to `graph_history_events` (`coverage.LEFT_OUT`,
  caches), so an import builds it again. A backup copies the database whole, so a restored digest matches the
  restored rows; an emptied table only costs one full write.
- Secure delete: the table holds no text beyond node ids that `graph_history_events` already holds, so the existing
  rules for that table apply unchanged.

## Proof

- **Equality:** the phase 0 harness compares `graph_history_events` already. Added cases: forget a person whose
  history rows are published, a source tombstone of a history row, an exclusion, a Work Fleet removal, a merge that
  moves rows between nodes, a node that disappears, and a build after the digest table was emptied. Each is also run
  undone. The harness runs on h, g and p.
- **A test** that no code outside `graph_history.publish` writes `graph_history_digest`.
- **Measured** against main on h and g at 240k and p at 30k: the publish pass and the whole child build, cold and
  repeat (a daily delta of 1% of rows, and a merge of a large person), peak RSS, and the publish lock time.
- **Kept if** repeat builds are at least 3 s faster on g and not slower on h or p, cold builds within 5%, peak RSS
  not higher. Computing the digests must cost less than the diff it saves. One improvement round, then kept or
  dropped.
