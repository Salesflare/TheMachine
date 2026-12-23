---
title: Lookalike senders
area: security
summary: Mail from an address that imitates someone you deal with is flagged on its to-do, and drafts never go to it.
covers: lookalike-senders
code: machine/people/lookalike.py, dashboard/todos-cards.js
order: 5
keywords: phishing, fake address, spoof, scam, impersonation, lookalike domain, fraud
---
## What it catches

Some scams come from an address that looks like one you know: `examp1e.com` for `example.com`, `example-billing.com`, one letter off, or two letters swapped. The Machine compares each sender's domain with the ones you already deal with.

Of two that look alike, the one you have written to, met or set up yourself is the real one, even when the other wrote first. When neither stands out that way, the newer one counts as the lookalike.

The same name at another ending, like `example.nl` next to `example.com`, is the same organization, not a lookalike. Free mail like gmail.com never counts.

## On a to-do

A to-do about such a message says so plainly, like "This isn't Alex. It came from examp1e.com, not example.com." The sender shows as the bare address, without a picture or a link to the person it imitates.

## What The Machine won't do

- It never gives a lookalike sender a role in your Graph, and never makes their domain a project's organization.
- It never merges them with the person they imitate, not even when they write in the same conversation under the same name, and never suggests them under **Same person?**.
- A reply it prepares goes to the address on record, not the lookalike one.

Your own choice always wins: you can still give them a role, merge them or write to any address.
