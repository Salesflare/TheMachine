# The Machine: Tasks, store listing

What to paste into the Chrome Web Store and Edge Add-ons when the extension is published. Nothing here is submitted by
the code: publishing is the owner's decision. It is a separate item from The Machine: Browser history
(`extension/STORE.md`), with its own single purpose.

## Build

```
cd extension/tasks && node --test tests/ && python3 package.py
```

`package.py` writes `dist/the-machine-tasks-chrome-<version>.zip` (Chrome and Edge) from this folder's files and the
shared `../address.js`, `../page.css` and `../icons/`. The code is plain and unminified, with no build step, no remote
code and no `eval`, so the zip is the source.

Each desktop release's GitHub release carries it, built from its signed tag, as
`the-machine-tasks-extension-<version>.zip` (desktop/README.md, Releases), for those who build or check it themselves.
People install it from the Chrome Web Store (Chrome, Edge, Brave and Arc):
https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd.

## Listing

- **Name:** The Machine: Tasks
- **Category:** Productivity
- **Short description (132 characters at most):** Work on your tasks with The Machine, right inside Todoist, Microsoft To Do and Google Tasks on the web.
- **Description:**

  The Machine is your own AI assistant that runs on your own server. It turns your tasks into to-dos it prepares for
  you: a draft, what it found and a Do it button. This extension brings that into your task app.

  - A task that is a to-do on your Machine gets a small The Machine button. It opens that to-do, with its draft and
    Do it.
  - Your own task that isn't a to-do yet gets Hand to The Machine. Your Machine takes it in and prepares it.
  - Nothing is sent or done by itself. You approve each step in your Machine.
  - It reads only task ids on Todoist, Microsoft To Do and Google Tasks pages, never a task's title, notes or anything
    else, and sends them only to your Machine, over HTTPS.
  - It keeps only which Machine it is connected to.

  You need a Machine with Todoist, Microsoft To Do or Google Tasks connected: https://themachine.computer

- **Privacy policy URL:** https://themachine.computer/privacy
- **Homepage URL:** https://themachine.computer
- **Support URL:** https://themachine.computer/help/tasks-extension
- **Screenshots (1280x800):** `store/1-todoist.png`, `store/2-google-tasks.png`, `store/3-microsoft-to-do.png`, made
  with made-up tasks by `SHOTS=extension/tasks/store node tests/test_tasks_extension.mjs`.
- **Small promo tile (440x280):** none needed.

## Single purpose

Work on the user's own tasks with their own The Machine server, right inside Todoist, Microsoft To Do and Google Tasks
on the web: open a task's to-do on their Machine, or hand a task to it.

## Permissions

| Permission | Why |
| --- | --- |
| `storage` | Keep the one pairing with the user's Machine: its address and a key. Nothing else is stored. |
| Host `https://*.app.themachine.computer/*` | The addresses of hosted Machines: the extension asks the user's own Machine about task ids there, over the user's sign-in. |
| Optional host `https://*/*` | Asked for only when the user connects a Machine on their own server, for that one origin (`permissions.request` with that origin), and given back on Disconnect. Never asked for any other site. |
| Content scripts on `https://app.todoist.com/app/*`, `https://to-do.office.com/tasks/*`, `https://to-do.live.com/tasks/*`, `https://tasks.google.com/*` | Read the ids of the tasks on the page and show the extension's button next to them. Nothing else on those pages is read. |

No `tabs`, no `history`, no `cookies`, no `webRequest`, no `scripting`, no `externally_connectable` (no web page can
message the extension), no web-accessible resources. `incognito` is `not_allowed`.

## Privacy practices (Chrome Web Store form)

- **Data collected:** Website content: only the ids of tasks shown on Todoist, Microsoft To Do and Google Tasks pages
  (and the open task's id in the address). No titles, notes or other text. Nothing else: no personally identifiable
  information, health, financial, authentication, personal communications, location, web history or user activity.
- **Certifications:**
  - I do not sell or transfer user data to third parties, outside of the approved use cases. (Yes)
  - I do not use or transfer user data for purposes that are unrelated to my item's single purpose. (Yes)
  - I do not use or transfer user data to determine creditworthiness or for lending purposes. (Yes)
- **Where it goes:** sent only to the user's Machine (the server they connect the extension to), over HTTPS, to find
  which tasks are to-dos there. On hosted Machines it passes through our servers in the EU. Not sold, not used for
  ads, not shared with anyone else. The extension keeps nothing but the pairing.
- **Remote code:** No, I am not using remote code.

## Test steps for reviewers

A Machine is needed to see the buttons. Give reviewers a test Machine's sign-in in the review notes, with a test
Todoist account connected to it.

1. Install the extension. Its settings page opens and asks for a Machine's address.
2. Sign in to the test Machine at `https://<name>.app.themachine.computer` in the same browser, enter that address in
   the extension and press **Connect**. It says Connected.
3. Open `https://app.todoist.com/app/today` signed in to the test Todoist account. A task that is a to-do on the Machine
   shows **The Machine**: clicking it opens the to-do in a new tab. One of the account's own tasks shows **Hand to The
   Machine**: clicking it makes a to-do on the Machine, and the button becomes **The Machine**. Nothing is sent or done
   by itself.
4. Any other site gets nothing. On the settings page, **Disconnect** ends the pairing and the buttons go.
