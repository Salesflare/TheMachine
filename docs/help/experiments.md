---
title: Experiments
area: cards
summary: Test what gets you named more in AI answers. The Machine finds the topics and writes the pages, you start each test, and it tells you honestly what came of it.
covers: experiments
code: machine/experiments, machine/app/goals.py, dashboard/todos-experiment.js
---
A goal can run experiments: small tests of what moves it. Today that works for one kind of goal, being named more often in answers of AI assistants like ChatGPT, with [Rankshift](rankshift.md) or [Trakkr](trakkr.md) connected.

Experiments are being tried out on a few Machines first, so you may not see them yet.

## Turn it on

In **Learning**, open **What I’ve learned**. Under **Goals**, press **Edit** on a goal, tick **Run experiments** and save. **AI it may use** sets how much of your AI model it may use each week: **A little**, **Normal** or **A lot**.

About once a week it looks at your numbers for topics where competitors are named and you hardly are. When a test can tell you something, one to-do comes with the pages it wrote, only from what your own website says.

## Start one

The to-do shows the whole test: what would change, what it saw and how it’s judged. Which topics get a page is drawn by lot, and the others stay as they are, to compare with.

1. Open each page, press **Copy** and paste it on your website. Its headings and bold text come along.
2. Press **It’s live**. That only starts the measuring. The Machine doesn’t publish the pages for you.

## When your website is in GitHub

With GitHub connected and Claude as your AI on your own Linux computer, **Edit** on the goal also asks for your **Website’s GitHub repository**. New tests then bring the change to your website’s code, ready to merge.

Only page files can change, like text, styles and templates, never packages, scripts or settings. Files that hold keys aren’t read.

**Code for** in the to-do shows every line. **Merge and start** makes a pull request with exactly that code and merges it once its checks pass, as your repository allows. If a review is needed, it waits for one. If your repository uses a merge queue, you merge the pull request yourself. When a check fails, nothing is merged and a to-do says why.

The code goes on top of your website’s newest version. When one of the same files was changed, renamed or deleted since, nothing is merged and a new proposal comes. In the rare case that happens at the very moment of the merge, a to-do says so and nothing is measured.

Merging also publishes it, if your repository does that. The measuring starts when GitHub says your website is updated, or when you press **It’s live**.

## Set one aside

**Suggest another** sets it aside for a different one. **Not needed** sets it aside for good: the same test doesn’t come back until the goal or the numbers really change. A proposal you leave alone goes away after two weeks.

Every start shows in [Activity](activity.md) and gives a notice, so you’d see one you didn’t start.

## What comes of it

After six weeks a to-do says whether it worked, didn’t help, or can’t be told. The first two weeks don’t count, because a page has to be found first. It ends early when the topics with a new page clearly drop. **What I learned** on the goal keeps every result, and the next proposal builds on them.

With few topics it can offer a smaller test. That one can say your topics rose more than the others, never that the pages did it.

## When there is no test

The goal says why: nothing connected counts it, there is too little history, you track too few questions, or it doesn’t know your brand’s website. Then add the address to the goal. With too few questions, **Questions to track first** lists what to add in Rankshift or Trakkr.

## Pause or stop

**Pause** on the goal: nothing new starts, and what runs is still measured. **Stop** ends one test. If a change is being merged at that very moment, it says so, because it can’t be stopped any more. Untick **Run experiments** in **Edit** to end all of them. That is also how to turn it off on a goal where nothing can run yet: there is nothing to pause there.

## What it can’t do

An experiment can’t send or spend anything, it merges only the code you approved, and no other AI or agent can start one through The Machine. On your own computer there is one limit: a normal [Do it](do-it.md) or a handoff to a coding agent runs as you, so it could press for you, just as it could already change your files. The notice is there for that.
