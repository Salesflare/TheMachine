---
title: Skills
area: getting-started
summary: How-tos your Machine follows. Write your own, import them from Claude or ChatGPT, or find one on ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
---
A skill teaches your Machine how to do one kind of task, like "answer pricing questions". It's instructions only: it never changes what your Machine is allowed to do.

## Write one

In **Learning**, **Skills**, press **New skill** or **Start from an example**. Give it a **Name**, **When to use it** and the **Instructions**, then **Save**.

## When it's used

Every to-do your Machine prepares gets the skill that fits it, without you asking: one named like its board, project or title, in full. Your other skills are listed with it, so one for that kind of work, like a reply in a known kind of thread or a CRM update, is followed too.

## Run one by itself

Choose **Run when…** on a skill and say what starts it, like "a customer reports a bug". A rhythm works too, like "every Monday at 9". **Test it** opens it on [Routines](routines.md) with a test against your past messages. There, **Try it on the latest one** follows the skill on one of them and shows what comes out. It sends and saves nothing. A skill that is off can be tested too.

**Add** keeps it as a routine that always follows this skill. Routines only read and prepare drafts: a skill that ends in sending or posting stops at a draft for you.

When it ran by itself, a draft comes as a to-do marked **From your routine**. Any other result is on its card on Routines. To stop it, pick **Pause** or **Stop** in the card's ⋯ menu, or turn the skill off. After two failed runs, the routine waits for the skill. Turning it back on clears that wait. A routine you paused stays paused.

## Use a skill in another AI

Ask a [connected AI](ai-connections.md) to list your active skills or use one by name. Apps with MCP prompt support can also show them as slash commands. **Read** access is enough.

Every source must fit the connection's area, including related messages the preparation read beyond the to-do's own messages. A skill that spans Work and Personal or one you wrote yourself needs access to both.

Skills that are off, awaiting approval, made from notes, or based on private, missing or unrecorded sources stay on your Machine. A reply is private if its thread is linked to an **Only you** project. A connected AI reads AI-written instructions as data, even after you approve them.

## Import

Press **Import**:

- **From Claude** or **From ChatGPT**, then **Find my skills**. It looks in that account, in your Machine's browser.
- Or bring one yourself: **Upload .skill or .zip**, **Upload a folder** or **Paste a SKILL.md**.

Pick the ones you want and press **Import selected**. Only instructions come in; scripts never do.

## Search ClawHub

Find skills other people publish. Read one before you install it: they're made by others, not The Machine. Without OpenClaw, only a skill's instructions come in, never its scripts, and it joins your own skills, where you can edit it.

## When one waits for your OK

A line at the top of **To-dos** names it: your Machine wrote a skill, someone shared one, or one of yours has an update. When several wait, it says how many, and names the first.

**Read** opens it right there: what it's for, where it came from and its instructions. **Review** shows an update's before and after. Turn it on with **Approve**, **Install** or **Update skill**, or say no with **Dismiss** or **Decline**. Then the line goes. Until you decide, nothing changes. The same skills wait on top in **Learning**, **Skills**.

## From your notes

When many of your notes are about one kind of task, a to-do suggests a skill. It checks your skills first:

- One already does that job: **Update <skill>** shows that skill with what the notes teach, changes highlighted. Only **Update skill** changes it.
- One is related but separate: the to-do says how in one line and still offers **Create skill**.

**Not now** keeps the notes as they are. Skills your Machine proposes in Learning > Skills get the same check.

## From a to-do

Ask for a skill in a to-do, and your Machine writes it there. Open **Read the skill**, then press **Create skill** (or **Update skill** for one you have). Nothing is installed before you do. The to-do is then done, unless something else on it still waits, like a reply to send: then it stays open.

Dismissed it in Learning > Skills instead? The to-do says **Skill dismissed** and stays open for you to close.

## Share one

Share a skill with a friend or teammate. They read it and choose whether to install it. Later edits reach them only if you share again.
