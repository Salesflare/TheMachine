# An incremental Graph build (design)

Status: design, revision 8. Revisions 1 to 5 kept the full rebuild and made it cheaper. The owner decided on a fully
incremental Graph instead: stored totals, updated from new, changed and deleted rows, in phases. Revisions 6 to 8
design that. Revision 8 answers the revision 7 reviews, listed at the end. Each phase is one pull request, measured
against main and kept only if it wins.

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
Both were closed: the passes after the opening still walked every row, so repeat builds won 10–15% at best. A phase
that leaves any per-history-row walk in place repeats that result, so phase 1 removes all of them at once.

## Targets

- **Repeat build:** at least 3× faster than main's child build on h and g at 240k, and not slower on p. Peak RSS is
  within 50 MB of the same store with no history. A repeat build here means two cases: a daily delta of about 1% of
  rows, and a concentrated delta (a busy sender's reply, and a merge of a large person).
- **Cold build** (first build, weekly recompute, `FOLD_VERSION` change): within 10% of main. The first fold of a new
  Machine is reported apart from that. Writing the fold is the main risk to this target. If phase 1 misses it, the
  PR reports the numbers and the owner decides.
- **Equality:** after every incremental build, the Graph equals a full rebuild's under the contract below.

## Principles

1. **The full rebuild is the reference.** It stays in the code. Every phase is tested against it, and production
   compares the two weekly.
2. **Stored contributions, totals recomputed per key with the same code.** Each history row's contribution is stored
   once, as compact rows.
   - A key that a change reaches (an identifier, a sender, a node or a pair) is recomputed from that key's stored rows
     by the same reducer the full rebuild uses.
   - Integer counts are incremented in place. Float sums use `math.fsum`, which gives the same result in any order,
     so a total is equal to the bit whichever rows it is summed from.
3. **The full rebuild changes its formulas first.** Where storing totals needs a different formula, the full rebuild
   switches to it in phase 0, with the Graph compared before and after and each difference listed. The incremental
   path never has a formula of its own.
4. **One resolver.** A row's accepted touches, gating, `listed`, `appears` and votes come from one function
   (`machine/graph/resolve.py`), used by both the full rebuild and the incremental build, at the same points in the
   pipeline as today.
5. **No per-history-row walk on a repeat build.** A repeat build reads the history rows that changed, and the stored
   rows of the keys they reach through indexes. Everything else it reads per identifier or per node (5–15k).
6. **Sealed, and nothing kept after Forget.**
   - Identifiers, names, thread keys and every text value are stored as numbers that point into one dictionary,
     `graph_ids(id, digest, value)`. The `value` column is sealed like messages (`message_seal.DERIVED`) and `digest`
     is a keyed 128-bit BLAKE2b, so a copy of the file without the key shows numbers, counts and dates only.
   - Forgotten identifiers are dropped before anything is stored, also from group mail and meetings that are kept.
   - A value is opened only when a key it belongs to is recomputed, or when the join pass needs it to order a
     multi-identifier group.

## Phase 0: the full rebuild's formulas (one PR, before any stored table)

- **Whole owner-local days for everything that fades.** This covers strength, live strength, pairs,
  `org_nodes.heat` (project strength and trend) and `Hidden`. Every faded value then changes once a day, at the
  owner's midnight.
- **Order-free sums.** Day weights, strength, live strength and `Hidden` use `math.fsum`. Pair weights become integer
  units of 1/2100: `0.2 / (n - 1)` for 2 to 8 nodes is an exact multiple, and the 0.5 cap is 1050. Units are divided
  once, before fading.
- **Ties by value.** `shown_name`, `best` (joins), `said_orgs` and `named_orgs` break exact count ties by
  `(-count, value)` instead of first encounter. A delete then only decrements a count.
- **Fixed orders.** `_signals` and `graph_history.rows` order by `occurred_at, id`. `Keys.together()` sorts its
  groups by (message before thread, then key) instead of dict insertion order.
- **Unchanged on purpose:**
  - A node's day weight sums every accepted touch of its identifiers (not the maximum).
  - Pairs use the event's stored-offset date and count 2 to 8 nodes.
  - The window compares `occurred_at` text.
  - Clamps that don't fade (a manual person's `FLOOR`, a relation's 0.5, a manual project person's 0.5) are applied
    after fading.
- **The equality harness** (below) lands here.

Measured: the Graph before and after on h, g and p. Expected differences: names on exact ties, strengths within a day,
and last-digit float differences. Each one is listed in the PR.

## The change feed

- **Events.** `graph_dirty(seq INTEGER PRIMARY KEY AUTOINCREMENT, event_id)`, append-only, as
  `embeddings.CHANGE_TRIGGERS` does.
  - **What fires it:** insert, delete, and update of `stamps.EVENTS_SHARED`'s columns. An update fires only when a
    value changed, and only when the old or the new row is history.
  - **What doesn't:** browsing kinds, and anything while the totals are not complete (`graph_totals_state.complete =
    0`). So sealing on or off, which resets first, queues nothing.
  - **Reading it:** a build reads `DISTINCT event_id WHERE seq <= mark` and deletes `WHERE seq <= mark`.
  - **Too long:** a queue over 50,000 rows means a full recompute.
- **The window.** The totals store the cutoff they were built for, `max(since, horizon)`.
  - A build with an earlier cutoff reads `[new, old)` as new rows. That happens when `advance()` admits history,
    which writes no event.
  - A later cutoff turns the rows before it into deletions.
- **Resolved sets, not stamps.** Some inputs decide which touches count: owner-kept senders and event ids (all of
  `mail_senders.KEPT`, plus promises and to-dos), warm-up domains, rooms and `people_kept`, room names, the computed
  owner after `setup.prepare` (addresses, names, numbers and handles, including what `owner.learn` adds from sent
  mail), the combined `wrote_to` (signals and history), and the history rows a signal copy shadows by message-id.
  - The totals store each of these sets as last published.
  - A build recomputes each set when its `data_stamps` counter moved (every build for the signal-derived ones), and
    takes the difference `old ^ new`.
  - Every history row of an identifier or event in the difference is re-resolved from the fold, without opening it.
  - A change to the owner's addresses, names or domains means a full recompute.
- **Other inputs**, by rule:
  - **The join pass reruns** (every build anyway): merges, `manual_nodes`, `identity_names`, `person_profiles`,
    `leaddelta_people`, `org_aliases`.
  - **Full recompute:** `forgotten_people` itself (unforget and journal restores), owner tables, time zone, account
    scope or boundary.
  - **Read per build as today, by passes that run over nodes or signals:** `decisions`, `event_projects`,
    `share_threads`, `share_private`, `side_rule`, `crm_tags`, `org_profiles`, `person_*`, `org_edits`, `projects`.
- **Watermark.** The build reads the feed's highest `seq` before it reads the signals and consumes only up to it, so
  a change that lands in between stays pending.
- **Snapshot check.** If `events_shared` moved between the signals read and the snapshot (`setup.counters` already
  records it), the try is `Outdated` and reads again. The last try holds the lock, as today. This keeps signals and
  history from one moment.
- **Signals-only builds** (`history=False`, after a removal) don't read or consume the feed and don't publish totals.

## What is stored

All columns are numbers: ids into `graph_ids`, days, flags, counts. Every table has a rowid, as `message_seal` needs.

- **`fold_events`**, one row per history row in the window:
  - account, kind, `occurred_at` (text id), owner-local day, stored-offset date;
  - message-id digest, thread id, true sender, bulk-gated flag, `mass_mail` inputs;
  - list and unsubscribe flags, `listed`, verified sender, future flag.
- **`fold_touches`**, one per touch of `touches()` (called as if the owner wrote to everyone), forgotten identifiers
  dropped:
  - event, position, identifier, raw name, plain-name digest;
  - weight and role with and without `wrote_to`, List-Id match;
  - `accepted` (after filters, gating and message-id winners), updated whenever the event is resolved.
- **`fold_sent`**, the owner's recipients: event and identifier. They are counted before message-id dedup and after
  unsubscribes.
- **`fold_appears`**: CRM contacts (also outside the touches), Stripe and Intercom names, headlines, X names. Event,
  identifier or domain, field, value id.

Each history row is opened once, when it is new or changed, and the resolver turns it into these rows.

Indexes on `fold_touches(identifier, accepted)`, `fold_events(thread)`, `fold_events(message-id)` and
`fold_touches(event)` serve:

- `Keys.signals` and `Keys.threads`;
- name groups (accepted touches by message, and by account, thread and plain-name digest);
- `project_weights` and `sides`, queried by the events and threads they name;
- `decisions` by its cards' event ids;
- entities' first event per identifier.

Totals, recomputed per dirty key:

- **`graph_id_totals`**, one row per identifier:
  - `wrote_to` count, last mail as the true sender (≤ now) and the last verified one;
  - `listed`, call and non-call counts, first instant (UTC), `seen_in` mask, headline and X name winners;
  - name votes, as `graph_votes(identifier, name, n)`.
- **`graph_domain_totals`**, one row per domain: CRM name (last wins), paying name (first wins), `said_orgs` votes.
- **`graph_day`**, per (identifier, owner-local day): the fsum of accepted weights, and role bits (wrote, heard, met,
  undated) for all and for live.
- **`graph_pairs`**, per (node pair, stored-offset date): integer units.
- **`Hidden`**, per sender, recomputed by `Hidden.add` over the sender's gated mail.
- **`graph_history_events`**, as today, written per dirty node.
- **`graph_future`**, history rows dated after now.

## How a build combines history with signals

Signals keep today's path until phase 2: a few thousand to 15k rows, read and parsed per build. They go through the
same resolver. The build combines them with the history totals of the identifiers they touch, plus the dirty ones:
votes add, `wrote_to` is a union, and day weights are an fsum per identifier and day before `DAY_CAP`.

- **Joins.** The join pass runs every build over identifier-level evidence, in phase 0's fixed order, refused
  candidates included:
  - owner merges, the directory and manual people;
  - name groups from accepted touches, history and signals together (for each thread a signal is on, its history
    touches are loaded too);
  - profiles, signatures and LeadDelta;
  - `join_names` and chat proof on the resulting union.

  Chat proof keeps its own reads: `_known_before` over all mail (outside the window too), rivals, and the body reads
  for addresses, booking links and companies. These are bounded by its candidates, and measured with busy chats.
- **Membership.** The totals store each identifier's node. Nodes whose members changed, under their old and new ids,
  become dirty, and every history event on a node whose membership changed becomes dirty for pairs. An ordinary
  changed event dirties only its own pairs.
- **Closeness.** For a dirty node, the build combines its identifiers' history days with its signal days per day,
  applies `DAY_CAP`, and fades. Pairs work the same way per dirty pair, capped at 1050 units after history and signals
  are combined. Roles, last day, accounts and next meeting come from `graph_day` and `graph_future`. `info.history`
  is the node's distinct history events, from `graph_history_events`.
- **Passes after closeness.** In phase 1, people, organizations, lookalikes, same person, organization nodes,
  relations and rows run over all nodes (5–15k), from totals, as today. `graph_publish` already writes only what
  changed. Partial runs come only if phase 1's profile shows these passes matter on h and g.
- **Published scores stay ordinary.** `graph_nodes.strength` and `graph_links.strength` keep today's faded values, so
  no reader changes and Team Graph scores stay comparable.

## Time passing

With whole-day fading, faded values change once a day. A build is due when the owner-local day differs from the
totals' `built_day`; the build skip mark includes that day. The first build after midnight marks every node dirty and
runs the normal passes from stored totals. That takes about 1–3 s, and it opens no history row. History rows dated
after now are kept in `graph_future`, and each build treats the ones that passed as changed. Unnamed work and project
signals are signal-only, and are computed per build as today.

## How each change updates the totals

| Change | What the build does |
|---|---|
| New row | Open and fold it, then resolve it. Its identifiers, nodes and pairs become dirty. |
| Changed row | Its old fold rows say what it reached. They are replaced, and both old and new keys become dirty. |
| Deleted at the source, or no longer history | As changed, with no new fold. Dictionary values no row references any more are deleted in the same publish. |
| A set in "Resolved sets" changes (first reply to a sender, the last sent mail gone, a signal copy shadowing a history row, a room or warm-up domain marked, a role or merge making someone kept, the owner's sent-from addresses) | The rows of the identifiers or events in `old ^ new` are re-resolved from the fold, without opening them. |
| Merge, split, undo, "not the same", directory, profile, LeadDelta | The join pass reruns, and nodes whose membership changed become dirty. |
| Forget, Work Fleet removal, `merge_account`, `forget_copied`, exclusion (when it removed rows), undoing a to-do that deletes history rows | In the same transaction, `graph_totals.reset` clears every fold, total and dictionary row and sets `complete = 0`. The next build is a full recompute. |
| Sealing on or off (`Store.message_protection`), restore (`backup._open_tree` before it opens anything, `backup.apply_hosted`), import (`moving.py`) | Reset, before anything opens sealed columns. |
| Owner identities, time zone, account scope, `FOLD_VERSION`, unforget | Full recompute. |

A full recompute is today's full rebuild that also writes the fold and totals. It computes into temp tables inside
#2587's read snapshot (the authorizer allows `temp`), then publishes under the fence in the same transaction as the
Graph. Nothing is written to the store before that, so a forget or removal meanwhile makes the try `Outdated`, and no
stale rows are left on disk. The lock time of that publish is measured. It mostly runs at the weekly recompute, Sunday
04:00.

## Concurrency

- **One state row.** `graph_totals_state` (one row: `complete`, `publish_seq`, cutoff, resolved-set digests, owner
  digest, `built_day`) is in `GRAPH_WATCHED`. Every totals publish bumps `publish_seq`, and every reset updates the
  row. A second build computed from the same totals, or across a reset, sees `graph_edits` move and is `Outdated`,
  even when nothing in the Graph changed.
- **One commit.** Under `BEGIN IMMEDIATE` the totals, the Graph rows and the consumed feed rows are written in one
  commit. A crash leaves the feed as it was.
- **Timeouts.** A child over its time budget raises `Stopped` and keeps the previous Graph. `graph_apart.py` no longer
  falls back to building in the server process.
- **Skip test.** `graph_dirty` goes into `GRAPH_INPUTS`. The fold and totals tables go into `UNCOUNTED`, as derived
  tables, so `tests/test_graph_skip.py` stays exact.

## Equality contract and harness

- **Compared:** every `graph_*` table and `mail_hidden`, at the same `now`, from the same starting `entity_ids`, with
  a deterministic entity allocator in tests.
  - Left out: `graph_state.took_ms`, `graph_probable.at`, and the totals' own bookkeeping.
  - Compared separately: entities' minimum event id and lookalikes' minimum instant.
  - Floats are compared exactly.
- **The harness** (`tests/graph_incremental.py`, from phase 0) applies each change, builds incrementally, builds a
  copy from scratch, and compares. Every case is also run undone. The cases:
  - **Rows:** new; edited (title only, body only, metadata); deleted and un-deleted; leaving history; `advance()`;
    the horizon passing; a future row passing; mixed offsets at the cutoff; DST; two copies with one `occurred_at`.
  - **Senders:**
    - a first reply to a non-bulk sender (0.15 to 0.30), and a first reply by a signal to a history-only bulk
      sender;
    - an old Promotions mail answered later;
    - a room or a forgotten address first in the touches, a warm-up domain marked, "Show as a person";
    - a role or merge making someone kept, a List-Id on a To address.
  - **Duplicates and votes:** a signal copy shadowing a history row, then deleted; a winner deleted; tied names.
  - **Joins:** a thread with one name in history and one in a signal; a new List-Id making an address shared; "not
    the same" blocking a later edge, then undone; chat proof gained and lost.
  - **Closeness and pairs:** two addresses of one person on one mail; a 9-person event becoming 8 by a merge; pairs
    on one day in history and signals; floor crossings by time alone (across local midnight) and by a delete.
  - **Downstream:** a first name appearing; a confusable domain's standing changing; an alias reparenting people; a
    share verdict on a history thread.
  - **Lifecycle:** forget with a kept group mail, then a cold rebuild, then reading the raw file for the address and
    name; Work Fleet removal; exclusion; restore; sealing on and off; `FOLD_VERSION` bumped.
  - **Concurrency:** a delete during a build; two builds; a reply between the signals read and the snapshot; a
    totals-only publish racing another build; a forget during a cold recompute.

## Fallbacks in production

- **Weekly full recompute:** Sunday 04:00 in the owner's time (`kept.fresh_since`), never in 01:30–03:30. It rebuilds
  from opened rows, logs how many totals differed (a count, no identifiers) to the error feed, and replaces them.
- **Daily sampled check:** once a day, one random node with at most 200 history rows. Its rows are opened, resolved
  with the build's own resolved sets, and compared with the stored totals. A mismatch logs `graph_check mismatch=<n>`
  and resets.
- **`FOLD_VERSION`** is a plain integer, bumped when what the fold stores or how it reads a row changes. A missed bump
  is caught by the harness in CI, and by the weekly recompute on Machines.

## Privacy, export, deletion

- **Sealed:** principle 6. Forgotten identifiers never enter the fold.
- **Export and backups:** `moving.py` deletes the fold, totals and dictionary from the staged copy before it opens
  sealed columns, then vacuums the copy, as it does for browsing. `backup.stage` does the same, so snapshots carry no
  fold. A test reads the exported file itself.
- **Inventory:** the tables are in `inventory.OWN`, with `reset` as their owner on every destructive path, and in
  `REGENERABLE` for retention. `tests/test_deletion_reach.py` checks they are empty after forget, Work Fleet removal
  and exclusion.
- **Lasting knowledge:** none is lost. Everything stored is derived and regenerable from the events.

## Phases

Each phase is one PR. It keeps the full rebuild, passes the harness for its stages, and is measured on h, g and p at
240k (p's 240k baseline is recorded first). The measurements cover:

- cold, daily and concentrated builds;
- rows visited and values opened;
- peak RSS, temp space, size on disk;
- publish lock time, WAL growth, and sync throughput with the triggers.

A phase is kept only if it meets its targets. It gets one improvement round, after which it is dropped.

| Phase | Contents | Kept if |
|---|---|---|
| 0 | Whole-day fading, fsum and pair units, ties by value, fixed orders, the equality harness | The Graph differs only in the listed ways; build time within noise |
| 1 | Feed, fold, dictionary, resolver, totals, joins over identifier evidence, closeness and pairs for dirty nodes, scoped `graph_history_events`, midnight rule, `Stopped` on timeout | The targets above on h and g, not slower on p, cold within 10% |
| 2 | Signals through the same tables (`history=0`) | 240k signals (1416 s on main) meet the same targets |

Partial runs of the passes after closeness are a phase only if phase 1's profile shows them worth it.

## Answers to the revision 7 reviews

| Finding | Answer |
|---|---|
| Codex 1, Antigravity 1–2: plain names and identifiers; forgotten people folded back from kept group mail | Everything stored is a number into a sealed dictionary; forgotten identifiers dropped before storing; a test reads the raw file after forget and a cold rebuild. |
| Codex 2, Antigravity 7: cold chunks written after a reset | Cold recomputes compute in temp tables and publish in one fenced transaction; no `gen` column. |
| Codex 3, Antigravity 3, 5: filter inputs, `owner_kept`, `owner.learn`, signal `wrote_to` and copies | Resolved sets stored and diffed (`old ^ new`), including the computed owner, combined `wrote_to` and shadowed rows; one resolver. |
| Codex 4, Antigravity 9: float order, tie orders | `math.fsum`, integer pair units, `occurred_at, id`, sorted `together()`, ties by value. |
| Codex 5, Antigravity 8: join order, cross-boundary threads, chat proof's reads, per-row walks in sides, decisions, `project_weights` | Fixed join order in phase 0; threads loaded across history and signals; chat proof keeps its bounded reads; those passes query the fold by event and thread. |
| Codex 6, Antigravity 6: instant-based fading, daily pass | Heat and `Hidden` on whole days too; the daily pass is the normal passes with every node dirty; the skip mark includes the day. |
| Codex 7, Antigravity 3.4: what to republish | The passes after closeness run over all nodes in phase 1; `graph_publish` diffs everything. |
| Codex 8, Antigravity 4: one snapshot, feed table, history flips | `events_shared` check between signals and snapshot; append-only feed; old or new history fires it. |
| Codex 9, Antigravity 14: harness and gates | Deterministic allocator, normalized fields, phase 1's own criterion, p at 240k, lock time and WAL measured. |
| Antigravity 10: resets and deletion reach | Tables in `inventory.OWN`; reset on the listed paths, before opening; exclusion resets only when it removed rows. |
| Antigravity 11–13: pair scope, future rows, sampled check | Pair invalidation only on membership change; every future history row tracked; the check is daily, bounded, and uses the build's sets. |
| Antigravity simplify | Taken: `fold_groups` dropped, integer pairs, no separate daily pass, append-only feed, wide per-identifier and per-domain tables, partial people deferred. |
