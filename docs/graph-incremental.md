# An incremental Graph build (design)

Status: design, revision 7. Revisions 1 to 5 kept the full rebuild and made it cheaper. The owner decided on a fully
incremental Graph instead: stored totals, updated from new, changed and deleted rows, in phases. Revision 6 designed
that, and revision 7 answers its two reviews (table at the end). Each phase is one pull request, measured against main
and kept only if it wins.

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
that leaves any per-history-row walk in place repeats that result, so phase 1 removes all of them at once (below).

## Targets

- **Repeat build** (a daily delta, about 1% of rows, plus one concentrated delta: a busy sender and a large merged
  person): at least 5× faster than main's child build on h, g and p at 240k. Peak RSS within 50 MB of the same store
  with no history.
- **Cold build** (first build, weekly recompute, `FOLD_VERSION` change): no slower than main beyond 10%. The first
  fold of a new Machine is measured and reported apart from that.
- **Equality:** after every incremental build, the Graph equals a full rebuild's under the contract below.

## Principles

1. **The full rebuild is the reference.** It stays in the code. Every phase is tested against it, and production
   compares the two weekly.
2. **Stored contributions, totals recomputed per key with today's code.** Each history row's contribution is stored
   once, as compact rows. A key a change reaches (an identifier, a sender, a node, a pair) is recomputed by running
   today's reducer (`Counter`, `Hidden.add`, the strength loop, `Union`) over that key's stored rows, in today's
   order. Only integer counts are incremented in place. Nothing is patched by adding or subtracting floats.
3. **The full rebuild changes its formulas first.** Where storing totals needs a different formula, the full rebuild
   switches to it first, in phase 0, with the Graph compared before and after and each difference listed. The
   incremental path never has a formula of its own.
4. **No per-history-row walk on a repeat build.** A repeat build reads the history rows that changed, and the stored
   rows of the keys they reach. Everything else it reads per identifier or per node (5–15k), never per history row.
5. **Sealed like messages.** The stored rows seal what `events` seals and keep plain what `events.metadata` keeps
   plain (`message_seal.PLAIN_METADATA`: addresses, thread and chat ids). Identifiers, which `graph_nodes` and
   `graph_history_events` already hold in the clear, stay plain, so `deletion_reach`, `Union` order and SQL lookups
   work as they do today. Display names, headlines, CRM, Stripe and Intercom names, and other `appears` values are
   sealed (`message_seal.DERIVED`). Message-ids are stored as a keyed digest.

## Phase 0: the full rebuild's formulas (one PR, before any stored table)

- **Whole-day fading.** `age(day)` becomes whole owner-local days (`today - day`), so a strength changes once a day,
  not every half hour. A message today counts fully until midnight, which also removes the "noon bucket" issue.
- **Vote ties by value.** Name, organization-name and shared-address votes break exact ties by `(-count, value)`
  instead of first encounter. A delete then only decrements a count; it never rescans for the new first encounter.
  A merged person's names are counted over their identifiers in sorted order, as today.
- **Sums in day order.** Strength, live strength and pairs sum each node's or pair's days in day order.
- **Unchanged on purpose:** a node's day weight still sums every accepted touch of its identifiers on an event (not
  the maximum). Pairs still use the event's own stored-offset date (`at.date()`) and `0.2 / (len(people) - 1)` for 2
  to 8 nodes. The horizon and window still compare the `occurred_at` text. `Hidden` still fades by the exact instant.
  Clamps that don't fade (a manual person's `FLOOR`, a relation's 0.5, a manual project person's 0.5) are applied
  after fading, as today.
- **The equality harness** (below) lands here too, comparing the full rebuild with itself across these changes.

Measured: the Graph before and after on h, g and p. The expected differences are names on exact ties and strengths
within a day, and each is listed in the PR.

## The change feed

- **Events.** Triggers on `events` upsert one pending row per event, `graph_dirty(event_id PRIMARY KEY, seq)`, on
  insert, delete, and update of `stamps.EVENTS_SHARED`'s columns (`title`, `body`, `metadata`, `occurred_at`,
  `account_id`, `kind`, `history`, `deleted`). They fire only when a value changed (`OLD IS NOT NEW`), never for
  browsing kinds, and only for `history=1` rows (signals keep today's path until phase 3). This is the pattern of
  `embeddings.CHANGE_TRIGGERS`.
- **Bulk rewrites** (sealing on or off, `plain_keys`, trimming quoted history) can queue every row once. A queue
  longer than 50,000 rows means a full recompute.
- **History admitted by `since`.** `graph_history.advance()` moves `since` back without writing events. The totals
  store the `since` they were built for, and a build whose `since` is older reads the interval `[new since, old
  since)` as new rows. Rows behind `since` in the feed are dropped unread.
- **Other inputs.** `setup.GRAPH_INPUTS` already has a `data_stamps` counter per table, which `tests/test_graph_skip.py`
  checks against what the build reads in SQL. The totals store the counters they were built from. A build compares
  them and handles each moved table by its declared rule:

| Input | Rule when it moved |
|---|---|
| `graph_merges`, `manual_nodes`, `identity_names`, `person_profiles`, `leaddelta_people`, `org_aliases` | the join pass reruns (it runs every build anyway, over identifier-level evidence) |
| `mail_shown`, `contact_marks`, `promises`, `suggestions` (`owner_kept`) | the senders they name are re-resolved (below) |
| `decisions`, `decision_annotations`, `event_projects`, `share_threads`, `share_private`, `side_rule`, `crm_tags`, `org_profiles`, `person_facts`, `person_photos`, `project_org_backfill`, `event_vectors` | read per build today by passes that stay per node or per signal: no change |
| `forgotten_salt`, owner tables (`own_addresses`, `own_domains`, `own_address_choices`, `owner_numbers`) | full recompute |

- **Config.** A digest of the build's non-table inputs is stored with the totals. A change in owner identities, time
  zone, account scope or boundary means a full recompute. `booking_links`, `kin` and `team` only rerun their passes.
- **Watermark.** A build reads the feed's highest `seq` before it reads the signals. It consumes only entries up to
  that mark, so a change that lands between the signals read and the snapshot stays pending for the next build.
- **Signals-only builds** (`history=False`, after a removal) don't read or consume the feed and don't publish totals.

## What is stored

Every table carries `gen`, the generation of the totals it belongs to (see Concurrency). Identifiers are plain;
`name` ids point into `graph_names_sealed(id, digest, value sealed)`.

| Table | One row per | Columns |
|---|---|---|
| `fold_events` | history row in the window | account, kind, `occurred_at` text, owner-local day, stored-offset date, message-id digest, thread key (plain), true sender, its candidate mailing reason (`mass_mail` inputs), list or unsubscribe flags, `listed`, verified sender, calendar created and updated |
| `fold_touches` | touch, in `touches` order, before filters | event, position, identifier, name id, weight with and without `wrote_to`, role with and without it |
| `fold_sent` | recipient of sent mail, counted before message-id dedup and after unsubscribes | event, identifier |
| `fold_appears` | CRM contact (also outside the touches), Stripe, Intercom, headline, X name | event, identifier or domain, field, sealed value |
| `fold_groups` | name group (`Keys.see`): per message, and per account, thread key and plain name | event or thread, plain name, identifier, first `(occurred_at, event_id)` |

Each history row is opened once, when it is new or changed, and read by today's functions (`touches`, `mass_mail`,
`unsubscribe_like`, `Keys.see`) into these rows. Its weight and role are stored both ways, so a change in `wrote_to`
needs no reopening. `Keys.signals` and `Keys.threads` for history come from indexes on `fold_touches(identifier)` and
`fold_events(thread)`.

Per-key totals, each recomputed from the rows above for its dirty keys:

| Total | Key | Reducer (today's code, in today's order) |
|---|---|---|
| `wrote_to` | identifier | count of `fold_sent` rows; the set used at the last publish is stored, so a crossing of 0 is seen |
| message-id winner | digest | signals first, then today's order |
| votes | identifier, name id | integer counts; ties by value (phase 0) |
| `said_orgs` | domain, org name | integer counts; ties by value |
| CRM names (last wins), paying names (first wins) | domain | the winning event per domain, recomputed from `fold_appears` when it changes |
| `senders`, `wrote` | identifier | the latest mail with the true sender, and the latest verified one |
| `listed`, `call_only` | identifier | flags from `fold_events` and call touches |
| `Hidden` | sender | `Hidden.add` over the sender's gated mail in stream order; published after the people pass, as today |
| history day weight | (identifier, owner-local day), uncapped | sums in day order |
| history pair weight | (node pair, stored-offset date), uncapped | per event over its nodes (2–8) |
| history rows per node | node, event | `graph_history_events` |

## How a build combines history totals with signals

Signals keep today's path through phase 2: a few thousand to 15k rows, read and parsed per build. The build loads the
history totals for the identifiers the signals touch, plus the dirty ones, and combines them with what the signals
give, for example votes added, `wrote_to` as a union, or day weights summed per node and day before `DAY_CAP`. The
history side is read per identifier or per node, never per row.

- **Joins.** The join pass runs every build, as today, over identifier-level evidence: owner merges, the directory,
  manual people, `fold_groups` rows with two or more identifiers (in `together()`'s order: messages by first
  encounter, then threads, then names), profiles, signatures, LeadDelta, then `join_names` and chat proof on the
  resulting union. Refused candidates are replayed too, so "not the same" behaves as today. This is 5–50k rows, not
  240k. Chat proof keeps its own queries (`_known_before` over all mail, rivals, body reads for booking links),
  answered from `fold_events` and `fold_touches` indexes where it reads history.
- **Membership.** Nodes whose members changed since the last publish, under their old and new ids, become dirty.
  Every history event on a dirty node becomes dirty for pairs, so a merge that turns a 9-person event into an
  8-person one recomputes all 28 of its pairs, including pairs of unchanged people.
- **Closeness.** For a dirty node, the build sums its identifiers' history day weights with its signal day weights
  per day, caps at `DAY_CAP` and fades by whole days, in day order, which is phase 0's formula. Pairs are recomputed
  the same way per dirty pair, with the cap of 0.5 applied after history and signals are combined. Roles, live roles,
  last day, accounts, next meeting and history counts come from the node's identifiers' rows.
- **Published scores stay ordinary.** `graph_nodes.strength` and `graph_links.strength` keep today's meaning, the
  faded value, so no reader changes, and Team Graph scores stay comparable across Machines. Fading is computed at
  build time, never stored as a factored value.

## Time passing

With whole-day fading, a score changes once a day. The first build after midnight in the owner's time zone runs a
**daily pass**. It recomputes every node's strength, `quiet`, gaps, project trend, the `FLOOR`, and the `Hidden` and
pair floors, from node-level day rows streamed in node and day order. It reads no history row and opens nothing. The
45–47 other builds of the day touch dirty nodes only. Some other things move with time:

- **Future meetings.** `graph_future(event, at)` lists them, and a build treats the ones that passed as changed events.
- **The 400-day horizon.** Rows that left the window since the last build count as deletions. They are found by a
  range read on `occurred_at` text, about a day's worth per build.

## How each change updates the totals

| Change | What the build does |
|---|---|
| New row | Open and fold it. Update counts, message-id winner, `wrote_to`. Its identifiers, its events' nodes and pairs become dirty. |
| Changed row | Its old fold rows say what it reached; they are replaced by the new fold, and both old and new keys are dirty. |
| Deleted at the source, or no longer history | Same as changed, with no new fold. Its sealed names and values stay at most until the next build, as its `graph_history_events` rows do today. |
| A sender crossing 0 in `wrote_to` (a first reply, or the last sent mail deleted or ageing out) | All mail from that sender, gated or not, is re-resolved from `fold_touches`' two weights and roles and `fold_events`' mailing inputs, without opening it. Votes, `said_orgs`, `Hidden`, groups, day and pair weights for those events are recomputed. |
| `owner_kept` input moved (shown as a person, a to-do or promise naming them) | Their mail is re-resolved the same way. |
| Merge, split, undo, "not the same", directory, profile, LeadDelta | The join pass reruns (it does every build), and membership changes make nodes dirty (above). |
| Forget a person, Work Fleet removal, `merge_account`, `forget_copied`, excluding sources | These delete event-linked rows eagerly. In the same transaction they call `graph_totals.reset`: every fold and total row goes, and the next build is a full recompute. They are rare, and reset is what removes every trace. |
| Owner identities, time zone, account scope, `FOLD_VERSION`, sealing turned on or off | Full recompute. |
| Restore (`backup.restore`, `backup.apply_hosted`), import (`moving.py`) | `graph_totals.reset` after the restore, before anything opens the tables. |

A full recompute is today's full rebuild that also writes the fold and totals. It runs in the child like any build.
It writes the new generation in chunks of 5,000 events per short transaction and switches `active_gen` at publish, so
the write lock is never held for the whole fold. Older generations are deleted after the switch.

## The passes after closeness

They run per node: people, organizations, lookalikes, same person, organization nodes, relations and rows. In phase 2
they run for dirty nodes plus what reads them. Where those reads are global, the pass reruns in full, over nodes only
(5–15k):

- **People:** for dirty nodes. Email-only nodes whose address matches a first name that appeared or disappeared
  (`firsts`, as a refcount) are dirty too.
- **Organizations, lookalikes, same person:** rerun in full each build (node-level; about 2.5 s together on p today) until
  the phase 2 profile shows one is worth narrowing, by its folded-name group, confusable bucket or name bucket.
- **Relations and rows:** for dirty pairs and nodes. `graph_publish` and `graph_history.publish` take a scope (the
  dirty node ids) and diff only inside it.

## Concurrency

- `graph_totals_state(active_gen, since, counters, config digest, built_day)` is in `GRAPH_WATCHED`, and every totals
  publish bumps `active_gen`. So two builds that started from the same totals cannot both publish: the second one
  sees `graph_edits` move and is `Outdated`, even when the first changed no Graph row.
- A build computes from #2587's snapshot (temp tables only), then under `BEGIN IMMEDIATE` writes the totals, the
  Graph rows and the consumed feed entries in one commit. A crash leaves the feed as it was.
- A child that exceeds its time budget raises `Stopped` and keeps the previous Graph. It is not rerun in the server.

## Equality contract and harness

- **Compared:** every `graph_*` table and `mail_hidden`, at the same `now`, from the same starting `entity_ids`.
  `graph_state.took_ms`, totals bookkeeping and generation numbers are left out. Floats are compared exactly.
- **The harness** (`tests/graph_incremental.py`, from phase 0) applies each change, builds incrementally, builds a
  copy from scratch, and compares. Its cases:
  - **Rows:** new, edited (title only, body only, metadata), deleted, un-deleted, no longer history; `advance()`;
    horizon passing; a future meeting passing; mixed offsets at the cutoff; DST.
  - **Senders:** first reply to a non-bulk sender (weights 0.15 to 0.30); the reply deleted; an old Promotions mail
    answered later; a room or forgotten address first in the touches; "Show as a person".
  - **Duplicates and votes:** a copy taking over a message-id; the winner deleted; a tied name; the first name of two
    deleted.
  - **Joins:** a group gaining and losing a member; a new List-Id making an address shared; "not the same" blocking a
    later edge, then undone; chat proof gained and lost.
  - **Closeness and pairs:** two addresses of one person on one mail; a merge in a 9-person event; pairs on one day
    in history and signals; floor crossings by time only and by a delete.
  - **Downstream:** a first name appearing; a confusable domain's standing changing.
  - **Lifecycle:** forget, then new mail from that address; Work Fleet removal; restore; sealing on and off;
    `FOLD_VERSION` bumped.
  - **Concurrency:** a delete during a build; two builds; a reply between the signals read and the snapshot; a
    totals-only publish racing another build.

## Fallbacks in production

- **Sampled check against the source:** each build picks 3 random nodes with history, opens their history rows (a
  few hundred decryptions), recomputes their touches, votes and strength from scratch, and compares the results with
  the stored totals. This catches feed or fold drift, which a check against the fold itself could not. A mismatch
  logs `graph_check mismatch=<n>` (no identifiers) to the error feed and resets the totals.
- **Weekly full recompute:** Sunday 04:00 in the owner's time (`kept.fresh_since`), never in 01:30–03:30. It
  rebuilds from opened rows, logs how many totals differed, and replaces them.
- **`FOLD_VERSION`** is a plain integer, bumped by hand when what the fold stores or how it reads a row changes. A
  missed bump is caught by the harness in CI, and by the weekly recompute on Machines.

## Privacy, export, deletion

- **Sealed:** see principle 5. A copy of the file without the key shows the same as the Graph tables in it already
  do: who and when, never what was said. Names and `appears` values are sealed.
- **Sealing on or off:** with message protection off, nothing is sealed, as with `events`. Turning it on or off
  resets the totals.
- **Export:** `moving.py` deletes the fold and totals tables from the staged copy before it opens sealed columns, then
  vacuums the copy, as it does for browsing. A test reads the exported database itself. `inventory.REGENERABLE` lists
  the tables for retention.
- **Deletion:** forget, removals and exclusions reset (above). Deletions at the source go through the feed. `inventory.LINKS` lists `fold_*` by event and identifier, so
  `deletion_reach` reaches them when it runs.
- **Lasting knowledge:** none is lost. Everything stored is derived and regenerable from the events.

## Phases

Each phase is one PR, keeps the full rebuild, passes the harness for its stages, and is measured on h, g and p at
240k. The measurements are cold child, repeat child with a 1% delta and with a concentrated delta, peak RSS, temp
space, write-lock time and WAL growth. A phase is kept only if repeat builds are clearly faster, memory is flat or
lower, and cold builds stay within budget. It gets one improvement round, after which it is dropped.

| Phase | Contents | Why in this order | Expected on repeat builds |
|---|---|---|---|
| 0 | Whole-day fading, ties by value, sums in day order, the equality harness | Every later phase needs these formulas and the harness | No speed change; the listed Graph differences only |
| 1 | Change feed, fold, every history total above, joins over identifier-level evidence, closeness and pairs for dirty nodes, scoped `graph_history_events` | Opening, identities and strength are about 80% of the time on h, 70% on g and 40% on p, and any per-row walk left in place repeats #2565 | No history row opened or walked except the changed ones; the passes after closeness still run per node in full |
| 2 | Passes after closeness on dirty nodes; scoped publish; daily pass | People is 11 s on p; the full per-node passes are what is left | Only dirty nodes rewritten |
| 3 | Signals through the same tables (`history=0`) | 240k signals took 1416 s on main | The same for signal-heavy stores |

## Answers to the revision 6 reviews

| Finding | Answer |
|---|---|
| Codex 1, Antigravity: `REGENERABLE` doesn't keep tables out of an export | `moving.py` deletes them from the staged copy before opening sealed columns; a test reads the export. |
| Codex 2, Antigravity: removals delete fold rows before a build can undo them; `deletion_reach` and interned ids | Destructive paths reset the totals in their transaction; identifiers stay plain, so `deletion_reach` matches them. |
| Codex 3, Antigravity: `wrote_to` changes direct mail weights and `mass_mail`, not only gated mail; `listed`, `senders`, `wrote`, `Hidden` | Weight and role stored both ways; a crossing re-resolves all of the sender's mail; each output has its own total and today's reducer. |
| Codex 4, Antigravity: feed misses title, body, `since`, `GRAPH_INPUTS`, config | Triggers on `EVENTS_SHARED`'s columns; `since` read as a cursor; a rule per `GRAPH_INPUTS` table by its stamp; a config digest. |
| Codex 5, Antigravity: day weight is a sum, not a maximum; pairs couple through `len(people)`; two kinds of day | Fixed: sum per touch; every event on a dirty node is dirty for pairs; owner-local day and stored-offset date kept apart. |
| Codex 6, Antigravity: factored strength breaks readers, Team Graph, mixed ordering, clamps; time-driven transitions | Published scores stay ordinary; whole-day fading and a daily pass; clamps after fading. |
| Codex 7, Antigravity: union order, refused candidates, `join_names` and chat proof need the union | The join pass runs every build over identifier-level evidence in today's order, refusals included; identifiers plain. |
| Codex 8, Antigravity: downstream reads are wider | `firsts` refcount; organizations, lookalikes and same person rerun in full over nodes until profiled. |
| Codex 9, Antigravity: watermark skew; concurrent zero-diff publishes; signals-only builds | Watermark before the signals read; `active_gen` in `GRAPH_WATCHED`; signals-only builds leave the feed alone. |
| Codex 10: first, last and equality contract | Ties by value (phase 0); per-domain CRM and paying rules; the contract above. |
| Codex 11, Antigravity: phase 1 can't win as scoped; cold cost | Phase 1 now removes every per-row walk; concentrated deltas, WAL and lock time measured; chunked cold writes; `Stopped` on timeout. |
| Both, simplify: drop the fold-only self-check and the code-hash test | The check now compares against opened source rows; `FOLD_VERSION` is a plain integer. |
| Antigravity, simplify: seal only what `events` seals | Done (principle 5). |
