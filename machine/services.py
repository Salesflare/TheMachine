"""Every service a connection can read (an account's `service` in config.json: 'gmail', 'slack', 'web_page'), with what
the code knows about each. A leaf: data only, it imports nothing, so any module and the dashboard (as JSON in the page,
dashboard_parts.kinds_json) can read it. A new service gets its row here; code asks this module instead of keeping a
map of services of its own. machine/kinds.py is the same for the kinds of event a service stores.

A service's row:
- name: what the owner calls it on a line that names the service (machine/names.SERVICES, service_name): 'Gmail'.
  None for a key that is no service of its own (google_docs: a Docs connection's Google provider, for its group).
- label: what + Add and setup call a built-in source (onboarding.LABELS): 'Other email'. None for a source with a
  connector file (connectors/*.py), whose label is its SETUP['label'].
- short: what the dashboard's status and error lines call it ("Signed out of Gmail", "Slack had a problem on its
  side", the Connect button of a to-do that needs it; Gmail is 'Gmail' and 'imap' is 'Other email' on every line): the page's SERVICE_NAMES (dashboard/todos-cards.js).
- sharing: what Fleet, Sharing calls a connection of it in "Your connections" (dashboard/fleet-sharing.js), None
  where it says `short`.
- unit: what a connection card counts ("1,204 events"), None for messages (dashboard/connections-cards.js).
- group: its + Add group (machine/sources/groups.py GROUPS): mail, calendar, chat, ... None where its connector's
  SETUP['group'] says it, else Other (groups.group_of). The calendar group is every calendar the page knows
  (CALENDAR_SERVICES).
- last: a catch-all source ("Other email": any other provider), shown after the A to Z rows of its group.
- signin: the sign-in through the control plane that connects it from the dashboard (fleet.SIGNIN_OF): Google for
  Gmail and Google Calendar together. None for one connected another way.
- connect: how it is added where no form or sign-in says it: from an app of The Machine's (APP), or with a code or QR
  code (PAIRED). None for the rest (machine/app/ai_connections.py).
- transports: the internal tools an account without a `service` of its own names in its `transport` instead
  (names.TRANSPORT_SERVICES): an account with transport 'gog' is Gmail.
- read_now: its newest messages can be read at any minute by a read of the account, without the shared browser: what
  Send later waits for before a message goes (machine/app/send_later.py). Not Slack, where it reads the conversation.
- video: for a video call service, the key a meeting booked with it keeps (meet.VIDEO, meet_sessions.video), named
  by its `short` name; video_links: the parts of an address that are a link to such a call (meet.VIDEO_LINKS).
- android: this service's Android apps (package names). While a connection of it reads well, new notifications from
  them for its account stay out, but only the kinds it reads (machine/sources/exclusions.py COVERS: mail, chat
  messages); without one, or with it failing, they come in (exclusions.connected_apps). Empty for a service with no such app (tests/test_exclusions.py
  names each).
- calls: for a phone system whose connection brings in the owner's calls itself (Aircall, RingCentral and the like),
  the Android apps those calls go through on the phone. While a connection of it reads well, the phone's own copy of
  a call through one of them stays out (machine/sources/phone_calls.py); a call the phone made itself always comes in.
  Empty for every service today: no connection here brings in calls yet.
- history: its connector brings in older messages or pages itself, as history (its history_page: Teams, LinkedIn, X,
  Notion; machine/store/history.py CONNECTOR_HISTORY; Docs unless the doc_pages flag is false, kind). False for the rest: mail, calendars, WhatsApp and Slack are
  read by machine/app/history.py, and most have none.
- reads, does: the words of its connection card's two switches (SWITCHES below).

Where names disagree, each is kept as it is today and said here, never picked silently:
- name and label: 'caldav' and 'ics' are both 'Calendar' on a line, 'Other calendar' and 'Calendar link (ICS)' in + Add; 'exchange' is 'Exchange' and 'Exchange Server';
  'salesflare' is 'Salesflare' and 'Salesflare CRM'; 'android' is 'Android' and 'Android notifications'; 'telegram'
  and 'signal' are 'Telegram' and 'Signal' on a line, 'Telegram chats' and 'Signal chats' in + Add; 'imessage' is
  'iMessage' and 'iMessage (Mac)'.
- short and name: 'calendar' is 'Calendar'
  and 'Google Calendar'; 'teams' is 'Teams' and 'Microsoft Teams'; 'rss' is 'Feed' and 'RSS'; 'docs' is 'Microsoft
  OneDrive' and 'Docs'; 'telegram', 'signal', 'android' and 'salesflare' say their + Add label.
- video and the service key: a booking keeps Google Meet as 'meet', not 'google_meet' (stored in meet_sessions, so it
  stays); a booking names Teams 'Teams', its `short` name.
- sharing and label: 'telegram' is 'Telegram' and 'salesflare' 'Salesflare' in Sharing, the rest that have one say
  their + Add label there.
"""

LAYER = 0  # every service a connection reads, with what the code knows of each (a leaf)

MAIL, CALENDAR, CHAT, MEETINGS, DOCS, CUSTOMERS, WORK, OTHER = 'mail', 'calendar', 'chat', 'meetings', 'docs', 'customers', 'work', 'other'
CODE = 'code'  # code hosts, coding agents and engineering issues (GitHub, Codex, Linear); WORK is Projects and tasks, any task app
ANALYTICS = 'analytics'  # numbers another service keeps (Rankshift, Search Console, Trakkr): reference for Pages and chat, never news
GROUPS = (MAIL, CALENDAR, CHAT, MEETINGS, DOCS, CUSTOMERS, WORK, CODE, ANALYTICS, OTHER)  # + Add's groups, in the order its list shows them

APP, PAIRED = 'app', 'code'  # a row's connect

_NO = {'label': None, 'short': None, 'sharing': None, 'unit': None, 'group': None, 'last': False, 'read_now': False, 'signin': None, 'connect': None, 'transports': (), 'history': False,
       'video': None, 'video_links': (), 'android': (), 'calls': (),
       # no Work or Personal question when it is added (onboarding.web_form): a device, the server itself, Docs (the address it
       # reads for), Obsidian (Personal until its card says Work), a task app
       'no_scope': False, 'reads': None, 'does': None,
       # its sign-in on a hosted Machine doesn't say whose it is: Work goes with the company its form asks for
       # (dashboard/connections-cards.js), never left to a guess
       'ask_company': False,
       # Work and Personal alike, each item placed by what it says (a task app: machine/todos/task_sync.py): its card says so
       'both': False,
       # a chat app on the owner's own number: a reply goes into one of its chats by chat_id, and a name it tells reads as
       # whose it is (machine/names.py OWNED_CHATS)
       'own_number': False}
TELEGRAM_APPS = ('org.telegram.messenger', 'org.telegram.messenger.web', 'org.thunderdog.challegram')

# Internal sources have names for message views, never accounts or settings cards.
INTERNAL = frozenset(('claude_code', 'codex_chat', 'chatgpt', 'claude'))

SERVICES = {
    'claude_code': {**_NO, 'name': 'Claude Code'},
    'codex_chat': {**_NO, 'name': 'Codex'},
    'chatgpt': {**_NO, 'name': 'ChatGPT'},
    'claude': {**_NO, 'name': 'Claude'},
    # mail and calendars
    'gmail': {**_NO, 'name': 'Gmail', 'read_now': True, 'label': 'Gmail', 'short': 'Gmail', 'sharing': 'Gmail', 'group': MAIL, 'signin': 'google',
              'transports': ('gog', 'gogcli', 'himalaya')},
    'calendar': {**_NO, 'name': 'Google Calendar', 'label': 'Google Calendar', 'short': 'Calendar', 'sharing': 'Google Calendar',
                 'unit': 'events', 'group': CALENDAR, 'signin': 'google'},
    'outlook': {**_NO, 'name': 'Outlook', 'read_now': True, 'label': 'Outlook', 'short': 'Outlook', 'sharing': 'Outlook', 'group': MAIL, 'signin': 'microsoft',
                'transports': ('msgraph', 'msgraph-cli')},
    'outlook_calendar': {**_NO, 'name': 'Outlook Calendar', 'label': 'Outlook Calendar', 'short': 'Outlook Calendar',
                         'sharing': 'Outlook Calendar', 'unit': 'events', 'group': CALENDAR, 'signin': 'microsoft'},
    'imap': {**_NO, 'name': 'Other email', 'read_now': True, 'label': 'Other email', 'short': 'Other email', 'group': MAIL, 'last': True},
    'icloud_calendar': {**_NO, 'name': 'iCloud Calendar', 'label': 'iCloud Calendar', 'short': 'iCloud Calendar', 'sharing': 'iCloud Calendar',
                        'unit': 'events', 'group': CALENDAR},
    'caldav': {**_NO, 'name': 'Calendar', 'label': 'Other calendar', 'short': 'Calendar', 'sharing': 'Other calendar', 'unit': 'events',
               'group': CALENDAR, 'last': True},
    'proton_calendar': {**_NO, 'name': 'Proton Calendar', 'label': 'Proton Calendar', 'short': 'Proton Calendar', 'sharing': 'Proton Calendar',
                        'unit': 'events', 'group': CALENDAR},
    'ics': {**_NO, 'name': 'Calendar', 'label': 'Calendar link (ICS)', 'short': 'Calendar', 'sharing': 'Calendar link (ICS)', 'unit': 'events',
            'group': CALENDAR, 'last': True},
    'exchange': {**_NO, 'name': 'Exchange', 'label': 'Exchange Server', 'short': 'Exchange', 'sharing': 'Exchange Server', 'unit': 'events',
                 'group': CALENDAR},
    # chat, customers, the owner's phone
    'slack': {**_NO, 'name': 'Slack', 'label': 'Slack', 'short': 'Slack', 'sharing': 'Slack', 'group': CHAT, 'signin': 'slack'},
    'salesflare': {**_NO, 'name': 'Salesflare', 'label': 'Salesflare CRM', 'short': 'Salesflare CRM', 'sharing': 'Salesflare', 'group': CUSTOMERS,
                   'transports': ('salesflare-rest',)},
    'salesforce': {**_NO, 'name': 'Salesforce', 'short': 'Salesforce', 'unit': 'updates', 'group': CUSTOMERS, 'signin': 'salesforce'},
    'android': {**_NO, 'connect': APP, 'name': 'Android', 'label': 'Android notifications', 'short': 'Android notifications', 'unit': 'notifications',
                'transports': ('openclaw-feed', 'existing_openclaw_feed', 'app-feed'), 'no_scope': True},
    'whatsapp': {**_NO, 'ask_company': True, 'connect': PAIRED, 'name': 'WhatsApp', 'read_now': True, 'label': 'WhatsApp', 'short': 'WhatsApp', 'sharing': 'WhatsApp', 'group': CHAT, 'own_number': True,
                 'transports': ('wacli', 'wacli-local', 'existing_wacli_local_store')},
    'telegram': {**_NO, 'connect': PAIRED, 'name': 'Telegram', 'read_now': True, 'label': 'Telegram chats', 'short': 'Telegram chats', 'sharing': 'Telegram', 'group': CHAT, 'own_number': True,
                 'transports': ('telegram_mirror', 'telegram_mirror_store')},
    'signal': {**_NO, 'connect': PAIRED, 'name': 'Signal', 'read_now': True, 'label': 'Signal chats', 'short': 'Signal chats', 'sharing': 'Signal chats', 'group': CHAT, 'own_number': True,
               'transports': ('signal_mirror', 'signal_mirror_store')},
    # Messages on a Mac: read there, or through The Machine desktop app on it (machine/sources/imessage.py)
    'imessage': {**_NO, 'connect': APP, 'name': 'iMessage', 'read_now': True, 'label': 'iMessage (Mac)', 'short': 'iMessage', 'sharing': 'iMessage', 'group': CHAT,
                 'transports': ('imessage-mac', 'imessage-desktop'), 'no_scope': True, 'own_number': True},
    'linkedin': {**_NO, 'name': 'LinkedIn', 'short': 'LinkedIn', 'sharing': 'LinkedIn', 'group': CHAT, 'transports': ('linkedin-inbox',), 'history': True},
    'x': {**_NO, 'name': 'X', 'short': 'X', 'sharing': 'X', 'group': CHAT, 'transports': ('x-inbox',), 'history': True},
    # LeadDelta brings in no messages: its card counts the connections it lists and the people in the Graph they are
    'leaddelta': {**_NO, 'name': 'LeadDelta', 'short': 'LeadDelta', 'unit': 'connections', 'group': CUSTOMERS},
    'intercom': {**_NO, 'name': 'Intercom', 'read_now': True, 'short': 'Intercom', 'sharing': 'Intercom', 'unit': 'conversations', 'group': CUSTOMERS,
                 'signin': 'intercom'},
    # meetings, work, docs and the rest
    'zoom': {**_NO, 'name': 'Zoom', 'short': 'Zoom', 'group': MEETINGS, 'signin': 'zoom', 'video': 'zoom', 'video_links': ('zoom.us/',)},
    'stripe': {**_NO, 'name': 'Stripe', 'short': 'Stripe', 'unit': 'events', 'group': CUSTOMERS, 'signin': 'stripe'},
    'github': {**_NO, 'ask_company': True, 'connect': PAIRED, 'name': 'GitHub', 'short': 'GitHub', 'unit': 'notifications', 'group': CODE, 'transports': ('gh',)},
    'trello': {**_NO, 'ask_company': True, 'name': 'Trello', 'short': 'Trello', 'unit': 'card changes', 'group': WORK, 'signin': 'trello'},
    'shortcut': {**_NO, 'ask_company': True, 'name': 'Shortcut', 'short': 'Shortcut', 'group': WORK, 'signin': 'shortcut'},
    'linear': {**_NO, 'ask_company': True, 'name': 'Linear', 'short': 'Linear', 'unit': 'items', 'group': CODE, 'signin': 'linear'},
    'todoist': {**_NO, 'name': 'Todoist', 'short': 'Todoist', 'unit': 'items', 'group': WORK, 'signin': 'todoist', 'no_scope': True, 'both': True},
    'ticktick': {**_NO, 'name': 'TickTick', 'short': 'TickTick', 'unit': 'items', 'group': WORK, 'signin': 'ticktick', 'no_scope': True, 'both': True},
    'ms_todo': {**_NO, 'name': 'Microsoft To Do', 'short': 'Microsoft To Do', 'unit': 'items', 'group': WORK, 'signin': 'microsoft_todo', 'no_scope': True, 'both': True},
    'google_tasks': {**_NO, 'name': 'Google Tasks', 'short': 'Google Tasks', 'unit': 'items', 'group': WORK, 'signin': 'google_tasks', 'no_scope': True, 'both': True},
    'docs': {**_NO, 'name': 'Docs', 'short': 'Microsoft OneDrive', 'unit': 'items', 'group': DOCS, 'signin': 'microsoft_docs', 'no_scope': True},
    'notion': {**_NO, 'ask_company': True, 'name': 'Notion', 'short': 'Notion', 'unit': 'items', 'group': DOCS, 'signin': 'notion', 'history': True},
    'google_meet': {**_NO, 'name': 'Google Meet', 'short': 'Google Meet', 'unit': 'meetings', 'group': MEETINGS, 'signin': 'google_meet',
                    'video': 'meet', 'video_links': ('meet.google.com/',)},
    # after Zoom and Google Meet: a tie between video links goes to the first row (meet.video_habit)
    'teams': {**_NO, 'name': 'Microsoft Teams', 'read_now': True, 'history': True, 'short': 'Teams', 'group': CHAT, 'signin': 'microsoft_teams',
              'video': 'teams', 'video_links': ('teams.microsoft.com/', 'teams.live.com/')},
    'granola': {**_NO, 'name': 'Granola', 'short': 'Granola', 'unit': 'meetings', 'group': MEETINGS},
    'fireflies': {**_NO, 'name': 'Fireflies', 'short': 'Fireflies', 'unit': 'meetings', 'group': MEETINGS},
    'rss': {**_NO, 'name': 'RSS', 'short': 'Feed', 'unit': 'items'},
    'web_page': {**_NO, 'name': 'Web page', 'short': 'Web page', 'unit': 'updates'},
    'shop': {**_NO, 'name': 'Shop', 'short': 'Shop', 'unit': 'orders', 'group': OTHER, 'no_scope': True},
    # AI search visibility: daily numbers
    'rankshift': {**_NO, 'name': 'Rankshift', 'short': 'Rankshift', 'unit': 'updates', 'group': ANALYTICS},
    'search_console': {**_NO, 'name': 'Google Search Console', 'short': 'Search Console', 'unit': 'updates', 'group': ANALYTICS,
                       'signin': 'search_console'},
    'trakkr': {**_NO, 'name': 'Trakkr', 'short': 'Trakkr', 'unit': 'updates', 'group': ANALYTICS},
    'browser': {**_NO, 'connect': APP, 'name': 'Browser history', 'label': 'Browser history', 'short': 'Browser history', 'unit': 'visits',
                'transports': ('extension',)},
    'obsidian': {**_NO, 'connect': APP, 'name': 'Obsidian', 'label': 'Obsidian', 'short': 'Obsidian', 'unit': 'notes', 'group': DOCS,
                 'transports': ('obsidian-desktop', 'obsidian-folder', 'obsidian-sync'), 'no_scope': True},
    'gateway': {**_NO, 'name': 'Machine health', 'label': 'Machine health', 'short': 'Machine health', 'unit': 'alerts',
                'transports': ('journald',), 'no_scope': True},
    'google_docs': {**_NO, 'name': None, 'group': DOCS},
}
# Each row's `android` (above), kept here so the rows stay readable
# A calendar connection maps only to a calendar app: Outlook's app is mail first, so Outlook Calendar has none.
for _key, _apps in {'gmail': ('com.google.android.gm', 'com.google.android.gm.lite'), 'calendar': ('com.google.android.calendar',),
                    'outlook': ('com.microsoft.office.outlook', 'com.microsoft.outlooklite'), 'slack': ('com.Slack',),
                    'salesflare': ('org.salesflare.app',), 'whatsapp': ('com.whatsapp', 'com.whatsapp.w4b'), 'telegram': TELEGRAM_APPS,
                    'signal': ('org.thoughtcrime.securesms',), 'linkedin': ('com.linkedin.android', 'com.linkedin.android.lite'),
                    'x': ('com.twitter.android', 'com.twitter.android.lite'), 'intercom': ('com.intercom.android',),
                    'stripe': ('com.stripe.android.dashboard',), 'github': ('com.github.android',), 'teams': ('com.microsoft.teams',)}.items():
    SERVICES[_key]['android'] = _apps
# Message apps whose direct connection waits for the collector's next round. Telegram, Signal, WhatsApp, mail
# and Slack have their own arrival paths. Intercom reads a whole conversation as one event, not individual bubbles.
PHONE_READ_KINDS = {'linkedin': 'linkedin.message', 'x': 'x.dm', 'teams': 'teams.message',
                    'intercom': 'intercom.conversation'}
# Each row's `reads` and `does`: the words of a connection's two switches (abilities.labels), what each lets The Machine
# do there. reads: what Brings in signals brings in, for every service. does: what Can do things does, for every
# service a connection of which can do things (abilities.can_act), else None. A few words each, never the generic name
# (tests/test_abilities.py checks every row).
SWITCHES = {
    'gmail': ('Read mail', 'Send emails you approve'), 'outlook': ('Read mail', 'Send emails you approve'),
    'imap': ('Read mail', 'Send emails you approve'), 'calendar': ('Read events', 'Add and change events you approve'),
    'outlook_calendar': ('Read events', None), 'icloud_calendar': ('Read events', None), 'caldav': ('Read events', None),
    'proton_calendar': ('Read events', None), 'ics': ('Read events', None), 'exchange': ('Read events', None),
    'slack': ('Read messages', 'Send messages you approve'), 'whatsapp': ('Read messages', 'Send messages you approve'),
    'telegram': ('Read messages', 'Send messages you approve'), 'signal': ('Read messages', 'Send messages you approve'),
    'imessage': ('Read messages', 'Send messages you approve'),
    'linkedin': ('Read messages', 'Send messages you approve'), 'x': ('Read messages', 'Send messages you approve'),
    'teams': ('Read messages', 'Send messages you approve'), 'intercom': ('Read conversations', 'Send replies you approve'),
    'salesflare': ('Read CRM updates', None), 'salesforce': ('Read CRM updates', None), 'leaddelta': ('Read connections', None),
    'android': ('Read notifications', None), 'zoom': ('Read meeting notes', None), 'google_meet': ('Read meeting notes', None),
    'granola': ('Read meeting notes', None), 'fireflies': ('Read meeting notes', None), 'stripe': ('Read billing events', None), 'github': ('Read notifications', None),
    'trello': ('Read card changes', None), 'shortcut': ('Read story changes', None),
    'linear': ('Read issues', 'Add and update issues you approve'),
    'todoist': ('Bring in tasks', 'Add and close tasks'), 'ms_todo': ('Bring in tasks', 'Add and close tasks'),
    'ticktick': ('Bring in tasks', 'Add and close tasks'),
    'google_tasks': ('Bring in tasks', 'Add and close tasks'),
    'claude_code': ('Read coding chats', None), 'codex_chat': ('Read coding chats', None),
    'chatgpt': ('Read messages', None), 'claude': ('Read messages', None),
    'docs': ('Read comments and shares', 'Open docs, make edits you approve'),
    'google_docs': ('Read comments and shares', 'Open docs, make edits you approve'),
    'notion': ('Read pages and comments','Open pages, make edits you approve'),
    'obsidian': ('Read notes', 'Edit notes you approve'), 'rss': ('Read the feed', None), 'web_page': ('Watch the page', None),
    'browser': ('Read visits', None), 'gateway': ('Watch Machine health', None), 'shop': ('Read Shop orders', None),
    'rankshift': ('Read AI visibility', None), 'trakkr': ('Read AI visibility', None), 'search_console': ('Read search numbers', None),
}
for _key, (_reads, _does) in SWITCHES.items():
    SERVICES[_key]['reads'], SERVICES[_key]['does'] = _reads, _does
# What the page gets of each row (dashboard_parts.kinds_json): only what its scripts read
PAGE_FIELDS = ('short', 'sharing', 'unit', 'group')


def of(*, group=None, signin=None, flag=None):
    """The services whose row matches every field given, in this module's order: of(group=MAIL) is
    ('gmail', 'outlook', 'imap'). A tuple, so callers can use it where a hand-written one was."""
    want = {'group': group, 'signin': signin}
    return tuple(key for key, row in SERVICES.items()
                 if all(value is None or row[field] == value for field, value in want.items()) and (flag is None or row[flag]))


def field(name):
    """{service: its value} for every service with a value in this field: field('name') is names.SERVICES."""
    return {key: row[name] for key, row in SERVICES.items() if row[name]}


def transports():
    """{transport: service}: what an account's transport says its service is, when it has none of its own."""
    return {transport: key for key, row in SERVICES.items() for transport in row['transports']}


def android_apps():
    """{package: (services)}: the Android apps whose notifications repeat a connection, each with the services it repeats."""
    found = {}
    for key, row in SERVICES.items():
        for package in row['android']:
            found.setdefault(package, ())
            found[package] += (key,)
    return found


def page():
    """The rows as the page carries them, with only populated PAGE_FIELDS."""
    return {key: {name: row[name] for name in PAGE_FIELDS if row[name]} for key, row in SERVICES.items() if key not in INTERNAL}
