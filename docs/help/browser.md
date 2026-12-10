---
title: Browser history
area: connections
summary: The pages you visit and what you search on Google, through The Machine's browser extension. Context only.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
---
## What it reads

The address and title of each page you visit in a browser with The Machine's extension, when you visited it, and the words of your Google searches. It never reads what is on the pages.

It leaves out:

- Incognito and private windows.
- Everything after a `?` in an address, except Google's search words and a few ids, like a YouTube video's.
- Parts of an address that look like a key, a code or a long random id, and everything after them.
- Addresses with a user name or password, sign-in, password, invite, reset, bank and payment pages, and local addresses.
- Billing, invoice, payment and checkout pages of any site: only the site comes in, without a title.
- Titles that carry a one-time code.
- Your Machine's own pages.
- Sites you exclude, and everything while it is paused.

These filters are best effort: they can miss something private. Exclude the site or remove the page when that happens.

Visits your browser syncs from your other devices, like your phone's Chrome, come in too. Turn off **Include visits from my other devices that this browser syncs** in the extension's settings to send only this browser's. A visit two of your browsers both send comes in once.

When you connect, the last 7 days come first, then new visits every few minutes.

## What it does with them

Visits and searches are context: they show up in search, Ask and Talk, and nowhere else. They never make a to-do or a review, and no background job reads them.

They are kept on your Machine, sealed, until you remove them: **Remove** in the extension, or delete them from your browser's history (see below). On a hosted Machine they pass through our servers in the EU on the way.

If an update changes how your Machine cleans addresses, your browsers need to connect again, and each sends back what it still has (up to 90 days). History your browser no longer keeps can't come back.

Your Machine uses them with the AI provider you chose only when you search, Ask or Talk.

History you share stays on your Machine; when your Machine browses for a task, what it reads on pages goes to the AI that runs that task. They never go to your team's Shared Graph or a Work Fleet, or your family or friends. They stay out of the Knowledge export and out of a move to another Machine: connect the extension to the new Machine instead.

Browser history is Personal. If you browse for work, switch it to Work on its card.

## What it can do

Nothing in your browser. It only reads your history.

## Connect it

1. Add [The Machine: Browser history](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) from the Chrome Web Store. Edge, Brave and Arc install it from there too. It isn't in Firefox Add-ons yet. Its first page says what it reads. Nothing is read until you agree, and only then does it ask your browser for access to your history.
2. In the dashboard, open **Connections**, then **Other**, and pick Browser history. It shows your Machine's address and a code.
3. In the extension, enter the address and the code. The code works for 10 minutes, once.

The extension shows which Machine your history will go to before you connect. A browser sends to one Machine. To switch, disconnect first.

A Machine on your own computer needs an `https` address. The extension asks for access to that address when you connect.

Loaded it by hand from a zip before it was in the store? Remove that copy and add the store's: only the store's updates by itself. Then pair it again.

## In the extension

The extension's button shows the latest pages it sent. **Remove** takes one off your Machine. **Exclude site** keeps a site out from then on. **Pause** stops reading until you turn it back on. Visits while paused are never sent.

When you delete history in your browser, the same pages go from your Machine too, and never come back, also not after you connect again. A later visit to the page does come in. Clearing all history clears it there as well.

## Remove a browser

In the dashboard: **Connections**, open Browser history, then **Remove** next to the browser. It stops sending right away. What it already brought in stays.

In the extension, **Disconnect** does the same from the browser side. If your Machine can't be reached, the extension says so and tries again by itself. Disconnecting Browser history on its card ends every browser. So does restoring your Machine from a backup: connect each browser again.
