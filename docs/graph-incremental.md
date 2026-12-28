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
- **Copies.** Exports and backups carry no stored totals (`chat_mirrors.scrubbed_copy`). The full rebuild regenerates them
  from the retained events and the other Graph inputs (owner decisions, merges, manual records).
- **Concurrency.** A build racing a change or another build publishes nothing stale; a crash leaves the change feed
  as it was.
- **Fallbacks.** A daily full build replaces any row that differs and logs how many did.

## Phase order

| Phase | What | Proof |
|---|---|---|
| 0 | The full rebuild's formulas: integer weight units, sorted float sums, `Hidden` per day; the equality harness. No stored totals. | The Graph differs from main only in a listed way the owner approves; build time within noise. |
| 1 | The smallest stage that gives a real repeat-build gain, with its own spec. | Phase 0's harness, and a measured repeat-build win. |
| 2+ | Further stages, one PR each, until repeat builds no longer walk all history. Signals last. | The same. |

## Phase 1: who is on a message, kept in lists

A build reads small lists instead of every message (`machine/graph/lists.py`, `fill.py`, `gather.py`).

1. **What changed.** Triggers list the messages that came, changed or went (`graph_touched`). Meetings that began since the
   last build and messages that left the horizon count as changed. Before a build those are read again, with the full
   build's own reader, and their old rows are replaced.
2. **Who is on a message** (`graph_on`): a person's number, the time, the message, the weight and the role. Totals per
   person and day, name, account and conversation are kept in whole numbers. A mail that is left out (a mailing, a bulk
   sender) keeps a row for its sender with no weight: when the owner writes to them, those mails are read again.
   Addresses and names are in one place only (`graph_who`), sealed, found by a keyed mark.
3. **The passes** are the full build's own. Where one asks about single messages, it asks an object that answers from the
   messages (`messages.py`) or from the lists (`gather.py`). Which people are joined and weighed: below.
4. **Publish.** Only the rows of changed messages, and of people who became somebody else's, are made and compared.

**Filling.** A Machine without lists fills them between two builds, in a process of its own and never beside a build:
500 messages per transaction, 20 seconds at a time. A stop loses nothing. Until everything is in, builds read the messages.
Each round first checks that the disk has room for a database twice as large (`free_disk`, as history does); the lists are
about half of it. Filling never starts while a Do it or a review runs, and its process ends within about a second when one
starts. Checking does the same on a Machine with room for one heavy thing at a time (`openclaw_cli.SLOTS`).

**The switch.** `graph_lists` in config.json, read at every build, so no restart is needed: `on` (also without it),
`compare` (builds read the messages; at most once an hour, the check below only counts) or `off`. What changes while it is off is noted, so on again goes on from there.

**When the lists are not used:** until they are filled, when the last try holds the write lock throughout, and when what
they were made with changed: the owner's addresses, accounts or time zone, warm-up or room rules, someone deleted for good,
another message key, or a newer version of the reader (`lists.VERSION`: raised with every change to what is read of a message, the name it gives
somebody included; a test holds the two together). Then everything is read again, in the same small pieces. A build
that fails with the lists (a full disk, a fault in their reader) is rolled back, logged and made once more from the messages.

**The check.** Once a day, right after a timed build, the Graph is made twice from one read snapshot, from the messages and
from the lists, who is one person with whom included, and nothing is published (`machine/graph/held.py`). So what comes in
meanwhile, on a Machine that takes in history all day, is no reason to skip it. What each would write to the published Graph
is compared: rows an earlier build left wrong are found too. If anything differs, the log says how many rows per table, never
whose, the lists are made again from the start, and builds read the messages until then. Wrong lists are emptied some thousands
of rows at a time, so nobody waits for the database (`fill.empty_first`): from the first moment nothing reads them. A check that could not be done (a Do it
or a review ran, no process free, or more than 500 MB was written beside it, which SQLite's log keeps until the snapshot closes) is tried after the next timed build; after a day without one the log says so once, with how
many could not be. The daily speed numbers have the checks as `graph_check` (`machine/speed_days.py`).
Where such a build could take more than an eighth of the memory, at most a minute a day goes to parts instead: the next messages
are put into the lists again and the next people added up again, and both must give what is there. That covers the lists,
not the passes that read them (so not who is joined with whom), nor the totals of the owner's own addresses (`graph_own`).
`compare` always compares everything, on any Machine, and changes nothing.

**Forgetting.** Deleting someone permanently empties all lists in the same transaction, whatever the switch: a mail to a group
has them too, and a name they had before may be on no message any more. They are filled again without them, and builds read
the messages until then. No list keeps a hash of them; `forgotten_people` alone keeps them from coming back. Leaving a Work
Fleet empties the lists too. A message deleted at its source is taken out of the totals
before the next build; until then they hold numbers only.

## Only the people a change concerns

Names, joins, weights and the people pass over everyone cost about 0.8 ms per person and build, whatever came in. So a build
from the lists can make again only whom a change concerns (`machine/graph/part.py`); everyone else keeps their rows. That is
`graph_lists: changed`; on `on`, the default, builds still go over everyone, and none of what follows is there: no table, no
trigger, no note (`machine/graph/follow.py` makes them before the first build on `changed` and takes them away within a minute of another setting).

**Whom.** Everyone who is or was on a message that changed (`graph_who_due`), and everyone the owner, a review, a look-up or
the CRM said something else of (`graph_about`, noted by triggers: the table and one of 4,096 groups of ids, never whom; the
build takes everyone of that group). With them, whoever those can touch: the same full name or
LinkedIn profile, a phone number in a mail, a domain that looks like theirs, the small projects a name on a work and a personal
contact shares, two of one name who were both with somebody now joined or told apart, the others on a message with two now joined or told apart, and a chat and an address that may be one person's: only when the address is written in a chat, or a meeting
with it was made in the week after a message in that chat.

**What the others are asked.** `graph_person` keeps per person what the passes ask of somebody who is not made again: their
identifiers and names, their exact strength, their organization, their small projects, when their meetings were made, what
"Same person?" compares. Sealed, one row each, found by keyed marks (`graph_find`). An organization that is made again adds up
everyone in it from those rows.

**In doubt, more people.** When a pass comes upon somebody outside who would change too (a name just too common now, a
question that falls off the list of 300, a project that says something else of them), the build starts again with them. After
six tries, or past one in ten people, it goes over everyone. So do the first build of a day (strengths fade once a day), other
settings, messages read by an older version, which notes nobody, and a change to anything not followed (`FOLLOWED` in `part.py`). A merge by the owner moves
those people's rows at once (`machine/graph/fold.py`); that is said of them alone, so the next build stays a small one.

**Checked.** After the daily check, what a build of only the people a change concerns would write is held against one over
everyone from the lists, both from one snapshot again, with the rows kept for the next build; on a large Machine too, where the
check against the messages goes in parts. `graph_lists: changed-checked` does so every hour, never beside a Do it or a review. What
differs is counted in the log, by table (`graph lists checked how=changed`), and a build over everyone follows at once.

**Deleted.** With the last message of a person, or the last with a name of theirs, their row is emptied in the transaction that
deletes it, by a trigger, and once more after each piece a build writes, when anything was deleted since that build read the messages; the next build then goes over everyone, because whom they touched is no longer known. When more than
500 messages changed since the last build (an account is removed), a deletion takes every row instead: working out whom each one
leaves without a message would hold the write lock too long. Of someone
deleted for good every row, mark and note goes, also when an older version does it: they go whenever the lists are emptied.

Still over everyone: projects and to-dos (small tables), and the first build of a day. That one could go in pieces.
