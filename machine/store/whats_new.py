"""What's new: one small notice on the dashboard about bigger features and improvements (dashboard/
shell-whats-new.js). ENTRIES is a pool of candidates that ship here, with the code: nothing is fetched. A release adds
to the pool; it never pushes a notice by itself.

Once a day, in the owner's early morning (MORNING, local time), the Machine picks what to tell today (pick_step, run
by the daily worker): the top PICKED unseen candidates by weight, then the newest, from those dated after the day this
person finished getting started (no backlog) and within the last KEEP_DAYS days (older ones expire unseen). Nothing may
qualify: then there is no notice that day. The pick shows the next time the dashboard opens that day; what wasn't picked
stays in the pool for a later morning. What a person saw is kept on their Machine (the `whats_new` milestone), so it
never shows again, on any device.

Adding a candidate (CONTRIBUTING.md, What's new): only for something a person would want to be told about. Add it at the
top with a new id and the day it merges, then add its strings to the catalogs (scripts/i18n_extract.py --add).
`scripts/release.py cut` checks a release's new entries with problems() below.
- id: never changes and is never reused.
- date: the day it shipped (YYYY-MM-DD).
- weight: how much a person would care, 1 to 3 (3: a new thing most people will use; 2: a clear improvement to
  something they use; 1: a small change worth a line). It decides the order, so set it honestly.
- title: a few words. text: one or two short sentences: what changed and what the person can do now.
- who (optional): 'team' for something only someone in a Work Fleet can use, 'own-ai' when it doesn't apply to
  Included AI, 'hosted' for something only a Machine we host has, or 'own-computer' for something it doesn't have.
- model (optional): a main model's id without its provider (like 'gpt-6.2-sol'), or several, for something only Machines whose
  main model it is can use: the morning's pick leaves it out everywhere else (models.openclaw_model).
- flag (optional): a true or false config key (docs/configuration.md, like 'linkedin_sequences') the feature waits for:
  left out of the pick on a Machine where it is off.
- service (optional): a source that must be connected for the morning's pick, or 'messages': any mailbox or chat app.
- action (optional): {'label': the button, 'run': a command id of the dashboard's palette (dashboard/shell-keys.js
  ACTIONS, like 'go-routines'), or 'search' for Search}. tests/test_whats_new.py checks it exists.
- app (optional): 'assistant' for something only the Android app that can be the phone's digital assistant has. The Machine can't
  know that, so the page asks the phone (dashboard/shell-whats-new.js), and it takes no place from the others in a pick.
- feature (optional): the id of a feature in Try next's catalog (machine/app/try_next.py CATALOG) this entry is about,
  so Try next leaves it out for someone who already uses that feature. Only entries with one join Try next.
- art: the name of its picture in WN_ART (dashboard/shell-whats-new.js): a small drawing of the feature in the
  dashboard's own look, without words (CONTRIBUTING.md says how to draw one). Every new candidate has one; the cut
  refuses one without. (The dashboard still draws a plain stand-in for an entry that has none.)
- shot (optional): a real screenshot in place of the drawing, where it shows more: its alt text, one plain English line. The
  pictures are brand/news/<id>-light.webp and -dark.webp, made from the sandbox's made-up data by
  sandbox/whats_new_shots.mjs. The page in it is English, so every other language keeps the drawing. Take it and its
  pictures out once the entry is past KEEP_DAYS."""
import datetime as dt
import json
import re

import i18n
from machine import feature_flags, services
from models import INCLUDED, openclaw_model
from timeutil import local_day, local_tz, now

MESSAGES = (*services.of(group=services.MAIL), *services.of(group=services.CHAT))  # 'messages'
ENTRIES = [
    {'id': 'telegram-one-press', 'date': '2027-01-03', 'weight': 3, 'flag': 'telegram_shared', 'open': 'telegram', 'title': 'The Machine in Telegram, in one press',
     'text': 'Press Connect in Settings, Notifications, then Start in Telegram. Your to-dos come there, and you can ask anything. No bot to make.',
     'action': {'label': 'Open Notifications', 'run': 'go-settings-notify'}, 'art': 'slackreply'},
    {'id': 'show-there', 'date': '2027-01-02', 'weight': 2, 'flag': 'hand_over', 'title': 'Show it on your other device',
     'text': 'Say “show that on my computer” or “put it on my phone”. Open The Machine there and it’s on the screen.',
     'action': {'label': 'Open the chat', 'run': 'talk'}, 'art': 'chats'},
    {'id': 'todo-event-invite', 'date': '2027-01-01', 'weight': 2, 'service': 'calendar', 'title': 'Bring someone along from a to-do',
     'text': 'An event on a to-do has an Invite field now. On a personal one, whoever you usually take along is one tap. Google mails them once you add it.',
     'action': {'label': 'Open Calendar', 'run': 'go-calendar'}, 'art': 'calsteps'},
    {'id': 'ask-connect', 'date': '2027-01-01', 'weight': 2, 'flag': 'ask_connect', 'title': 'Just ask, and connect on the spot',
     'text': 'When I need your calendar or another source for an answer, the button is right there. Once it’s connected, I answer by myself.',
     'action': {'label': 'Open the chat', 'run': 'talk'}, 'art': 'chats'},
    {'id': 'answer-parts', 'date': '2027-01-01', 'weight': 2, 'flag': 'answer_parts', 'title': 'Change my answer until it’s right',
     'text': 'Ask when you can meet or what to do first, then say “remove the second” or tap to pick. I book and send nothing until you say so.',
     'action': {'label': 'Open the chat', 'run': 'talk'}, 'art': 'chats'},
    {'id': 'chat-reactions', 'date': '2027-01-01', 'weight': 2, 'flag': 'chat_reactions', 'title': 'React to my messages',
     'text': 'Click or tap what I wrote in Chat and pick an emoji. If I asked you something, that’s your answer. I react to yours too.',
     'action': {'label': 'Open the chat', 'run': 'talk'}, 'art': 'rxpick'},
    {'id': 'robot-invites', 'date': '2027-01-01', 'weight': 2, 'flag': 'robot_invites', 'title': 'I raise my hand when it’s ready',
     'text': 'When something you asked for is done, I raise my hand on your computer and say what I found. Show me opens it in Chat.',
     'action': {'label': 'Open the chat', 'run': 'talk'}, 'art': 'desktop'},
    {'id': 'chat-camera', 'date': '2027-01-01', 'weight': 2, 'flag': 'main_chat', 'title': 'Take photos right in the chat',
     'text': 'On your phone, tap + next to the message box for the camera, your photos and your files.',
     'action': {'label': 'Open the chat', 'run': 'talk'}, 'art': 'chats'},
    {'id': 'voice-codex', 'date': '2027-01-01', 'weight': 3, 'flag': 'voice_codex', 'title': 'Talk on your ChatGPT plan',
     'text': 'Tap the wave in Chat and we talk. It uses the ChatGPT plan you already have, so there’s nothing to pay per minute.',
     'action': {'label': 'Open the chat', 'run': 'talk'}, 'art': 'talk'},
    {'id': 'robot-alive', 'date': '2027-01-01', 'weight': 2, 'flag': 'robot_alive', 'title': 'I look at what we’re talking about',
     'text': 'In Talk I look at the draft that waits for you, and up at you when you interrupt me. Tap me and I blink.',
     'action': {'label': 'Open the chat', 'run': 'talk'}, 'art': 'moods'},
    {'id': 'robot-moods', 'date': '2027-01-01', 'weight': 2, 'flag': 'robot_moods', 'title': 'See what I’m doing when we talk',
     'text': 'In Talk I listen while you speak, pick up my wrench when I’m working on it, and show a check when it’s done. On a to-do, you see me ask when I need you.',
     'action': {'label': 'Open the chat', 'run': 'talk'}, 'art': 'moods'},
    {'id': 'main-chat', 'date': '2026-12-31', 'weight': 3, 'flag': 'main_chat', 'title': 'Chat for everything',
     'text': 'Ask me anything or tell me what to do, typed or out loud. It goes on where you left off, and nothing goes out without your OK.',
     'action': {'label': 'Open the chat', 'run': 'talk'}, 'art': 'chats'},
    {'id': 'android-assistant', 'date': '2026-12-31', 'weight': 2, 'flag': 'android_assistant', 'app': 'assistant', 'title': 'Talk from any app on Android',
     'text': 'Pick The Machine as your phone’s digital assistant app in Settings, General. Then swipe in from a corner or hold the power button, and we talk.',
     'art': 'talk'},
    {'id': 'add-while-i-work', 'date': '2026-12-31', 'weight': 2, 'flag': 'steering', 'model': ('gpt-6.1-terra', 'gpt-6.2-sol'), 'title': 'Add something while I work',
     'text': 'Thought of something while I’m on a to-do? Write it in its chat. I read it before my next step and carry on with what I have.', 'art': 'addwhile'},
    {'id': 'ask-time-and-chats', 'date': '2026-12-31', 'weight': 2, 'service': 'messages', 'title': 'Ask about a time, or a chat',
     'text': 'Ask “what did Sam want for Christmas?” or “what time did they say?” in Search. I look in the right weeks, and read the lines around it in the chat.', 'art': 'chats'},
    {'id': 'how-do-you-know', 'date': '2026-12-31', 'weight': 2, 'flag': 'detail_sources', 'title': 'How do you know this?',
     'text': 'Press a detail on someone’s page, like their title or birthday, and I say where I got it. Press Not right, and it won’t come back.',
     'action': {'label': 'Try it', 'run': 'go-people'}, 'art': 'profile', 'shot': 'A job title on someone’s page, and under it the email signature and other sources it came from'},
    {'id': 'email-signatures', 'date': '2026-12-31', 'weight': 1, 'flag': 'signatures', 'service': 'messages', 'title': 'Details from email signatures',
     'text': 'Titles, phone numbers and addresses from people’s own signatures are now on their page. What colleagues share is on their organization’s.', 'art': 'profile'},
    {'id': 'who-can-introduce-you', 'date': '2026-12-31', 'weight': 1, 'flag': 'people_known', 'title': 'Who can introduce you',
     'text': 'On a company’s page you now see whom you know there. If that’s nobody, you see who could introduce you.', 'art': 'profile'},
    {'id': 'doubles-merge', 'date': '2026-12-31', 'weight': 1, 'flag': 'people_doubles', 'title': 'Doubles merge themselves',
     'text': 'When two contacts are certainly the same person, I make them one. Undo on their page puts everything back where it was.', 'art': 'profile'},
    {'id': 'morning-story', 'date': '2026-12-30', 'weight': 2, 'flag': 'morning_story', 'title': 'Your morning digest as a story',
     'text': 'Open your morning digest in To-dos and read your day as a short story, or tap Listen. The list is still under it.',
     'art': 'opened'},
    {'id': 'delete-connection-data', 'date': '2026-12-29', 'weight': 1, 'title': 'Delete what an account brought in',
     'text': 'Done with an old mailbox or chat app? Under Connections, Delete data takes out its messages, its to-dos and what I learned only there. It first says what goes.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'lessnoise'},
    {'id': 'silent-stops', 'date': '2026-12-28', 'weight': 1, 'title': 'You hear it when something stops',
     'text': 'If your phone or Mac goes silent, a skill switches itself off or LinkedIn is only partly read, you get one message that says since when.', 'art': 'mail'},
    {'id': 'talk-gpt-live', 'date': '2026-12-28', 'weight': 3, 'who': 'hosted', 'flag': 'talk_live_hosted', 'title': 'Talk to me like to a person',
     'text': 'Talk runs on GPT-Live, OpenAI’s live voice model. I listen while I speak, so cut in and I stop. Pause to think and I wait. It sounds far more natural.',
     'action': {'label': 'Start Talk', 'run': 'talk'}, 'art': 'talk'},
    {'id': 'faster-search-do-it', 'date': '2026-12-28', 'weight': 2, 'service': 'messages', 'title': 'Faster answers, faster Do it',
     'text': 'Search finds messages for a whole question much faster, also in a big mailbox. Do it starts sooner and looks several things up at once.',
     'action': {'label': 'Open Search', 'run': 'search'}, 'art': 'mail'},
    {'id': 'bill-other-account', 'date': '2026-12-28', 'weight': 2, 'service': 'messages', 'title': 'A bill with another bank account',
     'text': 'When a bill asks you to pay to another bank account than that sender gave before, its to-do says so first. Check with them before you pay.', 'art': 'bill'},
    {'id': 'telegram-own-bot', 'date': '2026-12-28', 'weight': 2, 'title': 'Ask me anything on Telegram',
     'text': 'Do your to-dos come on Telegram? Give me a bot of my own there, under Settings, Notifications. Then ask me anything, by text, voice or photo.',
     'action': {'label': 'Open Notifications', 'run': 'go-settings-notify'}, 'art': 'chats'},
    {'id': 'watch-face', 'date': '2026-12-28', 'weight': 2, 'service': 'android', 'title': 'Me on your watch face',
     'text': 'Got a watch with Wear OS 6? Get The Machine on Google Play there and pick my watch face. I wave when you raise your wrist and count what needs you.', 'art': 'face'},
    {'id': 'search-console-sites', 'date': '2026-12-28', 'weight': 2, 'who': 'own-computer', 'service': 'search_console', 'title': 'All your sites in Search Console',
     'text': 'Follow as many sites as you like. Open Search Console under Details, press Change next to Sites and tick them. No need to sign in again.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'sites'},
    {'id': 'claude-opus-5-6', 'date': '2026-12-28', 'weight': 1, 'model': 'claude-opus-5-6', 'title': 'Now on Claude Opus 5.6',
     'text': 'Claude Opus 5.6 does your work now. If you were on Opus 5.5, I switched by myself. Want 5.5 back? Pick it in Settings, Model.',
     'action': {'label': 'Open Model settings', 'run': 'go-settings-model'}, 'art': 'sol'},
    {'id': 'plan-limit-waits', 'date': '2026-12-28', 'weight': 1, 'who': 'own-ai', 'title': 'At your plan’s limit, I wait',
     'text': 'When your ChatGPT or Claude plan is at its limit, what you asked for stays in place. Its to-do says why it waits, and I go on once there’s room.', 'art': 'ontime'},
    {'id': 'calendar-steps', 'date': '2026-12-28', 'weight': 1, 'who': 'own-computer', 'service': 'calendar', 'title': 'Many events, one press',
     'text': 'Ask me to put a whole schedule in your Google calendar. Up to 12 changes are one list with one button, and only what fails is tried again.', 'art': 'calsteps'},
    {'id': 'trakkr-sign-in', 'date': '2026-12-28', 'weight': 1, 'title': 'Connect Trakkr without a key',
     'text': 'Sign in with Trakkr on any of its paid plans, no API key needed. Then ask me how often AI answers name your brand.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'connect'},
    {'id': 'linkedin-sequence-stops', 'date': '2026-12-28', 'weight': 1, 'flag': 'linkedin_sequences', 'service': 'linkedin', 'title': 'When a LinkedIn sequence stops',
     'text': 'A sequence that can’t reach LinkedIn tries again by itself. If it has to pause, you get a to-do that says why, with the button that fixes it.', 'art': 'liseq'},
    {'id': 'linkedin-catch-up', 'date': '2026-12-28', 'weight': 2, 'flag': 'linkedin_catch_up', 'service': 'linkedin', 'title': 'When someone you know changes jobs',
     'text': 'LinkedIn says when people change jobs or have a birthday. For someone you’re really in touch with, you get a to-do with a short draft.', 'art': 'profile'},
    {'id': 'known-about-tidy', 'date': '2026-12-28', 'weight': 1, 'flag': 'people_facts_sorted', 'title': 'What I know about someone, tidier',
     'text': 'On someone’s page, allergies and diets now come first and doubles are gone. If two facts can’t both be true, one press says which is right.', 'art': 'profile'},
    {'id': 'ask-from-connected-ai', 'date': '2026-12-28', 'weight': 2, 'title': 'Ask me from Claude or ChatGPT',
     'text': 'Ask your connected AI “when does my brother land?” and it passes the question to me. I look through what it may see and answer with the sources.', 'art': 'chats'},
    {'id': 'chat-plans', 'date': '2026-12-28', 'weight': 2, 'flag': 'chat_plans', 'service': 'calendar', 'title': 'Plans from your chats',
     'text': 'Agreed on something in a chat? I offer it for your calendar. It’s only added when you press Add to calendar.', 'art': 'meeting'},
    {'id': 'spam-by-itself', 'date': '2026-12-28', 'weight': 2, 'flag': 'spam_auto', 'service': 'messages', 'title': 'Obvious spam goes by itself',
     'text': 'Spam cleanup moves obvious spam to your spam folder and only asks about the rest. Its card in Routines lists each one, with Not spam to bring it back.',
     'action': {'label': 'Try it', 'run': 'go-routines'}, 'art': 'mail', 'shot': 'Spam cleanup in Routines: a mail it moved to spam, with Not spam next to it'},
    {'id': 'recap-short', 'date': '2026-12-28', 'weight': 1, 'service': 'messages', 'title': 'Your week in 20 seconds',
     'text': 'The weekly recap is now one short message: how the week went, what needs you and what is next. Tap it for the whole week.', 'art': 'meeting'},
    {'id': 'source-stopped', 'date': '2026-12-28', 'weight': 2, 'service': 'messages', 'title': 'A source that stops tells you',
     'text': 'When Gmail or another source needs you to sign in again, you get one message that says since when nothing new came in. It opens the right Reconnect.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'mail'},
    {'id': 'slack-threads', 'date': '2026-12-28', 'weight': 2, 'service': 'slack', 'title': 'Slack threads look like threads',
     'text': 'Replies stand under the message they answer, and the box shows where you write. Delete a recent message in Slack and it goes here too.', 'art': 'chats'},
    {'id': 'school-days', 'date': '2026-12-28', 'weight': 2, 'flag': 'school_days', 'service': 'messages', 'title': 'School closed? You’ll know in time',
     'text': 'When mail from school or a club mentions a day off or a trip, it’s in your Calendar. On a work day, you get a to-do too.', 'art': 'meeting'},
    {'id': 'trip-line', 'date': '2026-12-28', 'weight': 2, 'flag': 'trip_line', 'service': 'messages', 'title': 'Your next trip, above your to-dos',
     'text': 'From a week before you leave, one line shows your trip: nights without a stay, tomorrow’s flight and seat, or a time that changed. Tap it for the whole trip.',
     'action': {'label': 'Try it', 'run': 'go-calendar'}, 'art': 'meeting', 'shot': 'A line above the to-dos: Lisbon trip, Sunday to Wednesday'},
    {'id': 'from-openclaw', 'date': '2026-12-28', 'weight': 1, 'who': 'own-computer', 'title': 'Use me from OpenClaw',
     'text': 'You can ask your own OpenClaw about your to-dos, people and routines. Connect it under Settings, Apps: one command, with skills that tell it when to ask me.', 'art': 'chats'},
    {'id': 'snooze-until-reply', 'date': '2026-12-27', 'weight': 2, 'service': 'messages', 'title': 'Snooze until they reply',
     'text': 'Nothing to do until someone answers? Press Snooze and pick When they reply. The to-do comes back when their message arrives.', 'art': 'snoozereply'},
    {'id': 'invite-from-todo', 'date': '2026-12-27', 'weight': 2, 'who': 'own-computer', 'service': 'calendar', 'title': 'Invite people from a to-do',
     'text': 'Ask “put it on Thursday at 3 and invite Sam” on your own Google calendar. You see every guest first, and invitations go out when you approve.',
     'art': 'meeting'},
    {'id': 'documents-find-their-project', 'date': '2026-12-27', 'weight': 2, 'flag': 'docs_by_meaning', 'title': 'Notes find their project',
     'text': 'A note or document that never names its project can now show on that project’s page, with why. I don’t find them all. Press Take off if one is wrong.', 'art': 'files'},
    {'id': 'read-google-docs', 'date': '2026-12-27', 'weight': 2, 'who': 'own-computer', 'service': 'gmail', 'title': 'Read my Google Docs',
     'text': 'If your Google sign-in already reaches your Drive, press Read my Google Docs in Docs and files. I then know what’s in them.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'files'},
    {'id': 'calls-and-chats-by-name', 'date': '2026-12-27', 'weight': 1, 'service': 'messages', 'title': 'Calls once, chats by name',
     'text': 'A call shows once, also after you switch phones. A chat’s name goes on its older messages too, and a WhatsApp poll vote says what was voted.',
     'art': 'chats'},
    {'id': 'draft-as-written', 'date': '2026-12-26', 'weight': 1, 'flag': 'own_loop', 'title': 'See a longer draft being written',
     'text': 'When I write a longer draft, you see it grow in the to-do and its chat. The Send button comes once it’s done and checked.', 'art': 'writing'},
    {'id': 'draft-stays', 'date': '2026-12-26', 'weight': 2, 'title': 'Your draft stays while we talk',
     'text': 'Snooze a to-do, turn it into a routine or ask me something: the draft that was ready is still there. I take it off when you say you don’t want it.', 'art': 'opened'},
    {'id': 'robot-at-work', 'date': '2026-12-25', 'weight': 1, 'flag': 'robot_at_work', 'title': 'See me at work',
     'text': 'While I prepare a to-do, you see me read, type or think beside it, with what I’m doing.', 'art': 'aiwork'},
    {'id': 'drive-changes', 'date': '2026-12-25', 'weight': 2, 'service': 'docs', 'title': 'File it in Google Drive',
     'text': 'I can suggest filing something in Google Drive, with a button. You see where it goes and who can open it. Ask me yourself, and I can do it directly.',
     'art': 'files'},
    {'id': 'routines-on-time', 'date': '2026-12-25', 'weight': 2, 'title': 'Routines start on time',
     'text': 'A routine set for 10:00 now starts at 10:00, also when I’m busy checking your messages. Two at the same time run one after the other.',
     'action': {'label': 'Open Routines', 'run': 'go-routines'}, 'art': 'ontime'},
    {'id': 'analytics-connections', 'date': '2026-12-24', 'weight': 1, 'title': 'Rankshift and Trakkr, under Analytics',
     'text': 'Connect Rankshift or Trakkr, then ask in chat how often AI answers mention your brand, next to your competitors.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'connect'},
    {'id': 'docs-between-you', 'date': '2026-12-24', 'weight': 2, 'service': 'messages', 'title': 'The documents between you',
     'text': 'A person, organization or project now lists the files and links in your messages with them, from Google Docs to PDFs, and your notes about them.',
     'action': {'label': 'Open People', 'run': 'go-people'}, 'art': 'files'},
    {'id': 'voice-notes-included', 'date': '2026-12-23', 'weight': 2, 'flag': 'whatsapp_voice_included', 'service': 'whatsapp', 'title': 'WhatsApp voice notes, written out',
     'text': 'Turn on Read photos and voice notes for WhatsApp, and I write down what a voice note says.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'voicenote'},
    {'id': 'routines-by-asking', 'date': '2026-12-23', 'weight': 3, 'title': 'Ask me to repeat it',
     'text': 'Say “do this every Wednesday” or “keep an eye on it” in any chat and I make it a routine. New drafts wait for your Send.',
     'action': {'label': 'Open Routines', 'run': 'go-routines'}, 'art': 'repeat'},
    {'id': 'ask-by-role', 'date': '2026-12-23', 'weight': 2, 'title': 'Ask about “my accountant”',
     'text': 'Ask Search “what did my accountant ask for?”. It knows who that is from What they are to you on their page, in any language.',
     'action': {'label': 'Open Search', 'run': 'search'}, 'art': 'askrole'},
    {'id': 'phone-chats-people', 'date': '2026-12-23', 'weight': 1, 'service': 'android', 'title': 'Messenger chats count too',
     'text': 'When your Android phone shows a Messenger or Instagram message, I match it by full name to the person who wrote it, in your Graph and on your to-dos.',
     'art': 'chats'},
    {'id': 'days-ahead', 'date': '2026-12-23', 'weight': 2, 'service': 'calendar', 'title': 'Drafts that know your calendar',
     'text': 'When a message asks about Friday at 11 or next week, I look at your calendar before I start writing. So I say yes to a taken time far less often.',
     'art': 'meeting'},
    {'id': 'draft-before-slack', 'date': '2026-12-23', 'weight': 2, 'title': 'Your draft shows right away',
     'text': 'When you press Do it, I show the draft while I still check Slack. If something there changes it, I update it, unless you already edited or sent it.',
     'art': 'chats'},
    {'id': 'draft-on-open', 'date': '2026-12-23', 'weight': 2, 'flag': 'draft_on_open', 'title': 'The draft is there when you open it',
     'text': 'Open a to-do that waits for your reply and I write the draft right away. You read it, change it and send it yourself.',
     'art': 'opened'},
    {'id': 'graph-describe', 'date': '2026-12-22', 'weight': 2, 'title': 'Find people by describing them',
     'text': 'Type “customers in London I haven’t spoken to since summer” in the Graph’s search, and I set the filters. Works for organizations and projects too.',
     'action': {'label': 'Open People', 'run': 'go-people'}, 'art': 'describe'},
    {'id': 'teammate-in-touch', 'date': '2026-12-22', 'weight': 2, 'title': 'See when a teammate just wrote',
     'text': 'About to write to a client a teammate emailed or met this week? A line over the message box says so. Tap it to read what they shared.',
     'who': 'team', 'art': 'teammate'},
    {'id': 'chat-quotes', 'date': '2026-12-21', 'weight': 2, 'title': 'Replies show what they answer',
     'text': 'A chat reply that quotes a message now shows it on top, as in WhatsApp. Tap it to go to that message.',
     'art': 'chats'},
    {'id': 'inbox-work-by-meaning', 'date': '2026-12-21', 'weight': 2, 'title': 'Work chats under Work',
     'text': 'The Inbox now sorts each conversation by what it’s about, so a work chat on WhatsApp shows under Work. Move one in its ⋮ menu.',
     'art': 'inbox'},
    {'id': 'goal-experiments', 'date': '2026-12-21', 'weight': 2, 'flag': 'goal_experiments', 'title': 'Test what gets you named by AI',
     'text': 'Tick Run experiments on a goal. I find where AI names competitors and not you, write pages to test, and tell you what came of it.',
     'art': 'goals'},
    {'id': 'what-changed-every-channel', 'date': '2026-12-20', 'weight': 2, 'flag': 'what_changed', 'title': 'What changed? reads your chats too',
     'text': 'A new WhatsApp or Slack message that changes an older email, or the other way around, now gets a to-do. Work and Personal stay apart.',
     'action': {'label': 'Open Routines', 'run': 'go-routines'}, 'art': 'chats'},
    {'id': 'care-every-channel', 'date': '2026-12-20', 'weight': 1, 'flag': 'goals', 'title': 'Take care of this sees every channel',
     'text': 'A goal you hand over now follows all your mail and chats on its side, Work or Personal. No source to pick.',
     'art': 'goals'},
    {'id': 'try-next', 'date': '2026-12-19', 'weight': 2, 'title': 'Something to try, now and then',
     'text': 'Every few days at most, one feature that fits how you work shows at the top of To-dos. Turn it off in Settings, General.',
     'action': {'label': 'Open Settings', 'run': 'go-settings-general'}, 'art': 'todosections'},
    {'id': 'already-replied-note', 'date': '2026-12-19', 'weight': 2, 'title': 'Replied once, not twice',
     'text': 'A reply to an email you already answered now says Already replied, with when and a link to that to-do, before you send again.',
     'art': 'ticks'},
    {'id': 'already-done-note', 'date': '2026-12-19', 'weight': 1, 'title': 'Done once, not twice',
     'text': 'A payment, booking or event your Machine already did from another to-do now says Already done before you confirm it again.',
     'art': 'ticks'},
    {'id': 'private-todo-files', 'date': '2026-12-19', 'weight': 1, 'title': 'Private files on a to-do',
     'text': 'Ask a connected AI to save a screenshot to a to-do. It stays out of outgoing email.',
     'art': 'files'},
    {'id': 'zzz-night-sky', 'date': '2026-12-19', 'weight': 2, 'title': 'Catch the Zzz under the stars',
     'text': 'When you’re all caught up, poke the sleeping robot and play Catch the Zzz under a night sky.',
     'art': 'lessnoise'},
    {'id': 'skills-in-learning', 'date': '2026-12-18', 'weight': 2, 'title': 'Skills moved to Learning',
     'text': 'Skills now sit next to what your Machine learned, under Learning. Everything works as before.',
     'action': {'label': 'Open Skills', 'run': 'go-skills'}, 'art': 'learn'},
    {'id': 'whatsapp-tag-members', 'date': '2026-12-18', 'weight': 2, 'service': 'whatsapp', 'title': 'Tag people in groups',
     'text': 'Type @ in a WhatsApp group to pick a member. They get a real tag, like one from your phone.',
     'art': 'chats'},
    {'id': 'chat-mentions-by-name', 'date': '2026-12-18', 'weight': 1, 'service': 'whatsapp', 'title': 'Tags show names',
     'text': 'When someone is tagged in a WhatsApp or Signal group, the message now shows their name instead of a number.',
     'art': 'chats'},
    {'id': 'holiday-look', 'date': '2026-12-18', 'weight': 3, 'title': 'A holiday look',
     'text': 'Until early January, snow falls on the dashboard and the robot wears a Santa hat. Turn it off in Settings, This device.',
     'art': 'todosections'},
    {'id': 'calm-wash-look', 'date': '2026-12-18', 'weight': 3, 'title': 'A softer look',
     'text': 'A still wash of color now sits behind the app, with your to-dos on top. Everything is where it was.',
     'art': 'todosections'},
    {'id': 'web-form-do-it', 'date': '2026-12-18', 'weight': 1, 'title': 'Forms done for you',
     'text': 'A to-do that fills in a web form now has Do it: your Machine fills in the page and submits it after your tap.',
     'art': 'formfill'},
    {'id': 'calmer-todo-cards', 'date': '2026-12-18', 'weight': 2, 'title': 'Calmer to-dos',
     'text': 'Each to-do’s line shows what you act on and when it came in. Its area is under Details, and longer text ends in “…” with Show more.',
     'art': 'lessnoise'},
    {'id': 'fleet-costs-in-app', 'date': '2026-12-18', 'weight': 1, 'title': 'Fleet costs in the app',
     'text': 'On a hosted Machine, see what a Fleet costs, start one or leave one right in the Fleet tab.',
     'action': {'label': 'Open Fleet', 'run': 'go-fleet'}, 'art': 'profile'},
    {'id': 'hosted-account-in-app', 'date': '2026-12-18', 'weight': 2, 'who': 'hosted', 'title': 'Export and sign-in in Settings',
     'text': 'Export everything from Settings, General. Rename or remove passkeys, phones and app sign-ins, and change your address, in Settings, Account.',
     'action': {'label': 'Open Account', 'run': 'go-settings-account'}, 'art': 'logins'},
    {'id': 'slack-bot-your-tools', 'date': '2026-12-18', 'weight': 2, 'flag': 'slack_bot', 'title': 'The Machine in Slack knows your to-dos',
     'text': 'Ask it what’s on your list or your calendar today, or to snooze or finish a to-do. Hello and thanks get an answer right away.',
     'art': 'slackreply'},
    {'id': 'fleet-settings-in-app', 'date': '2026-12-18', 'weight': 2, 'who': 'team', 'title': 'Fleet settings in the Fleet tab',
     'text': 'Owners and admins switch security, company sign-in and more under Manage, and see who left and the Fleet’s activity.',
     'action': {'label': 'Open Fleet', 'run': 'go-fleet'}, 'art': 'profile'},
    {'id': 'connected-ai-todo-work', 'date': '2026-12-17', 'weight': 2, 'title': 'More ways to work on to-dos with your AI',
     'text': 'Ask a connected AI to add a private note, hand a to-do to Codex or Claude Code, or check how a run went.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'aiwork'},
    {'id': 'connected-ai-message-search', 'date': '2026-12-17', 'weight': 2, 'title': 'Find messages in connected AIs',
     'text': 'Ask your connected AI to search messages by account, sender, recipient or date. Exact matches come first.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'mail'},
    {'id': 'new-model-picker-versions', 'date': '2026-12-17', 'weight': 2, 'who': 'own-ai', 'title': 'New models in the picker',
     'text': 'When your AI plan gets a newer version of a model, your Machine can add it to the picker. Your current choice stays the same.',
     'action': {'label': 'Open Model settings', 'run': 'go-settings-model'}, 'art': 'picker'},
    {'id': 'project-board-next', 'date': '2026-12-17', 'weight': 2, 'title': 'See what’s next on your boards',
     'text': 'Booked calls appear on their projects. When two projects look like the same work, you can merge them or keep both.',
     'action': {'label': 'Open Projects', 'run': 'go-projects'}, 'art': 'files'},
    {'id': 'connected-ai-send', 'date': '2026-12-17', 'weight': 2, 'flag': 'ai_apps', 'title': 'Send a draft from your AI chat',
     'text': 'Turn on Send when I say so for a connected AI. After it shows or reads a ready email to you, ask it to send. You can undo it until sending starts.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'draftoptions'},
    {'id': 'linkedin-sequences', 'date': '2026-12-17', 'weight': 2, 'flag': 'linkedin_sequences', 'service': 'linkedin',
     'title': 'Set up LinkedIn follow-ups',
     'text': 'Set up a series of invites and messages on your LinkedIn connection. Nothing goes out until you approve the sequence.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'liseq'},
    {'id': 'linkedin-files', 'date': '2026-12-17', 'weight': 1, 'service': 'linkedin',
     'title': 'Attachments in LinkedIn messages',
     'text': 'See the files, photos, videos, and voice messages that came with a LinkedIn message. Select an attachment to open the conversation in LinkedIn.',
     'art': 'files'},
    {'id': 'goals', 'date': '2026-12-16', 'weight': 2, 'flag': 'goals', 'title': 'Goals in What I’ve learned',
     'text': 'Add a goal or confirm one The Machine finds in your messages. To-dos that help a confirmed goal can show up sooner.',
     'action': {'label': 'Open What I’ve learned', 'run': 'go-learning'}, 'art': 'goals'},
    {'id': 'connected-ai-setup', 'date': '2026-12-16', 'weight': 2, 'flag': 'ai_setup', 'title': 'Set up from your connected AI',
     'text': 'Ask your connected AI what’s connected or for a link to add a source. It can suggest routines and settings for you to approve.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'connect'},
    {'id': 'connected-ai-your-day', 'date': '2026-12-16', 'weight': 2, 'flag': 'ai_calendar', 'title': 'Ask your AI about your day',
     'text': 'Ask your connected AI what’s on your calendar and who you’re meeting, or say “read me my brief” to hear your morning summary.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'brief'},
    {'id': 'linkedin-send-reactions', 'date': '2026-12-16', 'weight': 2, 'flag': 'linkedin_reactions', 'service': 'linkedin',
     'title': 'React to LinkedIn messages',
     'text': 'Hover over a LinkedIn message or press and hold it to send an emoji reaction right from The Machine.',
     'art': 'rxpick'},
    {'id': 'phone-conversation-preview', 'date': '2026-12-16', 'weight': 2, 'title': 'See messages your phone already showed',
     'text': 'When Android shows a new LinkedIn, X, or Teams message, its preview can appear in the conversation while The Machine gets the full message.',
     'art': 'inboxhistory'},
    {'id': 'ticktick', 'date': '2026-12-16', 'weight': 2, 'title': 'TickTick',
     'text': 'Connect TickTick to bring in your tasks and see your to-dos there. Mark a task done in either place and it syncs to the other.',
     'art': 'taskimport'},
    {'id': 'connected-ai-todo-sections', 'date': '2026-12-16', 'weight': 2,
     'title': 'To-do cards in Claude and ChatGPT',
     'text': 'Ask your connected AI for your to-dos and they show as cards. Press Do it, mark one done, or undo, right in the chat.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'todosections'},
    {'id': 'inbox-search', 'date': '2026-12-16', 'weight': 2, 'title': 'Search in the Inbox',
     'text': 'Find a conversation by name or by words in its messages, even when it’s snoozed or done. Select the search icon in the Inbox.',
     'art': 'mail'},
    {'id': 'todos-top', 'date': '2026-12-16', 'weight': 2, 'title': 'A calmer top of To-dos',
     'text': 'The counters and the last check are one line now. When more than three extras come together, one row names them; tap one to open it.',
     'art': 'lessnoise'},
    {'id': 'browser-prepare', 'date': '2026-12-15', 'weight': 2, 'title': 'Browser history can help prepare to-dos',
     'text': 'Matching browser history can help prepare to-dos after you accept the new notice. Turn it off in Connections under Use it to prepare to-dos.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'watch'},
    {'id': 'ai-add-people', 'date': '2026-12-15', 'weight': 1, 'title': 'Add people from your AI',
     'text': 'Met someone? Tell Claude or ChatGPT, and an AI with Read & edit adds them to your Graph with their company and details. You can undo it in Activity.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'connect'},
    {'id': 'go-through-keyboard', 'date': '2026-12-15', 'weight': 2, 'title': 'Go through from the keyboard',
     'text': 'Go through now has Not needed (N) and Back (←), and Z undoes. Press O to start. Ctrl+Enter sends from the send dialog.',
     'action': {'label': 'Go through', 'run': 'go-through'}, 'art': 'brief'},
    {'id': 'skill-run-when', 'date': '2026-12-15', 'weight': 2, 'title': 'Run a skill when something happens',
     'text': 'Press Run when… on a skill and say what starts it, like a customer reporting a bug. Try it on a past message first; nothing is sent.',
     'action': {'label': 'Open Skills', 'run': 'go-skills'}, 'art': 'learn'},
    {'id': 'linkedin-personal-line', 'date': '2026-12-15', 'weight': 1, 'flag': 'linkedin_sequences', 'service': 'linkedin',
     'title': 'A personal line in LinkedIn sequences',
     'text': 'Give each person a line of their own in the invite note or a message. People shows each message as it will go out.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'chats'},
    {'id': 'intercom-reply-files', 'date': '2026-12-15', 'weight': 2, 'title': 'Files on Intercom replies',
     'text': 'A reply in Intercom can now carry files, like a PDF a customer asked for. Open them on the draft before you press Send.',
     'art': 'files'},
    {'id': 'ai-meeting-notes', 'date': '2026-12-15', 'weight': 2, 'title': 'Your AI can read your meeting notes',
     'text': 'An AI you gave Messages now also reads and searches your meeting notes. Ask it what was decided, or who does what. It never gets transcripts.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'meeting'},
    {'id': 'imessage-mac', 'date': '2026-12-14', 'weight': 2, 'title': 'iMessage from your Mac',
     'text': 'Your iMessage and SMS chats can come in from Messages on your Mac, with replies sent after your OK.',
     'action': {'label': 'Add a connection', 'run': 'add-connection'}, 'art': 'connect'},
    {'id': 'meeting-notes-with-context', 'date': '2026-12-14', 'weight': 2, 'title': 'Meeting notes, checked',
     'text': 'Every meeting with notes or a transcript gets The Machine’s own notes too, with names fixed and numbers checked against the shared deck.',
     'art': 'meeting'},
    {'id': 'fireflies-connector', 'date': '2026-12-14', 'weight': 1, 'title': 'Fireflies meeting notes',
     'text': 'Connect Fireflies and its summaries and transcripts show on the right meeting in your Calendar, for to-dos and follow-ups.',
     'action': {'label': 'Connect Fireflies', 'run': 'go-connections'}, 'art': 'meeting'},
    {'id': 'fewer-needless-todos', 'date': '2026-12-14', 'weight': 2, 'title': 'Fewer needless to-dos',
     'text': 'Chats you’ve answered, support chats your team handles, and pitches nobody asked for stay off your list; reply to-dos close when your answer comes in.',
     'art': 'lessnoise'},
    {'id': 'nightly-update-watch', 'date': '2026-12-14', 'weight': 1, 'title': 'Updates on your own computer',
     'text': 'A Mac running The Machine now updates itself each night too. If an update fails or falls a week behind, a to-do says why.',
     'art': 'kept'},
    {'id': 'ranked-drafts', 'date': '2026-12-14', 'weight': 2, 'title': 'Drafts for your top to-dos',
     'text': 'Your Machine keeps the top to-dos ready when usage allows. It prepares more in order when you open the dashboard. Work you ask for goes first.',
     'art': 'taskactions'},
    {'id': 'fast-browser', 'date': '2026-12-14', 'weight': 2, 'title': 'Quicker forms in Do it',
     'text': 'Do it now fills in forms and goes through wizards faster, with a quick model doing the clicks. It still stops before anything is sent or paid.',
     'art': 'formfill'},
    {'id': 'draft-response-options', 'date': '2026-12-13', 'weight': 2, 'title': 'A second approach when it helps',
     'text': 'Some drafts come with another approach you can read and use. Ask for changes can also suggest edits that fit the draft.',
     'art': 'draftoptions'},
    {'id': 'todo-explanations', 'date': '2026-12-13', 'weight': 1, 'title': 'Why a to-do was prepared that way',
     'text': 'Some prepared to-dos explain a choice. Tap the note to see the earlier message or what your Machine learned.',
     'art': 'explain'},
    {'id': 'done-counters', 'date': '2026-12-13', 'weight': 2, 'title': 'See what you got done',
     'text': 'To-dos now counts what you finished today and this week, and how many went out in one click, as prepared. A busy day may get a small surprise.',
     'art': 'ticks'},
    {'id': 'email-file-parts', 'date': '2026-12-13', 'weight': 2, 'title': 'What your email files say',
     'text': 'Ask and your to-dos now get the part of a PDF, Word, Excel or PowerPoint file in your email that answers, with the file and its email.',
     'art': 'files'},
    {'id': 'routine-triggers', 'feature': 'routines', 'date': '2026-12-13', 'weight': 3, 'title': 'Routines that run when something happens',
     'text': 'Start one with whenever, like: whenever a customer reports a bug, check GitHub and prepare a follow-up. Test against history shows what would have started it.',
     'action': {'label': 'Open Routines', 'run': 'go-routines'}, 'art': 'watch'},
    {'id': 'inbox-snooze-replies', 'date': '2026-12-13', 'weight': 2, 'title': 'Snoozed conversations return on a reply',
     'text': 'When someone writes in a snoozed conversation, it returns to the top of your Inbox. Snoozing a to-do no longer hides its conversation.',
     'art': 'later'},
    {'id': 'earlier-results', 'date': '2026-12-13', 'weight': 2, 'title': 'Builds on earlier work',
     'text': 'To-dos, routines and Ask now find the reports and research The Machine wrote before, marked as AI conclusions, so it doesn’t redo them.',
     'art': 'files'},
    {'id': 'doc-parts', 'date': '2026-12-13', 'weight': 2, 'title': 'The right part of your docs',
     'text': 'Ask and your to-dos now get the part of a long doc, PDF or sheet that answers, with its page, heading or cells. OneDrive PDFs and CSVs count too.',
     'art': 'files'},
    {'id': 'touch-someone-else', 'date': '2026-12-13', 'weight': 1, 'title': 'Stay in touch with anyone',
     'text': 'On the Stay in touch routine, tap Someone else to add anyone from your Graph, not only the people it suggests.',
     'action': {'label': 'Open Routines', 'run': 'go-routines'}, 'art': 'profile'},
    {'id': 'linkedin-x-reactions', 'date': '2026-12-13', 'weight': 1, 'title': 'Reactions on LinkedIn and X messages',
     'text': 'Emoji reactions on your LinkedIn messages and X direct messages now show on the message, like in Slack and Teams.',
     'art': 'rxpick'},
    {'id': 'docs-on-records', 'date': '2026-12-13', 'weight': 2, 'service': 'docs', 'title': 'Docs on people and projects',
     'text': 'A person, company or project now lists the Google Docs and Word files that belong to it, and its to-dos use them.',
     'action': {'label': 'Open Projects', 'run': 'go-projects'}, 'art': 'files'},
    {'id': 'todo-priority', 'date': '2026-12-13', 'weight': 2, 'title': 'What matters most comes first',
     'text': 'Important to-dos and ones that get worse with waiting now come right after what is due soon, and stay out of Older. Ones losing their point go last.',
     'art': 'brief'},
    {'id': 'doc-pages-on', 'date': '2026-12-13', 'weight': 2, 'title': 'Your Google Docs and Word files',
     'text': 'They are now part of what your Machine knows: it keeps the text of your Word files and the Google Docs it can open.',
     'art': 'files'},
    {'id': 'inbox-conversation-history', 'date': '2026-12-12', 'weight': 2, 'title': 'Conversations show what happened',
     'text': 'See replies alongside snooze and done marks, when snoozed chats came back (new until opened), and who promised what with a link to the promise.',
     'art': 'inboxhistory'},
    {'id': 'discoveries-template', 'date': '2026-12-12', 'weight': 2, 'title': 'Discoveries from the web',
     'text': 'Add the Discoveries template on Routines. Once a week it looks on the web for what could change what you do, and makes a to-do only when it finds something.',
     'action': {'label': 'Open Routines', 'run': 'go-routines'}, 'art': 'watch'},
    {'id': 'inbox-swipe', 'date': '2026-12-12', 'weight': 2, 'title': 'Swipe Inbox conversations on your phone',
     'text': 'Swipe right to mark a conversation done, or left to snooze it.',
     'art': 'swipe'},
    {'id': 'send-message-reactions', 'date': '2026-12-11', 'weight': 2, 'title': 'React to messages',
     'text': 'Hover over a message or press and hold it to pick an emoji. The picker appears where your connection can send a reaction.',
     'art': 'rxpick'},
    {'id': 'inbox-done-snooze', 'date': '2026-12-11', 'weight': 3, 'title': 'Mark conversations done or snooze them',
     'text': 'Clear a conversation or pick when it should come back. Its linked to-dos update too.',
     'art': 'later'},
    {'id': 'chat-read-receipts', 'date': '2026-12-11', 'weight': 2, 'title': 'See when your chat messages are read',
     'text': 'The Inbox shows check marks for Signal and Telegram and a Seen marker for LinkedIn when those apps report a read.',
     'art': 'ticks'},
    {'id': 'paste-reply-files', 'date': '2026-12-11', 'weight': 2, 'title': 'Paste a screenshot into a reply',
     'text': 'Paste a screenshot or drop a file into an email or WhatsApp conversation. Check the attachment before sending.',
     'art': 'chats'},
    {'id': 'salesflare-email-previews', 'date': '2026-12-11', 'weight': 1, 'title': 'Salesflare email by customer',
     'text': 'Find Salesflare email in the Inbox by customer and subject. Open Conversation info to see who else is on the email.',
     'art': 'inbox'},
    {'id': 'android-record-from-plus', 'date': '2026-12-11', 'weight': 1, 'title': 'Record a meeting from the Android app',
     'text': 'Tap + and choose Record meeting. Recording starts when you tap Start recording.',
     'art': 'recordplus'},
    {'id': 'cancel-pending-sends', 'date': '2026-12-11', 'weight': 2, 'title': 'Cancel a message before it goes out',
     'text': 'Choose Cancel beside Waiting to send. Once the message shows Sending…, it’s too late to cancel here.',
     'art': 'stop'},
    {'id': 'inbox-for-everyone', 'date': '2026-12-11', 'weight': 3, 'title': 'One Inbox for email and chat',
     'text': 'Your email and chats in one place. See what’s waiting on you, or on someone else.',
     'art': 'inbox'},
    {'id': 'people-in-conversations', 'date': '2026-12-10', 'weight': 2, 'title': 'Open people from conversations',
     'text': 'Tap a name in a conversation to open their profile or see their details. Go back to keep reading where you left off.',
     'art': 'profile'},
    {'id': 'inbox-wide-layout', 'date': '2026-12-10', 'weight': 1, 'title': 'More room in the Inbox',
     'text': 'Email threads are centered in the Inbox. On wider screens, Conversation info stays visible beside the open conversation.',
     'art': 'inboxwide'},
    {'id': 'whatsapp-message-ticks', 'date': '2026-12-10', 'weight': 1, 'title': 'See when WhatsApp messages are read',
     'text': 'Check marks beside the time show when your WhatsApp messages are sent, delivered, or read.',
     'art': 'ticks'},
    {'id': 'open-conversation-in-inbox', 'date': '2026-12-10', 'weight': 1, 'title': 'Open in Inbox',
     'text': 'When the Inbox is available, choose Open in Inbox from a conversation’s menu to pick up at the same message.',
     'art': 'inboxjump'},
    {'id': 'whatsapp-group-pictures', 'date': '2026-12-10', 'weight': 1, 'title': 'WhatsApp group pictures in the Inbox',
     'text': 'WhatsApp groups show their own picture in the Inbox and in the conversation when it is available.',
     'art': 'chats'},
    {'id': 'back-from-a-profile', 'date': '2026-12-10', 'weight': 1, 'title': 'Back to your Inbox',
     'text': 'A profile opened from the Inbox now has ‹ Inbox at its top left. It takes you back to the same conversation and place in the list.',
     'art': 'profile'},
    {'id': 'intercom-read-only-sharing', 'date': '2026-12-10', 'weight': 1, 'who': 'team',
     'title': 'Share Intercom with read-only access',
     'text': 'Sharing Intercom with your Work Fleet asks for a separate sign-in. If you already share your own sign-in, look for Switch to read-only in Connections.',
     'art': 'connect'},
    {'id': 'slack-channel-replies', 'date': '2026-12-10', 'weight': 2, 'title': 'Post to Slack channels from the Inbox',
     'text': 'Open a Slack channel and write at the bottom, or choose Reply in thread on a message. Nothing goes out until you press Send.',
     'art': 'slackreply'},
    {'id': 'todo-opens-the-chat', 'date': '2026-12-10', 'weight': 2, 'title': 'Reply right from a to-do',
     'text': "A to-do's messages now open as the chat or email thread, as in the Inbox, with the box to reply. Its own messages are marked and in view.",
     'art': 'chats'},
    {'id': 'task-app-actions', 'date': '2026-12-10', 'weight': 2, 'title': 'Review drafts in your task app',
     'text': 'See your to-do’s status in Todoist, Microsoft To Do and Google Tasks. Open it to read a result, '
             'review a draft or snooze without leaving your list.',
     'art': 'taskactions'},
    {'id': 'crop-pictures', 'date': '2026-12-10', 'weight': 2, 'title': 'Crop pictures',
     'text': 'A picture you upload for a person or organization now opens to crop: drag and zoom it, or fit a wide logo whole. '
             'It shows everywhere at once.',
     'art': 'profile'},
    {'id': 'ai-skills', 'date': '2026-12-10', 'weight': 2, 'title': 'Your skills in connected AIs',
     'text': 'Ask a connected AI to list or use your active skills. Apps that support MCP prompts can also show them as slash commands.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'learn'},
    {'id': 'ai-search-by-meaning', 'date': '2026-12-10', 'weight': 2, 'title': 'Connected AIs search by meaning',
     'text': 'With Messages on, ChatGPT and Claude can find a message even when the search uses different words. '
             'They can also look up rules and facts by topic.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'mail'},
    {'id': 'go-through-ask', 'date': '2026-12-10', 'weight': 1, 'title': 'Ask for changes and move on',
     'text': 'In Go through, press C to ask for changes. The to-do shows it is being rewritten, and you can go on; '
             'the new draft comes back, marked.',
     'action': {'label': 'Open To-dos', 'run': 'go-todos'}, 'art': 'brief'},
    {'id': 'conversation-newest', 'date': '2026-12-10', 'weight': 1, 'title': 'Conversations stay at the newest message',
     'text': 'Chats stay at the bottom as photos load. If you scroll up, select New messages to jump back when a message arrives.',
     'art': 'chats'},
    {'id': 'reorder-checkout', 'date': '2026-12-10', 'weight': 2, 'title': 'Shop right from your to-do',
     'text': 'Do it finds products to choose from. A Reorders to-do opens checkout with your usual quantity. You pay at the store.',
     'art': 'shop'},
    {'id': 'reply-stays-open', 'date': '2026-12-10', 'weight': 2, 'title': 'Replies stay in the conversation',
     'text': 'After Send, the conversation stays open and your message shows at the bottom right away. If it doesn’t go '
             'out, tap Retry.',
     'art': 'chats'},
    {'id': 'browse-in-your-chrome', 'feature': 'chrome-extension', 'date': '2026-12-09', 'weight': 3, 'title': 'Your Machine browses in your Chrome',
     'text': 'With The Machine for Chrome, your Machine can do a task on a site where you are signed in, in its own tabs. '
             'Stop ends it at once.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'connect'},
    {'id': 'ai-promises-routines', 'date': '2026-12-09', 'weight': 2, 'title': 'Close promises from ChatGPT or Claude',
     'text': 'With Read & edit, ask ChatGPT or Claude to mark a promise done, move its date, pause a routine or move a to-do to '
             'Work or Personal. Activity has Undo.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'connect'},
    {'id': 'go-through-done', 'date': '2026-12-09', 'weight': 1, 'title': 'Done in Go through',
     'text': 'Go through now has Done, or press D on a computer. It moves on to the next to-do, with Undo.',
     'action': {'label': 'Open To-dos', 'run': 'go-todos'}, 'art': 'brief'},
    {'id': 'notion-history', 'date': '2026-12-09', 'weight': 2, 'title': 'Your older Notion pages',
     'text': 'Your Machine now brings in your older Notion pages slowly in the background, so to-dos and Search find them by meaning.',
     'art': 'files'},
    {'id': 'todos-search-your-notes', 'date': '2026-12-09', 'weight': 2, 'title': 'To-dos check your notes',
     'text': 'When a to-do turns on a decision, price or plan you wrote down in Notion or Obsidian, your Machine now looks it up first.',
     'art': 'learn'},
    {'id': 'ai-todo-changes', 'date': '2026-12-09', 'weight': 2, 'title': 'Snooze to-dos from ChatGPT or Claude',
     'text': 'With Read & edit, ask ChatGPT or Claude to snooze a to-do, rename it or mark it not needed. The to-do says so, and '
             'Activity has Undo.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'connect'},
    {'id': 'google-tasks-for-everyone', 'date': '2026-12-09', 'weight': 2, 'title': 'Google Tasks, now for everyone',
     'text': 'Add Google Tasks under Connections to bring in your open tasks. Your to-dos show up there too, and Done syncs both ways.',
     'action': {'label': 'Add a connection', 'run': 'add-connection'}, 'art': 'taskimport'},
    {'id': 'sheets-slides-edits', 'date': '2026-12-09', 'weight': 2, 'title': 'Edit Google Sheets and Slides',
     'text': 'On a hosted Machine, a to-do can now change a linked Sheet or Slides file after your Save. Press Give access once per file.',
     'art': 'files'},
    {'id': 'reactions-on-messages', 'date': '2026-12-09', 'weight': 1, 'title': 'Reactions on their message',
     'text': 'A WhatsApp or Gmail reaction now shows as a small emoji on the message it reacts to. Tap it to see who reacted.',
     'art': 'chats'},
    {'id': 'desktop-record-meetings', 'date': '2026-12-09', 'weight': 2, 'title': 'Record meetings in the desktop app',
     'text': 'On Linux, the robot offers to record your Zoom, Meet or Teams call, with no bot joining. Notes and to-dos land as from your watch.',
     'art': 'meeting'},
    {'id': 'phone-record-offer', 'date': '2026-12-09', 'weight': 2, 'title': 'Record in-person meetings on your phone',
     'text': 'At an in-person meeting on your calendar, the Android app asks to record it. Tap, then Start recording. The notes go to that meeting.',
     'art': 'meeting'},
    {'id': 'phone-record-meeting', 'date': '2026-12-09', 'weight': 2, 'title': 'Record meeting notes on your phone',
     'text': 'In the Android app, tap Record meeting from its icon, Quick Settings or a home-screen widget. Your Machine writes the notes and to-dos.',
     'art': 'meeting'},
    {'id': 'gmail-every-minute', 'date': '2026-12-08', 'weight': 1, 'title': 'Gmail within a minute',
     'text': 'New Gmail now reaches your Machine within about a minute, not five.',
     'art': 'mail'},
    {'id': 'chats-within-seconds', 'date': '2026-12-08', 'weight': 2, 'title': 'Chat messages within seconds',
     'text': 'New WhatsApp, Telegram and Signal messages now reach your Machine within about 15 seconds, not a few minutes.',
     'art': 'chats'},
    {'id': 'imap-mail-at-once', 'date': '2026-12-08', 'weight': 1, 'title': 'Other email arrives at once',
     'text': 'New mail in a mailbox connected as Other email now reaches your Machine within seconds, when your provider supports it.',
     'art': 'mail'},
    {'id': 'talk-cleanup-picks', 'date': '2026-12-08', 'weight': 2, 'title': 'Sort spam and newsletters by voice',
     'text': 'In Talk, say "all spam" or "keep the second one". It reads your picks back and saves them after your yes.',
     'art': 'siri'},
    {'id': 'task-apps-same-order', 'date': '2026-12-08', 'weight': 2, 'title': 'Task apps in the same order',
     'text': 'Copies in Todoist, Microsoft To Do and Google Tasks now follow your to-dos’ order: Needs you on top, then Waiting and Later. Each has one link back.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'taskimport'},
    {'id': 'task-apps-match-the-machine', 'date': '2026-12-08', 'weight': 2, 'title': 'Task apps match your to-dos',
     'text': 'Todoist, Microsoft To Do and Google Tasks now get snoozed and waiting to-dos too, and new titles. A title you change there wins.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'taskimport'},
    {'id': 'reply-window', 'date': '2026-12-08', 'weight': 2, 'title': 'Reply from any message',
     'text': 'Open a message on someone’s timeline or in Search and press Reply. Write it right there, or press Draft it for me, then Send.',
     'action': {'label': 'Open People', 'run': 'go-people'}, 'art': 'compose'},
    {'id': 'wear-add-todo', 'date': '2026-12-08', 'weight': 2, 'title': 'Add a to-do from your watch',
     'text': 'Press Add a to-do on your Wear OS watch and say it. It reaches your Machine even when your phone was away.',
     'art': 'siri'},
    {'id': 'notion-pages', 'date': '2026-12-08', 'weight': 2, 'title': 'Your Notion pages',
     'text': 'Pages you write in Notion now come in with their text, and Notion meeting notes show on their meeting. Both help with your to-dos.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'files'},
    {'id': 'wear-os-talk', 'date': '2026-12-07', 'weight': 2, 'title': 'Talk live on your Wear OS watch',
     'text': 'Go through your to-dos by voice from your watch, hear drafts read out in full, and send with a spoken yes and Undo.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'siri'},
    {'id': 'wear-os', 'date': '2026-12-07', 'weight': 2, 'title': 'The Machine on Wear OS',
     'text': 'Talk to your Machine, handle your top to-dos, and record meeting notes from a Wear OS watch. Installs with the Android app.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'siri'},
    {'id': 'desktop-updates-itself', 'date': '2026-12-07', 'weight': 1, 'title': 'The desktop app updates on its own',
     'text': 'A new version now installs by itself when you quit the desktop app or leave it alone for a while. Never mid-use.',
     'art': 'desktop'},
    {'id': 'siri', 'date': '2026-12-07', 'weight': 2, 'title': 'Siri on iPhone',
     'text': 'Ask Siri to add a to-do, tell you what’s open with someone, or send a draft once you confirm it.',
     'art': 'siri'},
    {'id': 'task-apps-work-personal', 'date': '2026-12-05', 'weight': 2, 'title': 'Task apps hold Work and Personal',
     'text': 'Each task from Todoist, Microsoft To Do or Google Tasks now goes to Work or Personal by what it’s about.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'taskimport'},
    {'id': 'task-apps-snooze-moves-date', 'date': '2026-12-05', 'weight': 2, 'title': 'Snoozes move the date in your task app',
     'text': 'A snoozed to-do now stays open in your task app, moved to the day it comes back. Move a task to a later day there to snooze it.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'taskimport'},
    {'id': 'task-links-open-apps', 'date': '2026-12-05', 'weight': 1, 'title': 'Task links open the app',
     'text': 'Open in The Machine on a task in Todoist, Microsoft To Do or Google Tasks now opens the to-do in the phone '
             'app, or offers the desktop app.',
     'art': 'taskimport'},
    {'id': 'connection-switch-words', 'date': '2026-12-05', 'weight': 1, 'title': 'Clearer connection switches',
     'text': 'A connection’s switches now say what they do there, like Read mail or Send emails you approve.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'connect'},
    {'id': 'task-apps-all-to-dos', 'date': '2026-12-05', 'weight': 1, 'title': 'Every task app gets your to-dos',
     'text': 'With several task apps connected, each one now gets all your to-dos. Done in one is done in all of them.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'taskimport'},
    {'id': 'obsidian-sync-edits', 'date': '2026-12-05', 'weight': 1, 'title': 'Obsidian notes written in a folder too',
     'text': 'With Edit notes you approve on, a vault in a folder, or your own Obsidian Headless sync, gets your approved note changes too.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'files'},
    {'id': 'obsidian-edits', 'date': '2026-12-05', 'weight': 2, 'title': 'Your Machine can write in Obsidian',
     'text': 'Turn on Edit notes you approve on Obsidian, and a to-do can tick off a task in its note or add a new note. Each waits for your OK.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'files'},
    {'id': 'tasks-extension', 'date': '2026-12-05', 'weight': 2, 'title': 'Your to-dos inside your task app',
     'text': 'The Machine: Tasks, a browser extension, adds a button to your tasks in Todoist, Microsoft To Do and Google '
             'Tasks. Open a task’s to-do, or hand it over.',
     'art': 'taskimport'},
    {'id': 'obsidian-sync', 'date': '2026-12-05', 'weight': 2, 'title': 'Obsidian through Obsidian Sync',
     'text': 'Your Machine can now bring in an Obsidian vault through Obsidian Sync, without the desktop app.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'files'},
    {'id': 'obsidian-notes', 'date': '2026-12-04', 'weight': 2, 'title': 'Your Obsidian notes',
     'text': 'The desktop app can bring in your Obsidian vault. Your notes show up in search and Ask, help with your '
             'to-dos, and a task you jot down can become one.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'files'},
    {'id': 'ms-todo-import', 'date': '2026-12-04', 'weight': 2, 'title': 'Move your Microsoft To Do tasks',
     'text': 'Connect Microsoft To Do to bring in your open tasks. Your to-dos show up there too, and Done syncs both ways.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'taskimport'},
    {'id': 'todoist', 'date': '2026-12-04', 'weight': 2, 'title': 'Todoist',
     'text': 'Connect Todoist: your tasks that are due become to-dos, and your to-dos show up in Todoist. Done on either side is done on both.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'connect'},
    {'id': 'ai-mark-done', 'date': '2026-12-04', 'weight': 2, 'title': 'Mark to-dos done from ChatGPT or Claude',
     'text': 'With Read & edit, tell ChatGPT or Claude a to-do is done and it marks it done here. The to-do says so, and '
             'Activity has Undo.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'connect'},
    {'id': 'leaddelta', 'date': '2026-12-04', 'weight': 1, 'title': 'LeadDelta connects',
     'text': 'Connect LeadDelta and the people you already know get the email, phone and job it has for them. It only reads.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'connect'},
    {'id': 'spam-picks-stick', 'date': '2026-12-03', 'weight': 1, 'title': 'Spam cleanup remembers your picks',
     'text': 'A sender you picked Not spam for isn’t asked about again. One you picked Spam for comes back with Spam '
             'already picked, so one tap confirms it.',
     'action': {'label': 'Open Routines', 'run': 'go-routines'}, 'art': 'mail'},
    {'id': 'mac-app-store', 'date': '2026-12-03', 'weight': 1, 'title': 'The Mac app is in the Mac App Store',
     'text': 'Get The Machine for your Mac from the Mac App Store. The store keeps it up to date.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'desktop'},
    {'id': 'search-ask-row', 'date': '2026-12-03', 'weight': 2, 'title': 'Ask straight from Search',
     'text': 'Type a question in Search and Ask is the first result. Press Enter for a short answer from your own messages.',
     'action': {'label': 'Open Search', 'run': 'search'}, 'art': 'mail'},
    {'id': 'write-buttons', 'date': '2026-12-02', 'weight': 1, 'title': 'Buttons that say what they write',
     'text': 'A to-do’s button now says Write reply, Write email or Write message when that’s its next step. It only '
             'prepares: you check it before anything is sent.',
     'art': 'compose'},
    {'id': 'phone-desktop-push', 'date': '2026-12-02', 'weight': 2, 'title': 'Phone and desktop, each their own',
     'text': 'Notifications now has a Phone and a Desktop column. Pick what buzzes your phone and what shows on your computer.',
     'action': {'label': 'Open Notifications', 'run': 'go-settings-notify'}, 'art': 'desktop'},
    {'id': 'batched-reviews', 'date': '2026-12-02', 'weight': 2, 'title': 'Lighter reviews',
     'text': 'Most reviews of new messages now take a few short passes instead of one long one, so they use less of '
             'your AI plan.',
     'art': 'sol'},
    {'id': 'to-read-hint', 'date': '2026-12-01', 'weight': 1, 'title': 'Clearer what’s just to read',
     'text': 'Meeting briefings and the Daily digest now say there’s nothing to do. Done clears them once read.',
     'art': 'meeting'},
    {'id': 'doc-spacing', 'date': '2026-12-01', 'weight': 1, 'title': 'Tidier Google Docs',
     'text': 'Docs your Machine makes now have space between paragraphs. Text for someone’s page follows the entries already there.',
     'art': 'files'},
    {'id': 'phone-calls', 'date': '2026-11-30', 'weight': 2, 'title': 'Your phone’s calls',
     'text': 'The Machine app for Android can bring in your calls, once you say yes. They show with the people you talked to.',
     'art': 'connect'},
    {'id': 'ai-experience', 'date': '2026-11-30', 'weight': 2, 'title': 'Ask Claude how a to-do came about',
     'text': 'Claude and ChatGPT can now see why a to-do was made, how it changed and what came of it. With Messages on, '
             'they can also ask why a message got no to-do.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'connect'},
    {'id': 'meeting-files', 'date': '2026-11-29', 'weight': 1, 'title': 'Files on a meeting',
     'text': 'Files attached to a Google Calendar invite now show in the meeting’s details, one tap away. Only their links are kept.',
     'action': {'label': 'Open Calendar', 'run': 'go-calendar'}, 'art': 'meeting'},
    {'id': 'whatsapp-voice-notes', 'date': '2026-11-29', 'weight': 2, 'title': 'WhatsApp voice notes, written down',
     'text': 'With Read photos and voice notes on, new voice notes in your work chats are written down. Only the text '
             'is kept.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'chats'},
    {'id': 'claude-photos', 'date': '2026-11-29', 'weight': 1, 'title': 'Photos read with Claude too',
     'text': 'With Claude as your AI, The Machine now reads WhatsApp photos and second-hand listing photos, and runs its '
             'weekly check for missed work.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'connect'},
    {'id': 'outdated-learnings', 'date': '2026-11-29', 'weight': 1, 'title': 'Old learnings make way',
     'text': 'When a newer learning says otherwise, or you stop doing what one says, it counts less or is set aside. '
             'Undo it under Changes in What I’ve learned.',
     'action': {'label': 'Open What I’ve learned', 'run': 'go-learning'}, 'art': 'learn'},
    {'id': 'first-meeting-search', 'date': '2026-11-29', 'weight': 1, 'title': 'Briefings look up new people',
     'text': 'Before a first meeting, a short web search on your ChatGPT or Claude sign-in finds who they are and what '
             'their company does.',
     'action': {'label': 'Open Calendar', 'run': 'go-calendar'}, 'art': 'meeting'},
    {'id': 'recovery-key', 'date': '2026-11-29', 'weight': 2, 'title': 'A key to your own backup',
     'text': 'Backup in Settings, General now gives you a recovery key. With it, your Machine’s backup opens without '
             'us.',
     'action': {'label': 'Open Settings', 'run': 'go-settings-general'}, 'art': 'logins'},
    {'id': 'history-all', 'date': '2026-11-29', 'weight': 2, 'title': 'History as far back as you like',
     'text': 'Pick how far back each connection’s history goes, up to all of it. It comes in slowly, after new messages.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'mail'},
    {'id': 'desktop-app', 'date': '2026-11-27', 'weight': 3, 'feature': 'desktop-app', 'title': 'The Machine on your desktop',
     'text': 'Get the app for Windows, Mac or Linux: your dashboard in its own window, and a small robot in a corner to '
             'add a to-do or ask.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'desktop'},
    {'id': 'ai-learnings', 'date': '2026-11-27', 'weight': 2, 'title': 'Claude and ChatGPT learn with you',
     'text': 'A connected Claude or ChatGPT now starts each chat from what The Machine learned about you, and can save '
             'what you settle there.',
     'action': {'label': 'Open Apps', 'run': 'go-settings-apps'}, 'art': 'learn'},
    {'id': 'your-profile', 'date': '2026-11-27', 'weight': 2, 'title': 'Your profile, yours to edit',
     'text': 'What I’ve learned now starts with your profile: your role, languages and tone. Edit or remove any line.',
     'action': {'label': 'Open What I’ve learned', 'run': 'go-learning'}, 'art': 'profile'},
    {'id': 'ask-older-mail', 'date': '2026-11-27', 'weight': 2, 'title': 'Search reaches older mail',
     'text': 'When nothing kept answers a question, Search looks in your mailboxes too, so older emails count.',
     'action': {'label': 'Open Search', 'run': 'search'}, 'art': 'mail'},
    {'id': 'meeting-briefings', 'date': '2026-11-24', 'weight': 2, 'title': 'Better meeting briefings',
     'text': 'Briefings bring what was agreed in earlier meetings and what’s still open. A first meeting gets who '
             'they are and what their company does.',
     'action': {'label': 'Open Calendar', 'run': 'go-calendar'}, 'art': 'meeting'},
    {'id': 'send-later', 'date': '2026-11-24', 'weight': 2, 'title': 'Send later',
     'text': 'Approve a message and pick when it goes. If they write first, it stays unsent and the to-do comes back.',
     'art': 'later'},
    {'id': 'sheets-slides', 'date': '2026-11-24', 'weight': 2, 'title': 'Google Sheets and Slides, read too',
     'text': 'A Sheet or Slides file linked in a to-do is now read, like a Doc. Allow it on your Google Docs '
             'connection.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'files'},
    {'id': 'typing-kept', 'date': '2026-11-24', 'weight': 1, 'title': 'Half-typed text stays',
     'text': 'A message, to-do or answer you started stays after Esc, a reload or another page, on this device.',
     'art': 'kept'},
    {'id': 'gpt-6-2-sol', 'date': '2026-11-18', 'weight': 2, 'model': 'gpt-6.2-sol', 'title': 'Faster answers on GPT-6.2 Sol',
     'text': 'The Machine now runs on GPT-6.2 Sol with a ChatGPT sign-in: faster answers at the same price. Background '
             'work uses it too.',
     'action': {'label': 'Open Model settings', 'run': 'go-settings-model'}, 'art': 'sol'},
    {'id': 'login-accounts', 'date': '2026-11-16', 'weight': 2, 'title': 'Import sign-ins, several accounts',
     'text': 'Bring in sign-ins from 1Password, LastPass, Bitwarden or Chrome, and keep a Work and a Personal account '
             'for one site. A to-do signs in with the one that fits.',
     'action': {'label': 'Open Connections', 'run': 'go-connections'}, 'art': 'logins'},
    {'id': 'watch-a-page', 'date': '2026-11-14', 'weight': 2, 'title': 'Watch a web page',
     'text': 'Ask the chat to watch a page, or add one under Connections. A to-do comes only when something that '
             'matters on it changes.',
     'action': {'label': 'Add a connection', 'run': 'add-connection'}, 'art': 'watch'},
    {'id': 'team-brief-todos', 'date': '2026-11-13', 'weight': 2, 'who': 'team', 'title': 'Team brief to-dos',
     'text': 'Team brief to-dos now say who is waiting, what they asked and what’s at stake. Ask the team right from '
             'one.',
     'action': {'label': 'Open To-dos', 'run': 'go-todos'}, 'art': 'brief'},
    {'id': 'chat-look', 'date': '2026-11-13', 'weight': 1, 'title': 'Chats read like their app',
     'text': 'WhatsApp, Telegram, Signal and other chats now look like the app they came from.',
     'art': 'chats'},
    {'id': 'email-composer', 'date': '2026-11-12', 'weight': 2, 'title': 'Write an email right here',
     'text': 'Click an email address to write from your own mailbox, without leaving The Machine. Nothing goes out '
             'until you press Send.',
     'art': 'compose'},
    {'id': 'more-connections', 'date': '2026-11-12', 'weight': 2, 'title': 'Signal, any mailbox, any calendar',
     'text': 'Connect Signal chats, any mailbox over IMAP, and calendars from iCloud, Proton, Exchange or any '
             'CalDAV server.',
     'action': {'label': 'Add a connection', 'run': 'add-connection'}, 'art': 'connect'},
]

PICKED = 5  # at most this many in one morning's notice; 0 is fine

KEEP_DAYS = 21  # a candidate older than this expires unseen

MORNING = (5, 12)  # local hours: the pick is made from 05:00, or later that morning when the Machine was off at five

SETTLE_HOURS = 24  # nothing this long after getting started: the first look's own ending shows then

MARK = 'whats_new'  # milestones: at = when a notice was last closed, detail = {"seen": [ids]}

PICK = 'whats_new_pick'  # milestones: at = when the morning's pick was made, detail = {"day": local day, "ids": [ids]}

KEYS = {'id', 'date', 'weight', 'title', 'text', 'who', 'model', 'flag', 'service', 'action', 'art', 'shot', 'feature', 'app', 'open'}


def _models(entry):
    return (entry['model'],) if isinstance(entry['model'], str) else tuple(entry['model'])


def model_id(model):
    """A main model's id without its provider, in lowercase ('openai/GPT-6.2-Sol' -> 'gpt-6.2-sol'); '' when unknown."""
    return str(model or '').strip().rpartition('/')[2].lower()


def problems(entry):
    """What is wrong with one candidate, as short lines (empty when it is fine). The picture's and the button's names
    are checked against the dashboard by tests/test_whats_new.py; this needs nothing but the entry."""
    if not isinstance(entry, dict):
        return ['not a dict']
    found = [f'unknown key {k}' for k in sorted(set(entry) - KEYS)]
    found += [f'no {k}' for k in ('id', 'date', 'weight', 'title', 'text', 'art') if entry.get(k) in (None, '')]
    if entry.get('id') and not re.fullmatch(r'[a-z0-9-]+', str(entry['id'])):
        found.append('id: lowercase letters, digits and dashes only')
    art = entry.get('art')
    if art and (not re.fullmatch(r'[a-z]+', str(art)) or art == 'new'):  # `new` is the stand-in, not a picture
        found.append('art: the name of its own picture in WN_ART (lowercase letters)')
    if 'shot' in entry and not (isinstance(entry['shot'], str) and 10 <= len(entry['shot']) <= 120):
        found.append('shot: what the screenshot shows, 10 to 120 characters')
    try:
        dt.date.fromisoformat(str(entry.get('date')))
    except ValueError:
        found.append('date: YYYY-MM-DD')
    if entry.get('weight') is not None and (type(entry['weight']) is not int or not 1 <= entry['weight'] <= 3):
        found.append('weight: 1, 2 or 3')
    if entry.get('who') not in (None, 'team', 'own-ai', 'hosted', 'own-computer'):
        found.append("who: 'team', 'own-ai', 'hosted', 'own-computer', or left out")
    if entry.get('app') not in (None, 'assistant'):
        found.append("app: 'assistant', or left out")
    if 'model' in entry and not all(re.fullmatch(r'[a-z0-9][a-z0-9.-]*', str(m)) for m in _models(entry)):
        found.append("model: a model's id without its provider, like 'gpt-6.2-sol'")
    if 'flag' in entry and not re.fullmatch(r'[a-z][a-z0-9_]*', str(entry['flag'])):
        found.append("flag: a config key, like 'linkedin_sequences'")
    if 'feature' in entry and not re.fullmatch(r'[a-z][a-z0-9-]*', str(entry['feature'])):
        found.append("feature: a Try next catalog id, like 'watch-app'")
    if entry.get('open') not in (None, 'telegram'):
        found.append("open: 'telegram', or left out")
    if 'service' in entry and not re.fullmatch(r'[a-z][a-z0-9_]*', str(entry['service'])):
        found.append("service: a source name, like 'linkedin'")
    action = entry.get('action')
    if action is not None and not (isinstance(action, dict) and action.get('label') and action.get('run')):
        found.append('action: {label, run}')
    texts = [entry.get('title') or '', entry.get('text') or '', (action or {}).get('label', '') if isinstance(action, dict) else '', entry.get('shot') or '']
    if any(re.search('[—–!]', str(t)) for t in texts):
        found.append('no em or en dashes and no exclamation marks')
    if len(str(entry.get('title') or '')) > 40:
        found.append('title: 40 characters at most')
    if len(str(entry.get('text') or '')) > 160:
        found.append('text: 160 characters at most')
    return found


def onboarded(db):
    """When this person finished getting started on this Machine (ISO text), or None while they still are: when the
    first look stopped digging; on an install that never had one (it reviewed before first looks existed), when its
    first review finished."""
    row = db.execute("SELECT at FROM milestones WHERE name='first_dig_done'").fetchone()
    if row:
        return row[0]
    if db.execute('SELECT 1 FROM review_runs WHERE window_hours IS NOT NULL LIMIT 1').fetchone():
        return None  # its first look is still going
    return db.execute("SELECT min(finished_at) FROM review_runs WHERE status='ok'").fetchone()[0]


def _detail(db, name):
    row = db.execute('SELECT at,detail FROM milestones WHERE name=?', (name,)).fetchone()
    if not row:
        return None, {}
    try:
        detail = json.loads(row[1] or '{}')
    except ValueError:
        detail = {}
    return row[0], detail if isinstance(detail, dict) else {}


def seen(db):
    """(when a notice was last closed, the ids seen so far)."""
    at, detail = _detail(db, MARK)
    ids = detail.get('seen')
    return at, {str(i) for i in ids} if isinstance(ids, list) else set()


def _for_ai(entry, model):
    return entry.get('who') != 'own-ai' or (model or '').partition('/')[0] != INCLUDED


def _hosted(config):
    """A Machine we host: its config has the control plane's https manage address (as machine/sources/gateway.py)."""
    return str((config or {}).get('manage_url') or '').startswith('https://')


def candidates(db, current, entries=None, team=False, model=None, config=None):
    """The candidates this person could be told about today, best first (weight, then the newest): dated after the day
    they finished getting started and at most KEEP_DAYS old, not seen yet, for the team only on a Machine in a Work
    Fleet, for own AI only without Included AI, for hosted only on a Machine we host, for one model only where the main `model` is it, and behind a flag
    only where `config` has it on, for what our cloud opens only where it did (_opened). None while they are getting started (and SETTLE_HOURS after)."""
    start = onboarded(db)
    if not start or dt.datetime.fromisoformat(start) + dt.timedelta(hours=SETTLE_HOURS) > current:
        return []
    known = seen(db)[1]
    today = local_day(current)
    first, oldest = local_day(start).isoformat(), (today - dt.timedelta(days=KEEP_DAYS)).isoformat()
    pool = [e for e in applies(ENTRIES if entries is None else entries, team, model, config)
            if first < e['date'] <= today.isoformat() and e['date'] >= oldest and e['id'] not in known and _opened(db, e)]
    return sorted(pool, key=lambda e: (e.get('weight') or 1, e['date']), reverse=True)


def _opened(db, entry):
    """`open`: what goes through our cloud, like its Telegram bot, is news only where the Network's directory says it is open
    for this account and it isn't connected yet. Never on a Machine without an account."""
    if not entry.get('open'):
        return True
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='fleet_meta'").fetchone():
        return False
    row = db.execute("SELECT value FROM fleet_meta WHERE key='directory'").fetchone()
    said = (json.loads(row[0]) or {}).get(entry['open']) if row else None
    return isinstance(said, dict) and said.get('open') is True and not said.get('linked')


def _services(entry):
    return MESSAGES if entry.get('service') == 'messages' else (entry.get('service'),)


def applies(entries, team=False, model=None, config=None):
    """The entries this Machine can use at all: for the team only in a Work Fleet, for hosted only on a Machine we host,
    for one model only where it is the main one, for own AI only without Included AI, with their source connected and
    their flag on. Also Try next's filter for the pool (machine/app/try_next.py)."""
    connected = {a.get('service') for a in (config or {}).get('accounts') or () if isinstance(a, dict) and not a.get('shared')}
    return [e for e in entries
            if (team or e.get('who') != 'team') and (e.get('who') != 'hosted' or _hosted(config)) and not (e.get('who') == 'own-computer' and _hosted(config))
            and (not e.get('model') or model_id(model) in _models(e))
            and _for_ai(e, model) and (not e.get('service') or connected & set(_services(e)))
            and (not e.get('flag') or feature_flags.on(config, e['flag']))]


def pick_step(db, current=None, entries=None, team=False, model=None, config=None):
    """The morning's pick: once a day, in the owner's MORNING hours, the top PICKED candidates are what today's notice
    shows. Outside those hours, or when today's pick is made, nothing changes. The ids picked, or None."""
    current = current or dt.datetime.fromisoformat(now())
    local = current.astimezone(local_tz())
    if not MORNING[0] <= local.hour < MORNING[1]:
        return None
    day = local.date().isoformat()
    if _detail(db, PICK)[1].get('day') == day:
        return None
    pool = candidates(db, current, entries, team, model, config)
    ids = [e['id'] for e in [e for e in pool if not e.get('app')][:PICKED] + [e for e in pool if e.get('app')]]
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)',
               (PICK, current.isoformat(), json.dumps({'day': day, 'ids': ids})))
    return ids


def due(db, current=None, entries=None, config=None):
    """The entries to tell this person about now: this morning's pick, in its order, less what they saw already. None
    before the morning's pick, on a day it picked nothing, or once today's notice was closed."""
    current = current or dt.datetime.fromisoformat(now())
    detail = _detail(db, PICK)[1]
    if detail.get('day') != local_day(current).isoformat():
        return []
    last, known = seen(db)
    if last and local_day(last) == local_day(current):
        return []
    by_id = {e['id']: e for e in (ENTRIES if entries is None else entries)}
    ids = detail.get('ids') if isinstance(detail.get('ids'), list) else []
    picked = [by_id[i] for i in ids if i in by_id and i not in known]
    # The model can switch to Included AI after the morning's pick.
    if config is not None and any(e.get('who') == 'own-ai' for e in picked):
        model = openclaw_model(config)
        picked = [e for e in picked if _for_ai(e, model)]
    return picked


def view(db, current=None, entries=None, config=None):
    """The notice for the dashboard's status, in the person's language: {'entries': [{'id', 'title', 'text',
    'action': {'label', 'run'} or None, 'art': its picture or None, 'shot': its screenshot's alt text, only in English}]} (this morning's pick), or None."""
    new = due(db, current, entries, config)
    if not new:
        return None
    return {'entries': [{'id': e['id'], 'title': i18n.t(e['title']), 'text': i18n.t(e['text']), 'art': e.get('art'),
                         **({'shot': e['shot']} if e.get('shot') and i18n.language_name() == 'English' else {}),
                         **({'app': e['app']} if e.get('app') else {}),
                         'action': {'label': i18n.t(e['action']['label']), 'run': e['action']['run']} if e.get('action') else None}
                        for e in new]}


def mark_seen(db, current=None, entries=None, config=None, unshown=()):
    """The notice was closed (Close or its button): what it showed (all but `unshown`, the ids this
    device's app can't do) counts as seen and never shows again, and nothing
    more shows today. What wasn't picked stays in the pool. Nothing is written when nothing was due."""
    new = due(db, current, entries, config)
    if not new:
        return False
    current = current or dt.datetime.fromisoformat(now())
    known = seen(db)[1] | {e['id'] for e in new if not (e.get('app') and e['id'] in unshown)}
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)',
               (MARK, current.isoformat(), json.dumps({'seen': sorted(known)})))
    return True


class WhatsNewStore:
    """Store methods for the dashboard's What's new notice."""

    def whats_new(self, current=None, entries=None, config=None):
        with self.connect() as db:
            return view(db, current, entries, config)

    def whats_new_seen(self, current=None, entries=None, config=None, unshown=()):
        with self.connect() as db:
            mark_seen(db, current, entries, config, unshown)
        return {'whats_new': None}

    def whats_new_pick(self, current=None, entries=None, team=False, model=None, config=None):
        with self.connect() as db:
            return pick_step(db, current, entries, team, model, config)
