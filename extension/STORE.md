# The Machine: Browser history, store listing

What to paste into the Chrome Web Store, Edge Add-ons and Firefox Add-ons (AMO) when the extension is published. Nothing
here is submitted by the code: publishing is the owner's decision. Live in the Chrome Web Store (Chrome, Edge, Brave and
Arc install from there):
https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja. Not in Firefox
Add-ons yet.

## Build

```
cd extension && npm test && npm run package
```

`package.py` writes `dist/the-machine-browser-history-chrome-<version>.zip` (Chrome and Edge, `manifest.json`) and
`dist/the-machine-browser-history-firefox-<version>.zip` (`manifest.firefox.json` as its `manifest.json`). The code is
plain and unminified, with no build step, no remote code and no `eval`, so the zip is the source.

Each desktop release's GitHub release carries the Chrome and Edge zip, built from its signed tag, as
`the-machine-browser-extension-<version>.zip` (desktop/README.md, Releases), for those who build or check it
themselves. People install it from the store.

## Listing

- **Name:** The Machine: Browser history
- **Category:** Productivity
- **Short description (132 characters at most):** Sends your browsing history and Google searches to your own Machine, so it can use them as context when it helps you.
- **Description:**

  The Machine is your own AI assistant that runs on your own server. This extension gives it your browsing history as
  context, so it knows what you were looking at when it helps you search and when you talk to it.

  - Nothing is read until you agree on the extension's first page.
  - It sends the site and plain address, title and time of the pages you visit, and the words of your Google searches.
    It never reads what is on the pages.
  - It leaves out Incognito, sign-in, password, invite, reset, bank and payment pages, addresses with a user name or
    password, parts of an address that look like a key, code or random id (and the rest after them), titles with a
    one-time code, local addresses, and everything after a ? in an address (except Google's search words and a few
    ids like a YouTube video's). Billing, invoice and checkout pages send only the site.
  - These filters are best effort: they can miss something private. Exclude a site or remove a page at any time.
  - Pause it, remove a page or exclude a site from its button at any time. Visits from your other synced devices can be
    turned off.
  - Your history is sent to your Machine, over HTTPS. Your Machine uses it with the AI provider you chose only when you
    search, Ask or Talk. On hosted Machines it passes through our servers in the EU. It is never sold or used for ads.
  - Your Machine keeps it, sealed, until you remove it. A page you remove from the extension or delete from your
    browser's history goes from your Machine too.

  You need a Machine: https://themachine.computer

- **Privacy policy URL:** https://themachine.computer/privacy
- **Homepage URL:** https://themachine.computer
- **Support URL:** https://themachine.computer/help/browser

## Single purpose

Send the user's own browsing history and Google searches to the user's own The Machine server, as context for their
personal assistant.

## Permissions

| Permission | Why |
| --- | --- |
| `history` (optional) | Asked for only when the user presses **Agree** on the disclosure page, and given back on **Withdraw**. The extension's single purpose: read the pages the user visited (`chrome.history`) to send them to their own Machine, and see when the user deletes history so the Machine deletes it too. |
| `storage` | Keep the user's consent, the pairing with their Machine, their settings (paused, excluded sites, synced visits), the visits waiting to be sent, and the list of recently sent items the popup shows. |
| `alarms` | Read new history every 5 minutes and retry sending later when the Machine can't be reached, without keeping the service worker running. |
| Host `https://*.app.themachine.computer/*` | The addresses of hosted Machines: the extension sends history to the user's own Machine there and pairs with it. |
| Optional host `https://*/*` | Asked for only when the user connects a Machine on their own server, for that one https host (`permissions.request` with that host, and its port in Chrome when it is 8443; Firefox takes no port in a match pattern). The extension sends only to the address it paired with. Never asked for any other site. |

No content scripts, no `tabs`, no `webRequest`, no `cookies`, no `externally_connectable` (no web page can message the
extension: it pairs with a code the user types). `incognito` is `not_allowed`.

## Privacy practices (Chrome Web Store form)

- **Data collected:** Web history (addresses, titles and times of visited pages; Google search terms). The filters that keep private pages out are best effort. Nothing else: no
  personally identifiable information, health, financial, authentication, personal communications, location, user
  activity (clicks, keystrokes) or website content.
- **Certifications:**
  - I do not sell or transfer user data to third parties, outside of the approved use cases. (Yes)
  - I do not use or transfer user data for purposes that are unrelated to my item's single purpose. (Yes)
  - I do not use or transfer user data to determine creditworthiness or for lending purposes. (Yes)
- **Where it goes:** sent to the user's Machine (the server they pair the extension with), over HTTPS. Their Machine
  uses it with the AI provider they chose for it only when they search, Ask or Talk. On hosted Machines it passes
  through our servers in the EU. Not sold, not used for ads, not shared with anyone else. Kept on their Machine, sealed,
  until they remove it (a page removed in the extension or deleted from the browser's history goes there too).
- **Remote code:** No, I am not using remote code.
- **Limited Use:** the use of information received from Google APIs adheres to the Chrome Web Store User Data Policy,
  including the Limited Use requirements.

Firefox: `data_collection_permissions` in `manifest.firefox.json` declares `browsingActivity` and `searchTerms` as
required.

## Prominent disclosure

`consent.html` opens on install and before anything is read. It says what is read, what is left out and where it goes,
links the privacy policy, and has **Agree and continue** and **No thanks**. The extension holds no history permission
before Agree; Agree asks the browser for it. Nothing is read or sent before Agree.
**Withdraw** in the settings takes it back and disconnects.

## Test steps for reviewers

No account is needed to check that nothing happens without consent; a Machine is needed to see history arrive.

1. Install the extension. The disclosure page opens. Press **No thanks**: nothing is read; the popup says to finish
   setting up.
2. Open the popup's link, press **Agree and continue**, and allow access to history. The settings page asks for a
   Machine's address and a code, and shows where history will go.
3. To pair, sign in to a Machine (a hosted one at `https://<name>.app.themachine.computer`; give reviewers a test
   Machine's sign-in in the review notes), open **Connections**, then **Other**, pick **Browser history**, and enter its address and code in the
   extension's settings.
4. Visit a few pages and a Google search. Within 5 minutes the popup lists them, and the Machine's Browser history
   card counts them. A bank or sign-in page and an Incognito window never appear.
5. In the popup, **Remove** one item, **Exclude site** for another, then turn on **Pause** and visit a page: it never
   appears, also not after Pause is turned off.
6. In the settings, **Disconnect** ends the pairing; **Withdraw** also takes back the consent.
