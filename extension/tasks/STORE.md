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
code and no `eval`, so the zip is the source without its comments (`../plain.py`).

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

  - A task that is a to-do on your Machine shows its status on the row. Open the status to read a draft, result or
    question, approve a ready step, snooze or dismiss. Edit opens the to-do on your Machine.
  - Your own task that isn't a to-do yet gets Hand to The Machine. Your Machine takes it in and prepares it.
  - Nothing is sent or done by itself. Send enables after the exact draft in view is confirmed.
  - Only task IDs from Todoist, Microsoft To Do and Google Tasks go to your Machine, over HTTPS. The extension hides
    its own link and marker locally without sending your notes.
  - It keeps only which Machine it is connected to.

  You need a Machine with Todoist, Microsoft To Do or Google Tasks connected: https://themachine.computer

- **Privacy policy URL:** https://themachine.computer/privacy
- **Homepage URL:** https://themachine.computer
- **Support URL:** https://themachine.computer/help/tasks-extension
- **Screenshots:** Run `SHOTS=<output folder> node tests/test_tasks_extension.mjs` from the repository root for current
  light, dark, desktop and narrow screenshots with made-up tasks. Crop or scale copies for each store's upload.
- **Small promo tile (440x280):** none needed.

## Single purpose

Work on the user's own tasks with their own The Machine server, right inside Todoist, Microsoft To Do and Google Tasks
on the web: check and act on its own to-dos, or hand a task to it.

## Permissions

| Permission | Why |
| --- | --- |
| `storage` | Keep the one pairing with the user's Machine: its address and a key. Nothing else is stored. |
| Host `https://*.app.themachine.computer/*` | The addresses of hosted Machines: the extension asks the user's own Machine about task ids there, over the user's sign-in. |
| Optional host `https://*/*` | Asked for only when the user connects a Machine on their own server, for that one origin (`permissions.request` with that origin), and given back on Disconnect. Never asked for any other site. |
| Content scripts on `https://app.todoist.com/app/*`, `https://to-do.office.com/tasks/*`, `https://to-do.live.com/tasks/*`, `https://tasks.google.com/*` | Read task IDs, put status on each row, and recognize the extension's own lines in notes to hide them locally. |

No `tabs`, no `history`, no `cookies`, no `webRequest`, no `scripting`, no `externally_connectable` (no web page can
message the extension), no web-accessible resources. `incognito` is `not_allowed`.

## Privacy practices (Chrome Web Store form)

- **Data collected:** Website content: only the ids of tasks shown on Todoist, Microsoft To Do and Google Tasks pages
  (and the open task's ID in the address). The paired Machine returns the to-do content the user opens, including
  personal communications in drafts. The extension displays it locally and sends actions only to that Machine.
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
3. Open `https://app.todoist.com/app/today` signed in to the test Todoist account. Select **Draft ready** to read
   a draft. **Send** becomes available after the full draft has been shown. Use **Edit** to open the to-do in a new tab.
   **Hand to The Machine** on an unlinked task creates a to-do and replaces the button with its status.
4. Any other site gets nothing. On the settings page, **Disconnect** ends the pairing and the buttons go.
