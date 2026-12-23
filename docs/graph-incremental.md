# An incremental Graph build (direction)

Status: direction, not a spec. It sets the goal, the principles, the phase order and the rules every phase must meet.
It does not bind mechanisms: each phase writes its own short spec, reviewed on its own. The earlier full designs
(revisions 6 to 10 of this file, in its git history) are input for those specs.

## Goal

A Graph build walks all history every time, even when one mail came in. On the synthetic 240k-row h and g stores,
main's worker builds took 38–98 s, most of it opening rows and the identities pass: the worker reopens every history
row in the window (in-process builds reuse unchanged opened rows, but still walk them all). The owner decided (12-08)
that the Graph goes fully incremental: stored totals, updated from new, changed and deleted rows, in phases. Earlier
tries (#2565, #2617) still walked all history and improved repeat builds by about 10–15% at best; they were closed.

## Principles

1. **The full rebuild stays the reference.** It stays in the code, every phase is tested against it, and production
   compares the two on a schedule.
2. **Totals are stored and updated in place.** Stored sums are integers, so adding and subtracting is exact. Where
   that needs a different formula, the full rebuild switches to it first, in its own phase.
3. **One code path decides what a row contributes,** used by both the full and the incremental build.
4. **Each phase removes a walk end to end.** After phase 0, each phase removes its targeted walk over all history
   end to end and must show a repeat-build gain. The last phase leaves no walk over all history on ordinary repeat
   builds.
5. **Kept only if better.** Each phase is one PR, measured against main on the synthetic h, g and p stores (cold
   build, repeat build with a small and a concentrated delta, peak memory, publish lock time). One improvement round,
   then it is kept or dropped.

## Rules every phase must meet

- **Equality.** After any change and an incremental build, the Graph equals a full rebuild's, exactly, floats
  included. Phase 0's harness checks this for every change kind the phase handles, including the change undone.
- **Forget.** Nothing stored outlives a forget, a Work Fleet removal or an exclusion, and a forgotten person never
  comes back through stored data, also not from kept group mail or kept CRM rows.
- **Deletes.** At commit, a message deleted at the source leaves no contribution in the stored totals; the existing
  tombstone and learning rules still apply. Removed cells are wiped with secure delete whether message protection is
  on or not (that does not by itself clear old WAL bytes at commit).
- **Whole days.** Scores fade by whole days, turning at 04:00 in the owner's time (`units.fade_day`), so between two
  builds of one day a row changes only when something happened to it. The build after 04:00 fades every score.
- **Sealed.** Stored text that identifies a person is sealed like messages; stored data without the key shows
  numbers, counts and dates only.
- **Copies.** Exports, backups and before-change copies carry no stored totals. The full rebuild regenerates them
  from the retained events and the other Graph inputs (owner decisions, merges, manual records).
- **Concurrency.** A build racing a change or another build publishes nothing stale; a crash leaves the change feed
  as it was.
- **Fallbacks.** A weekly full recompute replaces any stored total that differs and logs how many did. A sampled
  self-check, non-destructive and behind a flag, may run in between.

## Phase order

| Phase | What | Proof |
|---|---|---|
| 0 | The full rebuild's formulas: integer weight units, sorted float sums, `Hidden` per day; the equality harness. No stored totals. | The Graph differs from main only in a listed way the owner approves; build time within noise. |
| 1 | The smallest stage that gives a real repeat-build gain, with its own spec. | Phase 0's harness, and a measured repeat-build win. |
| 2+ | Further stages, one PR each, until repeat builds no longer walk all history. Signals last. | The same. |

## Phase 1 and on: only what was touched

A build after new mail redoes the people that mail touches, and writes their rows only. Everyone else's rows stand.

1. **What changed.** Triggers list the messages that came, changed or went (`graph_touched`). Meetings that began since
   the last build and messages that left the horizon count as changed. The counters (`setup.GRAPH_INPUTS`) say which
   other tables changed: one this phase doesn't follow yet means a full build.
2. **Who is on a message** (`graph_on`): a person's number, the day, the message, the weight and the role, as the full
   build's own reader decides them. A mail that is left out (a mailing, a bulk sender) keeps a row for its sender with
   no weight: when the owner writes to them, those mails are read again. Addresses and names are in one place only
   (`graph_who`), sealed, found by a keyed mark. Forgetting someone wipes that text; the mark stays, so they never
   come back.
3. **Which people.** Those on a changed message before or after it, plus everyone they are or could be joined with: the
   same full name, a pair in one message or conversation, the same profile, a chat and an address with one first name.
   Names are found by keyed marks too. The joins run on that group with the full build's own code.
4. **Their rows.** Contact per day comes from `graph_on`; the passes that make a person, an organization, a link and a
   question run on that group. An organization adds up its members' stored totals (whole numbers, so exact).
5. **Publish** writes the group's rows and takes away the ones it no longer has.

**When the list can't be trusted** (the first build, a missing trigger or counter, another owner identity or setting, a
newer version of the reader, a failed check), the build is a full one. So is the first one after 04:00: it fades every
score, and compares every row with what the touched builds left. A row that differs is repaired, counted in the log,
and the lists are made again.

**Order never decides.** The full build breaks ties by the rows themselves (the most used name, then alphabetically;
joins by reason, then by address), not by the order messages are read in. A touched build reads them in another order.
