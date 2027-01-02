# The Machine for iOS and Android

A thin native app around the owner's own Machine. The dashboard is always loaded from the Machine itself, so a new
dashboard release reaches the app at once, with no store update. The app itself only holds:

- **The start page** (`www/`): Sign in, the offline page, and a small "Self-hosted?" link for a Machine of one's own.
- **Sign-in through the system** (`MachineShellPlugin`): the account's sign-in opens in the system's sign-in sheet
  (`ASWebAuthenticationSession` on iOS, a Custom Tab on Android), so passkeys, Face ID and saved Google or Microsoft
  sign-ins work. It comes back on `computer.themachine.app://signed-in` and the app opens the Machine.
- **Connections' sign-ins** ("Sign in with Shortcut", Notion, Slack, Zoom and the rest): the hosted dashboard's hop to
  the account (`/hop?t=...&app=1`, which the account gives the app's WebView only) and a self-hosted Machine's start link
  (`/connect/start/<id>`, the app adds `app=1`) open in the same sheet (`connectionStart` in `www/machine-url.js`, and
  natively). The account's end comes back on `computer.themachine.app://connected?h=<part>`, and the app opens the saved
  Machine's dashboard at `#<part>` (`connectedPart`: + Add's form or "connected", nothing else; no sign-in token). A
  sign-in started in a browser keeps coming back to the browser. Connections then follows the new connection by itself
  (`connectionsSettle` in `dashboard/connections-shared.js`), as it does whenever the page is in front again.
- **Push**: native notifications through APNs and FCM. They are content-free wakeups ("New to-do"); on Android the
  app asks the Machine for the to-do's short line and shows that, and the rest is fetched when the owner opens it.
- **Share to The Machine**: text, links and up to 5 files from any app's share sheet open the dashboard's New to-do,
  filled in, for the owner to check and add. On Android, Open with The Machine on a PDF, an image or a text file does
  the same (a `VIEW` of a `content://` file). A name without its extension gets the one of its type (`ShareName`), since
  the Machine takes files by extension. The file goes from the phone to the owner's Machine only, when New to-do
  uploads it. The app keeps a share until the signed-in dashboard is there to take it (the same probe on both,
  `TAKES_SHARE` and `takesShare`): not for a page that says the Machine is starting, nor before a needed sign-in.
  On iOS each share waits in the app group on its own until then
  (`ios/App/Shared/ShareBox.swift`): several shares in a row open together in one New to-do, in order, as far as it takes
  them (5 files, 10 MB, 2,000 characters), and the rest the next time the app comes to the front.
- **The phone's own questions**: the microphone (Talk, dictation) and notifications are asked by the phone itself when
  the owner taps the mic or Turn on. Only once the phone won't ask again does the dashboard show one line with
  Open settings, the app's page in the phone's settings (`machinePhone` in `www/inject.js`).
  The microphone goes only to the main frame of exactly the saved Machine's own origin, hosted, on a tailnet or on its
  own domain, and the app decides that itself (`MediaGate` on iOS; `MicGate` on Android, where the page says first
  through `MachinePhone`), not Capacitor's `allowNavigation`.
  While notifications are off, the home screen has one line with Turn on and an X (7 days). The phone's question never
  comes by itself (neither the start page nor the dashboard asks on a first load): once setup is done and a to-do is
  there, the dashboard's own short dialog says what notifications are for, with Turn on (then the phone asks) and Not
  now; after Not now it comes back 1, 3, 7 and 7 days later, 5 times at most (`pushAskMaybe` in
  `dashboard/settings-device.js`). Any answer but yes counts as a No for good: Open settings from then on.
  On Android, the dashboard's offline bar can open the Tailscale app itself (Open Tailscale, `machinePhone.tailscale`).
- **Notifications** (Android): the phone's notifications to the owner's Machine, once they allow it. See below.
- **The Machine's browser**: the dashboard's Browser pane, closed with its X or Back. Opened on its own (an older
  dashboard, a link straight to it) it gets a floating X back to the dashboard (`www/inject.js`).

- **Never a blank window** (iOS, and the same app on a Mac): after sleep the page's process can be gone or hung, which
  left a white window until the app was closed. On every return (in front again, unlocked, the network back, a wake)
  the app asks the page what it shows and opens it again when no answer comes in time or it shows nothing (`checkPage`,
  also a few seconds after every load); a second empty page in a row, or a load stuck for 30 s, gets the app's offline
  page instead. On a Mac, after a sleep of 5 minutes or more the page is opened again unless something is typed or open
  in it (the dashboard's `pageInUse`). The end of the page's process is heard before Capacitor's own reload
  (`PageWatch`). A page can also be alive and full of words while the window doesn't paint it, which no script can tell:
  on a Mac the app looks at its own window (`paints`, an on-screen copy of the page without its scrollbar). One flat
  color twice in a row, in a theme of any color: the page is put in the window anew, and when that doesn't help the app
  starts a new WebView (`freshView`), also when something was typed (chat drafts and waiting decisions are kept on the
  device and come back; other half-filled fields don't). It only acts where a look has seen a page before, and never on
  a page that paints. The sleep itself is counted by the clocks (`asleep`), so many short sleeps add up. Cmd+R loads
  the page again by hand. The offline page tries again by itself once online, in front again, or every 30 s, and the
  dashboard says "The page didn't load" with Try again when its script doesn't come.
- **Back** (Android): closes the dashboard's open dialog or sheet first (`machineBack`, `dashboard/shell-back.js`),
  then goes back in the Machine's pages; from the first page it leaves the app.
- **Camera attachments**: the camera button in a reply uses the file input's `capture` attribute. So does **Camera** under the + of
  Chat, a to-do's chat and New to-do (`dashboard/shell-attach.js`), for as long as the app gives the page no live view
  (`machinePhone.camera`: `MicGate` and iOS's `MediaGate` let the microphone through only).
  On Android, `MachineChrome` launches the phone's camera app directly and gives it one file in the app's private
  cache through the existing FileProvider. The app doesn't need camera or storage permission. Files uses
  the regular file picker. On iOS, WKWebView handles capture itself.
- **Links that open the app**: a hosted Machine's dashboard address, `https://<name>.app.themachine.computer/` (a
  to-do's "Open in The Machine" link in Todoist, TickTick, Microsoft To Do and Google Tasks copies (or "Chat" where offered), with `#card=<id>` or
  `#chat=<id>`), opens in the app: Android App Links (`autoVerify`, an intent filter for `*.app.themachine.computer`
  with path `/` only) and iOS universal links (`applinks:*.app.themachine.computer` in `App.entitlements`), verified
  with the files the cloud serves (the cloud repo's `cloud/app_links.py`, which names the app's team, id and signing
  certificates; a new signing key goes there first). The saved Machine's own link opens at its to-do (`AppLink.place`,
  `linkPlace` on iOS; at once, or once its page is in), its bare front page just opens the app; another Machine's,
  another page or `#part` of it, or no Machine saved yet opens in the browser at that same address (Android a plain
  https view pinned to the default browser, `AppLink.browser`; iOS Safari's view), never back into the app. Self-hosted Machines
  keep the browser: an app can only claim the names it is built with, and each has to serve those files itself.

Native code is kept small and stable on purpose: new features belong in the dashboard.

## How the app finds the Machine

| Owner | How |
|---|---|
| Hosted Machine | Sign in with the account (Google, Microsoft or passkey at themachine.computer). The account knows the Machine. The app says which hosted Machine it was on (`was`), so in a browser signed in to another account the account asks first instead of the app going along silently. |
| Self-hosted, on The Machine Network | The same sign-in: the Machine reports its Tailscale dashboard address to its owner's account only, and it is removed when they leave the Network. |
| Self-hosted, no account | "Self-hosted?" on the start page: scan the code in the dashboard's Settings, Apps, under "Not on the Network?", or type its address: the `.ts.net` one, or the dashboard's own https domain (https on 443 or 8443, the default port; no other port; never an IP address; under themachine.computer only a name one label deep, like `my.themachine.computer`, and not one the cloud serves itself (`www`, `app`, `mcp`, `api`, `network`, `network2`, `relay`, `mail`): deeper names, like `<name>.mcp.themachine.computer`, end TLS on another tenant's Machine, so an address saved there before no longer opens, and on iOS the notification extension, Siri and the notification buttons, which share the same check, send it no request and none of the kept sign-in). Before it is saved the app asks it for its manifest, so a typo or another site gets "That's not a Machine". Tailscale has to be on the phone when the address is on the tailnet. |

The app sign-in is bound to the app that started it: the app sends a challenge (SHA-256 of a random verifier) to
`app.themachine.computer/open?to=app&c=...`, and only that app can redeem the handoff it gets back (`&v=<verifier>`).
The cloud side is in the cloud repo's `docs/mobile-app.md`.

The WebView only opens the saved Machine (and, for a hosted Machine, other `*.app.themachine.computer` names after a
rename). Every other link opens in the system browser, except a connection's sign-in (the sheet, above) and, on
Android, a Gmail link, which opens in the Gmail app when it is installed. Only the app's own start page can change the saved Machine.

## ChatGPT's sign-in

On a self-hosted Machine the owner can sign in with ChatGPT in Settings, Model (docs/credential-broker.md, "Our own sign-in"). OpenAI's page
comes back only to `127.0.0.1`, which is the phone. So when that page's address leaves for the browser, the app listens on the port in it
(`SignInAnswer`), for one answer with the state of that address, 10 minutes at most, and gives it to the dashboard as `machinesignin`. On iOS it
opens in the sign-in sheet; on Android in the browser, with a `shortService` (`SignInForeground`, 3 minutes) and a job (`SignInAwake`, the rest of the 10) so Android doesn't freeze the app meanwhile. The app
keeps and logs nothing: the code is worth nothing without the verifier, which never leaves the Machine.

Google's page in a setup with the owner's own Google app (Gmail, Google Calendar, Search Console) comes back to `127.0.0.1` too, and is caught the
same way: only `accounts.google.com`, at `/oauth2/callback` on the port in its address, given to the dashboard as `machinegoogle`. The page knows by
`machinePhone.googleSignIn` (`machineDesktop.googleSignIn` in the desktop app) that it needs no paste step.

A browser can't hear either page, so there the dashboard offers the step in the app: `computer.themachine.app://connected?h=connect=<source>`
(`chatgpt` for ChatGPT's) opens the saved Machine's dashboard at that step, and starts nothing. A link that starts the app waits until the
start page has opened the Machine.

The event's `detail` is what came back; `''` when the page was closed (iOS); `null` when the app doesn't listen: its time ran out, or the port is
taken. The dashboard then offers to open Google again or paste the address. Cancel there goes to `computer.themachine.app://sign-in-stopped`,
which ends the listener. The answer only goes to the Machine the sign-in was started on.

## Push

1. The app gets a push token (APNs or FCM) and hands it to the Machine (`www/inject.js`, action `app_push_register`).
2. The Machine registers it with the account's push relay (cloud repo, `/api/fleet/app-push`). A self-hosted Machine
   only gets push when it is on The Machine Network; otherwise the app works without notifications and says so once.
3. When something needs the owner, the Machine asks the relay to wake the phone. The push carries a fixed text and a
   to-do id, never the content.
4. The app registers with `fetch`, and asks the saved Machine about the to-do (`GET api/notice?tag=`): its title
   (what it is about, at most 60 characters: "Pick a time with Sam"; a state other than ready in front, "Preparing:
   ..."), next step (at most 120: the draft's recipient and first words, "Send to Sam: Tuesday works", or the question
   for the owner), buttons and their words, or `gone` for a to-do that no longer waits. No answer: the fixed text. The Machine's Text in notifications off gives the fixed
   text too. The lock screen with previews hidden shows the fixed text only.
5. Buttons: the notice lists them per kind (`QUICK` in `machine/delivery/push.py`; the app asks with `v=2` and the
   wakeup's kind, an older app gets Do it, Snooze and Mark done). Do it (a to-do not started yet), Snooze (2 hours,
   or until tomorrow on a reminder) and Mark done are each the dashboard's own `decide` (`GET api/session` for the CSRF token,
   then `POST api/action` with the Machine's Origin and the sign-in), after unlocking, without opening the app; then
   the to-do's line says what happened ("Snoozed it"). Open, Open draft, Answer and Sign in open the app at the
   to-do. Nothing is sent from a notification: a draft or final step opens the app.
6. One notification per to-do (its id). When a to-do no longer waits (done, snoozed, not needed, here or anywhere),
   the Machine sends one `clear` wakeup without text (`app_clear_step`) and the app takes it away.
7. Android (`MachinePushService`, which replaces Capacitor's FCM service and still runs it): a data-only push (kind,
   ready or needs-you, the to-do id, the fixed text and a "{} to-dos need you" line), the notice with the WebView's
   cookies (over Tailscale for a Machine of their own), buttons in `NotificationActions` (Android 12+: unlock first; the opening ones open the app).
   No answer: the fixed text with "Tap to open.", or the count of that kind since the app was last opened, at once;
   the app asks once more 2 seconds later, and an answer then takes its place without a second buzz. Still none:
   `NoticeRetry` (JobScheduler, any network) asks again once the phone is online, backing off, for up to 12 hours,
   while the fixed one still shows (not tapped, swiped away or cleared, the app not opened since). A press on a button
   is kept first and sent again until the Machine has it (`NoticePress`, JobScheduler too, also when the app opens or a push
   comes), by the iPhone's rules (8, below). Several of the
   app's notifications are grouped by Android itself (its summary is only the header). Words: `PushText` (tests:
   `PushTextTest`).
8. iOS: the relay's alert has `mutable-content`, and the Notification Service extension (`NotificationService/`,
   bundle `computer.themachine.app.notifications`) asks for the notice with the sign-in the app keeps in the app
   group's keychain (`Shared/MachineNotice.swift`, this device only). Buttons are a notification category per set of buttons (up to 16 kept), the
   running ones with `authenticationRequired`, the opening ones `foreground`, handled in `MachineActions` (`AppDelegate.swift`) in front of Capacitor's delegate.
   A press is kept on the phone first (`Shared/PressBox.swift`, tests: `tests/PressBoxTest.swift`) and sent with one
   decision id, which the Machine counts once: for about 20 seconds at once, then whenever the app wakes (opened, its page
   in, a `clear` push, a background refresh iOS grants). Meanwhile its notification says the Machine didn't answer yet. "Couldn't
   reach your Machine" comes only when it is given up: after 12 hours, a 2 hour snooze after those 2 hours, "until tomorrow" at
   midnight. No background URLSession: that one follows redirects, and would take the sign-in along.
   `clear` is a background push, which iOS may hold back: opening the app also takes away notifications for
   to-dos that no longer wait.

Tokens are per owner and revocable: signing out of the app, removing the phone in Settings, or leaving the Network
removes them.

## Siri (iOS)

`ios/App/App/MachineSiri.swift`: App Shortcuts (App Intents, iOS 16+), no setup, each phrase with the app's name, at
most 10. Every intent has `.requiresAuthentication` and asks the owner's Machine with the sign-in the notification
buttons use (`MachineNotice.act`: `GET api/session` for the CSRF token, then `POST api/action`). The Machine side is
`machine/app/siri.py` (`siri_*` actions, owner only): Add a to-do is New to-do, reads are the connected AIs' tools,
Snooze and Mark done are `decide` with a `siri-` decision id. Send (any draft Talk sends: email, chats,
docs): `siri_draft` pins the to-do's only draft on the Machine and hands out a one-time `confirm` id, with recipients,
Cc, Bcc, subject, full text and attachment names; the app shows and speaks them, `requestConfirmation(...,
confirmationActionName: .send)`, then `siri_send` with that id approves exactly that draft, once, with source
`voice` and Talk's Undo hold (a replay is a duplicate). A changed draft or an old id (180 s) is refused and Siri asks
again; Can do things off ends with its reason. A Machine without the actions answers "Your Machine needs an
update for this." Spoken words come from the Machine (i18n); phrases and fallback lines are English.

## Gemini (Android)

`android/app/src/main/java/computer/themachine/app/MachineFunctions.kt`: AppFunctions (Jetpack
`androidx.appfunctions` 1.0.0, Android 16+), the counterpart of the Siri shortcuts: `addTodo`, `findTodos`,
`whatsOpenWith`, `listPromises`, `snoozeTodo`, `markTodoDone`, `getDraftToSend` and `sendDraft`. KSP generates
`MachineFunctionsService` (in the manifest, bound only by the system with `BIND_APP_FUNCTION_SERVICE`, enabled only
from Android 16 by `res/values-v36/assistant_functions.xml`) and its schema; `res/xml/app_metadata.xml` tells the
model how to use them, and its description (`assistant_functions_description`, in every language) is what people see;
Play refuses a bundle without one, and without the instructions repeated as `appfn:description`. The logic is `GeminiCalls.kt` (tests: `GeminiCallsTest.kt`), the requests `GeminiLink.kt`:
the saved Machine and the WebView's sign-in, as the notification buttons use them, never handed to the assistant.
Nothing runs while the phone is locked or the app is signed out, and the Machine takes the `siri_*` actions
(`machine/app/siri.py`) only from its owner. Everything from other people (titles, names, promises, the draft) is
wrapped in `<untrusted source="messages">` with the Machine's own escaping before the model reads it.

The library doesn't tell the app which app called (only the system's assistant, Gemini on most phones, or `adb`
can), so the records claim no more than that: `via: android`, `android-` ids, and **Approved with the Android
assistant**. No showing is kept: a model got the draft, which proves no reader.

Sending is two calls, never one: `getDraftToSend` hands out the to-do's only draft in full with a one-time
`android-` confirmation id; `sendDraft` takes it only after the owner confirmed that exact draft with the
assistant. The app refuses an id it never handed out, one for another to-do, a second use, and one used within 4
seconds of the handout (monotonic clock; a draft fetched and sent in one step: the id is spent, so the draft must be
shown again). The Machine then checks it as for Siri (same draft, under 180 s, once) and holds the send 10 s. Meanwhile
the phone shows the owner who it goes to, the subject and the first lines, with **Undo** (`GeminiNotice.kt`, the
chat's own `talk_undo`). With the app's notifications off, `sendDraft` refuses. Older Machines hand out `siri-`
ids; the app then says the Machine needs an update and passes nothing of the draft on.

Building needs AGP 9.1+ and compileSdk 37 (the library's minimum); `targetSdk` stays 36. Gemini itself only calls
an app's functions once Google lists it in Connected Apps (Play Console, a preview for now). Until then, test on an
Android 16 phone with `adb`:

```
adb shell cmd app_function list-app-functions --package computer.themachine.app
adb shell "cmd app_function execute-app-function --package computer.themachine.app \
  --function 'computer.themachine.app.MachineFunctions#findTodos' --parameters '{\"withDraftOnly\": true}'"
```

or with Google's AppFunctions testing agent (github.com/android/appfunctions, `agent/`), which needs a privileged
install. Gemini's own developer mode (on the web) only reaches MCP servers over HTTPS, not an app's functions.

## Notifications (Android)

The Machine reads the phone's notifications, as the OpenClaw app did (phones paired that way keep working). On the
Machine: `machine/sources/phone_app.py` and `docs/help/android.md`.

1. In Connections, Android, the owner taps **Allow notification access** (`machinePhone.notificationAccess`,
   `www/inject.js`). The app's own screen comes first (an `AlertDialog`, `notes_*` strings in every language the app
   has): what goes where. It shows once per Machine, also when access was already allowed in Android's settings; then
   Android's notification access page for the app, then only the battery step. Calls are never asked here: they are
   their own connection (Calls, below).
2. Back in the app with access on, the page asks the Machine for this phone's token with its own sign-in (action
   `phone_notifications_register`) and hands it to the app, only for the Machine the owner said yes to. `PhoneLink`
   keeps it in a file that is never backed up or moved to a new phone (`noBackupFilesDir`), with that Machine. The
   Machine keeps only its hash; **Remove** on the Android card ends it. Another Machine or signing out ends it on the
   phone, and the yes with it.
3. `NotificationReader` (a `NotificationListenerService`) hands each notification, and each one taken away, to
   `PhoneQueue`'s own thread, which appends it to a file that is never backed up (at most 2,000). Never the app's own,
   ongoing ones (music, navigation, downloads), group summaries or the system's (`PhoneNotes.skip`). The text is the
   long text, else an inbox style's lines, else the short text, plus the account line an app shows (`subtext`) and
   Android's category (`category`, null when unset: the Machine leaves out only the kinds a connection there reads
   itself). When Android lets go of the listener, the app asks for it back (`requestRebind`), also each time it starts.
4. `PhoneUpload`, a job that needs a network (so Doze only delays it), sends them in batches of at most 100 over
   https to `api/phone/notifications` with the dashboard's sign-in and the token (`X-Phone-Token`), and once an hour (and each time the
   dashboard loads in the app, so a phone back in reach stops reading not connected at once) an empty batch to say
   the phone is still there, with `"access": "off"` when notification access went off after the
   yes (Needs you asks), plus `"notes": "declined"` with no yes to them (a phone that only sends its calls, on its
   calls' batches too: off on the card, never asked, still heard from; a Machine from before reads plain off). Every batch
   also says `"call_log": "on"` or `"off"`, whether the phone sends its calls now (`PhoneCalls.said`): the Machine's
   Android calls tile goes by it, unless the phone went quiet past its usual rhythm (the same test as Needs you's
   Phone disconnected, `connectors.phone_out_of_rhythm`). Saying yes with access already allowed sends at once. One
   run at a time (`PhoneNotes.Single`), and sent lines leave the queue by content, never by count. Offline or signed
   out: kept and tried again with backoff. Too many or the Machine busy: after its Retry-After. A batch the Machine
   can't read is halved until the one notification is found; only that one goes. Removed, or Android disconnected on
   the Machine (its own `unknown_phone` or `turned_off`, not any 401 or 410): the token and the queue go, and only
   another tap asks again, unless the phone was set up again while that upload was on its way (a newer token stays).
   Each tap on the page (Allow notification access, or Try again while it waits for the phone) gets a new token in
   place of the old one, so setting up again after **Remove** never needs a reinstall, and a new token's first
   upload goes at once. On a hosted Machine the uploads go only to its slug host (`<slug>.app.themachine.computer`),
   never its name: a name can pass to another account, a slug never does. The slug is bound when the phone is paired:
   the dashboard asks the cloud (`GET /_machine/upload-host`) before and after it registers the phone and hands the
   token to the app with the slug only when both answers agree; the token is valid only on the Machine that made it,
   so nothing is sent anywhere to prove it. A token the app doesn't keep is removed on the Machine again; the phone's
   earlier token stays good until the app kept the new one, then ends as replaced (its unread rows stay). Each new
   token is a new pairing (`Pairing`: token, address, a random id and the slug, read together once per run), and each
   queued notification carries the id of the pairing it was accepted for, checked again when it is written. A new
   token for the same Machine keeps the owner's yes, where calls stand and the queue of its earlier pairings. Another
   Machine (another slug or address than the one bound) needs the yes said on the app's own screen just now: where
   calls stand starts afresh, and the earlier queue never goes to it. A hosted phone paired by an earlier version (no
   slug) keeps uploading to its name and says "Pair this phone again" once (`SyncNotice`); paired again (the same
   account), its backlog goes on to the new pairing. A sign-in or page at another hosted name isn't taken as a rename:
   uploads pause and the app says "Pair this phone again"; the same slug then picks up the queue. Each request checks the pairing, the sign-in and the address are still the ones its run
   started with, else the run ends; while a sign-in is under way nothing is sent. Sign out in the app is one path: the
   app ends the pairing first (or, if it doesn't answer in 5 s, the page removes the phone on the Machine), then the
   dashboard wipes its cache and signs out. Android follows the account sign-out in its WebView, then returns to the
   app's own sign-in screen. Sign out in a computer's browser leaves phones alone. A Machine of the owner's own
   uploads to its address.

Each notification's app, account line, title and text reach the Machine as they are. There, one-time codes are
replaced before anything is kept, and the text is sealed like every message. Nothing a notification says is logged on
the phone or the Machine.

## Calls (Android)

The phone's calls (incoming, outgoing, missed, declined), so the Machine shows them with people. On the Machine:
`machine/sources/phone_calls.py`. The one build asks for `READ_CALL_LOG` in its manifest, and reads nothing until the
owner says yes on the app's own screen and then to Android's question.

1. Their own connection: in Connections, Android calls, the owner taps **Allow call log access**
   (`machinePhone.callAccess`, `www/inject.js`; the dashboard's `connections-phone-app.js`). The app's own screen
   (`calls_*` strings) says what goes where: each call's number and country, whether the caller hid it, the contact
   name the phone shows, time, length, direction (declined too) and the calling app when it isn't the phone's own, to
   the owner's Machine (on a hosted Machine kept on The Machine's servers), the last 30 days first, then in the
   background. **Agree** is once per Machine; then Android's own call log question. Allowed without a token yet (calls
   before notifications), the page gets one as for notifications: the token is the phone's, kept for either yes
   (`PhoneUpload.linked`), while notifications go only with their own (`PhoneUpload.notesOn`). That register says
   `notes: false`, so the Machine shows the phone's notifications as off on its card and tile, never asked about in
   Needs you, until the phone says otherwise. Registers that arrive together (the load's own and the page's) share one. Each page is Connected by the phone's own state (`machinePhone.callState`, `noteState`), asked again
   when the app comes back to the front. Android refusing for good answers `blocked`, and the page opens the app's
   settings page.
2. `PhoneUpload`'s job (never Android's main thread) first reads the calls after the last one the Machine took
   (`CallLogReader`, `PhoneLink` `calls_after`, a file never backed up), oldest first, and sends them in their own
   batches of at most 100 (`{"notifications":[],"calls":[...]}`) over the same token path. Where reading stands moves
   on only once the Machine took them (`PhoneCalls.moves`); a call it can't read is found by halving and passed. A
   read never goes back more than 30 days (`PhoneCalls.from`), whenever the yes was. Voicemail, blocked calls
   and ones answered on another device never go (`PhoneCalls.direction`).
3. A JobScheduler job on the call log's content runs the upload once a call ends; the hourly run reads them too.
   Neither job outlives a restart of the phone, and a calls-only phone has no notification listener to set them
   again, so `CallLogReader.revive` does: when the phone starts (`PhoneBoot`, `RECEIVE_BOOT_COMPLETED`), when the
   app opens and in the calls page's check. At start, any phone with a token also gets its hourly upload again.
   Another Machine, signing out, the phone removed or Android turned off on the Machine (`PhoneUpload.forget`), or
   Android's permission gone, ends the yes and where reading stood (`CallLogReader.unlink`): the screen asks again.
   With the permission gone, the token stays for that Machine (`calls_off`) and an upload goes soon, so a phone that
   sends only its calls still says `"call_log": "off"`.

On the Machine, a number only calls show never goes to Network discovery (Graph `call_only`), and a national number
that doesn't fit its country's length gets no E.164 (`phone_calls.NATIONAL`).

The Machine keeps each call once (its id is the phone, the call id and its time), number and name sealed.

**Play.** `READ_CALL_LOG` is restricted: the release needs Google's approval of its Permissions Declaration Form, under
"Enterprise archive, business & enterprise CRM, and/or enterprise device management" (CRM: READ_CALL_LOG only),
backed by https://themachine.computer/crm. Data safety adds "Calls and messages: Call logs" (collected, optional, App
functionality). READ_SMS has no CRM exception, and texts already come in through their notifications.

## The assistant gesture (Android)

`AssistActivity` answers Android's `ACTION_ASSIST`, which puts the app in the phone's list of digital assistant apps
(role `android.app.role.ASSISTANT`); the icon's **Talk** shortcut opens it too. It shows nothing: a locked phone is
unlocked first, then `MainActivity` opens and the page's `machineAssist` (`dashboard/assist.js`) starts Talk, or New
to-do with the microphone where Talk isn't ready. Back from there leaves the app (`machineAssistBack`). There is no voice
interaction service, so no screen contents are asked for, and what Android sends along is not read.
With the role Android also gives the call log's permission (and takes it back with the role). That sends nothing: calls
go only with the owner's own yes (`CallLogReader.on`).

Android never lets an app ask for this role: `machinePhone.assistant(true)` opens Android's own page, and Settings' row
(flag `android_assistant`) says whether it is ours. The activity is always on, whatever the flag says: Android takes the
role from an app whose activity is switched off, so the owner would silently lose their choice.

## The robot widget (Android)

The Machine on the home screen (`RobotWidget`), an icon of 1x1 when placed, and any size larger: in the pose of that moment, with the
number of open to-dos on his shoulder, never a title or a name. He opens Chat, the number To-dos; at 1x1 all of it opens To-dos.
When it is wide, a few words stand beside him ("Working on 1", "No connection").

- **The number** is the watch's (`WearSync`, `wear_todos`): after a push, a notification's button, the app opened or left
  (within seconds), and every 15 minutes in the same WorkManager refresh, which runs without a watch too while a widget is
  placed, but not in battery saver. After two hours without an answer an alarm that never wakes the phone asks once more,
  and without one he sleeps, with no number.
- **The pose** is the one of `brand/robot-poses.json` at that moment (`RobotWidgetLogic`, checked by `RobotWidgetLogicTest`).
  On the person's birthday the Machine says only `hat: true`, and he has his party hat on all day.
- **The pictures** are `app/src/main/res/drawable-nodpi/robot_<pose>_*.webp`, all from one 3D robot, as stickers:
  `scripts/sticker.py` puts the even white outline and the soft shadow around any cut-out picture. `RobotWidgetPoses` has
  the table. What floats free of him (steam, notes, the lines of a cheer) is a picture of its own too, `_loose`.
- He blinks and makes his pose's own movement, a few seconds in every thirty (`drawable/robot_moves_*`). The home screen
  plays that from his layout: an endless `ProgressBar` with a list of pictures, which Android stops while the home screen
  isn't in sight. Nothing of the app runs for it. The number is a picture of its own in front of him.
- **From one pose to the next** (`layout/robot_widget_change`, 1.2 seconds): first his number and what floats around him go,
  then he moves back to how he stands and into the new pose, a picture at a time, and once he stands there, what floats
  there and his number come. Each picture is an `ImageView` with its own start and end in `anim/robot_change_*`, so they
  all run on the clock of the home screen and only one of them shows at any moment.
- With animations switched off or in battery saver he stands still and changes at once, from the next time the widget is drawn.
- There is no card: he and his number stand loose on the wallpaper, light and dark alike, and words on a white pill.

`RobotWidgetTest` (on an emulator) draws it in every size, light and dark and with large text.

## Record meeting (Android)

**+** → **Record meeting** in the Android dashboard, the launcher shortcut, the Quick Settings tile (`RecordTile`, on while it
records) and the 1x1 home-screen widget (`RecordWidget`, no timed updates) only open `RecordActivity`. The dashboard uses
the Android-only `MachinePhone` bridge from the saved Machine's main dashboard page. The screen shows the watch's
consent line, then **Start recording**,
which alone starts `PhoneRecorderService` (foreground `microphone` service, ongoing notification with the time
recorded, **Pause** or **Resume**, and **Stop**). It records the watch's format (`PhoneRecording.kt`: 30-second
16 kHz mono 16-bit WAV clips, at most 2 hours of audio), pauses its microphone while the phone is in a call
(`AudioManager` mode), and sends the clips the watch's way: `WearAudioStore` (session `phone_…`, bound to the Machine
the phone is on), `WearBridgeLogic.flushSession`, `wear_meeting_chunk` and `wear_meeting_finish`, each clip deleted once
the Machine confirms it. `phone.json` keeps its start, last clip and clip count, so a recording the app was closed
during is finished with what it kept (`PhoneRecorder.finishLeft`, on opening the app or the screen and in
`WearSyncJob`). It uses the phone's own microphone (or a wired or USB one); a Bluetooth headset's would hear only its
wearer.

For a recording still waiting on the phone, **Discard** removes its local files and refreshes the list once the
removal succeeds. If it fails, the recording stays listed with an error and can be retried.

**Record <meeting>?** (`RecordOffer.kt`, on unless the owner turns it off on the record screen): the phone asks the
Machine for the day's in-person meetings (`wear_meetings`: someone else in it, no video link, so never one whose notes
come from Zoom, Meet or Teams) when the app opens, on the Machine's pushes (at most every 5 minutes) and hourly
(`RecordOfferWorker`), pinned to the Machine it is on. An inexact alarm (`RecordOfferAlarm`, no exact-alarm
permission) offers each meeting once around its start, unless the phone records already. The offer opens the record
screen with the meeting named; Start recording there records, and the finish carries that meeting's `event_id`.
Sign-out or turning it off clears the list, the alarm and the worker.

**Play.** `FOREGROUND_SERVICE_MICROPHONE` needs its foreground service declaration (App content): the owner starts the
recording, the notification shows it the whole time, and Stop ends it. Data safety: "Audio: Voice or sound
recordings" (collected, optional, App functionality).

## Wear OS

`android/wear/`: companion app for Wear OS 4+ (`minSdk = 33`), sharing `applicationId "computer.themachine.app"`
with the phone app so Play distributes them together with no separate sign-in or pairing. The watch talks only to the
phone over Google's Wearable Data Layer (`MessageClient`, `DataClient`, `ChannelClient`, `CapabilityClient`), never to
the Machine directly and never holding Machine credentials.

- **Phone bridge** (`WearBridgeService.kt`, `WearBridgeLogic.kt`, `WearMachineClient.kt`, `WearAudioStore.kt`,
  `WearSync.kt`, `WearSyncJob.kt`, `WearTalkProtocol.kt`, `WearTalkSessionLogic.kt`, `WearTalkHost.kt`, `WearTalkReport.kt`,
  `assets/wear-talk-bridge.js`, `assets/wear-talk-audio.js`): handles full-duplex live Talk over `ChannelClient`
  (`/machine/wear/talk/audio/<session>`) by hosting the dashboard's real `talkStart` WebRTC session inside a dedicated
  offscreen WebView strictly pinned to the saved Machine's origin (denying all phone mic/camera requests, streaming 16 kHz
  mono PCM16 frames over `MachineWearTalk` `ArrayBuffer` messages and Web Audio, which runs in an AudioWorklet off the
  page's main thread: the app answers its one script address on the Machine's origin from `wear-talk-audio.js`;
  reusing the Machine's exact `machine/talk_live.py` confirmation/readback/Undo rules without adding any new send path). While
  it carries a Talk the phone app runs `WearTalkForeground`, a quiet foreground service so Android doesn't slow or
  freeze its audio with the screen locked: type `shortService` on Android 14+ (no permission or Play declaration of
  its own; about 3 minutes, renewed by the watch's `/machine/wear/talk/keep` message every 2 minutes, which Android
  allows inside `WearBridgeService`'s callback), untyped below. It also handles `/machine/wear/decide` (`done` and `snooze` only, using
  `NotificationActions.decide`; acks say done, refused or transient so the watch keeps transient ones under the same
  decision id), `/machine/wear/refresh` (`wear_todos`), and chunked meeting audio streams
  (`/machine/wear/meeting/chunk/<pairing>/<session>/<seq>` -> `wear_meeting_chunk`, then `wear_meeting_finish`;
  `/machine/wear/meeting/discard`). Every queued item carries the pairing (a hash of the saved Machine URL) it was made
  for; the phone drops items for another Machine and tells the watch, which shows a short note. Pushes `/machine/todos` via `DataClient` when the watch app installs or reconnects
  (`onCapabilityChanged`), on every FCM message from the Machine, notification actions, watch actions, Talk session end,
  and every 15 minutes via `WearRefreshWorker` (WorkManager, kept across reboots and updates) while a watch is paired;
  none of these needs the phone app open. `WearSyncJob` only retries waiting meeting audio. The count is the dashboard's
  **For you** count (`wear_todos`).
- **Watch app** (`android/wear/src/main/java/computer/themachine/app/wear/`): Kotlin + Compose Material 3 for Wear OS +
  Horologist (`WearScreens.kt`; Talk as a chat in `TalkChat.kt`, its words in `TalkWords.kt`), `WearTalkService` + `TalkLink` + `LiveTalkState` + `WatchTalkProtocol` (full sidebar Talk from
  `TalkTileService`, `HomeScreen`, or the Wear OS long-press `ASSIST` / `VOICE_COMMAND` option, plus per-to-do Talk from
  `TodoDetailScreen`; foreground `microphone` service + `OngoingActivity` with Mute/End and stopwatch; 16 kHz mono PCM16
  20 ms streaming over `ChannelClient`; `VOICE_COMMUNICATION` + hardware AEC + instant `AudioTrack` flush on barge-in;
  automatic routing to connected Bluetooth earbuds or watch speaker; mic open strictly while Live and unmuted; zero audio
  stored; refuses plainly with **Phone not connected** when phone is away), `TodosTileService` (top 3 "For you" to-dos),
  `TodoCountComplicationService` (count of "For you" to-dos; a tap opens Home), **Add a to-do** (beside the robot on Home and
  `AddTodoTileService`: the system speech input, then `/machine/wear/add` queued on the watch under its `wear-add-` id;
  the phone calls `wear_add`, whose to-do id comes from that id, and `/machine/wear/add/undo` calls `wear_undo_add`), `MeetingRecorderService` (explicit press after the
  consent line `"Tell the people in the meeting you're recording."`, foreground `microphone` service + `OngoingActivity`,
  hard 2-hour cap on time recorded, Pause (mic off, timer stopped) and Resume in the same recording, 30-second 16 kHz mono 16-bit WAV chunks streamed via `ChannelClient`; waiting recordings are never
  deleted by age and show on the Record screen with Send now and Discard; `progress.json` keeps the start, last clip and clip count, so one cut off
  by an empty battery, a restart or an update is finished with its clips the next time the phone is near or the app opens), and offline queueing (`WatchQueueLogic.kt`).
  The exported activity starts Talk without a tap only for its own tile (a private launch key in the tile's extras) or
  the system's long-press assistant; other apps' launches open the Talk screen. Watch tiles and complications never poll (`freshnessIntervalMillis = 0`);
  opening the app, the To-dos tile or the complication on to-dos older than 15 minutes (or none yet, shown as
  **Updating…**) sends one `/machine/wear/refresh`, at most once a minute (`PhoneBridge.refreshIfStale`). Each meeting WAV chunk
  is deleted from watch and phone private storage (`noBackupFilesDir`) as soon as the Machine confirms receipt.
- **Watch face** (`android/watchface/`): known problem in Google's face runtime (2.0.1 on Wear OS 5 and
  2.0.19 on Wear OS 6, measured on the emulator): after its
  process restarts, a face often draws once and then keeps a frozen time while the screen is lit. Opening an app and going
  back to the face ends it. A face with only a clock and a step count does it too, so it isn't our layout or its clips.
  Reported to Google: [issue 600089311](https://issuetracker.google.com/issues/600089311).
- **Machine side** (`machine/app/wear.py`): owner-only `wear_todos`, `wear_meeting_chunk` (transcribes with voice
  input's own engine choice, `VoiceApp.voice_transcribe`, and discards audio immediately), and `wear_meeting_finish`
  (matches to a calendar meeting only when exactly one overlaps the recording, via
  `meeting_notes.match(overlap_only=True)`, else saves them as the owner's own notes; saves the verbatim transcript via `Store.save_meeting_notes`, and runs `meeting_writer`).
- **Strings**: all strings in `android/wear/src/main/res/values/strings.xml` are translated across the same 10
  languages as `:app` (`values-de`, `values-es`, `values-fr`, `values-it`, `values-ja`, `values-ko`, `values-nl`,
  `values-pt-rBR`, `values-ru`, `values-zh-rCN`), checked by `tests/test_mobile_shell.py`.

## Building

```
cd mobile
npm ci
npm test
npm run sync      # the Capacitor CLI, pinned, through npx
```

**Android** (any OS): JDK 21 and the Android SDK (platform 37). `cd android && ./gradlew :app:assembleDebug :wear:assembleDebug`.
The Java and Kotlin unit tests (`android/app/src/test`, `android/wear/src/test`) run with
`./gradlew :app:testDebugUnitTest :wear:testDebugUnitTest`. CI has no Android SDK: it runs only
the pure classes' tests (`PairingTest`, `UploadHostTest`, `PhoneNotesTest`, `PhoneCallsTest`, `PushTextTest`, `SignInAnswerTest`) with the
JDK alone, in `tests/test_mobile_shell.py`; run the rest after changing the app's code. FCM needs
`android/app/google-services.json` from the Firebase project (not in git); without it the app works without push.

Run the Record meeting screen tests, and a notification's buttons (`PressTest`, the Machine a stand-in inside it), on a fresh, signed-out Android emulator. Check Android 14 and 15 or later for
system bar placement, with the system in both light and dark mode:
`./gradlew :app:connectedDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=computer.themachine.app.RecordActivityTest`.

**iOS**: Xcode on a Mac: open `ios/App/App.xcodeproj`, team Salesflare, and run. The Share extension
(`ios/App/ShareExtension`) hands over through the app group `group.computer.themachine.app`.
The workflow **iOS app build** (Actions, Run workflow) checks the native code compiles on GitHub's Mac runners; it
never runs on its own, since macOS minutes cost 10x. With **upload** ticked it archives a signed build and uploads it
to TestFlight instead, signed through the App Store Connect API key in the repo secrets (`ASC_KEY_ID`,
`ASC_ISSUER_ID`, `ASC_KEY_P8`, `APPLE_TEAM_ID`); the build number is the run number.
With **walk** ticked it builds the app for a simulator and walks it on made-up data (`ios/walk/walk.sh`): signing in, the
to-dos, a chat, ChatGPT's sign-in sheet, Talk with a stand-in voice, a notification, one the app puts up itself, and a page shared from
Safari while the Machine is starting. The Machine is the sandbox, the account and the voice are
stand-ins (`ios/walk/front.mjs`), and the pictures are kept with the run for 7 days.
With a **review_version** (`1.0.9`) and its **review_build** it builds nothing and shows that version in App Store
Connect; with **submit** ticked too it makes the version, writes **whats_new**, attaches the build and sends it to App
Review. Apple releases it once approved. With **prepare** instead of submit it does all but send it, and replaces the version's
pictures with those in `ios/store-images` (`iphone-6.9`, `iphone-6.3`, `ipad-13`) when the branch has that folder.

## Store details

| | iOS | Android |
|---|---|---|
| Store name | The Machine Computer | The Machine Computer |
| Home screen name | The Machine | The Machine |
| ID | `computer.themachine.app` (Share: `computer.themachine.app.share`) | `computer.themachine.app` |
| Category | Productivity | Productivity |
| Icon | `ios/App/App/Assets.xcassets/AppIcon.appiconset` | `android/app/src/main/res/mipmap-*` |

Subtitle (iOS, 30 characters): *Your assistant for email, work*

Short description (Play, 80 characters): *Your own assistant for email and work, on your phone.*

Description:

> The Machine is your own assistant for email and work. This app opens your Machine on your phone: your to-dos,
> drafts and chat, with notifications when something needs you.
>
> Sign in with your account from themachine.computer. Running your own Machine? Connect it with its address.
>
> Share links, text and files from any app to add them as a to-do.
>
> On Android, let your Machine read your phone's notifications, so messages from any app reach your to-dos.

### Sign-in only

Accounts are created and paid for on the web. The app has no sign-up, plans, prices or buying links (App Store
3.1.3(b), multiplatform services): the start page only says "Use your account from themachine.computer" without a
link, and the dashboard hides every plan, billing and upgrade element when it runs in the app (its user agent ends in
`TheMachineApp/<n>`). The account's pages it opens in the phone's browser say they are the app's (`from=app`: the account
adds it to a hosted Machine's, the dashboard to a self-hosted Machine's links), so they show none either.
Deleting the account stays reachable in the app (Settings, Account, Open account), as App Store 5.1.1(v) asks.

### Privacy labels (App Store) and Data safety (Play)

The app itself collects nothing for the developer: no analytics, no ads, no tracking. What the owner sees is their
own Machine.

| Data | Collected | Why | Linked to them | Tracking |
|---|---|---|---|---|
| Email address, name (account) | Yes | App functionality (sign-in) | Yes | No |
| Device ID (push token) | Yes | App functionality (notifications) | Yes | No |
| Emails, messages, files, contacts | Processed by the owner's own Machine; on a hosted Machine stored by The Machine for the owner | App functionality | Yes | No |
| Notifications on the phone (Android, only once allowed): the app's name, title, text and account line | Yes, to the owner's own Machine; on a hosted Machine stored by The Machine for the owner | App functionality | Yes | No |

Play Data safety: data is encrypted in transit; the owner can ask for deletion (Settings, Account, Open account,
Delete account); no data shared with third parties; no data sold. For notifications (collected, optional: only once
the owner turns it on, App functionality, processed off the phone): "Messages: Emails", "Messages: SMS or MMS" and
"Messages: Other in-app messages" (a notification can quote any of them), "App activity: Installed apps" (each
notification's app) and "App activity: Other user-generated content".

Notification access (`BIND_NOTIFICATION_LISTENER_SERVICE`) is not one of the permissions with a Play Permissions
Declaration Form. What applies is Play's User Data policy: a prominent in-app disclosure and the owner's yes before
any of it leaves the phone. That is the app's own screen (`notes_body`: each notification's app, account line, title
and text go to the owner's Machine, on a hosted Machine kept on The Machine's servers), shown once per Machine before
any token or upload, also when access was allowed in Android's settings directly. Another Machine, also one saved by
signing in, or signing out asks again. Its strings are translated by hand in each `values-*`: the daily translator
doesn't read these files, and a test checks that every language has them.

### Review notes (draft)

> The Machine is an assistant that runs on the customer's own Machine (hosted by us or self-hosted). This app is a
> companion: it signs in with an existing account and opens that account's Machine. Accounts are created and paid for
> on the web at themachine.computer; the app has no sign-up, prices or purchase links.
>
> Native features: system sign-in with passkeys (ASWebAuthenticationSession), push notifications for new to-dos,
> and a Share extension that adds shared links, text and files as a to-do.
>
> Demo account: on the sign-in page, tap App review at the bottom and sign in with the review account below. It opens
> a Machine with sample mail and to-dos.
> Account deletion: for a normal account, Settings, Account, Open account, Delete account. The review account itself is
> deleted by us after the review.

The review account is the existing reviewer account used for the AI app directory reviews, with its reviewdemo
Machine (sample mail and to-dos); its sign-in is given only in the store consoles.

### Policy risk

- Apple 4.2 (minimum functionality) and 2.5.2: a remote-loaded web app can be rejected as "a website in a wrapper";
  native push, passkey sign-in and the Share extension are what answer that, and 2.5.2 is not at risk since no code
  is downloaded into the app itself (the dashboard runs in the WebView like a web page).
- Apple 3.1.1/3.1.3(b): fine as long as nothing in the app steers to buying; the in-app mode hides it all.
- Google Play: remote web content is allowed (Webview spam policy targets apps that only show third-party sites);
  the account deletion URL and Data safety form are required.
