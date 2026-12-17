---
title: Browser history
area: connections
summary: The Machine for Chrome lets your Machine browse in your Chrome, and can share the pages you visit as context.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
---
## What it reads

Browser history is optional. Turn on **Share browser history** in the extension's settings to share it. Then it reads the address and title of each page you visit, when you visited it, and the words of your Google searches. It never reads what is on the pages.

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

When you turn it on, the last 7 days come first, then new visits every few minutes. Turn it off and the extension gives back its access to your history. Nothing from while it was off is ever sent.

## What it does with them

Visits and searches never create to-dos or go into reviews.

They are kept on your Machine, sealed, until you remove them: **Remove** in the extension, or delete them from your browser's history (see below). On a hosted Machine they pass through our servers in the EU on the way.

If an update changes how your Machine cleans addresses, your browsers need to connect again, and each sends back what it still has (up to 90 days). History your browser no longer keeps can't come back.

Your Machine uses shared history with your chosen AI provider when you search, Ask or Talk. Once you accept the updated privacy notice in your browser extension, it can also use matching history to prepare to-dos in the background. If you skip the notice, sharing continues.

Preparation with history is on by default after you agree and share history. To turn it off, open Browser history in **Connections** and turn off **Use it to prepare to-dos**. The change takes effect on the next attempt, even for to-dos already waiting or retrying.

Only matching pages and searches from the last 30 days in the to-do's own area can help prepare it. They stay out of reviews and drafts. Removing a page or deleting shared history takes it out of the next attempt.

Shared history stays out of your team's Shared Graph, Work Fleets, and sharing with family and friends. It stays out of the Knowledge export. When your Machine browses for a task, what it reads on pages goes to the AI that runs that task.

If you move to a new Machine, stored visits, searches, and browser pairings stay behind. Your conversations and transcripts move with you and may contain traces of earlier browsing. Connect the extension to your new Machine.

Browser history is Personal. If you browse for work, switch it to Work on its card.

## What it can do

Your Machine can browse in your Chrome for a task, signed in as you. See **Browsing for your Machine** below. Browser history itself only reads.

## Connect it

1. Add [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) from the Chrome Web Store. Edge, Brave and Arc install it from there too. It isn't in Firefox Add-ons yet. Its first page says how it works. Nothing starts until you agree.
2. In the dashboard, open **Connections**, then **Other**, and pick Browser history. It shows your Machine's address and a code.
3. In the extension, enter the address and the code. The code works for 10 minutes, once.
4. To share your history too, turn on **Share browser history** in the extension's settings. Your browser asks for access to your history then.

Shared your history before the extension was called The Machine for Chrome? The update asks you once to accept its new permission, for browsing. Until you accept it on Chrome's extensions page, Chrome keeps the extension off. Nothing is lost: once it's back on, it sends the visits from while it was off.

To let your Machine browse here too, press **Review** in the extension's button and agree. Connected before for your history only? Then enter a new code from **Connections** in the extension's settings. Browsing gets its own key; your history's key can't turn it on.

The extension shows which Machine your history will go to before you connect. A browser sends to one Machine. To switch, disconnect first.

A Machine on your own computer needs an `https` address. The extension asks for access to that address when you connect.

Loaded it by hand from a zip before it was in the store? Remove that copy and add the store's: only the store's updates by itself. Then pair it again.

## In the extension

The extension's button shows the latest pages it sent. **Remove** takes one off your Machine. **Exclude site** stops sharing from that site and its subdomains and removes all their previously shared visits and searches, even ones no longer on the list.

**Pause** stops reading until you turn it back on. Visits while paused are never sent. While connected, the extension keeps removals that need a Machine update.

If you disconnect or withdraw before an older Machine can remove an excluded site, the browser still disconnects. The extension tells you if earlier history may still be there. To remove it, open Browser history in **Connections** and choose **Delete shared history**. This deletes all shared history.

When you delete a page from your browser's history, it goes from your Machine too, and never comes back, also not after you connect again. A later visit to the page does come in. Clearing all history clears it there as well. Clearing a time range doesn't fully reach your Machine: Chrome only reports pages with no visit left. Use **Delete shared history** after one.

This works while **Share browser history** is on: history you delete while it is off doesn't reach your Machine. Delete it there instead: **Connections**, open Browser history, then **Delete shared history**. Everything your browsers shared up to then goes, and none of it comes back; later visits still come in.

## Browsing for your Machine

When your Machine needs a website for a task, it can use your Chrome, signed in as you:

- Your Machine can read and act on pages in the tabs it opens.
- It opens its own tabs, in a window and tab group named **Your Machine is using Chrome**. It only uses those tabs, never your other tabs. Drag a tab out of the group and it's yours again.
- If Chrome can't get one of those tabs ready for safe browsing, that tab closes.
- Pages it opens aren't shared as your history. While history sharing is on, they're also taken out of your Chrome history, unless you visited them yourself too.
- What it sees in its tabs, like a page's text, titles, messages and screenshots, goes to your Machine for the task and from there to the AI provider set up for that task, also when history sharing is off. Web addresses in browser data are shortened. That can be anything your accounts show there, like messages, health or financial details.
- In its tabs, sites keep what you already allowed them in Chrome, like files a site may open, your camera or your location. It can't use Chrome's cookie store, pick files on your computer itself or change Chrome's settings. Its approval rules are the same as in its own browser.
- Your Machine never opens pages on your own computer or home network.
- A request to a public name can still reach a device on your network before Chrome checks its address. A site's own saved data and background workers in your Chrome can still be read or used. Your Machine's tabs don't open WebSockets or WebTransport connections.
- It needs the extension's site access set to **On all sites** in Chrome. Limit it, and browsing turns off at once and its tabs close until you set it back.
- It can't read or change your clipboard, also on a site you allowed to.
- While it uses a tab, Chrome shows a bar saying The Machine for Chrome started debugging this browser. That is expected. Closing the bar stops your Machine.
- The extension's badge says ON. **Stop** in its button ends it at once: its tabs close, and the task carries on in your Machine's own browser. **Let it browse here** allows it again. Disconnect and Withdraw close its tabs too. When Chrome restarts the extension, its tabs close and the task goes on in a new window.
- Its window holds only its own tabs. Any other tab there closes at once. Drag a tab out of it to keep it: your Machine never uses that tab again.
- **Browse with** in the extension or on the card: **Prefer this computer** uses your Chrome whenever it's open. **Prefer my Machine** uses your Machine's own browser, and your Chrome only when you ask: if Google refuses your Machine's sign-in, the sign-in dialog offers to try it in your Chrome. While it borrows your Chrome for that task, any chat that browses at the same time uses your Chrome too.
- A task's steps say when it moved from one browser to the other.

It works in Chrome, Edge, Brave and Arc, not in Firefox.

## Remove a browser

In the dashboard: **Connections**, open Browser history, then **Remove** next to the browser. It stops sending right away. What it already brought in stays.

In the extension, **Disconnect** does the same from the browser side. If your Machine can't be reached, the extension says so and tries again by itself. Disconnecting Browser history on its card ends every browser. So does restoring your Machine from a backup: connect each browser again.
