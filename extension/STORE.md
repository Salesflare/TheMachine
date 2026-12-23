# The Machine for Chrome, store listing

What to paste into the Chrome Web Store, Edge Add-ons and Firefox Add-ons (AMO) when the extension is published. Nothing
here is submitted by the code: publishing is the owner's decision. Live in the Chrome Web Store (Chrome, Edge, Brave and
Arc install from there):
https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja. Not in Firefox
Add-ons yet. Version 0.2.0 renames it from "The Machine: Browser history" and adds browsing for the Machine; the same
store item, so people who have it get the update. Chrome asks them once to accept the new permissions; until they do,
the extension stays off.

The separate [The Machine: Tasks listing](tasks/STORE.md) covers task status and review in Todoist, Microsoft To Do
and Google Tasks. Its update uses the same permissions.

## Build

```
cd extension && npm test && npm run package
```

`package.py` writes `dist/the-machine-browser-history-chrome-<version>.zip` (Chrome Web Store, `manifest.json`),
`dist/the-machine-browser-history-edge-<version>.zip` (Edge Add-ons: the same files, saying Edge wherever a
person reads Chrome: the name, the pages and the tab group; Edge asks listings not to name other browsers) and
`dist/the-machine-browser-history-firefox-<version>.zip` (`manifest.firefox.json` as its `manifest.json`). The code is
plain and unminified, with no remote code and no `eval`: the zip is the source without its comments (`plain.py`).

Each desktop release's GitHub release carries the Chrome and Edge zip, built from its signed tag, as
`the-machine-browser-extension-<version>.zip` (desktop/README.md, Releases), for those who build or check it
themselves. People install it from the store.

## Listing

- **Name:** The Machine for Chrome
- **Category:** Productivity
- **Short description (132 characters at most):** Lets your own Machine browse in your signed-in Chrome, in its own tabs. Optionally shares your browsing history as context.
- **Description:**

  Your Machine can book, look up and fill in things on the websites you're signed in to. It works in its own tabs, and
  you can stop it any time.

  Browsing for your Machine:

  - When your Machine needs a website for a task, it can use this Chrome, signed in as you, instead of its own
    browser. It opens its own tabs in a window and tab group named "Your Machine is using Chrome", and only ever uses
    those tabs. Your other tabs are never read or touched.
  - What it reads in its tabs, like a page's text and screenshots, goes to your Machine for the task and from there to
    the AI provider set up for that task, also when history sharing is off.
  - In its tabs, sites keep what you already allowed them in Chrome, like files a site may open, your camera or your
    location. It can't use Chrome's cookie store, pick files on this computer itself or change Chrome's settings. It
    follows the same approval rules as on your Machine.
  - Browse with: Prefer this computer (your Machine uses Chrome whenever it is open) or Prefer my Machine (only when you
    press Try it in my Chrome after a site refused its own browser's sign-in). It acts here then only while that
    borrow lasts, and closes its tabs when it ends. The press happens on the Machine, so the extension relies on the
    paired Machine to say so.
  - Stop in the extension's button ends it at once and closes its tabs; Resume starts a new connection, so a task
    borrowing this Chrome needs a new Try it in my Chrome. Chrome shows a bar saying the extension started
    debugging while your Machine uses a tab; closing it stops your Machine too.

  Browser history, only if you turn it on:

  - Off until you turn on Share browser history in the settings. It asks Chrome for access to your history then, and
    gives it back when you turn it off.
  - It sends the site and plain address, title and time of the pages you visit, and the words of your Google searches.
    It never reads what is on the pages.
  - It leaves out Incognito, sign-in, password, invite, reset, bank and payment pages, addresses with a user name or
    password, parts of an address that look like a key, code or random id (and the rest after them), titles with a
    one-time code, local addresses, and everything after a ? in an address (except Google's search words and a few
    ids like a YouTube video's). Billing, invoice and checkout pages send only the site.
  - These filters are best effort: they can miss something private. Exclude a site or remove a page at any time.
  - Pause it, remove a page or exclude a site from its button at any time. Visits from your other synced devices can be
    turned off.
  - Pages your Machine opens in its own tabs are never shared as your history.
  - History you share stays on your Machine; when your Machine browses for a task, what it reads on pages goes to the AI that runs that task.
  - Your history is sent to your Machine over HTTPS. Your Machine uses it with your chosen AI provider when you search,
    Ask or Talk. After you accept the updated privacy notice, it can also use matching history to prepare to-dos in the
    background. It never uses it for reviews or includes it in drafts. To turn off preparation with history, open
    Browser history in Connections on your Machine. On hosted Machines it passes through our servers in the EU.
    It is never sold or used for ads.
  - Your Machine keeps it, sealed, until you remove it. A page you remove from the extension or delete from your
    browser's history goes from your Machine too, while sharing is on. History you delete while sharing is off doesn't
    reach your Machine: delete it there (Browser history card, Delete shared history). Excluding a site also removes
    all previously shared visits and searches from it and its subdomains on Machines that support site removal.
  - If an update changes how your Machine cleans addresses, pair again: your browser sends back what it still has.
    History your browser no longer keeps can't come back.

  Nothing starts until you agree on the extension's first page. You need a Machine: https://themachine.computer

- **Privacy policy URL:** https://themachine.computer/privacy
- **Homepage URL:** https://themachine.computer
- **Support URL:** https://themachine.computer/help/browser

## Single purpose

Connect the user's Chrome to their own The Machine server, their personal assistant: it browses for them in tabs the
extension opens for it, and, if they turn it on, gets their browsing history as context.

## Permissions

Browsing's five (`debugger`, `declarativeNetRequest`, `tabs`, `webNavigation`, `tabGroups`) are new in 0.2.0: the
update asks people who have the history-only version once to accept them. Access to every site (`<all_urls>`) adds no
warning to the debugger's ("Read and change all your data on all websites"); it is used only for the policies added to
the Machine's tabs (no workers, no clipboard: Chrome applies a header rule only where the extension has host access). If the user
limits the extension's site access in Chrome (on click, or some sites only), browsing turns off at once and the
Machine's tabs close, until access is back on all sites (the settings say so).

| Permission | Why |
| --- | --- |
| `debugger` | The extension's purpose: the user's Machine runs a website for a task in a tab the extension opened for it (`chrome.debugger.attach` on that tab only, then the page commands the Machine sends: load a page, read it, click, type, take a screenshot). Never attached to a tab the extension didn't open. Another site's frame or a worker in that tab that runs in a process of its own gets its own debugger session (auto-attach), kept by the extension and never handed to the Machine: it starts paused, gets the same address check and bypasses as the tab, and nothing of the tab goes to the Machine until it is set up. Commands that reach past the page (Chrome's cookie store, other sites' storage, files on the computer, the browser itself) are refused, in the extension and on the Machine. A page keeps the permissions the user already gave its site in Chrome (a file it may open, the camera, the location): the Machine acts with them, like the user would. Of the network events and results it passes on, only a few plain headers (a page's type and size) keep their values: never cookies, sign-in headers, keys or redirect addresses, never what a page posts, never a WebSocket's or EventSource's own messages. Web addresses in that data (every address field, a page element's link or source) are shortened: no keys in them (a token, a signature, a sign-in ticket, a key in the path, anything after a share route like /s/ or /d/), no fragment, and no query values but a search's words or a page number, so a return address in one never goes; a sign-in, reset, invite or payment page shows only its site. An address that doesn't read one way only (a user name or password in it, a malformed site) shows as [link], and an image's list of sources (srcset) never goes. A page's title, a dialog's message and an error's text are the page's content and go as they are. Console messages are never passed on; of an uncaught error only where it happened, never its message or values. Each command carries only the params the extension's table names for it. What a page itself shows (its text, titles, messages), and what a script the Machine runs there reads, goes to the Machine as it is: that is the page's content. Of `Fetch` only letting a request go on, wait or fail: never an answer of the Machine's own, which could set cookies in the user's Chrome. Stop, closing the debugging bar, Disconnect, Withdraw and a lost connection to the Machine (the browser removed there, or no answer to two pings) detach at once and close the Machine's tabs. Its key and mouse events never paste from or copy to the user's clipboard (no paste, cut or copy shortcut or command, no middle click), and its pages can't use the clipboard API, even on a site the user allowed to (a `Permissions-Policy` set on each page and frame of its tabs, in place of the site's own there; its tabs skip sites' own service workers and Chrome's cache, so every page comes from the network with it; before each command the extension reads, in a world of its own in the page, whether Chrome applies it, and a tab whose page comes without it, or where Chrome doesn't apply it, is closed before anything of it is passed on). |
| `declarativeNetRequest` | Keeps the user's own computer and network out of the Machine's tabs: a few session rules, limited to those tab ids, blocks addresses like localhost, private and link-local addresses and `.local` names, also on a redirect or a page's own request. Chrome lets an extension block by address, not by what a name resolves to, so a public name that points into the user's network may reach a device there (the consent page explains this); that tab is closed at its first answer, before anything of it is passed on. Those tabs skip sites' own service workers and Chrome's cache, so every page comes with an address to check; a page that comes without one is closed the same way. They still run in the user's own Chrome profile, so data a site saved there earlier (its Cache Storage, local storage) and its background workers already running or
installed there (a shared or service worker) can still be read or used on that site's pages. One more rule blocks every WebSocket and WebTransport connection from those tabs, whatever its address: a public name may lead into the user's network, and a socket's answer comes with no address to check. And its pages start no workers (one more policy, `worker-src 'none'`, added to each page and frame of those tabs): a shared or service worker runs outside any tab, where these rules can't reach its requests. Where Chrome gives no session for such a frame, one more rule blocks other sites' frames in that tab. A tab opens at about:blank and loads its page only once Chrome confirmed these rules. Never applied to the user's other tabs; reads no request. |
| `tabs` | Open the Machine's tabs in their own window, close them, and send the Machine the address and title of those tabs only (`chrome.tabs.get` and `onUpdated` for its own tab ids). The Machine's window holds only tabs the extension made: any other tab there is closed at once, its requests blocked meanwhile. A tab moved out of that window or group is the user's for good: the page the Machine ran there closes, and its address opens again in a new tab of the user's (a window of its own when the tab stayed in the Machine's window), so nothing the Machine started on that page keeps running. Chrome may let such a tab's first request out before the block lands: it is never attached, and nothing of it reaches the Machine. |
| `webNavigation` | Close a tab or popup window a page of the Machine's opens elsewhere, by where Chrome says it came from (`onCreatedNavigationTarget`, its source tab only). No other navigation is read. |
| `tabGroups` | Put the Machine's tabs in a group named "Your Machine is using Chrome", so the user always sees which tabs it is using. |
| `history` (optional) | Asked for only when the user turns on **Share browser history** in the settings, and given back when they turn it off or press **Withdraw**. Reads the pages the user visited (`chrome.history`) to send them to their own Machine, and sees when the user deletes history so the Machine deletes it too. Pages the Machine opened in its own tabs are never sent; while sharing is on, an address only the Machine visited is deleted from Chrome's history (`history.deleteUrl`), so the user's history isn't cluttered with them. |
| `storage` | Keep the user's consent, the pairing with their Machine, their settings (Browse with, Stop, paused, excluded sites, synced visits), the visits waiting to be sent, and the list of recently sent items the popup shows. |
| `alarms` | Read new history every 5 minutes, retry sending later when the Machine can't be reached, and reopen the connection to the Machine after Chrome stopped the service worker, without keeping the worker running. |
| Host `https://*.app.themachine.computer/*` | The addresses of hosted Machines: the extension pairs with the user's own Machine there, connects to it for browsing and sends history to it. |
| Optional host `https://*/*` | Asked for only when the user connects a Machine on their own server, for that one https host (`permissions.request` with that host, and its port in Chrome when it is 8443; Firefox takes no port in a match pattern). The extension talks only to the address it paired with. Never asked for any other site. |

No content scripts, no `webRequest`, no `cookies`, no `externally_connectable` (no web page can message the extension:
it pairs with a code the user types). `incognito` is `not_allowed`. Firefox has no `debugger`: there the extension
only sends history (`manifest.firefox.json`).

## Privacy practices (Chrome Web Store form)

- **Data collected:** every category the form lists, since browsing can carry any of them. Each one, except web
  history, only from the tabs the extension opens for the user's Machine, never from the user's other tabs. Those tabs
  are signed in as the user, so what the Machine reads there for a task (a page's text, a screenshot, its address and
  title, the page's own network requests) is whatever the user's accounts show on that page:
  - Personally identifiable information: names, addresses, emails, ids on those pages.
  - Health information: a patient portal or health app the task opens.
  - Financial and payment information: a bank, shop or invoice page the task opens.
  - Authentication information: a sign-in form the Machine fills in for the task. Chrome's cookie store stays out of
    reach. Only the DevTools commands, events and fields the Machine's browser tool uses pass, by one table
    (cdp-schema.js): cookies, headers other than a body's type and size, what a page posts, WebSocket and EventSource
    messages and the keys in an address field never do. A page's own content goes as it is, its title and messages
    too: a key that a page shows, or that a script the Machine runs there reads, included.
  - Personal communications: an inbox or chat the task opens.
  - Location: a page that shows where the user is, like a map or a delivery address.
  - Web history: only when the user turns on Share browser history: addresses, titles and times of visited pages;
    Google search terms. The filters that keep private pages out are best effort. Also the addresses of the Machine's
    own tabs.
  - User activity: the network requests of the Machine's own tabs (never the user's clicks or keystrokes in their own
    tabs).
  - Website content: the text, images and screenshots of the pages in the Machine's own tabs.
- **Certifications:**
  - I do not sell or transfer user data to third parties, outside of the approved use cases. (Yes)
  - I do not use or transfer user data for purposes that are unrelated to my item's single purpose. (Yes)
  - I do not use or transfer user data to determine creditworthiness or for lending purposes. (Yes)
- **Where it goes:** sent to the user's Machine (the server they pair the extension with), over HTTPS. Their Machine
  uses history with their chosen AI provider when they search, Ask or Talk. After they accept the updated privacy notice,
  it can also use matching history to prepare to-dos in the background, never for reviews or in drafts. They can turn off
  preparation with history under Browser history in Connections on their Machine. What the Machine reads in its own tabs
  goes to the AI provider for the task it is doing (also when history sharing is off). On hosted Machines it passes
  through our servers in the EU. Not sold, not
  used for ads, not shared with anyone else. In the listing's words: "History you share stays on your Machine; when your Machine browses for a task, what it reads on pages goes to the AI that runs that task." History is kept on their Machine, sealed, until they remove it (a page
  removed in the extension or deleted from the browser's history while sharing is on goes there too, and so does all
  history cleared; a time range cleared in Chrome reaches it only for pages with no visit left, so after one, and for
  history deleted while sharing is off, the user deletes it on the Machine's Browser history card, Delete shared history).
  Excluding a site sends a key for the site and removes earlier shared visits and searches from it and its subdomains.
  An older Machine needs an update for this. Disconnect or Withdraw still disconnects the browser and points the user
  to Delete shared history on their Machine if any excluded history may remain there.
  An individual page deletion goes to the Machine as one-way keys of the page's address, never the address, and only removes that
  page's visits; after an update from 0.1, whose pairings didn't record what each Machine had, it goes to any Machine
  paired again, also for a page that Machine never had.
- **Remote code:** Yes. Justification: the user's Machine sends Chrome DevTools Protocol commands through the
  `debugger` API, including `Runtime.evaluate` with JavaScript it runs in the pages of the tabs the extension opened
  for it (reading a page, filling a form), as browser automation does. Nothing runs in the extension's own context:
  its code is all in the package, with no eval, no remote script and no content scripts.
- **Limited Use:** the use of information received from Google APIs adheres to the Chrome Web Store User Data Policy,
  including the Limited Use requirements.

Firefox: `data_collection_permissions` in `manifest.firefox.json` declares `browsingActivity` and `searchTerms`.

## Prominent disclosure

`consent.html` opens on install and before anything starts. It says how the Machine browses here (its own tabs and
group, what it can't do, the debugging bar, Stop, Browse with), what history is read if the user turns it on, what is
left out and where it goes, links the privacy policy, and has **Agree and continue** and **No thanks**. Nothing
connects before Agree. The extension holds no history permission until the user turns on **Share browser history**
in the settings, which asks the browser for it; turning it off gives it back. Existing sharers see the new notice
once. Sharing continues if they skip it. A paired browser must accept the new notice (version 3) before the Machine
uses matching history to prepare to-dos. The previous agreement (version 2) still covers browsing in the Machine's
own tabs. **Withdraw** in the settings takes the agreement back and disconnects the browser.

## Test steps for reviewers

No account is needed to check that nothing happens without consent; a Machine is needed to see browsing and history.

1. Install the extension. The disclosure page opens. Press **No thanks**: nothing starts; the popup says to finish
   setting up.
2. Open the popup's link and press **Agree and continue**. No history permission is asked. The settings page asks for
   a Machine's address and a code, and shows where it will connect.
3. To pair, sign in to a Machine (a hosted one at `https://<name>.app.themachine.computer`; give reviewers a test
   Machine's sign-in in the review notes), open **Connections**, then **Other**, pick **Browser history**, and enter its address and code in the
   extension's settings.
4. On the Machine, start a task that opens a website (for example, ask it to look something up on a site you are
   signed in to). A window opens with a tab group named "Your Machine is using Chrome", Chrome shows its debugging
   bar, and the extension's badge says ON. Your other tabs are untouched.
5. Press **Stop** in the popup: its tabs close, the badge clears, and the task continues in the Machine's own
   browser. **Let it browse here** allows it again.
6. In the settings, turn on **Share browser history** and allow access. Visit a few pages and a Google search. Within
   5 minutes the popup lists them, and the Machine's Browser history card counts them. A bank or sign-in page and an
   Incognito window never appear.
7. In the popup, **Remove** one item, **Exclude site** for another, then turn on **Pause history** and visit a page: it
   never appears, also not after Pause is turned off. Turn off **Share browser history**: the permission is given back.
8. In the settings, **Disconnect** ends the pairing; **Withdraw** also takes back the consent.
