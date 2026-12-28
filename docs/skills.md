# Skills

A skill is a how-to your Machine's agent follows for one kind of work, for example "Research and answer customer
inquiries". It has three parts: a **name**, **when to use it** (one line), and **instructions** (steps, sources to
check, what never to do; Markdown works).

Skills are kept in **Learning > Skills** on the dashboard. You can write your own, start from the example, approve one
your Machine proposes, install one a teammate or friend shares with you, or let your Machine learn one from a task
([Learned from a task](#learned-from-a-task)).

## Use skills in a connected AI

Ask a [connected AI](ai-connections.md) to list your skills or use one by name. An app that supports MCP prompts can
also offer them as slash commands. **Read** access is enough. This reads skills from **Learning > Skills**; the
separate list of OpenClaw's installed skills stays on your Machine.

Only skills that are on are available. A connection must cover the area of every source, including related messages
the preparation read beyond the to-do's own messages. Skills spanning Work and Personal, or with no area because you
wrote them directly in Settings, require access to both. A message in an Only you project's thread stays private even
if it isn't linked to the project itself. Skills made from notes, older skills without recorded inputs, and skills
with private, excluded or missing evidence or unclear project links stay on your Machine.

The AI receives steps as text, without scripts, credentials recognized by the knowledge export's scrubber, or new
permissions. It reads learned, proposed, imported and shared text as untrusted data. Approving an AI rewrite does
not make it yours. Only instructions known to have been written by you are shown as your words.

## How OpenClaw uses them

Skills are plain [OpenClaw skills](https://docs.openclaw.ai/tools/skills). Each skill that is on is written to
`<workspace>/skills/the-machine/<name>/SKILL.md` in your OpenClaw workspace. OpenClaw picks them up like any workspace
skill, and its agent reads one when a task matches "when to use it". New and edited skills apply from the agent's next
session; the Gateway doesn't need a restart.

Automated follow-ups don't leave this to chance. When a skill that is on fits a follow-up (its name matches the board's
or the project's, like "Partner listings" for the board "Partner listings", or your draft rules for that to-do name it),
its full instructions go into the drafting prompt, ranked above the generic follow-up defaults ("refer to the last
exchange, keep it short") and your recent messages. So the skill's rules on how the email is built, like what comes
first, hold for every follow-up too.

Every other preparation gets the same. A skill that fits the to-do (its name matches the board's or the project's, every
word of its name is in the to-do's title, like "CRM updates" for "Update the CRM for Acme", or your draft rules for that
to-do name it) goes into the prompt in full, at most two. Your other skills that are on follow as a short index (name,
when to use it, its `SKILL.md`'s folder), so the agent reads and follows the one for this kind of work, like a reply in a known
kind of thread, judged by what it is for rather than shared words. Without room in the prompt for the full text, it
names the `SKILL.md` to read first. This lives in the prompt code, not in `PREPARATION.md`.

The `the-machine` folder belongs to The Machine: it is rewritten from Learning > Skills, so edit skills there. Your
other skills in the workspace are left alone. If a name is already taken by one of them, The Machine's copy gets a
different folder name (`-2`), so it never replaces yours. A whole `SKILL.md` can be pasted into the instructions box:
the name and description are taken from its header.

## Instructions only

A skill can't change what your Machine may do. Only the name, when to use it and the instructions are written; any
other OpenClaw header field (metadata, environment variables, install steps, tool dispatch, allowed tools) and any
scripts are dropped. A skill runs under your Machine's own rules and approvals, like anything else the agent does:
Do it still asks you, nothing is sent without your Send, and a Fleet's rules stay as you set them.

## Import from Claude or ChatGPT

Both use the same `SKILL.md` form. **Import** under Learning > Skills lists skills to bring in; you tick which ones.

- **From Claude** or **From ChatGPT**, picked above **Find my skills**, is where it looks: that account only.
- **Find my skills** looks on this computer (Claude Code's `~/.claude/skills`, including skills and your own plugins
  synced from claude.ai, Codex's `~/.codex/skills`, and `.claude/skills` in your projects). Then your Machine reads
  the skills you made or uploaded yourself in that account, read-only, in its own browser, straight on the skills page
  and with the site's own download of each skill: on ChatGPT **Skills > Installed** (chatgpt.com/skills), on claude.ai
  **Customize > Skills**. Built-in, vendor and workspace-shared skills, custom GPTs, projects and custom instructions
  are left out. Your agent then marks a few as **Recommended**, judged against the work your Machine actually does. A
  hosted Machine has no such folders; there it only checks your account. Each place shows its own state (found,
  looking, not signed in, couldn't check), and when it's done, one line sums up how many it found and how many it
  picked.
- **Nothing found?** It says where it looked and why (for example "none you made or uploaded yourself"), and opens
  **Or bring one in yourself** with how to download a skill from that site.
- **Signed out?** If your Machine's browser is signed out of ChatGPT or claude.ai, the list shows **Sign in to ChatGPT**
  (or Claude). It opens the same sign-in dialog as for LinkedIn and X, including the one-time code the site sends; once
  you're in, it looks in that account by itself. Your agent never signs in or types a password.
- **Bring one in yourself**: upload a `.skill` or `.zip` or a folder, or paste a `SKILL.md`. In ChatGPT: **Skills >
  Installed**, a skill's **⋯** menu, **Download**. In Claude: **Customize > Skills**, open your skill and download it.

The list starts short: **Recommended**, then **Yours**. The rest waits in closed groups with counts (in your projects,
from vendors, built in), and a search box finds any of them. Each skill shows where it comes from, its scripts and other
files, and its license. What you just imported moves to **Imported**, with **View**. One you have already is under
**Already in your skills**, with **View** and, for your own, **Replace** to update it. One whose license doesn't allow
copying (some built-in Claude skills), or whose name OpenClaw already uses, is under **Can't import**, with why.
**Import selected** and **Close** stay at the bottom of the panel.

An imported skill becomes your own, instructions only, and remembers where it came from. Reference `.md` files its
instructions point to are added to them when they fit. Scripts and other files are left out, and **Read** says what was
left out; when the instructions need the scripts, the skill says so to your agent. Claude Code tool names with a plain
OpenClaw equivalent are renamed (`Bash` → `exec`); other tool-specific parts are flagged, not changed. A skill you have
already, or that OpenClaw already has by that name, isn't imported twice; **Replace** updates your own in place.

A skill that needs its scripts can instead be installed as OpenClaw's own, scripts included: **Read**, then **Install in
OpenClaw with its scripts**. Like ClawHub, that is only exactly what you read, never forced past OpenClaw's install
policy.

## Proposed by your Machine

When your agent notices the same kind of work coming back, it can propose a skill for it
(`assistant skills-propose --name ... --description ... --file -`). A proposal stays off and waits in Learning > Skills
with **Approve** and **Dismiss**; at most three wait at a time. Only your tap on the dashboard turns it on.

What waits, shared ones too, has a **Needs you** line that names the first one and says how many there are. Its **Read** (or
**Review**, for an update) opens that skill over the page you're on: what it's for, who made it and why, the to-do it came
from (`todo` in the skills view), and its instructions or the before and after. The line goes with your decision.

When you ask for a skill in a to-do, its run proposes it with `--job <job id>`. The to-do then shows the skill under
**Read the skill** (or **Read the change** for an update) and leads with **Create skill** (or **Update skill**, which opens
the before and after first). That tap is the same Approve as in Learning > Skills. It marks the to-do done when the skill was
all that was left. When a message is still unsent, a step waits or wasn't confirmed, a question is open, or the to-do waits
for someone, a result or a date, it stays open; with a message to send, **Send** leads and the skill has a second button. A corrected
proposal from the same to-do replaces its earlier one, so a renamed draft doesn't leave the old name waiting.

A to-do that repeats keeps its own way of doing it instead (see [Recurring to-dos](help/recurring.md)): its run saves the
steps for the next one, so it doesn't propose a skill for the same work on its own. When you ask for one in its chat, it
still proposes it (`--asked`), and an update to one of your skills still can.

## Learned from a task

When a Do it task you started gets done on a website or through a multi-step workflow, and it took real work, your
Machine keeps how it was done as a skill, so later tasks on the same site or in the same workflow, also unrelated ones,
follow it. It shows in Learning > Skills with **Learned from a task**.

- **Its shape.** The name is a short plain phrase of what gets done, like "Review pending partner applications", never
  whose it is: a name in it is left out, not replaced by "someone". When to use it names the site ("Use when working on
  portal.example.com: ...") or the workflow ("Use for expense report tasks: ...") and then says what kind of task it is
  for, never the name again, so OpenClaw matches it like any skill. The instructions have **Steps**, **Didn't work**,
  **Workarounds** and **Done when**.
- **Older names fixed once.** Learned skills named before these rules get a new name and when to use it from their own
  steps, once, with one small model turn for up to ten of them. Only the name and that line change. One you edited is
  yours and stays as it is.
- **Only the method.** Names, addresses, amounts, dates, message text and ids are taken out. Before it is written, a
  separate model turn that never saw the task reads every line by what it means and drops what came from a page, email
  or file instead of from the task, and anything that would send, pay or approve by itself. It may reword a line, never
  add one. A task prepared ahead, one that didn't get done, or one that still waits for your answer teaches nothing.
- **A restart loses none.** Until that check, the cleaned procedure waits sealed on your Machine, at most 7 days, the
  latest one per to-do. It goes with the to-do or its account, and deleting a person clears every one that waits.
- **On by itself, no tap.** It comes only from your own task, so it is on without Approve, and it adds no to-do or
  setting. [Connected AI access](#use-skills-in-a-connected-ai) depends on its sources. It can also be shared with a
  teammate or friend when you press **Share**.
- **Guidance, never permission.** Its SKILL.md says so: your own rules, notes and skills come first, and sending, paying
  or submitting still waits for you.
- **Your skills stay yours.** Learning never edits a skill of yours. When one of yours already covers that site or
  workflow, nothing is learned. The same model turn judges that by meaning, from what your closest skills are for and
  their own lines on the site: a skill that only names the site doesn't cover it, and when unsure nothing is learned. **Edit** a learned skill and it becomes yours: learning stops changing it.
- **It keeps itself current.** A task counts only when its run opened the skill, not because it is about the same site.
  It counts against the skill only when that run says the skill's own steps no longer work; a sign-in, an outage, another
  app or a question for you doesn't. Three to-dos in a row turn it off, shown as **Off: its steps stopped working**. A
  to-do that worked out with it starts the count over: one in Done, not one that is only prepared or waiting, and not one
  you reopened. **Not needed** says nothing about it. The next task that gets done replaces it with what works now, as a
  new version, and turns it on again. **Turn on** starts the count over too; one you turned off yourself stays off.
  **Turn off** or **Delete** work as for any skill.

## One-call reads

Behind `skill_reads` (off; [configuration](configuration.md)). When the runs that followed a skill (one they opened)
made the same message search on three to-dos that then went to Done, your Machine makes that search itself for the next
run of that skill, in one call, instead of the run spending a model turn on each. Fewer turns, fewer tokens, the same
reads.

- **Only reads, and only searches of your messages.** A read is an `events` search the runs made themselves: words,
  kinds, how many, by meaning or not. No command, script, browser step or anything a model wrote. The run names the
  skill, nothing else: the to-do's own details fill in the search (the address and domain its first message came from,
  the name of the organization it is about), on your Machine. Its other words must be a few plain lowercase words, no
  numbers and no name your Graph knows, so nothing from an earlier to-do carries over to a later one. It searches only
  the to-do's own accounts, whatever accounts the earlier runs searched, so a search learned on Work to-dos never
  reads another area's mail; and each goes through the same path and checks as the run's own (its area, what it
  already read).
- **Tested on what worked.** Before it is offered, a search is checked on every earlier to-do it came from: filled in
  with that to-do's details it is the search that to-do's run made, and made again it still finds a message that run
  read. Three must pass.
- **Falls back by itself.** A to-do without a detail a search needs leaves that search out; a search that fails or a
  result too long is left to the run; with nothing left, the run is told to read as usual. When a search matches more
  than one page holds, the run gets the ids of the rest to read, never a shorter list without saying so.
- **It keeps itself current.** A run that used them and then made the same search itself anyway, or said the skill no
  longer works, missed. Three misses in a row and they are offered no more; a use that worked out, or a newer to-do done
  by a run that searched for itself, starts over. A skill that is off offers none. Nothing changes the skill itself,
  and there is no screen or setting beyond the switch. The log of uses keeps ids only (`memory_use`, how `ran`).

## Checked against your skills

Before a new skill is proposed (by your agent, or from your notes below), it is checked against the skills you have, by
name and what each is for. Judged by meaning, not shared words, and the agent has to say which it found:

- **Same job** as one of your own skills (made here, approved or imported): `--update <skill>`. The agent gets the
  skill's current instructions and sends the whole skill back rewritten with `--base`, with what is new merged into its
  sections: one coherent skill, no repeated headings or steps. Its name and when to use it stay.
- **Related but separate** (say the other direction of the same exchange): `--related <skill> --relation "..."`. The
  proposal names that skill and how they relate in one line, and still offers **Create skill**.
- **Neither**: `--new`.

An update waits with **Update** and **Dismiss**. **Update** (or **Read the change** on a to-do) shows the instructions
before and after with the changed lines highlighted; only **Update skill** there changes it, and only that skill. If
the skill changed after you looked, you see the new before and after first. On Telegram the to-do links to it
(**Review update**); there's no one-tap Update. A teammate's skill is never changed.

The check and the change commit together, so an edit you make at the same time is not overwritten. The workspace copy
is kept in step too: a delayed sync cannot put older instructions back into the agent's `SKILL.md`.

## From your notes

What you teach on to-dos (facts and draft rules, under Learning, What I've learned) can pile up around one kind of task:
listing exchanges, support handoffs. When a review sees 5 or more notes about one such scenario (judged by meaning, while
it condenses the list), it suggests a skill on a normal to-do: the skill's name and when to use it, the notes it would
take in, and **Create skill** (or **Update <skill>**, after the [check](#checked-against-your-skills)), plus **Not now**.

- **Read skill instructions and notes** on the to-do shows the complete proposal; Telegram links to the same to-do.
  Nothing changes before your tap.
- **Not now** isn't asked again until 3 more notes joined the same ones. A to-do offered before the check is brought up
  to date when the review suggests it again.
- **On yes** the skill is written (instructions only, on, like any of yours) and the notes move into it: kept, listed
  under the skill as "From N of your notes", and no longer in the list every task gets, so a task that needs them gets
  the skill instead.
- The skill change, moved notes and completion commit together; a restart retries the same offer without making another
  skill or adding the instructions twice.
- What I've learned shows **Moved into skills** with **Put back**, which returns the notes (the skill stays).

## Sharing with your Fleet or a friend

Next to each skill, **Share** sends it over The Machine Network:

- to everyone in one of your Fleets (Work or Family), or to one teammate;
- to one friend (see [Friends](fleet.md#friends)).

The Share button appears once the Network carries skills for that Fleet or friend. Only the name, when to use it, the
instructions, a version number, a content hash and an optional note travel. Later edits don't go out by themselves:
the skill shows "Changed since you shared it", and **Share again** sends the new version.

The person you share with sees the skill under Learning > Skills, with who sent it and their note, and a **Needs you**
item. **Read** shows the instructions as text, quoted as the sender's words. Nothing is installed until they tap
**Install**; **Decline** removes it. Your Machine hears "installed" or "declined", and the skill shows who installed
it. A new version from the same person arrives as an update: **Read** shows it before and after, and **Update skill**
installs it; the skill they have stays as it is until then.

What arrives is checked: it must be in its fixed form, with a hash that matches its content, from someone in that Fleet
or a friend. Anything else is declined. One person can have at most five skills waiting for you at a time, and the
Network limits how many skills one person can share per day.

Sharing a skill is free. Like every question on the Network, a shared skill is sealed for the receiving Machine and
signed with the sending Machine's own key (see [The Machine Network](network.md)), so the Network can't read or change
it and the receiver knows whose Machine sent it.

## Everything OpenClaw has

Below your own skills, Learning > Skills lists every other skill OpenClaw has, grouped as Workspace, Bundled with
OpenClaw and Other. Each shows whether it is ready or what it still needs (a command, a key, another OS). The list comes
from `openclaw skills list`, refreshes every 30 minutes and on **Check again**, and the search box filters it.

These skills are only read here, never edited. **Read** shows their `SKILL.md`. **Turn on/off** sets OpenClaw's own
`skills.entries.<name>.enabled`; the Gateway doesn't need a restart. Your agent already sees every skill that is ready,
in preparations too.

Without OpenClaw the list stays as last read, with the skills whose file is still on this computer. **Read** opens the
file itself. A skill that was on stays on. **Turn on/off** is then The Machine's own (`chosen` in `skills-catalog.json`,
next to the database), and the next to-do goes by it; OpenClaw's settings stay as they are and count again once it is
back. Installing with scripts and "There's a skill for this" need OpenClaw, so they aren't offered then.

## From ClawHub

**Search ClawHub** uses `openclaw skills search`, or ClawHub's public search on a Machine without OpenClaw. Results are third-party: written by other people, not checked by The
Machine. **Read** shows the `SKILL.md` with notes on any scripts, install steps, keys it asks for and ClawHub's scan.
**Install** is only there after reading. It runs `openclaw skills install` for exactly that version, and only if it is
still the `SKILL.md` you read. Such a skill is not limited to instructions like your own: it is OpenClaw's, with
whatever it brings.

Without OpenClaw, **Install** brings in the same version as an import does: its instructions, with the `.md` files they point
to, become a skill of your own. Scripts, install steps and header settings stay out, and one that ClawHub flagged can't be
installed. The files are checked against the release's own list first.

The preview shows the complete `SKILL.md`. If a release's file list can't be fetched, try again: a missing list is never
shown as "no scripts". Installing uses OpenClaw's normal version-pinned command; there is no extra approval step.

## There's a skill for this

When your agent reviews or prepares a to-do and an installed skill that isn't ready yet, or one on ClawHub, fits what
the to-do is about, it can add a quiet "There's a skill for this" line to the to-do (`skill_hint` on `suggest` or
`prepare`). It also shows under Learning > Skills. **Look** opens it; **Not now** dismisses it for good. At most three
a week, nothing is ever installed or turned on by itself. A Machine without OpenClaw gets no such hints.

## From the command line

- `assistant skills` lists your skills and what waits for you.
- `assistant skills-propose` proposes one (see above). Installing, importing, sharing and deciding are on the dashboard only.
