"""The dashboard's source, assembled: dashboard.html with its parts filled in.

The dashboard is served as one page and one script file: the page with its stylesheet and small scripts inline (its CSP,
ETag and compression are per page), and its main script as a file named by its contents, which browsers keep with its
compiled code (machine/web/serving.py dashboard_script); the service worker keeps both for offline starts. Its source is
one page all the same, and can still be split by area: a whole line

    /*@include dashboard/<name>.js*/        in a script
    /*@include dashboard/<name>.css*/       in the stylesheet
    <!--@include dashboard/<name>.html-->   in the markup

in dashboard.html stands for the file dashboard/<name>.<kind>, which holds those lines as they were (the file ends with
a newline, which ends the line the marker took). Only names of lowercase letters, digits and dashes inside dashboard/,
and parts don't include other parts. assemble() puts them back, so the page served is byte for byte the page before the
split. Everything that reads the dashboard's source (the service, tests, scripts) reads it through here
(tests/dashboard-page.mjs is the same for the Node tests); tests/test_dashboard_parts.py checks that.

A leaf module: no imports from the app."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
PAGE = 'dashboard.html'
FOLDER = 'dashboard'
KINDS = ('js', 'css', 'html')
# Parts the served page loads when they're first needed, not with the main script (machine/web/serving.py
# dashboard_script): each group's parts leave the main script and are served as one file of their own, named by its
# contents, that lazyPart(group) in shell-core.js loads (and the page fetches in the background once it's drawn whole
# and idle after its load event and the owner has left it alone for a few seconds, so they never slow the start).
# The source keeps every part in its place, so assemble(), the tests and the demo have them all inline and
# lazyPart() is done at once there. A group's parts run after the main script, so the main script reads none of their
# names while it loads, and calls into them only through lazyRun() or behind lazyIn() (shell-core.js).
# A group's .css parts: the page keeps each one's rules outside its /*@lazy*/ ... /*@eager*/ runs (the rules for
# what only the group's own scripts draw), in a <style data-lazy-css="<name>"> of its own at the part's place, and the
# group's file starts by putting the whole part there: the rules keep their order, so the cascade is as before, and
# they're in before anything of the group draws. tests/test_dashboard_parts.py checks that every rule in a lazy run
# names a class, id or data- attribute only the group's scripts write.
# tests/test_lazy_parts_dashboard.mjs checks the page with them held back and with them refused.
# The page fetches them in this order: what a tap on To-dos opens comes first (New to-do, Search, Send, a sign-in).
LAZY = {
    # a to-do's Repeat box (repeat chip, Repeat…, Skip this one) and New to-do's Repeats; before it, so each comes on its own
    'repeatpick': ('todos-repeat-pick.js',),
    'newtodo': ('new-todo-dialog.js', 'shell-speed.js'),  # shell-speed.js: first in line, so it runs soon after the page is quiet
    # what opens from something already opened: a to-do's project and area pickers (its ⋯), the model menu (a chat, Help).
    # Asked for at the page's first touch (shell-core.js) and as a chat draws its picker, so it's in before the press that needs it
    'press': ('todos-press.js',),
    'touch': ('shell-touch.css', 'shell-touch.js'),  # 44px to press on a touch screen; early, so it's in before a chat opens; and the mascot's blink and small moves
    'attach': ('shell-attach.css', 'shell-attach.js'),  # the menu of the + left of a message box on a phone or tablet, and the camera inside the app
    'stickers': ('main-chat-stickers.css', 'main-chat-stickers.js'),  # the robot's stickers behind the + in Chat (chat_sticker_pick), opened from 'attach'
    'capture': ('main-chat-capture.css', 'main-chat-capture.js'),  # a line of Chat as a picture (capture), from the line's box ('reactpick')
    'assist': ('assist.js',),  # the Android app's assistant gesture and its row in Settings
    'omarchy': ('settings-omarchy.js',),  # on Omarchy only; a page that follows its theme starts in the colors it kept
    'palette': ('shell-palette.js',),
    'palacts': ('shell-palette-actions.js',),  # the palette's actions without a key; loaded with it (lazyPeer)
    'snooze': ('todos-snooze.js',),
    'compose': ('todos-send.js', 'todos-compose.js'),
    'kept': ('todos-kept.css', 'todos-kept.js'),
    'docwrite': ('todos-send-doc.js',),
    'calsteps': ('todos-cal-steps.css', 'todos-cal-steps.js'),  # several calendar changes on one to-do
    'caledit': ('todos-cal-edit.css', 'todos-cal-edit.js'),  # a calendar change in the send dialog, ready to edit
    'invite': ('calendar-invite.css', 'calendar-invite.js'),  # its Invite field, and the Calendar form's; loaded with either (lazyPeer)
    'filewrite': ('todos-filewrite.css', 'todos-filewrite.js'),  # a Sheet or Slides edit (machine/sending/file_writes.py), drawn through fileW
    'aiedit': ('settings-ai-edit.css', 'settings-ai-edit.js'),  # a connected AI's Change panel, drawn through aiConnection
    'aitools': ('settings-ai-tools.css', 'settings-ai-tools.js'),  # the coding tools' fold in Settings, Apps; not in 'settings', which is at its budget
    'sendlater': ('todos-send-later.js',),
    'redo': ('todos-redo.js',),  # a to-do being changed keeps its card as it was, its draft in sight (status instructions)
    'keptbox': ('todos-kept-box.js',),
    'signin': ('connections-signin-dialog.js',),
    'signinchrome': ('connections-signin-chrome.js',),  # the sign-in's Try it in my Chrome; not in 'signin', which is at its budget
    'logins': ('connections-logins.css', 'connections-logins.js'),
    'deliveries': ('connections-deliveries.js',),
    'conndata': ('connections-data.css', 'connections-data.js'),  # Disconnect's question and Delete data
    'loginimport': ('connections-login-import.css', 'connections-login-import.js'),
    'emailframe': ('events-email-frame.js',),
    # Reply under a message opened outside its to-do and the reply window it opens (also from an Inbox row); not in
    # 'emailframe', which is at its budget
    'replywin': ('events-reply.js', 'events-reply-window.js'),
    'replyctx': ('events-reply-context.css', 'events-reply-context.js'),  # the conversation over the reply window's box
    'threadend': ('events-thread-end.css', 'events-thread-end.js'),  # chat and mail readers follow new messages
    'replybox': ('events-reply-box.css', 'events-reply-box.js'),  # the reply window's box as a chat app's, "Message" in it
    'replyslack': ('events-reply-slack.css', 'events-reply-slack.js'),
    # the reply window past its box: its title's mark, a small Draft it for me, Send later on Send, an email's thread
    'replymore': ('events-reply-more.js',),
    'replymail': ('events-reply-mail.js',),  # an email's head, out of 'replymore' (its budget)
    'replygm': ('events-reply-gmail.css', 'events-reply-gmail.js'),  # an email's thread as Gmail's, and where its compose goes
    'replyin': ('events-reply-inline.css', 'events-reply-inline.js'),  # an email's compose rows, and the card under the thread
    # a chat opened as a chat app's, from everywhere, and the reply window shown whole at once: its head and pill
    'replychat': ('events-reply-chat.css', 'events-reply-chat.js'),
    # a to-do's messages opened in the window the Inbox opens them in, marked, with Back to the to-do in its ⋮
    'msgtodo': ('events-todo-open.js',),
    'mailtodo': ('events-todo-mail.js',),  # its email thread in the reply window: the to-do's mail marked and in view
    'replyattach': ('events-reply-attach.css', 'events-reply-attach.js'),
    'replytransfer': ('events-reply-transfer.css', 'events-reply-transfer.js'),
    'replysent': ('events-reply-sent.js',),  # Send keeps the window open, what went at its bottom
    'sentwhere': ('events-sent-where.js',),  # where a to-do went once its step was sent, as a toast
    'sendcancel': ('events-send-cancel.css', 'events-send-cancel.js'),
    'replyinfo': ('events-reply-info.css', 'events-reply-info.js'),  # Conversation info, from the reply window's head
    'ciview': ('events-reply-info-view.js',),  # what Conversation info shows, loaded as it opens
    'pushed': ('events-pushed.css', 'events-pushed.js'),  # a phone's viewers and reply window as screens pushed over the list
    'viewer': ('events-viewer.js',),  # a viewer's ⋮ with its Open in links, a message viewer opening on its newest
    'msgmedia': ('events-message-media.css', 'events-message-media.js'),  # fetched with msgview and before the Inbox (shell-core.js), and first in idle order; the emoji codes too
    'msgview': ('events-message.css', 'events-message.js'),
    'replymarks': ('events-reply-marks.js',),  # what the owner did, as lines in an email's reply window; loaded by msgview
    'convpeople': ('events-conv-people.js',),
    'cpop': ('events-person-pop.js',),
    'ownemoji': ('events-own-emoji.css', 'events-own-emoji.js'),  # a Slack workspace's own emojis as pictures, with the first message that has one
    'rx': ('events-reactions.css', 'events-reactions.js'),  # reactions on messages; not in 'msgview', which is at its budget
    'quote': ('events-quote.css', 'events-quote.js'),  # a quoted reply's block on its bubble, loaded with 'mailtext' (lazyPeer)
    'reactpick': ('events-react-picker.css', 'events-react-picker.js'),
    'teamline': ('events-teammate.css', 'events-teammate.js'),  # a teammate was just in touch with who this goes to
    'mention': ('events-mention-picker.css', 'events-mention-picker.js'),  # "@" in a WhatsApp group's box: its members
    'msgcall': ('events-message-call.css', 'events-message-call.js'),  # a WhatsApp call in its chat's thread; the same
    'msgticks': ('events-message-ticks.js',),  # delivery marks and their updates in an open chat
    'receiptart': ('events-receipt-art.css', 'events-receipt-art.js'),
    'mailtext': ('events-message-text.css', 'events-message-text.js'),  # a plain-text email's body, its quote behind •••; the same
    'mailhtml': ('events-mail-html.js',),  # a text body that is HTML
    'mailfit': ('events-mail-fit.js',),  # fold quotes and fit wide tables without holding up the email frame
    'photozoom': ('events-photo-zoom.js',),
    'samephoto': ('events-photos-same.js',),  # two WhatsApp messages that are one HD photo, from before wacli said so
    'voice': ('todos-chat-voice-rec.js',),
    'ask': ('todos-ask.js',),
    'calendar': ('calendar-view.css', 'calendar-view.js'),
    'calconv': ('calendar-conversations.css', 'calendar-conversations.js'),  # recordings on no meeting: only for who has some
    'clearrun': ('todos-clear.css', 'todos-clear-run.js'),
    'clearlive': ('todos-clear-live.css', 'todos-clear-live.js'),  # Go through kept current, its saves behind the screen, Ask for changes' box; not in 'clearrun', which is at its budget
    'keys': ('todos-send-keys.js', 'todos-clear-keys.js', 'todos-snooze-keys.js'),  # Go through (and its Not needed), the send dialog and Snooze from the keyboard; asked for as each opens
    'connections': ('base-layout.css', 'connections-cards.js'),
    'connlink': ('connections-link.js',),  # a link to a source's form or a sign-in's way back; not in 'connections', which is at its budget
    'asklink': ('connections-ask.js',),  # the link a connected AI gives the owner (#ask=), seldom opened
    'phone': ('connections-phone.js',),  # the Android phone's steps and rows; not in 'connections', which is at its budget
    'here': ('shell-here.css', 'shell-here.js'),  # Turn on checks and Ask for a source on a hosted Machine
    'slackbot': ('connections-slack-bot.js',),  # The Machine in Slack's row; not in 'connections', which is at its budget
    'phoneapp': ('connections-phone-app.js',),  # The Machine app's own pages: Android notifications, Android calls
    'browser': ('connections-browser.js',),  # Browser history: its browsers on the card, and Delete shared history
    'browserpair': ('connections-browser-pair.css', 'connections-browser-pair.js'),  # its pairing page under + Add; not in 'browser', which is at its budget
    'googlestep': ('connections-google.js',),  # Google's page in a setup with the owner's own Google app
    'picks': ('connections-picks.css', 'connections-picks.js'),  # a setup's list with ticks, and its row under Details
    'obsidianpair': ('connections-obsidian.css', 'connections-obsidian.js'),
    'imessagepair': ('connections-imessage.css', 'connections-imessage.js'),  # its page under + Add, from the desktop app on a Mac like Obsidian's
    'crmsync': ('connections-crm-sync.js',),  # Update contact details, a section of the Salesforce card
    'liwelcome': ('connections-li-welcome.js',),  # the LinkedIn welcome on the LinkedIn card
    'liwform': ('connections-li-welcome.css', 'connections-li-welcome-form.js'),  # its editor opens on Set up
    'lsq': ('connections-li-seq.css', 'connections-li-seq.js'),  # LinkedIn sequences on the LinkedIn card, while their flag is on: the list
    # a sequence's editor and people, and the limits: their window, on a click in the list
    'lsqform': ('connections-li-seq-form.css', 'connections-li-seq-form.js'),
    'lsqpeople': ('connections-li-seq-people.css', 'connections-li-seq-people.js'),  # its people, in the same window
    'pushask': ('settings-push-ask.css', 'settings-push-ask.js'),  # the phone app's question before the phone's (pushAskMaybe)
    'fleet': ('fleet-manage.css', 'fleet-rules.js', 'fleet-sharing.js', 'fleet-tabs.js', 'fleet-manage.js'),
    'fleetedit': ('fleet-manage-edit.css', 'fleet-manage-edit.js'),  # Manage's changes and each Fleet's settings, hosted: with the control plane's answer
    'fleetcosts': ('fleet-costs.css', 'fleet-costs.js'),  # a hosted Machine's What it costs, Start another Fleet, Leave: a window
    'fleetshare': ('fleet-intercom.js',),
    'fleetask': ('fleet-questions.css', 'fleet-questions.js'),
    'fbpeople': ('todos-facebook-people.css', 'todos-facebook-people.js'),
    'brief': ('fleet-brief-todo.css', 'fleet-brief-todo.js'),
    'faminvite': ('family-invite.js',),  # the invite line on a family to-do and its switch in Settings: seldom drawn
    'famwindow': ('family-invite-window.css', 'family-invite-window.js'),  # its window on a hosted Machine, also from a person's page
    'game': ('todos-game.css', 'todos-game.js'),  # Catch the Zzz: its scene is drawn and styled only as it opens
    'followups': ('graph-followups-review.css', 'graph-followups-review.js'),
    'admin': ('admin.css', 'admin.js'),  # Admin (flag `admin`): what the owner bought, drawn only on its own tab
    'adminadd': ('admin-add.js',),  # its Add a purchase and Find the manual, on their first press; not in 'admin', which is at its budget
    'pages': ('pages.css', 'pages.js'),  # Pages (the living_pages experiment): drawn only on its own tab, with the next two
    'pageblocks': ('pages-blocks.css', 'pages-blocks.js'),  # what is on a page, charts too
    'pagechange': ('pages-change.css', 'pages-change.js'),  # a page changed, by saying it or by hand
    'graph': ('graph-pages.css', 'graph-crm.css', 'graph-notes.css', 'graph-lists.js', 'graph-boards.js',
              'graph-followups-settings.js', 'graph-record.js', 'graph-tabs.js', 'graph-crm.js', 'graph-describe.js', 'graph-notes.js'),
    'facts': ('graph-facts.js',),  # the line under a fact, the Graph's and Learning's: loaded with either (lazyPeer)
    'fudialog': ('graph-followups-dialog.js',),
    'help': ('help-panel.css', 'help-panel.js'),
    'split': ('graph-split.css', 'graph-split.js'),
    'bdayedit': ('graph-birthday-edit.js',),  # a person's birthday as an editor, on its press; not in 'graph', which is at its budget
    'crop': ('graph-crop.js',),  # the Picture dialog's crop step, loaded as a picture is picked (picCrop)
    'settings': ('settings-ai.css', 'settings-export.css', 'settings-general.js', 'settings-ai.js',
                 'settings-export.js', 'settings-notify.js', 'settings-upkeep.js', 'settings-apps.js',
                 'settings-activity.js'),
    'support': ('settings-support.js',),  # Support access: Settings, Security and Report a bug, loaded with either (lazyPeer)
    'modeltrials': ('settings-model-trials.js',),  # a model of the owner's that none of us checked: tested or not yet
    'modelacts': ('settings-model-actions.js',),  # Use a reset and the training line's Done, on their press
    'acctbill': ('settings-account-billing.js',),  # Settings, Account's billing lines; not in 'settings', which is at its budget
    'acctsec': ('settings-account-security.css', 'settings-account-security.js'),  # Settings, Account's address, friends, sign-in and data rows; not in 'settings', which is at its budget
    'hostexport': ('settings-export-hosted.js',),  # Export everything on a hosted Machine, through its owner's server (loadExport)
    'skills': ('learning-skills.js',),  # Learning, Skills: drawn when that tab shows (learnTabs)
    'skillwhen': ('learning-skill-when.css', 'learning-skill-when.js'),  # a skill's Run when, loaded on its press
    'skillupdate': ('learning-skill-update.js',),
    'learning': ('learning-missed.css', 'learning-bring.js', 'learning-share.js', 'learning-missed.js'),
    'learnfacts': ('learning-facts.js',),  # what was learned, asked for by learnedList; not in 'learning', which is at its budget
    'goals': ('learning-goals.css', 'learning-goals.js'),  # Goals on What I've learned, drawn through goalsBox (machine/routines/goals.py)
    'care': ('learning-care.css', 'learning-care.js'),  # Take care of this from a to-do or a project: its sheet
    'memimport': ('learning-import.css', 'learning-import.js'),
    'mailcheck': ('todos-mail-check.css', 'todos-reset-nudge.css', 'todos-mail-check.js', 'todos-reset-nudge.js'),
    'milestone': ('todos-milestone.css', 'todos-milestone.js'),
    'trips': ('todos-trips.css', 'todos-trips.js'),  # a trip ahead, one line over the to-dos: only fetched while there is one
    'msshare': ('todos-milestone-share.css', 'todos-milestone-share.js'),
    'tally': ('todos-tally.css', 'todos-tally.js'),  # the counters on top of To-dos
    'extras': ('todos-extras.css', 'todos-extras.js'),  # more than three extras over the to-dos: one row that names them
    'cheer': ('todos-cheer.css', 'todos-cheer.js'),  # a busy day's celebration, loaded as it starts
    'recipe': ('todos-recipe.css', 'todos-recipe.js'),
    'routines': ('routines-page.css', 'routines-page.js'),
    'rtmore': ('routines-more.css', 'routines-more.js'),  # a trigger routine's runs a day, Stay in touch's Someone else: not in 'routines', at its budget
    'inbox': ('inbox-view.css', 'inbox-view.js'),
    'ibactions': ('inbox-actions.js',),  # the Inbox's Done and Snooze, loaded with it (LAZY_WITH)
    'ibviews': ('inbox-views.css', 'inbox-views.js'),  # the Inbox's row of views and its ⋯ menu, loaded with 'ibactions' (lazyPeer)
    'ibsearch': ('inbox-search.css', 'inbox-search.js'),
    'ibsave': ('inbox-save.js',),  # what a press of those does, loaded on the first one; not in 'ibactions', which is at its budget
    'ibswipe': ('inbox-swipe.css', 'inbox-swipe.js'),  # a finger's swipe on an Inbox row, loaded by inboxView
    'messages': ('events-list.css', 'events-list.js'),  # the separate Messages results page
    'ibsplit': ('inbox-split.css', 'inbox-split.js'),
    'ibwait': ('inbox-wait.css', 'inbox-wait.js'),  # the Inbox's right while one loads or didn't open; not in 'ibsplit', which is at its budget
    'ibdock': ('inbox-dock.css', 'inbox-dock.js'),  # the always visible info panel on the widest Inbox layout
    'ibfresh': ('inbox-fresh.js',),  # the Inbox live: new messages merged in  # the Inbox on a wide screen: the list and the open conversation side by side
    'ibmove': ('inbox-move.js',),  # Move to Work or Personal in an open conversation's ⋮; not in 'ibactions', which is at its budget
    'iblink': ('inbox-link.js',),  # a conversation dialog's jump to the Inbox
    'routinetodos': ('todos-cleanup.css', 'todos-cleanup.js', 'todos-routine-change.js', 'todos-facebook-birthdays.js'),
    'digest': ('todos-digest.css', 'todos-digest.js'),
    'secondhand': ('todos-secondhand.css', 'todos-secondhand.js'),
    'subs': ('todos-subs.css', 'todos-subs.js'),
    'adminreveal': ('admin-reveal.js',),  # Admin's Subscriptions tab opens as that receipt the first time; only asked for when it does
    'reveal': ('todos-reveal.css', 'todos-reveal.js'),  # its to-do opens as a receipt (reveals), asked for only by it
    'matter': ('todos-matter.css', 'todos-matter.js'),  # a to-do with everything one change touches (machine/store/matters.py)
    'reorder': ('todos-reorder.css', 'todos-reorder.js'),
    # a goal proposal's to-do: its questions inline (machine/routines/goals.py); and a test of a goal: its to-do, and what a goal shows of
    # its tests (machine/experiments); and work that keeps coming back (machine/routines/takeover_offer.py). One group: a second one costs every first load its name and hash
    'goal': ('todos-experiment.css', 'todos-goal.js', 'todos-experiment.js'),
    'buy': ('todos-shop.css', 'todos-shop.js'),
    'older': ('todos-older.css', 'todos-older.js'),
    'recap': ('todos-recap.css', 'todos-recap.js'),
    'areadigest': ('todos-area-digest.css', 'todos-area-digest.js'),
    'talk': ('todos-chat-talk-view.js', 'todos-chat-talk-live.js', 'todos-chat-talk-gpt.js', 'todos-chat-talk-stop.js', 'todos-chat-talk-codex.js'),
    'talkstep': ('todos-talk-step.css', 'todos-talk-step.js'),  # what it does while an answer is awaited, loaded with 'talk' (lazyPeer); not in it, which is at its budget
    'mainchat': ('main-chat.css', 'main-chat.js'),  # Chat, the one ongoing conversation (main_chat)
    'there': ('shell-there.js',),  # something they asked to see on this device (hand_over), asked for once the status says it is on
    'map': ('answer-map.css', 'answer-map.js'),  # the map above places under an answer (answer_map)
    'parts': ('main-chat-rows.css', 'main-chat-rows.js'),  # rows under an answer that they can change (answer_parts), and what to connect for one (ask_connect), also on a to-do and a routine
    'during': ('todos-chat-during.css', 'todos-chat-during.js'),  # a message sent while The Machine works on the to-do (steering)
    'atwork': ('todos-at-work.css', 'todos-at-work.js'),  # the robot next to a running to-do's step and in Talk (robot_at_work)
    'moods': ('todos-moods.css', 'robot-eyes.js', 'todos-moods.js'),  # he listens and speaks in Talk, asks and is sorry on a to-do (robot_moods)
    'robotmodel': ('robot-model.js',),  # the robot from one model, in the place of robot-eyes.js's (robot_model)
    'compact': ('todos-compact.css', 'todos-compact.js'),
    'whatsnew': ('shell-whats-new.css', 'shell-whats-new.js'),
    'inboxclean': ('todos-inbox-cleanup.css', 'todos-inbox-cleanup.js'),  # Inbox Cleanup's to-do and its routine's switches; its rows' look is routinetodos' (lazyPeer)
    'archive': ('todos-archive.js',),  # Archive the email too?, after Mark done, and its row in Settings (archive_on_done)
    'trynext': ('try-next.css', 'try-next.js'),  # Try next's row (machine/app/try_next.py): only on a day with a suggestion
    'leftwork': ('learning-kept.js',),
    'backup': ('settings-backup.css', 'settings-backup.js'),  # Settings, Export, Backup; not in 'settings', which is at its budget  # lessons that wait after leaving a Work Fleet (machine/learning/kept_lessons.py); not in 'learning', which is at its budget
    'restored': ('settings-backup-review.js',),  # what a restore left to confirm; not in 'backup', which is at its budget
    'aisource': ('settings-ai-source.js',),
    'chatgptask': ('shell-chatgpt-ask.js',),  # the card that asks to sign in with ChatGPT again (setupRender), and how a sign-in starts
    'chatgptown': ('settings-chatgpt.js',),  # Settings, Model's own ChatGPT sign-in, only where the Machine offers it
    'aisheet': ('shell-ai-signin.js',),  # signing in to ChatGPT, Claude or Codex, in one sheet (aiSheet)
    'aipick': ('shell-ai-pick.js',),  # that window for choosing which AI does the work: Included AI, a plan or an API key
    'aiswitch': ('shell-ai-switch.js',),  # that sheet after a sign-in while Included AI does the work; not in 'aisheet', which is at its budget
    'aiown': ('shell-ai-own.js',),  # that sheet for The Machine's own ChatGPT sign-in: its steps and the pasted address
    'aisetup': ('shell-ai-setup.js',),  # that sheet as a step of a hosted Machine's setup, in setup's look
    'ownai': ('settings-own-ai.js',),  # Settings, Model: choosing the AI on a Machine that never had OpenClaw
    'telegramown': ('settings-telegram-own.js',),  # Settings, Notifications: The Machine's own Telegram bot, only with Telegram on
    'toolsignin': ('connections-tool-signin.js',),  # Connections: The Machine's own sign-ins to the owner's tools, only without OpenClaw
    'standin': ('shell-standin.js',),  # the limit banner's Use Included AI line; not in 'aisource', which is at its budget  # Settings, Model's Included AI or your own; not in 'settings', which is at its budget
    'desk': ('settings-desk-link.js',),
    'promiseclose': ('todos-promise-close.js',),  # a promise's Done, Not needed (with Undo), Do it and Nudge  # a to-do's link opened in a browser: perhaps an offer of the desktop app
    'aioffer': ('shell-ai-offer.css', 'shell-ai-offer.js'),  # Needs you's Use Included AI on a hosted Machine with no working AI; not in 'aisource', which is at its budget
    'setupfirst': ('setup-first.css', 'setup-first.js'),  # the setup card's first step, for a Machine without mail or a calendar
    'setupqr': ('setup-qrcode.css', 'setup-qrcode.js'),  # the setup card's phone row opened on a computer: its QR code and store links
    'looks': ('base-looks.css', 'base-looks.js'),  # the earlier looks (?look=current, glass-soft, glass, glass-earth): shell-core.js asks for them at the start
    'holiday': ('base-holiday.css', 'base-holiday.js'),  # the holidays (HOLIDAYS in shell-core.js, ?look=holiday): shell-core.js asks for it at the start in the season
}
# Groups the page fetches together with its main script (a preload link, serving.py) and runs at start: they draw over the
# to-dos, so coming in after the first to-dos they pushed them down. A first drawing that needs one still on its way
# waits for it (render in shell-render.js)
LAZY_EARLY = ('mailcheck', 'milestone', 'tally', 'extras')
# {group: the groups whose names its scripts use without asking for them in the code (lazyRun, lazyPart, lazyIn)}, ''
# for the main script: they are in whenever that code runs, for the reason beside it. tests/test_lazy_names.mjs holds
# every script to the main script's names, its own and these.
LAZY_WITH = {
    # the main script: only once its part set or opened what it acts on (talk, mic, fr, aiView, Help's own model box)
    # (a to-do's kind box isn't here: todos-cards.js reads it as self[box+'Box'] once lazyIn(box))
    '': ('talk', 'voice', 'followups', 'settings', 'help', 'sentwhere'),  # sentwhere: only a to-do it marked itself (went)
    'settings': ('support',), 'help': ('support',),  # both come with it (lazyPeer)
    'graph': ('facts',), 'learning': ('facts',), 'newtodo': ('repeatpick',),  # the same
    'press': ('help',),  # only once Help's own model box is there to press
    # drawn or opened only by that part
    'moods': ('talk', 'talkstep'), 'talk': ('talkstep',), 'talkstep': ('moods', 'talk'), 'atwork': ('talk',),  # only while a call is on
    'map': ('parts',),  # only drawn by it
    'adminreveal': ('admin',),  # only drawn by puListDraw
    'reveal': ('subs', 'robotmodel', 'moods'),  # only drawn by subsBox; it waits for the robot's part itself
    'parts': ('mainchat',),  # asked for only by Chat (mcPart)
    'there': ('pages',),  # pagesShown only from the menu that part drew
    'mainchat': ('sendcancel', 'talk'),  # chatSendLine once chatSendOn says so; Talk's names while the voice is on, or once its part is in
    'calconv': ('calendar', 'replychat'),  # its lines only as the Calendar draws them; its Delete once the viewer has its menu
    'admin': ('adminadd',), 'adminadd': ('admin',),  # puAdd only once Add a purchase is open
    'aiedit': ('settings',), 'aitools': ('settings',), 'acctbill': ('settings',), 'acctsec': ('settings',), 'hostexport': ('settings',), 'digest': ('routines',), 'routinetodos': ('routines',), 'inboxclean': ('routinetodos', 'routines', 'emailframe', 'mailtext', 'mailhtml'), 'rtmore': ('routines',), 'docwrite': ('compose',), 'fbpeople': ('routinetodos',), 'fleetask': ('fleet',), 'fleetedit': ('fleet',), 'famwindow': ('fleetcosts',),
    'logins': ('signin',), 'signinchrome': ('signin',), 'msshare': ('milestone',), 'split': ('graph',), 'crop': ('graph',), 'bdayedit': ('graph',), 'pages': ('graph', 'pageblocks', 'pagechange'), 'pageblocks': ('pages', 'pagechange', 'graph'), 'pagechange': ('pages', 'pageblocks', 'graph'),
    'msgview': ('emailframe', 'rx', 'mailtext', 'convpeople', 'msgmedia', 'replychat'),  # replychat: only viewHead, which the viewer runs after its menu's
    'ownemoji': ('reactpick',),  # asks for 'rx' first, which brings it (lazyPeer)
    'reactpick': ('rx', 'mainchat'),  # lazyPart('rx') waits for both before drawing a message; mainchat: only for a line of Chat (rxLine: an id only mcReact gives, which Chat runs)
    'stickers': ('attach', 'mainchat'),  # opened only from attach's menu, which has Stickers only for Chat's own + (attachOpen)
    'capture': ('milestone', 'msshare', 'mainchat'),  # captOpen waits for the milestone's two; only a line of Chat opens it
    'calsteps': ('compose', 'caledit'),  # calAsk: only sendOpen runs it, once both are in
    'caledit': ('compose', 'invite'),  # only in the open send dialog; invite comes with it (lazyPeer)
    'calendar': ('invite',),  # the same
    'teamline': ('compose',),  # only the send dialog's editSend runs it
    'mention': ('compose',),  # only the send dialog's editSend and sendOpen run it
    'convpeople': ('msgview', 'compose'),
    'emailframe': ('msgview', 'mailtext', 'replychat', 'threadend', 'replywin'),  # emailOpen waits for its renderers; the menu comes from replychat
    'fleet': ('settings', 'connections'),  # fleetView waits for Settings', connectAdd for Connections'
    'connlink': ('connections',),  # openConnectLink waits for both
    'asklink': ('connlink', 'connections'),  # the same, for all three
    'conndata': ('connections',),  # only a button on Connections opens it, and Disconnect on a hosted Machine is there
    'phone': ('connections',),  # asked for only by connections-cards.js
    'phoneapp': ('connections',),  # the same
    'slackbot': ('connections',),  # the same
    'browserpair': ('connections',),  # the same
    'googlestep': ('connections',),  # the same
    'picks': ('connections',),  # the same
    'obsidianpair': ('connections',),  # the same
    'imessagepair': ('connections',),  # the same
    'crmsync': ('connections',),  # the same
    'liwelcome': ('connections',),  # the same
    'liwform': ('liwelcome',),
    'lsq': ('connections', 'liwelcome'),
    'lsqform': ('lsq',),  # opened only by a click in the list
    'lsqpeople': ('lsqform', 'lsq'),  # loaded after it (connections-li-seq.js)
    'learnfacts': ('learning',),  # drawn into learnedList, and opened (learnedShow) once Learning is in
    'goals': ('learning', 'goal'),  # xpOption, xpGoal and xpArgs behind lazyIn('goal') (xpIn); asked for only by learnedList (goalsBox), in the learning part
    'kept': ('compose', 'mailhtml', 'followups', 'caledit'),  # only while their dialogs are open; compose comes with mailhtml (lazyPeer)
    'compose': ('mailhtml', 'kept', 'replyin', 'caledit'),  # mail editing uses its peer; replyRestore is called from replyin
    'sendlater': ('compose',),  # the send dialog keeps the batch it approves
    'replywin': ('compose', 'msgview'),  # openReply waits for it; replyBar runs in the viewer, which has msgview
    'replyctx': ('replywin', 'compose', 'emailframe', 'msgview', 'msgticks', 'rx', 'replybox', 'threadend'),  # replyReady loads the conversation renderers before openReply shows it
    'clearrun': ('clearlive', 'keys'),  # every use is in Go through's open dialog, which openClearRun opens once clearlive and keys are in
    'clearlive': ('clearrun',),  # only openClearRun loads it
    'keys': ('clearrun', 'clearlive', 'snooze'),  # each runs only in its own open dialog, once that part is in
    'inbox': ('ibactions', 'ibviews', 'receiptart'),  # the Inbox needs the controls, its views and the read receipt marks
    'ibviews': ('inbox',),
    'ibsearch': ('inbox', 'ibactions', 'ibviews'),
    'ibsplit': ('inbox',),  # loaded by inboxView, after the rows and controls
    'ibfresh': ('inbox',),  # the same
    'ibactions': ('inbox',),
    'ibsave': ('inbox', 'ibactions', 'snooze'),  # loaded only by ibSave and ibSnooze, on a drawn Inbox row; snooze: only after its dialog picked a time (remindBack)
    'ibswipe': ('inbox', 'ibactions'),  # loaded by inboxView, once the rows and their buttons (ibSave, ibSnooze) are in
    'ibmove': ('inbox', 'ibactions', 'replychat'),  # loaded only by ibHeader; it draws into a ⋮ menu, which replychat made
    'iblink': ('inbox', 'ibsplit'),  # ibLinkOpen runs once the Inbox and its split are drawn
    'ibwait': ('inbox', 'ibsplit'),  # loaded only by inbox-split.js, as the Inbox goes side by side
    'ibdock': ('ibsplit',),  # ibGo loads it; the dock loads replyinfo when it first draws
    'replybox': ('compose', 'mailhtml', 'msgview', 'mailtext', 'replyin', 'replyslack'),  # replyReady loads these before replyContext draws the box, plus replyslack in openReply for Slack
    'replyslack': ('compose', 'sendcancel', 'kept', 'receiptart', 'replyin'),  # openReply loads it after replyReady and sendcancel
    'replymore': ('compose', 'msgview', 'replychat', 'replyinfo', 'emailframe', 'replyattach', 'replytransfer'),  # openReply loaded these first
    'replymail': ('msgview', 'replychat', 'replygm'),  # replyMore runs it, in openReply's open window (as 'replymore')
    # gmBox and gmThread run in openReply's open window, which loaded them all (replyReady); it reopens there itself
    'replygm': ('msgview', 'emailframe', 'replyin', 'convpeople'),
    'replymarks': ('msgview',),  # loaded only by msgview, once gmThread drew its cards in an open reply window
    'replyin': ('compose', 'msgview', 'replygm', 'replybox', 'replychat'),  # gmBox runs in openReply's open window too (replyReady)
    'threadend': ('msgview', 'msgticks', 'convpeople'),  # emailOpen and replyReady load it with the message renderer
    'msgticks': ('msgview', 'receiptart', 'replyin', 'compose', 'sendcancel', 'replysent'),  # pending bubbles run in the reply window; retries run after replysent handled the send; it follows a conversation msgview drew
    'receiptart': ('compose', 'kept', 'replyin'),  # only pending reply helpers use these, once the reply window is ready
    'pushed': ('compose', 'replyinfo'),  # only on a click in the open reply window, which loaded them (replyReady)
    'replyinfo': ('pushed',),  # replyReady and the viewer load it before opening the manual panel
    'ciview': ('msgmedia', 'emailframe', 'convpeople'),  # the windows load these before rendering their info
    'replychat': ('compose', 'emailframe'),  # replyAsk and replyChat only in openReply's window (replyReady)
    'viewer': ('msgview', 'replychat', 'emailframe', 'replyinfo'),  # viewMore runs here, with the menu's helpers
    # todoOpen loads the viewer's parts before anything here runs (emailOpen, viewMore, the marker's style)
    'msgtodo': ('emailframe', 'msgview'),
    'mailtodo': ('msgtodo',),  # only todoOpen loads it
    'replyattach': ('compose', 'mailtext'),  # replyMore runs it, in openReply's open window (which has both)
    'replytransfer': ('compose', 'replyattach'),  # replyMore runs it after openReply loads both (clipboard naming and draft)
    'replysent': ('compose', 'sendcancel', 'receiptart', 'replyin'),  # the open reply window loads these before sending or restoring a pending send
    'keptbox': ('kept', 'newtodo'),  # waits for Kept; New to-do's chips only for its own box
    'backup': ('settings',),  # an EXPORT_OPTIONS entry: Settings, Export asks for it
    'restored': ('backup', 'settings'),  # asked for by Settings, Export once the backup part is in; wraps its EXPORT_OPTIONS entry
    'leftwork': ('learning',),  # draws only into What I've learned once Learning drew it (keptDraw)
    'chatgptown': ('settings', 'chatgptask', 'aisheet'),  # asked for only once Settings is in (renderModelUsage); aisheet: only while its sheet is open (self.aiSi)
    'aipick': ('aisheet',),
    'aiswitch': ('aisheet',),  # asked for only by the sheet's asTest
    'aisheet': ('chatgptask', 'chatgptown', 'aiown', 'aisetup'),  # only for The Machine's own ChatGPT sign-in: aiSheet('own') waits for all three before it draws
    'aisetup': ('aisheet',),  # asked for only by aiSheet('own'), once those are in
    'aiown': ('aisheet', 'chatgptask', 'chatgptown', 'aisetup'),  # asked for only by aiSheet('own'), once those are in
    'telegramown': ('settings',),  # asked for only by renderNotify
    'ownai': ('settings',),  # asked for only once Settings is in (renderModelUsage)
    'aisource': ('settings',),  # asked for only by Settings' upkeepRender, with the account's view it reads
}
LAZY_RUN = re.compile(r'/\*@lazy\*/\n.*?(?:/\*@eager\*/\n|\Z)', re.S)
FENCE = re.compile(r'/\*@(?:lazy|eager)\*/\n')
MARKER = re.compile(r'/\*@include dashboard/([a-z0-9-]+\.(?:js|css))\*/|<!--@include dashboard/([a-z0-9-]+\.html)-->')


def marker(name):
    """The line (without its newline) that stands for dashboard/<name> in dashboard.html."""
    line = f'<!--@include {FOLDER}/{name}-->' if name.endswith('.html') else f'/*@include {FOLDER}/{name}*/'
    if not MARKER.fullmatch(line):
        raise ValueError(f'not a dashboard part name: {name}')
    return line


def included(line):
    """The part name a line (without its newline) stands for, or None."""
    m = MARKER.fullmatch(line)
    return m and (m[1] or m[2])


def includes(source):
    """The part names dashboard.html's source includes, in order."""
    return [name for line in source.split('\n') if (name := included(line))]


def expand(source, folder, kinds=KINDS, clean=None):
    """source with every include line replaced by its part from folder (a Path to the dashboard/ folder). kinds: only
    the parts of these kinds ('js', 'css', 'html'); the other include lines stay. clean: as assemble_split's."""
    if '@include' not in source:
        return source
    out = []
    for line in re.split(r'(?<=\n)', source):
        name = included(line.rstrip('\n'))
        if not name or name.rsplit('.', 1)[1] not in kinds:
            out.append(line)
            continue
        part = (Path(folder) / name).read_text(encoding='utf-8')
        if not part.endswith('\n') or f'@include {FOLDER}/' in part:
            raise ValueError(f'{FOLDER}/{name}: a part ends with a newline and includes no other part')
        part = clean(name, part) if clean else part
        out.append(part if line.endswith('\n') else part[:-1])
    return ''.join(out)


# The page's <script id="source-kinds" type="application/json">: every kind of event and of message the app knows
# (machine/kinds.py), the to-do status groups (machine/todo_states.py), the services (machine/services.py) and voice
# input's languages (locale_prefs.LANGUAGE_TABLE), for the page's scripts to read instead of
# lists of their own. The same for every owner, so it's filled in here, where the demo and the tests get it too.
KINDS_MARK = '__SOURCE_KINDS__'


def _leaf(root, name, folder='machine'):
    """<folder>/<name>.py of the app in root, a leaf that imports none of the app; beside this file when root has none."""
    import importlib.util
    path = Path(root or ROOT) / folder / f'{name}.py'
    if not path.is_file():
        path = ROOT / folder / f'{name}.py'
    spec = importlib.util.spec_from_file_location(f'app_{folder or "root"}_{name}', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def todo_groups(module):
    """todo_states' named groups (ALL, OPEN, CLOSED, ...): every upper-case tuple of statuses."""
    return {name: list(value) for name, value in vars(module).items()
            if name.isupper() and isinstance(value, tuple) and value and set(value) <= set(module.ALL)}


def kinds_json(root=None):
    """machine/kinds.py, machine/todo_states.py and machine/services.py of the app in root as the page's JSON: {"kinds":
    {...}, "sends": {...}, "todo": {"CLOSED": [...], ...}, "services": {"gmail": {"short": "Email", ...}, ...}}. Read from that folder's own files (leaves with no imports), so a page
    assembled from another checkout gets that checkout's; a folder with only the page and its parts (a copy a test
    makes) gets the ones beside this file. "mic": voice input's languages, locale_prefs.mic_languages() ([code, name,
    BCP-47 tag], in the menu's order)."""
    kinds, states, services = _leaf(root, 'kinds'), _leaf(root, 'todo_states'), _leaf(root, 'services')
    mic = _leaf(root, 'locale_prefs').mic_languages()
    # </ can't end the script element early: no kind or name has one, and < keeps it so if one ever did
    return json.dumps({'kinds': kinds.page(), 'sends': kinds.SENDS, 'todo': todo_groups(states), 'services': services.page(),
                       'mic': mic}, separators=(',', ':'), sort_keys=True).replace('<', '\\u003c')


def assemble(root=None, page=None):
    """The dashboard page's source as served (before the service fills in __BASE__ and the like). root: the app's
    folder (default: this one); page: another dashboard.html to assemble instead (its parts beside it, in dashboard/)."""
    path = Path(page) if page else Path(root or ROOT) / PAGE
    return expand(path.read_text(encoding='utf-8'), path.parent / FOLDER).replace(KINDS_MARK, kinds_json(path.parent), 1)


def files(root=None):
    """dashboard.html and the parts it includes: what a change to the page's source changes."""
    root = Path(root or ROOT)
    return [root / PAGE] + [root / FOLDER / name for name in includes((root / PAGE).read_text(encoding='utf-8'))]


def assemble_split(root=None, clean=None):
    """(page, {group: script}): the page's source as assemble() gives it, without the LAZY parts, and each LAZY
    group's parts joined in the source's order. A .css part stays in the page without its lazy runs, in a style
    element of its own; the group's script starts by putting the whole part in there (see LAZY). clean(name, text) is
    each file's text to use instead, dashboard.html's and every part's: the service leaves the comments out
    (machine/web/comments.py)."""
    path = Path(root or ROOT) / PAGE
    group_of = {name: group for group, names in LAZY.items() for name in names}
    lazy, styles, out = {group: [] for group in LAZY}, {group: [] for group in LAZY}, []
    clean = clean or (lambda name, text: text)
    for line in re.split(r'(?<=\n)', clean(PAGE, path.read_text(encoding='utf-8'))):
        name = included(line.rstrip('\n'))
        if name in group_of and name.endswith('.css'):
            css = clean(name, (path.parent / FOLDER / name).read_text(encoding='utf-8'))
            out.append(f'</style><style data-lazy-css="{name}">\n' + LAZY_RUN.sub('', css) + '</style><style>\n')
            styles[group_of[name]].append([name, FENCE.sub('', css)])
        elif name in group_of:
            lazy[group_of[name]].append(expand(line if line.endswith('\n') else line + '\n', path.parent / FOLDER, clean=clean))
        else:
            out.append(line)
    for group, css in styles.items():
        if css:
            lazy[group].insert(0, 'for(const [n,c] of ' + json.dumps(css, ensure_ascii=False) + ')'
                               '{const s=document.querySelector(`style[data-lazy-css="${n}"]`);if(s)s.textContent=c}\n')
    return (expand(''.join(out), path.parent / FOLDER, clean=clean).replace(KINDS_MARK, kinds_json(path.parent), 1),
            {group: ''.join(parts) for group, parts in lazy.items()})
