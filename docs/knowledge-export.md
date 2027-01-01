# Knowledge for another AI: the format

Everything an owner's Machine learns belongs to them. **Knowledge for another AI** (Settings, General, Export, or
`assistant export-knowledge`) writes it as plain, open files any AI or person can read without The Machine:
Markdown for reading, JSONL for records, CSV for tables. This page is the schema. Help article:
[docs/help/knowledge-export.md](help/knowledge-export.md). The full export to move a Machine is a different thing
(`assistant export`, [operations.md](operations.md#moving-to-another-computer)).

Code: `machine/export/knowledge.py` (collect, render, zip, encrypt), `machine/export/experience_records.py` (the
experience: proposals, decisions, draft edits, actions, outcomes, changes), `machine/export/coverage.py` (where every table
goes, or why it stays out), `machine/app/knowledge_export.py` (the dashboard action and its one-time download),
`cli.py` (`export-knowledge`). Tests: `tests/test_knowledge_export.py`, with `tests/knowledge_export_eval.py`, a reader
that knows nothing of The Machine and answers questions from the folder alone.

## Version

`manifest.json` has `"format": "the-machine-knowledge"` and `"schema_version": 2`. A change that removes or renames a
field, or changes what one means, raises the version. Adding a field or a file does not; readers ignore what they don't
know. Dates are ISO 8601 (`2026-11-03`, or `2026-11-03T09:15:00+00:00` with a time, UTC).

Version 2 adds the experience files (closed to-dos, proposals, decisions, draft edits, actions, outcomes, changes) and
changes one meaning: a fact or rule the learning loop wrote from messages, and the owner didn't edit, now reads
`said_by: the-machine` (it read `owner`). Everything else is as in version 1, so a version 1 folder reads as a
version 2 folder without those files.

## Layout

```
the-machine-knowledge/
  README.md              what this is, the layout and how an AI should use it
  manifest.json          format, schema_version, created_at, options, left_out counts, counts, files, ids, references
  owner/profile.md       the owner: preferences, facts, rules, how they write, signatures, their promises
  people/<slug>.md       one page per person
  organizations/<slug>.md
  projects/<slug>.md
  skills/<slug>.md       one procedure per file
  team-briefs/<slug>.md  the latest brief of each work team
  notes/                 the chat's own notes (USER.md, MEMORY.md, memory/*.md), when there are any
  records/*.jsonl        every record, one JSON object per line
  tables/*.csv           contacts, organizations, todos, promises
```

The download is a zip with this folder at its root, or that zip encrypted with a passphrase (`.zip.enc`: OpenSSL
`enc -aes-256-cbc -pbkdf2 -iter 600000 -md sha256`; open it with
`openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -md sha256 -in <file> -out knowledge.zip`).

## Ids

Every record has a stable `id`; records point at each other by id.

- Entities: `email:<address>` or another identity for a person, `org:<domain>` for an organization, `project:<n>` for a project.
- Sources: `m-` and 16 hex characters, the same for the same message in every export.
- Others: `fact-<n>`, `rule-<n>` (one keeps its id when it moves to `fact_history.jsonl`), `style-<channel>`, `promise-<n>`, `todo-<id>`, `skill-<slug>`, `brief-<fleet>`, `summary-<entity>-<n>`.
- The experience: `proposal-<to-do>#<revision>`, `decision-<id>`, `edit-<id>`, `action-<id>`, `outcome-<id>`, `change-<n>`.
  A to-do keeps its `todo-<id>` when it closes.

## Records

`said_by` is `owner` (the owner said or wrote it), `the-machine` (learned by the owner's Machine, including a fact or
rule its learning loop wrote that the owner didn't edit), `ai:<name>` (saved by a connected AI) and, in the experience,
`teammate` (a Work Fleet teammate) or `unknown` (from before who was kept). `sources` is a list of source ids.

| File | One line is | Fields |
|---|---|---|
| `entities.jsonl` | a person, organization or project | `id`, `kind` (person, org, project), `name`, `file`, `last_contact`; `tags`, `fields` (custom fields, name to value), `owned_by` (a teammate's record); person: `emails`, `phones`, `organization`, `organization_name`, `role`, `title`, `location`, `side` (work, personal), `closeness`, `next_meeting`, `notes`; org: `domain`, `domains`, `role`, `about`; project: `board`, `stage`, `stage_reason`, `next_step`, `notes`, `state`, `closed`, `value`, `outcome`, `close_date`, `sources`. Empty fields are left out |
| `relationships.jsonl` | a link between two entities | `from`, `to` (entity ids), `kind` (member, project, together, relation), `label` (reads "from label to": works at, works on, often together with, or the owner's words), `strength`, `last_at`, `said_by`, `sources` |
| `facts.jsonl` | something known | `id`, `text`, `sort` (fact, preference, commitment, event), `about` (entity ids; empty is the owner), `side`, `written_side`, `written_side_by`, `said_by`, `said_at`, `learned_at`, `valid_until`, `sources`, `run`, `attempt` |
| `rules.jsonl` | a rule the owner's drafts follow | `id`, `text`, `applies_to`, `said_by`, `said_at`, `learned_at`, `sources` |
| `fact_history.jsonl` | a fact or rule that no longer holds | `id` (`fact-<n>` or `rule-<n>`), `kind` (fact, rule), `status` (ended: past its end day or overturned by a newer message; merged: a newer one took its place; moved: into a skill, a writing style or a person's record), `text`, `sort`, `about`, `side`, `said_by`, `said_at`, `learned_at` (saved), `valid_until`, `ended_at`, `merged_at`, `replaced_by` (the id of what took its place: a fact, rule, skill, writing style or entity; empty when that is not in the export), `sources`. One the owner forgot is never here, nor what was merged into it |
| `writing_style.jsonl` | how the owner writes on one channel | `id` (`style-<channel>`), `channel`, `text`, `said_by`, `updated_at` |
| `signatures.jsonl` | a mailbox's signature | `account`, `text`, `html`, `source`, `updated_at` |
| `skills.jsonl` | a procedure | `id`, `slug`, `name`, `description`, `body` (Markdown steps), `status` (on, off), `origin`, `version`, `updated_at` |
| `summaries.jsonl` | a summary line about an entity | `id`, `about`, `kind`, `text`, `said_by`, `sources`, `facts`, `promises` |
| `promises.jsonl` | a promise | `id`, `direction` (mine: the owner promised; theirs: promised to the owner), `who`, `what`, `due`, `state`, `made_at`, `about`, `todo` (a to-do id; empty when that to-do is not in the export), `together`, `sources`, `run`, `attempt` |
| `todos.jsonl` | an open to-do | `id`, `title`, `text`, `status`, `due`, `snoozed_until`, `area`, `project`, `about`, `created_at`, `sources` |
| `team_briefs.jsonl` | a work team's latest brief | `id`, `fleet`, `text`, `built_at` |
| `sources.jsonl` | a message something came from | `id`, `kind` (like gmail.message), `at`, `account`, `provider_id`, `thread`, `side` (the mailbox's label now), `written_side` and `written_side_by` (its label when the message came in: `written`, or `inferred` later), `about`, `version` (the reading now), `first_seen_at`, `earlier` (readings it replaced: `version`, `seen_at`, `replaced_at`, `state`; never their words); `title`, `sender` and `text` (of the reading now) only with message text on. A message deleted at its source is a marker with only `id`, `deleted_at_source` (true) and `deleted_at`, whatever the options; one the owner excluded or deleted permanently has none |
| `runs.jsonl` | a piece of AI work a row names in `run` | `id`, `kind` (review, preparation, profile, skills, routine, summary, photo), `code_version`, `started_at`, `finished_at`, `status`, `attempts` (each model try: `attempt`, `asked_provider`, `asked_model`, `provider`, `model`, `effort`, `basis`, `fallback`, `status`, `fail_reason`), `prompts` (`name`, `hash` into `prompt_parts.jsonl`) |
| `prompt_parts.jsonl` | a prompt text a run started from | `id` (its hash), `name`, `from`, `first_at`, `text`. `from` `release` is The Machine's own text; `rule_file` is a rule file (AGENTS.md, PREPARATION.md) as it was on disk at the run's start, which on a self-hosted Machine can carry the owner's own edits. Those are the owner's words and go in like their rules; nothing from messages or people |
| `findings.jsonl` | something found in older messages or after a change, shown as a to-do or waiting to be | `id` (`finding-<id>`), `kind` (look_further, consequences, takeover), `title`, `text`, `status` (waiting, shown, not_needed), `area`, `due`, `found_at`, `shown_at`, `parts` (what a change affects: `text`, `sure`, `status`, `source`), `todo`, `said_by`, `sources`. What was found and never checked, or refused, is not in it |
| `work_kinds.jsonl` | work of the owner's that comes back | `id` (`work-<id>`), `name`, `how` (how they do it, as learned: `learned` with lines per part, `asked` in their own words, `result` of how many tries went as they did it; empty when nothing was learned), `status`, `area`, `first_at`, `last_at`, `todos`, `said_by`, `sources` |

`fact_history.jsonl` and `rules.jsonl` also carry `run` and `attempt`, and past facts `written_side`. A row with no
`run` was written outside a run, or before runs were kept.

`manifest.json` says how ids connect, for a reader that knows nothing else: `ids` maps an id prefix (`fact-`, `m-`,
`proposal-` and the rest below) to the files it can point into, `other_ids` names the rest (entity ids, run ids,
prompt hashes), and `references` lists, per file, each field that holds ids (`evidence[].source` is a field inside a
list) and the files it points into. Every reference in an export resolves; the tests check it.

## The experience (version 2)

What happened on each to-do the export has, open or closed: what The Machine proposed, what the owner decided and
changed, what was done and what came of it. Every line names its to-do (`todo`) and whose it is (`said_by`), and points
at the others by id. Absence is never proof: no edit is not approval, no reply is not a no.

| File | One line is | Fields |
|---|---|---|
| `closed_todos.jsonl` | a to-do marked done or not needed | as `todos.jsonl`, plus `closed_at` and `closed_by` (a decision id) |
| `proposals.jsonl` | one version of a to-do, as put forward | `id`, `todo`, `revision`, `state`, `said_by`, `made_by`, `run`, `attempt`, `made_at`, `logged_at`, `title`, `text`, `drafts` (`draft`, `kind`, `to`, `subject`, `text`), `reason`, `gap` (redacted: its words were deleted), `evidence` (`source`, `version`), `shown` (`surface`, `draft`, `first_at`, `last_at`, `times`), `shown_state` (shown or unknown, never "not shown") |
| `decisions.jsonl` | a move on a to-do | `id`, `todo`, `choice`, `meaning`, `words`, `said_by`, `actor`, `surface`, `on_proposal`, `until`, `at` |
| `draft_edits.jsonl` | a draft changed | `id`, `todo`, `kind`, `how` (edited, or written_elsewhere: the owner answered in their own mail or chat), `said_by`, `from_draft`, `to_draft`, `before` and `after` (`subject`, `text`), `at`, `sources`. A written_elsewhere `after` is the sent message: only with message text on |
| `actions.jsonl` | something The Machine did | `id`, `todo`, `draft`, `approved_by` (a decision id), `kind`, `to`, `subject`, `status`, `queued_by`, `created_at`, `updated_at`, `error`, `states` (`state`, `at`, `detail`), `receipt` (`effect_key`, `provider_id`, `message_id`, `repeat_of`; `url` only with message text on); `text` only with message text on |
| `outcomes.jsonl` | what came of an action, to-do or promise | `id`, `of`, `todo`, `kind` (sent_as_written, sent_after_edit, sent, bounced, replied, done, promise_kept, taken, not_needed, result), `class` (delivery, reply, completion, result), `at`, `latency_seconds`, `judged_by`, `certainty` (proven, likely, unknown), `note`, `proof` (ids of proposals, decisions, edits, actions, promises), `sources`, `source_versions` (each source's version when it was judged). A `done` judged by `model:done_elsewhere` is what the owner did elsewhere for a to-do they marked done (within a day of that tap): its proof is their Mark done decision, its `sources` the message or meeting, its `at` when that happened, its `note` a fixed line like "Answered in Slack". Undo or Reopen drops it, and so does deleting that message: one whose message is gone is never exported |
| `changes.jsonl` | a value replaced on a record | `id`, `at`, `record` (any id above), `other`, `table`, `field`, `old`, `new` (a summary's lines as a list), `why`, `actor`, `said_by`, `run`, `attempt`, `source`, `old_source` |

## Tables

| File | Columns |
|---|---|
| `contacts.csv` | id, name, organization, role, title, emails, phones, side, closeness, last_contact, tags, file |
| `organizations.csv` | id, name, domain, role, last_contact, tags, file |
| `todos.csv` | id, title, status, due, area, project, created_at, about |
| `promises.csv` | id, direction, who, what, due, state, made_at |

Several values in one cell are separated by `; `.

## What goes in, and what stays out

- Never: passwords, keys, tokens, sign-ins. Text that looks like a key anywhere in the export reads
  `[removed: looked like a key]`.
- Forgotten: a fact or rule the owner removed is not in the export, also not in `fact_history.jsonl`, and
  neither is what was merged into it.
- Message text: off by default. Then `sources` holds only ids, kinds, dates, mailbox and thread, enough to find the
  message in the owner's own mailbox.
- Private and Careful: off by default. Then Only-you projects and what is only on them, private or sensitive threads
  and what came only from them, and teammates' records and briefs of Careful Fleets are left out. `manifest.json`
  `left_out` counts them.
- The experience follows the same rules: only on to-dos and records the export has; a version, outcome, change or
  edit that rests on a private message is left out and counted; a teammate's words on a decision stay out while a
  Careful Fleet exists. What the owner deleted is gone from these records before the export reads them.
- A message that is gone (excluded, or its person deleted permanently) takes its thread's privacy
  marks with it, so a content-free mark (`private_gone`: its id and when) keeps that it was private: what still rests
  on it (a fact, a to-do, a promise) stays out unless Private and Careful is on. Any other gone message is only a
  reference that no longer resolves; the row stays. A message deleted at its source is checked on the thread it keeps.
  A version that rested on any such message has no words, whatever the options (`gap`: `redacted`), as in the app.
- Out always: other Machines' and teammates' data, settings, photos, proposals the owner has not taken on (skill and
  board ideas, team learnings), and how The Machine runs (queues, logs, caches). `machine/export/coverage.py` lists every table with where it goes or why it
  stays out, and `tests/test_knowledge_export.py` fails on a new table that is in neither.
