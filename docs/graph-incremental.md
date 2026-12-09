# An incremental Graph build (design)

Status: design, revision 10. Revisions 1 to 5 kept the full rebuild and made it cheaper. The owner decided on a fully
incremental Graph instead: stored totals, updated from new, changed and deleted rows, in phases. Revisions 6 to 10
design that. Revision 10 answers the revision 9 reviews, listed at the end. Each phase is one pull request, measured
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
that leaves any per-history-row walk in place repeats that result, so phase 1 removes all of them at once, including
the ones outside the Graph passes (chat proof, embeddings, link publishing).

## Targets

- **Repeat build:** at least 3× faster than main's child build on h and g at 240k, and not slower on p. Peak RSS is
  within 50 MB of the same store with no history. A repeat build here means two cases: a daily delta of about 1% of
  rows, and a concentrated delta (a busy sender's reply, and a merge of a large person).
- **Cold build** (first build, weekly recompute, `FOLD_VERSION` change): within 10% of main. The first fold of a new
  Machine is reported apart from that. If phase 1 misses it, the PR reports the numbers and the owner decides.
- **Lock time:** no publish holds the write lock longer than 3 s on g or p at 240k (the app's busy timeout is 20 s).
- **Equality:** after every incremental build, the Graph equals a full rebuild's under the contract below.

## Principles

1. **The full rebuild is the reference.** It stays in the code. Every phase is tested against it, and production
   compares the two weekly.
2. **Stored contributions, totals updated in place.** Each history row's contribution is stored once, as compact
   rows. A change adds or subtracts its contribution from the totals of the keys it reaches (identifier, sender, node,
   pair). That is exact because every stored sum is an integer: weights are integer units (phase 0). Winners (names,
   last and first instants) are recomputed per reached key from its stored rows by the reducer the full rebuild uses.
3. **The full rebuild changes its formulas first.** Where stored totals need a different formula, the full rebuild
   switches to it in phase 0, with the Graph compared before and after and each difference listed. The incremental
   path never has a formula of its own.
4. **One resolver.** A row's accepted touches, gating, `listed`, `appears` and votes come from one function
   (`machine/graph/resolve.py`), used by both builds, at the same points in the pipeline as today.
5. **No per-history-row walk on a repeat build.** A repeat build reads the history rows that changed, and the stored
   rows of the keys they reach, through indexes. Everything else it reads per identifier, node or pair.
6. **Sealed, and nothing kept after Forget.**
   - Person and organization strings (identifiers, names, headlines, CRM, Stripe and X names, `appears` hints) are
     stored as numbers into one dictionary, `graph_ids(id, digest, value, refs)`, indexed by `digest`. `value` is
     sealed like messages (`message_seal.DERIVED`, sealed on insert) and `digest` is a keyed 128-bit BLAKE2b. Thread
     keys (without the account) and message-ids are stored as keyed digests only.
   - The digest key is derived from the message key. With protection off it is a random key in
     `graph_totals_state`, replaced on every reset.
   - Values that are plain in `events` already (`occurred_at`, kind, account) are stored plain, so the window is an
     indexed range. Each row also gets a plain `utc_at`, used for every instant comparison.
   - One interning function writes every dictionary value, and it refuses forgotten people on every path: touches,
     the owner's recipients, the true sender, `appears`, CRM and Stripe names (also of bulk addresses), domain
     winners, composed hints, thread-derived fields and the stored resolved sets. It checks both the forgotten
     identifiers and the `name:` keys Forget records, so a kept CRM row that names a forgotten person by name alone
     doesn't bring the name back.
   - `refs` counts references from every table that holds dictionary ids, fold and totals alike. The writer knows
     each row's ids, so a removed row decrements them and a value at zero is deleted in the same transaction.
   - Every transaction that deletes from these tables sets `secure_delete` on first, whether protection is on or
     not.

## Phase 0: the full rebuild's formulas (one PR, before any stored table)

- **Whole owner-local days for everything that fades:** strength, live strength, pairs, `org_nodes.heat` and its
  `heat_day`, project people, decisions and `Hidden`. Every faded value changes once a day, at the owner's midnight.
- **Integer weights.** A touch weight becomes integer micro-units (`round(w * 1_000_000)`), `DAY_CAP` is 1,000,000
  units per (node, day), and units are divided once, before fading. Pair weights become units of 1/2100
  (`0.2 / (n - 1)` for 2 to 8 nodes is exact; the 0.5 cap is 1050). `Hidden` sums units per (sender, day) and fades
  once per day instead of per mail.
- **Order-free float sums.** Strength, live strength, pair strength and `Hidden` sum their faded days with
  `math.fsum` over sorted days. Sums over nodes that stay floats (relations, `org_nodes`, decisions, projects) use
  `math.fsum` over sorted keys.
- **Ties and winners by value, not encounter.**
  - `shown_name`, `best`, `said_orgs` and `named_orgs` break exact count ties by `(-count, value)`.
  - Last-wins and first-wins fields (`crm_names`, `x_names`, headlines, `paying_names`, `Hidden`'s instant, reason and
    name) pick by UTC `(at, event_id)`, the same whether the row is a signal or history. `Hidden` keeps the latest
    non-empty name.
- **Fixed orders.** `_signals` and `graph_history.rows` order by `occurred_at, id`.
  - `Keys.together()` orders groups by their first member's UTC `(at, event_id)`. That is the encounter order today
    within one source, so merges change only where signals and history interleave; each change is listed.
  - `people` iterates nodes sorted; lookalikes pick a twin by lowest node id; `same_person` sorts by
    `(-score, a, b)` before its top-300 cut.
- **Unchanged on purpose:**
  - A node's day weight sums every accepted touch of its identifiers (not the maximum).
  - Pairs use the event's stored-offset date and count 2 to 8 nodes.
  - Clamps that don't fade (a manual person's `FLOOR`, a relation's 0.5, a manual project person's 0.5) are applied
    after fading.
- **The equality harness** (below) lands here.

Measured: the Graph before and after on h, g and p. Expected differences: names on exact ties, merges where signals and
history interleave, strengths within a day, and rounding to micro-units. Each one is listed in the PR, and phase 0 is
kept only with the owner's approval of that list.

## The change feed

- **Events.** `graph_dirty(seq INTEGER PRIMARY KEY AUTOINCREMENT, event_id)`, append-only, as
  `embeddings.CHANGE_TRIGGERS` does.
  - **What fires it:** insert, delete, and update of the columns the fold reads (`EVENTS_SHARED`'s, without `body`),
    when a value changed and the old or the new row is history. Browsing kinds never fire it.
  - **The window gate:** a row fires only when its `occurred_at` (old, new or either) is at or after
    `graph_totals_state.gate`. The gate is never later than any cutoff a running build may publish:
    - a reset sets it to `''`, so everything fires during a cold recompute;
    - `graph_history.advance()` lowers it in the same transaction that moves `since`;
    - a build whose cutoff is earlier than the stored one lowers it in a fenced write before it opens its snapshot;
    - only a publish raises it, to the cutoff it publishes, in the same commit.
  - **Always on.** The triggers fire also while the totals are not complete, so a cold recompute sees every change
    that lands during it. A reset clears the feed in its own transaction.
  - **Mail both ways.** A second, ungated trigger feeds `graph_mail_ways` (below) from every `gmail.message` insert,
    delete and change of `from`, `to`, `labels` or `occurred_at`, history or not, inside the window or before it.
  - **Reading it:** a build reads `DISTINCT event_id WHERE seq <= mark` and deletes `WHERE seq <= mark`.
  - **Keys:** `graph_dirty_keys(seq, kind, key)` holds keys whose winners need recomputing after a tombstone, read and
    consumed the same way.
  - **Too long:** a queue over 50,000 rows in the window means a full recompute.
- **One snapshot.** The build opens its read transaction first, then reads the feed's `mark`, the signals,
  `own_addresses.evidence` and the fold, all in that snapshot. A cold recompute reads the same way, so its `mark`
  matches its source reads, and it consumes only up to it. A change after the snapshot stays queued for the next
  build. When `setup.prepare` has to write, the build writes under the fence and then stops with `Outdated`; the
  retry reads everything again in one snapshot, where `setup.prepare` has nothing left to write. There is no
  `events_shared` retry.
- **The window.** The totals store their cutoff, `max(since, horizon)`. A build with an earlier cutoff reads
  `[new, old)` as new rows (`advance()` writes no event). A later cutoff turns the rows before it into deletions,
  found through the `occurred_at` index. An unset `since` means no history.
- **Resolved sets.** Some inputs decide which touches count: owner-kept senders and event ids (all of
  `mail_senders.KEPT`, plus promises and to-dos), the combined `wrote_to` (signals and history), and the history rows
  a signal copy shadows by message-id.
  - The totals store each set as last published, in a form an index can map back: owner-kept event ids as plain
    event ids (as `graph_dirty` already holds them), shadowed rows as message-id digests (indexed on `fold_events`),
    identifiers as `graph_ids` digests.
  - A build recomputes each set when its `data_stamps` counter moved (every build for the signal-derived ones), and
    takes the difference `old ^ new`.
  - Every history row of an identifier or event in the difference is re-resolved from the fold, without opening it.
- **Inputs digest, full recompute on change:** the computed owner after `setup.prepare` (emails, team, domains, slack,
  handles, phones, names), `self_records`, time zone, account scopes and `side_of_account`,
  `forgotten_people.people_now`, warm-up domains, rooms and `people_kept`, room names, `FOLD_VERSION`. These change
  rarely, so one cold build is the simple answer.
- **Other inputs**, by rule:
  - **The join pass reruns** (every build anyway): merges, `manual_nodes`, `identity_names`, `person_profiles`,
    `leaddelta_people`, `org_aliases`.
  - **Read per build as today, by passes that run over nodes or signals:** `decisions`, `event_projects`,
    `share_threads`, `share_private`, `side_rule`, `crm_tags`, `org_profiles`, `person_*`, `org_edits`, `projects`.
- **Signals-only builds** (`history=False`, after a removal) don't read or consume the feed and don't publish totals.

## What is stored

Every table has a rowid, as `message_seal` needs.

- **`fold_events`**, one row per history row in the window, future rows included:
  - account, kind, `occurred_at` (text, indexed), `utc_at` (indexed), owner-local day, stored-offset date;
  - message-id digest, thread digest and its `exact` flag, true sender, bulk-gated flag, `mass_mail` inputs;
  - list and unsubscribe flags, `listed`, verified sender, future flag;
  - for calendar rows, `created` and `updated`.
- **`fold_touches`**, one per touch of `touches()` (called as if the owner wrote to everyone):
  - event, position, identifier, raw name, plain-name id, `room_like`;
  - weight units and role with and without `wrote_to`, List-Id match;
  - `accepted` (after filters, gating and message-id winners) and `hidden` (counted for a hidden sender instead),
    updated whenever the event is resolved.
- **`fold_sent`**, the owner's recipients: event and identifier. Counted before message-id dedup and after
  unsubscribes.
- **`fold_appears`**: CRM contacts (all of them, also outside the touches), Stripe and Intercom names, headlines, X
  names, raw-name and List-Id evidence. Event, identifier or domain, field, value id.
- **`graph_mail_ways(address digest, direction, event, utc_at)`**, for chat proof's `_known_before`: one row per
  address and direction of every `gmail.message`, whatever its window or history flag, exactly as
  `chat_proof.py:248-255` reads them (from the sender when the owner didn't write it; from `to` when they did).
  Forgotten addresses are refused before hashing. "Known before" is then an earliest-`met` touch before the instant,
  or an earliest row in both directions before it, each one indexed read. A cold recompute fills it whole. When its
  trigger queue isn't drained, chat proof runs today's query for its few candidates instead.

Each history row is opened once, when it is new or changed, and the resolver turns it into these rows. Indexes:
`fold_touches(identifier, accepted, event)`, `fold_touches(event)`, `fold_events(thread)`, `fold_events(message-id)`,
`fold_events(occurred_at)`, `fold_events(utc_at)`, `fold_appears(event)`, `fold_appears(key, field)`,
`fold_sent(event)`, `fold_sent(identifier)`, `graph_mail_ways(address, direction, utc_at)`.

**Future rows.** A history row dated after now is folded at once. Everything the full rebuild takes from it at once
goes into the totals at once (votes, `listed`, `appears`, call counts, `Hidden`, name groups, history events and
count). What the full rebuild gates on `at <= now` (day units, pairs, accounts, `wrote`, last mail) waits in
`graph_future` and is added, once, when the row comes due.

Totals, history only, updated per change:

- **`graph_id_totals`**, one row per identifier:
  - its node, its domain id, its first event id;
  - `wrote_to` count, last mail as the true sender (at or before now) and the last verified one, the time-gated
    `wrote` maximum;
  - `listed` and List-Id match counts, call and non-call counts, first instant (UTC), work and personal counts (the
    `seen_in` mask is read from them);
  - headline and X name winners; name votes as `graph_votes(identifier, name, n)`; plain-name counts as
    `graph_plain_names(identifier, plain name, n)`, from the touches, not re-derived from votes; `appears` hints as
    `graph_id_appears(identifier, value, n)`; per-account counts as `graph_id_accounts(identifier, account, n)`.
- **`graph_domain_totals`**, one row per domain: CRM name (last wins), paying name (first wins), `said_orgs` votes.
- **`graph_name_groups`**: history message and exact-thread groups with at least two distinct accepted identifiers
  under one plain name, with their order key. A few hundred rows, updated per dirty event or thread, so
  `Keys.together()` never scans the fold.
- **`graph_day`**, per (identifier, owner-local day): integer units, and role counts (wrote, heard, met, dated), so a
  delete decrements them.
- **`graph_node_totals`**, per node: faded history strength, last day, last talk day, usual gap, owner days, met and
  talk flags, history count, `kept`. Recomputed for dirty nodes and at midnight. Live strength is signal-only and
  stays per build.
- **`graph_pairs`**, per (node pair, stored-offset date): uncapped integer units. **`graph_pair_totals`**, per pair:
  faded history strength and last day.
- **`graph_hidden_day`**, per (sender, owner-local day): integer units and mail count, and the sender's winners.
  Re-faded at midnight with the nodes.
- **`graph_history_events`**, as today, written per dirty node and per node whose `kept` flipped. A signals-only
  build that empties it marks every node's `kept` as unknown, so the next history build rewrites it whole.
- **`graph_future`**, the `at <= now` contributions of history rows dated after now, by `utc_at`.

## How a build combines history with signals

Signals keep today's path until phase 2: a few thousand to 15k rows, read and parsed per build, through the same
resolver. Signal contributions are never stored. Each build overlays them from scratch on the history totals, so a
signal that stops counting simply isn't there next time.

- **Which keys get the overlay.** Every key any signal contribution reaches, now or at the last build (stored as
  digests): identifiers and nodes from touches, and also from `appears` (every CRM contact, not only the first five),
  hidden senders, domains whose CRM, paying or `said_orgs` winners a signal feeds, and pairs. Those are recomputed
  from history totals plus signals. Every other key uses its history total unchanged. A published score is never a
  base.
- **Combining:** votes add, `wrote_to` is a union, day units add per (node, day) before `DAY_CAP`, pair units add
  before the cap. All integers, so the order doesn't matter; the faded days are then summed with `fsum` over sorted
  days.
- **Joins.** The join pass runs every build over identifier-level evidence, in phase 0's order, refused candidates
  included:
  - owner merges, the directory and manual people;
  - name groups: `graph_name_groups` plus the signals' groups, with the history touches of each thread a signal is on;
  - profiles, signatures and LeadDelta;
  - `join_names` and chat proof on the resulting union.
- **Chat proof by index.** `_known_before` reads `graph_mail_ways` and the earliest `met` touch. Rivals filter
  candidate identifiers by first name, then probe `fold_touches` by identifier and `utc_at`. Booking links, addresses and companies are read from the bodies
  of its candidates' events only.
- **Membership.** Nodes whose members changed, under their old and new ids, become dirty. For pairs, only the events
  with an identifier whose node changed become dirty, not every event of the surviving node.
- **Closeness.** A dirty node is recomputed from its identifiers' `graph_day` rows; a dirty pair from its
  `graph_pairs` rows. Accounts come from `graph_id_accounts`, next meeting from `graph_future`.
- **Passes after closeness.** In phase 1, people, organizations, lookalikes, same person, organization nodes,
  relations and rows run over all nodes and pairs from `graph_node_totals` and `graph_pair_totals`, as today.
  Partial runs come only if phase 1's profile shows these passes matter.
- **Sides and projects by index.** The side pass and `project_weights` read the accepted events of the threads and
  events that carry side or project evidence (`share_threads`, `event_projects`, decisions) through
  `fold_events(thread)` and the event index, not every accepted event.
- **Publishing.** `graph_links` is staged through a temp table and diffed in SQL, with
  `INSERT ... ON CONFLICT DO UPDATE ... WHERE` something changed, so unchanged links fire no trigger. The history
  publisher stages and diffs only the rows of dirty nodes and nodes whose `kept` flipped. Embeddings filter by id in
  SQL instead of loading all vectors. Repeat-build tests assert the rows each of these visits.
- **Published scores stay ordinary.** `graph_nodes.strength` and `graph_links.strength` keep today's faded values, so
  no reader changes and Team Graph scores stay comparable.

## Time passing

Faded values change once a day. The skip mark adds the owner-local day, and the hourly backstop
(`GRAPH_KEEP_SECONDS`) stays, so future rows that came due and the Sunday recompute still run on a quiet day. The
first build after midnight re-fades `graph_node_totals`, `graph_pair_totals` and `graph_hidden_day` from their day
rows and runs the normal passes. That opens no history row; its time is measured. Each build adds the
`graph_future` contributions that came due (by `utc_at`) and deletes them from `graph_future`. Unnamed work and
project signals are signal-only, as today.

## How each change updates the totals

| Change | What the build does |
|---|---|
| New row | Open and fold it, resolve it, add its units and counts. Its identifiers, nodes and pairs become dirty. |
| Changed row | Subtract its old fold rows, replace them, add the new ones. Old and new keys become dirty. |
| No longer history | As changed, with no new fold. |
| Deleted at the source (tombstone) | In the tombstone's own transaction, `graph_totals.remove_events` (the same function a build uses) subtracts the event's contributions from the totals, queues the keys it reached in `graph_dirty_keys`, deletes its fold rows and decrements `refs`, and bumps `publish_seq` so a running build is `Outdated`. The next build recomputes the winners of those keys from the remaining rows. Nothing of the event waits on disk for a build. |
| A resolved set changes (first reply to a sender, the last sent mail gone, a signal copy shadowing a history row, a role or merge making someone kept) | The rows of the identifiers or events in `old ^ new` are re-resolved from the fold, without opening them. |
| Merge, split, undo, "not the same", directory, profile, LeadDelta | The join pass reruns; nodes whose membership changed become dirty. |
| Forget, Work Fleet removal, `merge_account`, `forget_copied`, exclusion that took out a folded event, undoing a to-do that deletes history rows | In the same transaction, before generic sweeps, one schema-aware `graph_totals.reset` clears fold, totals, dictionary and feed and sets `complete = 0`. Routine merges (`notification_update_merged`) don't reset. |
| Sealing on or off (`message_seal.protect` and `unprotect`), restore (`backup._open_tree`, `backup.apply_hosted` with `secure_delete` on), import (`moving.py`) | Reset, before anything opens sealed columns. |
| A change to the inputs digest | Full recompute. |

**Full recompute.** Today's full rebuild that also writes the fold and totals, inside #2587's read snapshot, values
sealed before they reach temp tables. It then publishes in one fenced transaction if that stays under the 3 s lock
target. If phase 1 measures more, it writes in bounded chunks behind `complete = 0`, and each chunk's own
`BEGIN IMMEDIATE` checks `graph_edits` first, so a forget or removal meanwhile aborts it with `Outdated` and leaves no
row after the reset. Only the final fenced transaction sets `complete = 1`, publishes the Graph, raises the gate and
consumes the feed; a build stopped before it leaves `complete = 0` and the next build starts over. The skip mark adds
the earlier chunks' own counter changes. The weekly recompute diffs against the stored totals instead of rewriting
unchanged rows.

## Concurrency

- **One state row.** `graph_totals_state` (one row: `complete`, `publish_seq`, cutoff, resolved-set digests, inputs
  digest, `built_day`) is in `GRAPH_WATCHED`. Every publish bumps `publish_seq`, and `reset` upserts the row, so even
  an empty state fires the trigger. A second build from the same totals, or across a reset, is `Outdated`.
- **One commit.** Under `BEGIN IMMEDIATE` the totals, the Graph rows and the consumed feed rows are written in one
  commit. A crash leaves the feed as it was.
- **Timeouts.** A child over its time budget raises `Stopped` and keeps the previous Graph. Only on a timeout does
  `graph_apart.py` stop falling back to the server process; in-memory stores and sandbox errors keep the fallback.
- **Skip test.** `graph_dirty`, the fold and totals tables go into `UNCOUNTED` in `tests/test_graph_skip.py`; the
  feed is already counted through `events_shared`.

## Equality contract and harness

- **Compared:** every `graph_*` table and `mail_hidden`, at the same `now`, from the same starting `entity_ids`, with
  a deterministic entity allocator in tests.
  - Left out: `graph_state.took_ms`, `graph_probable.at`, and the totals' own bookkeeping.
  - Compared separately: entities' minimum event id and lookalikes' minimum instant.
  - Floats are compared exactly.
- **The harness** (`tests/graph_incremental.py`, from phase 0) applies each change, builds incrementally, builds a
  copy from scratch, and compares. Every case is also run undone. The cases:
  - **Rows:** new; edited (title only, metadata); deleted and un-deleted; leaving history; `advance()`; the horizon
    passing; a future row before and after it comes due; mixed offsets at the cutoff and around now; DST; two copies
    with one `occurred_at`; a deep backfill before the window; a backfill insert and a metadata edit during a build
    that widens the window.
  - **Senders:** a first reply to a non-bulk sender (0.15 to 0.30), and a first reply by a signal to a history-only
    bulk sender; an old Promotions mail answered later; a forgotten address first in the touches; "Show as a person";
    a role or merge making someone kept; a List-Id on a To address; a hidden sender crossing the floor at midnight.
  - **Signals:** a signal that stops counting (deleted, or shadowed) while its node gets no history change; a CRM
    signal whose sixth contact is a history person, then deleted.
  - **Duplicates and votes:** a signal copy shadowing a history row, then deleted; a winner deleted; tied names; a
    newer signal and an older history row for the same CRM, X or headline field.
  - **Joins:** a thread with one name in history and one in a signal; a new List-Id making an address shared; "not
    the same" blocking a later edge, then undone; chat proof gained and lost; a known-before mail older than the
    window deleted or excluded; one-way old mail, then an old reply backfilled; chat proof while the mail-ways queue
    is not drained.
  - **Closeness and pairs:** two addresses of one person on one mail; a 9-person event becoming 8 by a merge; pairs
    on one day in history and signals; floor crossings by time alone (across local midnight) and by a delete; a
    sender offset ahead of the owner's date.
  - **Downstream:** a first name appearing; a confusable domain's standing changing; an alias reparenting people; a
    share verdict on a history thread; a same-person score tie at the 300 cut.
  - **Lifecycle:** forget with a kept group mail, kept spam and a CRM contact past the fifth, then a cold rebuild,
    then reading the raw file and the dictionary lookups for the address and name, with protection on and off; a
    forgotten name on a kept CRM row as the account name; a source tombstone, with an unrelated contribution on the
    same day surviving it; Work Fleet removal; exclusion; restore; sealing on and off; a staged export and a nightly
    snapshot read as files; `FOLD_VERSION` bumped.
  - **Concurrency:** a delete and a tombstone during a build; two builds; an insert and a metadata edit after a cold recompute's
    snapshot; a totals-only publish racing another build; a forget during a cold recompute, chunked or not;
    `setup.prepare` writing, then the retry.

## Fallbacks in production

- **Weekly full recompute:** Sunday 04:00 in the owner's time (`kept.fresh_since`), never in 01:30–03:30. It rebuilds
  from opened rows, replaces what differs, and logs to the error feed only when the count of differing totals is
  above zero (a count, no identifiers).
- **Sampled self-check:** once a day, one random node with at most 200 history rows. Its rows are opened and run
  through the full rebuild's reducer with the build's own resolved sets, and compared with the stored totals. A
  mismatch logs `graph_check mismatch=<n>` and schedules the next build as a full recompute; it never resets the
  fold itself. It ships behind a flag and is turned on after its own harness case passes. Both reviewers suggested
  dropping it in favor of the weekly recompute alone; it stays because the owner asked for a sampled check, and it is
  cheap and non-destructive.
- **`FOLD_VERSION`** is a plain integer, bumped when what the fold stores or how it reads a row changes. A missed bump
  is caught by the harness in CI and by the weekly recompute on Machines.

## Privacy, export, deletion

- **Sealed:** principle 6. Forgotten identifiers never enter the dictionary on any path. With protection off, values
  are as plain on disk as messages are, and `secure_delete`, set by every transaction that deletes from these
  tables, wipes removed ones.
- **One strip helper** removes the fold, totals, dictionary and feed from any copy that leaves the live store: staged
  exports (`moving.py`), `backup.stage`, nightly snapshots, `Store.copy_before`, `backup.snapshot_before_change`
  (also for an older before-change file already on disk) and `work_removal`'s backup. It runs before sealed columns
  are opened and vacuums the copy. A test reads each file.
- **Inventory:** the tables go in a `DERIVED_RESET` list in `machine/export/inventory.py`, which
  `tests/test_deletion_reach.py` recognizes, with tests that they are empty after forget, Work Fleet removal,
  exclusion, and that a source tombstone leaves nothing of the event. They count as regenerable for retention.
- **Lasting knowledge:** none is lost. Everything stored is derived and regenerable from the events.

## Phases

Each phase is one PR. It keeps the full rebuild, passes the harness for its stages, and is measured on h, g and p at
240k (p's 240k baseline is recorded first). The measurements cover:

- cold, daily, concentrated and midnight builds;
- rows visited and values opened;
- peak RSS, temp space, size on disk;
- publish lock time, WAL growth, and sync and backfill throughput with the triggers.

A phase is kept only if it meets its targets. It gets one improvement round, after which it is dropped.

| Phase | Contents | Kept if |
|---|---|---|
| 0 | Whole-day fading, integer units, winners by value, fixed orders, the equality harness | The Graph differs only in the listed ways, approved by the owner; build time within noise |
| 1 | Feed, fold, dictionary, resolver, totals, name groups, joins over identifier evidence, closeness for dirty nodes and pairs, signal overlay, indexed chat proof, staged link publish, SQL embeddings filter, midnight rule, `Stopped` on timeout | Repeat, cold, memory and lock targets on h and g; not slower on p |
| 2 | Signals through the same tables (`history=0`) | 240k signals (1416 s on main) meet the same targets |

Phase 1 is the opening and the identities pass together (28–57 s of h's and g's 38–98 s), which is why it is the first
measured phase. Splitting it does not work: the earlier tries show any per-row walk left in place keeps the build
slow. Partial runs of the passes after closeness are a phase only if phase 1's profile shows them worth it.

## Answers to the revision 9 reviews

Revision 9 answered the revision 8 reviews (Codex: 1 blocker, 4 highs; Antigravity: 4 blockers, 5 highs). Round 4
found the following; revision 10 answers each.

| Finding | Answer |
|---|---|
| Codex blocker 1, Antigravity blocker 3: the window gate misses rows while the window widens, or during a cold build | A separate `gate` in `graph_totals_state`: `''` after a reset, lowered by `advance()` and before a widening build's snapshot, raised only by a publish. |
| Codex blocker 2, Antigravity blocker 1: a tombstone deletes the fold the next build needs to subtract | The tombstone transaction subtracts the contributions itself (`remove_events`, shared with builds), queues the keys for winners, then deletes; `refs` counts every table. |
| Codex blocker 3, Antigravity blocker 2: an earliest instant can't say whether mail went both ways; batch lag; old deletes; forgotten | `graph_mail_ways` by address digest and direction over all mail, ungated trigger, filled whole on a cold build, forgotten refused; today's query while its queue isn't drained. |
| Codex blocker 4: the overlay misses signal contributions without a touch | Overlay keys from every contribution: `appears` (all CRM contacts), hidden senders, domain winners, pairs. |
| Antigravity blocker 4: no `secure_delete` with protection off | Every deleting transaction sets it; a digest key of its own when protection is off. |
| Antigravity blocker 5: future rows | Folded at once; only the `at <= now` contributions wait in `graph_future`, added once when due. |
| Antigravity blocker 6: float order across days, `Hidden` per mail | Phase 0: `fsum` over sorted days; `Hidden` in day units. |
| Codex high 1: a forgotten name on a kept CRM row | The interner also checks Forget's `name:` keys, for domain names and composed hints. |
| Codex high 2: sides and the history publisher still read all history | Indexed reads by thread and event; history staging scoped to dirty and `kept`-flipped nodes; rows visited asserted. |
| Antigravity high 7: digests can't map back to event ids | Owner-kept as event ids, shadowed as message-id digests, identifiers as `graph_ids` digests. |
| Antigravity high 8: a torn snapshot after `setup.prepare` | It writes, then `Outdated`; the retry reads in one snapshot. |
| Antigravity high 9: mixed offsets | Plain indexed `utc_at` for every instant comparison. |
| Antigravity high 10: `refs` and `appears` | `refs` over all tables; `appears` as dictionary ids in `graph_id_appears`. |
| Should-fix (both) | Chunked publish's final commit and skip mark; link upserts that fire no trigger on unchanged rows; signals-only builds marking `kept` unknown; `DAY_CAP` per node; role counts; hidden mail counts; plain-name counts; thread digest without account; indexes; strip helper call sites; browsing kinds excluded. |

Settled before round 4 and not reopened: the sampled self-check (non-destructive, flagged), phase 0's listed
differences for the owner's approval, phase 1 as one PR, the targets.
