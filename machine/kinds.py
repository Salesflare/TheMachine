"""Every kind of event a source stores (`events.kind`, '<service>.<type>') and every kind of message a to-do can
send, with what the code knows about each. A leaf: data only, it imports nothing, so any module and the dashboard
(as JSON in the page, dashboard_parts) can read it. A new kind gets its row here; code asks this module instead of
spelling kinds out in a tuple of its own (tests/test_architecture.py counts the lists that still do).

An event kind's row:
- service: the service that reads it (machine/services.py), None for The Machine's own (a Fleet hand-off, a
  note the owner wrote, notes added to a meeting)
- name: what a to-do's source line calls it ("signal from Slack"), None for a kind it never names
  (machine/store/cards.source_label)
- via: the Graph's word for where someone was in touch ("last talked via LinkedIn"), None where it says the service's
  key: mostly its name, but a CRM's copy of an email is "email" and an X message "X" (graph.VIA)
- view: how the message viewer reads it: email, chat, notification or card (machine/store/message_view.py)
- family: what it is: mail, chat, meeting, notification or card
- timeline: its group on a person's Graph timeline: email, meetings, intercom, chats or other (graph.TIMELINE_SOURCES)
- send: the kind of message (SENDS) a reply to it goes out as, None when nothing replies to it
- mark: its one-color mark when the account it came in on says no more (dashboard/todos-logos.js sourceMark)
- markdown: its body renders as markdown (message_view.MARKDOWN_KINDS)
- media: a photo or file it sent without a caption shows as a chip (message_view.MEDIA_KINDS)
- messenger: a conversation that reads like its messenger app, bubbles with their times (events-message.js THREAD_IM)
- body_spacing_reread: a regular sync can refresh the stored body's spacing without a new version (machine/store/events.py)
- conversation_key: the metadata key that names its conversation (graph.thread_key), where that key is in the clear in a sealed
  store too (message_seal.PLAIN_METADATA). None for any other kind, a phone's texts too (their chat id is the whole key): one
  of those is held against every Only you message (machine/knowledge/core.only_you_near)
- receipts: its outgoing delivery state is shown in the viewer (machine/store/message_delivery.py)
- reactions: how its source keeps an emoji reaction (machine/reactions.py), for every mail and chat kind: 'stored',
  a row of its own the connector marks; 'on_message' or 'skipped', kept on the message or left out by the source, so
  never a message here; 'copy', a teammate's shared copy, as its own source had it
- apart: its details a review gets in a field of their own or not at all, so left out of its metadata there
  (machine/store/review.review_view)
- notes: the owner's own notes or knowledge pages (a "second brain"): a to-do's run gets the ones that bear on it and
  searches them with note-find (machine/app/obsidian.py NOTE_KINDS). A new notes connector's kind says notes and joins.
- figures: the service's own numbers, what a page about numbers is made from first (machine/knowledge/page_figures.py): 'summary', a row
  that says its numbers in lines ("Label: 12%", "Label: Name 12%, Name 8%"); 'records', one payment or deal per row
"""

LAYER = 0  # every kind of event and of message, with what the code knows of each (a leaf)

MAIL, CHAT, MEETING, NOTIFICATION, CARD = 'mail', 'chat', 'meeting', 'notification', 'card'
FAMILIES = (MAIL, CHAT, MEETING, NOTIFICATION, CARD)
VIEWS = ('email', 'chat', 'notification', 'card')
TIMELINE_GROUPS = ('email', 'meetings', 'intercom', 'chats', 'other')

_NO = {'reactions': None, 'react': None, 'via': None, 'send': None, 'timeline': 'other', 'markdown': False, 'media': False, 'messenger': False, 'notes': False, 'apart': (), 'receipts': False, 'body_spacing_reread': False, 'conversation_key': None, 'figures': None}

KINDS = {
    # mail
    'gmail.message': {**_NO, 'conversation_key': 'thread_id', 'reactions': 'stored', 'react': 'mail', 'via': 'email', 'service': 'gmail', 'name': 'email', 'view': 'email', 'family': MAIL, 'timeline': 'email', 'send': 'email', 'mark': 'mail'},
    'outlook.message': {**_NO, 'reactions': 'stored', 'react': 'none', 'service': 'outlook', 'name': None, 'view': 'email', 'family': MAIL, 'send': 'email', 'mark': 'outlook'},
    'ms_graph.message': {**_NO, 'reactions': 'stored', 'react': 'none', 'service': 'outlook', 'name': None, 'view': 'email', 'family': MAIL, 'send': 'email', 'mark': 'source'},
    'imap.message': {**_NO, 'reactions': 'stored', 'react': 'none', 'service': 'imap', 'name': None, 'view': 'email', 'family': MAIL, 'mark': 'imap'},
    'salesflare.email': {**_NO, 'conversation_key': 'thread_id', 'reactions': 'skipped', 'react': 'none', 'via': 'email', 'service': 'salesflare', 'name': 'CRM email', 'view': 'email', 'family': MAIL, 'timeline': 'email', 'send': 'email', 'mark': 'salesflare', 'body_spacing_reread': True},
    'fleet.email': {**_NO, 'reactions': 'copy', 'react': 'none', 'service': None, 'name': 'email', 'view': 'email', 'family': MAIL, 'mark': 'mail'},
    # chat
    'slack.message': {**_NO, 'conversation_key': 'channel_id', 'reactions': 'on_message', 'react': 'multiple', 'via': 'Slack', 'service': 'slack', 'name': 'Slack', 'view': 'chat', 'family': CHAT, 'timeline': 'chats', 'send': 'slack', 'mark': 'slack', 'markdown': True},
    'teams.message': {**_NO, 'reactions': 'on_message', 'react': 'multiple', 'via': 'Teams', 'service': 'teams', 'name': 'Teams', 'view': 'chat', 'family': CHAT, 'timeline': 'chats', 'send': 'teams', 'mark': 'teams', 'markdown': True, 'messenger': True},
    'whatsapp.message': {**_NO, 'conversation_key': 'chat_id', 'reactions': 'stored', 'react': 'replace', 'via': 'WhatsApp', 'service': 'whatsapp', 'name': 'WhatsApp', 'view': 'chat', 'family': CHAT, 'timeline': 'chats', 'send': 'whatsapp', 'mark': 'whatsapp', 'markdown': True, 'media': True, 'messenger': True, 'receipts': True},
    'telegram.message': {**_NO, 'conversation_key': 'chat_id', 'reactions': 'on_message', 'react': 'replace', 'via': 'Telegram', 'service': 'telegram', 'name': 'Telegram', 'view': 'chat', 'family': CHAT, 'timeline': 'chats', 'send': 'telegram', 'mark': 'telegram', 'markdown': True, 'media': True, 'messenger': True, 'receipts': True},
    'signal.message': {**_NO, 'conversation_key': 'chat_id', 'reactions': 'stored', 'react': 'replace', 'via': 'Signal', 'service': 'signal', 'name': 'Signal', 'view': 'chat', 'family': CHAT, 'timeline': 'chats', 'send': 'signal', 'mark': 'signal', 'media': True, 'messenger': True, 'receipts': True},
    # Messages on a Mac (machine/sources/imessage.py): tapbacks come in, none go out (Messages can't send one)
    'imessage.message': {**_NO, 'conversation_key': 'chat_id', 'reactions': 'stored', 'react': 'none', 'via': 'iMessage', 'service': 'imessage', 'name': 'iMessage', 'view': 'chat', 'family': CHAT, 'timeline': 'chats', 'send': 'imessage', 'mark': 'imessage', 'media': True, 'messenger': True, 'receipts': True},
    # chats from the phone's notifications (machine/sources/phone_threads.py), on the phone's account; answered there too
    'messenger.message': {**_NO, 'reactions': 'skipped', 'react': 'none', 'via': 'Messenger', 'service': 'android', 'name': 'Messenger', 'view': 'chat', 'family': CHAT, 'timeline': 'chats', 'send': 'messenger', 'mark': 'messenger', 'messenger': True},
    'instagram.message': {**_NO, 'reactions': 'skipped', 'react': 'none', 'via': 'Instagram', 'service': 'android', 'name': 'Instagram', 'view': 'chat', 'family': CHAT, 'timeline': 'chats', 'send': 'instagram', 'mark': 'instagram', 'messenger': True},
    'linkedin.message': {**_NO, 'conversation_key': 'conversation_id', 'apart': ('attachments', 'attachment_fallback'), 'reactions': 'on_message', 'react': 'multiple', 'via': 'LinkedIn', 'service': 'linkedin', 'name': 'LinkedIn', 'view': 'chat', 'family': CHAT, 'timeline': 'chats', 'send': 'linkedin', 'mark': 'linkedin', 'messenger': True, 'receipts': True},
    'x.dm': {**_NO, 'conversation_key': 'conversation_id', 'reactions': 'on_message', 'react': 'none', 'via': 'X', 'service': 'x', 'name': 'X message', 'view': 'chat', 'family': CHAT, 'timeline': 'chats', 'send': 'x', 'mark': 'x', 'messenger': True},
    'x.mention': {**_NO, 'conversation_key': 'conversation_id', 'via': 'X', 'service': 'x', 'name': 'X', 'view': 'card', 'family': CARD, 'timeline': 'chats', 'send': 'x', 'mark': 'x'},
    'intercom.conversation': {**_NO, 'conversation_key': 'conversation_id', 'reactions': 'skipped', 'react': 'none', 'via': 'Intercom', 'service': 'intercom', 'name': 'Intercom', 'view': 'chat', 'family': CHAT, 'timeline': 'intercom', 'send': 'intercom', 'mark': 'intercom', 'body_spacing_reread': True},
    'fleet.message': {**_NO, 'reactions': 'copy', 'react': 'none', 'service': None, 'name': 'message', 'view': 'chat', 'family': CHAT, 'mark': 'chat', 'markdown': True},
    'fleet.intercom': {**_NO, 'reactions': 'copy', 'react': 'none', 'service': None, 'name': 'Intercom', 'view': 'chat', 'family': CHAT, 'mark': 'intercom'},
    # meetings
    'calendar.event': {**_NO, 'via': 'calendar', 'service': 'calendar', 'name': 'calendar', 'view': 'card', 'family': MEETING, 'timeline': 'meetings', 'mark': 'cal'},
    'outlook.event': {**_NO, 'service': 'outlook', 'name': None, 'view': 'card', 'family': MEETING, 'mark': 'outlook'},
    'ms_graph.event': {**_NO, 'service': 'outlook', 'name': None, 'view': 'card', 'family': MEETING, 'mark': 'source'},
    'salesflare.meeting': {**_NO, 'service': 'salesflare', 'name': 'CRM meeting', 'view': 'card', 'family': MEETING, 'timeline': 'meetings', 'mark': 'salesflare'},
    'meeting.notes': {**_NO, 'service': None, 'name': 'meeting notes', 'view': 'card', 'family': MEETING, 'timeline': 'meetings', 'mark': 'cal', 'markdown': True},
    'meeting.transcript': {**_NO, 'service': None, 'name': 'transcript', 'view': 'card', 'family': MEETING, 'timeline': 'meetings', 'mark': 'cal'},
    'zoom.summary': {**_NO, 'service': 'zoom', 'name': 'Zoom notes', 'view': 'card', 'family': MEETING, 'timeline': 'meetings', 'mark': 'zoom', 'markdown': True},
    'zoom.transcript': {**_NO, 'service': 'zoom', 'name': 'Zoom transcript', 'view': 'card', 'family': MEETING, 'mark': 'zoom'},
    'google_meet.notes': {**_NO, 'service': 'google_meet', 'name': 'Meet notes', 'view': 'card', 'family': MEETING, 'mark': 'google_meet', 'markdown': True},
    'google_meet.transcript': {**_NO, 'service': 'google_meet', 'name': 'Meet transcript', 'view': 'card', 'family': MEETING, 'mark': 'google_meet'},
    'teams.notes': {**_NO, 'service': 'teams', 'name': 'Teams notes', 'view': 'card', 'family': MEETING, 'mark': 'teams', 'markdown': True},
    'teams.transcript': {**_NO, 'service': 'teams', 'name': 'Teams transcript', 'view': 'card', 'family': MEETING, 'mark': 'teams'},
    'granola.notes': {**_NO, 'service': 'granola', 'name': 'Granola notes', 'view': 'card', 'family': MEETING, 'mark': 'granola', 'markdown': True},
    'granola.transcript': {**_NO, 'service': 'granola', 'name': 'Granola transcript', 'view': 'card', 'family': MEETING, 'mark': 'granola'},
    'fireflies.notes': {**_NO, 'service': 'fireflies', 'name': 'Fireflies notes', 'view': 'card', 'family': MEETING, 'mark': 'fireflies', 'markdown': True},
    'fireflies.transcript': {**_NO, 'service': 'fireflies', 'name': 'Fireflies transcript', 'view': 'card', 'family': MEETING, 'mark': 'fireflies'},
    'notion.notes': {**_NO, 'service': 'notion', 'name': 'Notion meeting notes', 'view': 'card', 'family': MEETING, 'mark': 'notion', 'markdown': True},
    'notion.transcript': {**_NO, 'service': 'notion', 'name': 'Notion transcript', 'view': 'card', 'family': MEETING, 'mark': 'notion', 'markdown': True},
    # notifications
    'android.notification': {**_NO, 'service': 'android', 'name': 'phone', 'view': 'notification', 'family': NOTIFICATION, 'mark': 'android'},
    'whatsapp.call': {**_NO, 'service': 'whatsapp', 'name': 'WhatsApp', 'view': 'chat', 'family': NOTIFICATION, 'mark': 'whatsapp'},  # in its chat's thread only (machine/sources/whatsapp.call_events)
    'android.call': {**_NO, 'via': 'phone', 'service': 'android', 'name': 'call', 'view': 'notification', 'family': NOTIFICATION, 'mark': 'phone'},
    'gateway.alert': {**_NO, 'service': 'gateway', 'name': 'The Machine', 'view': 'notification', 'family': NOTIFICATION, 'mark': 'gateway'},
    'machine.system_log': {**_NO, 'service': None, 'name': 'The Machine', 'view': 'notification', 'family': NOTIFICATION, 'mark': 'gateway'},
    # cards: an item with a state
    'shop.order': {**_NO, 'service': 'shop', 'name': 'Shop order', 'view': 'card', 'family': CARD, 'mark': 'shop'},
    'docs.comment': {**_NO, 'service': 'docs', 'name': 'Doc comment', 'view': 'card', 'family': CARD, 'send': 'doc_reply', 'mark': 'docs', 'markdown': True},
    'docs.mention': {**_NO, 'service': 'docs', 'name': 'Doc mention', 'view': 'card', 'family': CARD, 'send': 'doc_reply', 'mark': 'docs', 'markdown': True},
    'docs.suggestion': {**_NO, 'service': 'docs', 'name': 'Suggested edit', 'view': 'card', 'family': CARD, 'send': 'doc_reply', 'mark': 'docs', 'markdown': True},
    'docs.shared': {**_NO, 'service': 'docs', 'name': 'Shared doc', 'view': 'card', 'family': CARD, 'mark': 'docs'},
    # a Google Doc's or Word file's own text (machine/sources/doc_pages.py): the owner's knowledge, never news
    'docs.page': {**_NO, 'service': 'docs', 'name': 'Document', 'view': 'card', 'family': CARD, 'mark': 'docs', 'notes': True},
    'github.notification': {**_NO, 'via': 'GitHub', 'service': 'github', 'name': 'GitHub', 'view': 'card', 'family': CARD, 'mark': 'github', 'markdown': True},
    'github.ci': {**_NO, 'service': 'github', 'name': 'GitHub CI', 'view': 'card', 'family': CARD, 'mark': 'github', 'markdown': True},
    # a failed check, read only for a routine that runs on them (machine/routines/github_checks.py): never a signal
    'github.check': {**_NO, 'service': 'github', 'name': 'GitHub check', 'view': 'card', 'family': CARD, 'mark': 'github', 'markdown': True},
    'notion.comment': {**_NO, 'service': 'notion', 'name': 'Notion comment', 'view': 'card', 'family': CARD, 'send': 'doc_reply', 'mark': 'notion', 'markdown': True},
    'notion.mention': {**_NO, 'service': 'notion', 'name': 'Notion mention', 'view': 'card', 'family': CARD, 'send': 'doc_reply', 'mark': 'notion', 'markdown': True},
    'notion.task': {**_NO, 'service': 'notion', 'name': 'Notion task', 'view': 'card', 'family': CARD, 'mark': 'notion', 'markdown': True},
    'notion.page': {**_NO, 'service': 'notion', 'name': 'Notion page', 'view': 'card', 'family': CARD, 'mark': 'notion', 'markdown': True, 'notes': True},
    'notion.edit': {**_NO, 'service': 'notion', 'name': 'Notion page changed', 'view': 'card', 'family': CARD, 'mark': 'notion'},
    'linear.issue': {**_NO, 'service': 'linear', 'name': 'Linear issue', 'view': 'card', 'family': CARD, 'mark': 'linear', 'markdown': True},
    'linear.mention': {**_NO, 'service': 'linear', 'name': 'Linear mention', 'view': 'card', 'family': CARD, 'mark': 'linear', 'markdown': True},
    'linear.comment': {**_NO, 'service': 'linear', 'name': 'Linear comment', 'view': 'card', 'family': CARD, 'mark': 'linear', 'markdown': True},
    'linear.review': {**_NO, 'service': 'linear', 'name': 'Linear review request', 'view': 'card', 'family': CARD, 'mark': 'linear', 'markdown': True},
    'linear.triage': {**_NO, 'service': 'linear', 'name': 'Linear triage', 'view': 'card', 'family': CARD, 'mark': 'linear', 'markdown': True},
    'linear.due': {**_NO, 'service': 'linear', 'name': 'Linear due date', 'view': 'card', 'family': CARD, 'mark': 'linear', 'markdown': True},
    'todoist.task': {**_NO, 'service': 'todoist', 'name': 'Todoist task', 'view': 'card', 'family': CARD, 'mark': 'todoist', 'markdown': True},
    'ticktick.task': {**_NO, 'service': 'ticktick', 'name': 'TickTick task', 'view': 'card', 'family': CARD, 'mark': 'ticktick', 'markdown': True},
    'ms_todo.task': {**_NO, 'service': 'ms_todo', 'name': 'Microsoft To Do task', 'view': 'card', 'family': CARD, 'mark': 'ms_todo'},
    'google_tasks.task': {**_NO, 'service': 'google_tasks', 'name': 'Google Tasks task', 'view': 'card', 'family': CARD, 'mark': 'google_tasks'},
    'shortcut.move': {**_NO, 'service': 'shortcut', 'name': 'Shortcut', 'view': 'card', 'family': CARD, 'mark': 'shortcut', 'markdown': True},
    'trello.action': {**_NO, 'service': 'trello', 'name': 'Trello', 'view': 'card', 'family': CARD, 'mark': 'trello', 'markdown': True},
    'stripe.event': {**_NO, 'figures': 'records', 'service': 'stripe', 'name': 'Stripe', 'view': 'card', 'family': CARD, 'mark': 'stripe'},
    'salesforce.opportunity': {**_NO, 'figures': 'records', 'service': 'salesforce', 'name': 'CRM deal', 'view': 'card', 'family': CARD, 'mark': 'salesforce'},
    'salesforce.task': {**_NO, 'service': 'salesforce', 'name': 'CRM task', 'view': 'card', 'family': CARD, 'mark': 'salesforce'},
    'salesforce.activity': {**_NO, 'service': 'salesforce', 'name': 'CRM activity', 'view': 'card', 'family': CARD, 'mark': 'salesforce'},
    'rss.item': {**_NO, 'service': 'rss', 'name': 'feed', 'view': 'card', 'family': CARD, 'mark': 'rss'},
    'web_page.change': {**_NO, 'service': 'web_page', 'name': 'web page', 'view': 'card', 'family': CARD, 'mark': 'web_page'},
    # AI search visibility numbers: reference, never news (connectors/rankshift.py stores them as reviewed)
    'rankshift.day': {**_NO, 'figures': 'summary', 'service': 'rankshift', 'name': 'Rankshift', 'view': 'card', 'family': CARD, 'mark': 'rankshift'},
    'rankshift.trend': {**_NO, 'figures': 'summary', 'service': 'rankshift', 'name': 'Rankshift', 'view': 'card', 'family': CARD, 'mark': 'rankshift'},
    # how the owner's sites do in Google Search (connectors/search_console.py): the same
    'search_console.day': {**_NO, 'figures': 'summary', 'service': 'search_console', 'name': 'Search Console', 'view': 'card', 'family': CARD, 'mark': 'search_console'},
    'search_console.trend': {**_NO, 'figures': 'summary', 'service': 'search_console', 'name': 'Search Console', 'view': 'card', 'family': CARD, 'mark': 'search_console'},
    'trakkr.day': {**_NO, 'figures': 'summary', 'service': 'trakkr', 'name': 'Trakkr', 'view': 'card', 'family': CARD, 'mark': 'trakkr'},
    'trakkr.trend': {**_NO, 'figures': 'summary', 'service': 'trakkr', 'name': 'Trakkr', 'view': 'card', 'family': CARD, 'mark': 'trakkr'},
    # the owner's own browsing (machine/sources/browser_history.py): context, never a signal
    'browser.visit': {**_NO, 'service': 'browser', 'name': None, 'view': 'card', 'family': CARD, 'mark': 'browser'},
    'browser.search': {**_NO, 'service': 'browser', 'name': None, 'view': 'card', 'family': CARD, 'mark': 'browser'},
    # the owner's own notes from an Obsidian vault, through the desktop app (machine/sources/obsidian.py)
    'obsidian.note': {**_NO, 'service': 'obsidian', 'name': 'Obsidian note', 'view': 'card', 'family': CARD, 'mark': 'obsidian', 'markdown': True, 'notes': True},
    'claude_code.session': {**_NO, 'service': 'claude_code', 'name': 'Claude Code session', 'view': 'card', 'family': CARD, 'mark': 'claude'},
    'codex.session': {**_NO, 'service': 'codex_chat', 'name': 'Codex session', 'view': 'card', 'family': CARD, 'mark': 'codex'},
    'owner.card': {**_NO, 'apart': ('files',), 'service': None, 'name': 'note', 'view': 'card', 'family': CARD, 'mark': 'note'},
    'fleet.request': {**_NO, 'service': None, 'name': 'Fleet', 'view': 'card', 'family': CARD, 'mark': 'gateway'},
    'fleet.brief': {**_NO, 'service': None, 'name': None, 'view': 'card', 'family': CARD, 'mark': 'gateway'},
    'machine.fault': {**_NO, 'service': None, 'name': 'The Machine', 'view': 'card', 'family': CARD, 'mark': 'gateway'},
    'machine.parked_fix': {**_NO, 'service': None, 'name': None, 'view': 'card', 'family': CARD, 'mark': 'gateway'},
    'machine.moved': {**_NO, 'service': None, 'name': None, 'view': 'card', 'family': CARD, 'mark': 'gateway'},
    # a goal proposal's to-do (machine.app.goals.goals_todos): its own signal, so no chat or thread of the owner's reads onto it
    'goal.proposal': {**_NO, 'service': None, 'name': None, 'view': 'card', 'family': CARD, 'mark': 'gateway'},
}

# The kinds of message a to-do can send (a prepared action's `kind`), in the order the code lists them. A send kind's row:
# - name: the app it goes out in, as Settings, Activity names it (activity_log.MESSAGE_KINDS)
# - text_only: a message without a subject (next_actions.TEXT_KINDS)
# - to_person: it reaches a person: their conversations are read before it shows (handled_check), the owner is nudged
#   to send it (push), an agent job edits its draft (agent_jobs); a reply in a doc's comments is none of these
# - send_now: a connected AI may send its draft when the owner says so in a later message (card_actions send_now)
# - send_later: it can wait for its time (machine/store/send_later.py): its conversation can be read right before it goes.
#   Not LinkedIn and X, where that read is the shared browser at that very minute, nor a reply in a doc's comments
# - files: how many files one reply carries (the reply window's paperclip and camera, message_reply_send): WhatsApp one,
#   its words the caption; an email or an Intercom reply up to five (the reply window's own cap, as its tray shows
#   them; a prepared draft takes ten). 0 where the send path carries text only: Slack
#   (its sign-in has no files:write), Telegram and Signal (their mirrors' outboxes send text), Teams (a file needs a OneDrive upload),
#   LinkedIn and X (typed in the browser), a doc's comments
SENDS = {
    'email': {'name': 'Email', 'text_only': False, 'to_person': True, 'send_now': True, 'send_later': True, 'files': 5},
    'linkedin': {'name': 'LinkedIn', 'text_only': True, 'to_person': True, 'send_now': True, 'send_later': False, 'files': 0},
    'slack': {'name': 'Slack', 'text_only': True, 'to_person': True, 'send_now': True, 'send_later': True, 'files': 0},
    'x': {'name': 'X', 'text_only': True, 'to_person': True, 'send_now': True, 'send_later': False, 'files': 0},
    'whatsapp': {'name': 'WhatsApp', 'text_only': True, 'to_person': True, 'send_now': False, 'send_later': True, 'files': 1},
    'telegram': {'name': 'Telegram', 'text_only': True, 'to_person': True, 'send_now': False, 'send_later': True, 'files': 0},
    'signal': {'name': 'Signal', 'text_only': True, 'to_person': True, 'send_now': False, 'send_later': True, 'files': 0},
    'imessage': {'name': 'iMessage', 'text_only': True, 'to_person': True, 'send_now': False, 'send_later': True, 'files': 0},
    # through the chat's notification on the phone, so only while it still shows there: never later (sending/phone_reply.py)
    'messenger': {'name': 'Messenger', 'text_only': True, 'to_person': True, 'send_now': False, 'send_later': False, 'files': 0},
    'instagram': {'name': 'Instagram', 'text_only': True, 'to_person': True, 'send_now': False, 'send_later': False, 'files': 0},
    'intercom': {'name': 'Intercom', 'text_only': True, 'to_person': True, 'send_now': False, 'send_later': True, 'files': 5},
    'teams': {'name': 'Teams', 'text_only': True, 'to_person': True, 'send_now': False, 'send_later': True, 'files': 0},
    'doc_reply': {'name': 'Docs', 'text_only': True, 'to_person': False, 'send_now': False, 'send_later': False, 'files': 0},
}
# Each send kind: the provider's id of a message it sent, as its synced copy's metadata spells it ({source_id}: the
# copy's own id; a Message-ID any case, no <>), in the form the send's result names it (next_actions' transports).
# machine/store/sent_echo.py matches a kept send to its synced copy by these; not on the page.
SENT_IDS = {
    'email': ('mid:{message-id}', 'id:{source_id}'),
    'linkedin': ('{message_id}',),
    'slack': ('slack:{channel_id}:{message_ts}',),
    'x': ('xdm:{message_id}', 'x:{tweet_id}'),
    'whatsapp': ('whatsapp:{message_id}',),
    'telegram': ('telegram:{chat_id}:{message_id}',),
    'signal': ('signal:{chat_id}:{sent_at}',),
    'imessage': ('imessage:{message_id}',),
    'messenger': ('messenger:{message_id}',),  # the phone gives no id: matched on chat, words and time (sent_echo)
    'instagram': ('instagram:{message_id}',),
    'intercom': ('intercom:{conversation_id}',),  # the conversation's own row: a reply is its newest part
    'teams': ('teams:{chat_id}:{message_id}',),
    'doc_reply': ('doc:{comment_id}:{reply_id}',),
}
SEND = tuple(SENDS)  # every send kind: a draft the owner approves before it goes out
TEXT_ONLY = tuple(k for k, s in SENDS.items() if s['text_only'])  # a message without a subject
TO_PERSON = tuple(k for k, s in SENDS.items() if s['to_person'])  # it reaches a person, not a doc's comments
SEND_NOW = tuple(k for k, s in SENDS.items() if s['send_now'])  # a connected AI may send it at the owner's word
SEND_LATER = tuple(k for k, s in SENDS.items() if s['send_later'])  # the owner can pick when it goes
IN_TELEGRAM = ('email', 'linkedin', 'slack', 'x', 'whatsapp')  # its draft shows whole in the owner's bot, with Send; the others open the dashboard


# What the page gets of each event kind's row (dashboard_parts.kinds_json): only what its scripts read
PAGE_FIELDS = ('name', 'messenger', 'receipts')


def page():
    """The event kinds as the page carries them: {kind: {field: value}} with PAGE_FIELDS only."""
    return {kind: {name: row[name] for name in PAGE_FIELDS if row[name]} for kind, row in KINDS.items()}


def of(*, family=None, view=None, timeline=None, service=None, send=None, flag=None):
    """The event kinds whose row matches every field given, in this module's order: of(family=MAIL),
    of(flag='markdown'). A tuple, so callers can use it where a hand-written one was."""
    want = {'family': family, 'view': view, 'timeline': timeline, 'service': service, 'send': send}
    return tuple(kind for kind, row in KINDS.items()
                 if all(value is None or row[key] == value for key, value in want.items()) and (flag is None or row.get(flag)))


def conversation_key(kind):
    """The metadata key SQL can find this kind's conversation by, or None (also for a kind not known here)."""
    return KINDS.get(kind, _NO)['conversation_key']


# A service's own numbers (Rankshift, Trakkr): one row per day, and per brand one overview of the last weeks
FIGURE_KINDS = tuple(kind for kind, row in KINDS.items() if row['figures'] == 'summary')
FIGURE_OVERVIEWS = tuple(kind for kind in FIGURE_KINDS if kind.endswith('.trend'))
RECEIPT_SENDS = frozenset(KINDS[kind]['send'] for kind in of(flag='receipts'))

# The owner's own browsing (machine/sources/browser_history.py): private context, never a
# to-do's evidence or a project's message, so never in what an agent, a Fleet or a connected AI reads through those.
BROWSING = of(service='browser')
CODING_SESSIONS = of(service='claude_code') + of(service='codex_chat')
BROWSING_REFUSED = ("That is a page or search from the owner's browser history: it is never a to-do's evidence or a project's "
                    'message. Use the messages it is about.')

# What a save takes of each kind of draft one turn may rewrite (machine/app/one_turn_change.py, next_actions.validate);
# the rest of a saved draft the service fills in again
DRAFT_TAKES = {'email': ('to', 'cc', 'bcc', 'subject', 'thread_id', 'in_reply_to', 'references', 'signature', 'snooze_days', 'by_email'),
               'linkedin': ('conversation_id', 'profile', 'to_name'), 'x': ('conversation_id', 'reply_to'),
               'slack': ('user_id', 'to_email', 'to_name'), 'telegram': ('chat_id', 'to_name'), 'whatsapp': ('chat_id', 'to_name'),
               'intercom': ('conversation_id',)}
