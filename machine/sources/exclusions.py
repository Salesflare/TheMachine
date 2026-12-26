"""What a source leaves out: the owner's exclusion rules, the default ones (Android status notices, routine calendar
blocks, automatic mail subjects) and the checks a sync runs on each event. Moved out of assistant.py as is."""
import datetime as dt
import html
import re

from machine.abilities import signals_on
from machine.names import account_service
from machine.services import SERVICES
from machine.sources.reading import CALENDAR_SERVICES, short_outage
from machine.timeutil import now


def routine_recurring_instance(metadata):
    """A recurring meeting's occurrence that still starts at its original time and isn't canceled."""
    if not metadata.get('recurring_event_id') or metadata.get('status') == 'cancelled':
        return False
    start, original = metadata.get('start') or {}, metadata.get('original_start') or {}
    if not isinstance(start, dict) or not isinstance(original, dict):
        return False
    if start.get('date') or original.get('date'):
        return start.get('date') == original.get('date')
    try:
        return dt.datetime.fromisoformat(start['dateTime'].replace('Z', '+00:00')) == \
            dt.datetime.fromisoformat(original['dateTime'].replace('Z', '+00:00'))
    except (KeyError, ValueError, AttributeError):
        return False


def excluded_by_rules(rules, event):
    return first_rule(rules, event) is not None


def first_rule(rules, event):
    """The position in `rules` of the first rule that leaves this event out, None for none (excluded_by_rules).
    Owner-chosen noise that is never stored (account config `exclude`; a routine_recurring rule only skips the review, see
    routine_rules). A rule matches when
    all its conditions hold: `channels` (Slack channel names), `bots_only`, `packages`
    (Android package names), `chats` (WhatsApp or Telegram chat IDs), `senders` (email address substrings)
    or `routine_recurring` (calendar instances of a recurring event that weren't moved or canceled),
    usually combined with `titles` (exact event titles, case-insensitive), or `text`
    (case-insensitive regular expressions searched in the title and body)."""
    metadata = event.get('metadata') or {}
    for index, rule in enumerate(rules or []):
        if 'channels' in rule and metadata.get('channel_name') not in rule['channels']:
            continue
        if rule.get('bots_only') and not (metadata.get('bot_id') or metadata.get('subtype') == 'bot_message'):
            continue
        if 'packages' in rule and metadata.get('package_name') not in rule['packages']:
            continue
        if 'chats' in rule and metadata.get('chat_id') not in rule['chats']:
            continue
        if rule.get('routine_recurring') and not routine_recurring_instance(metadata):
            continue
        if 'titles' in rule and str(event.get('title', '')).strip().casefold() not in {t.casefold() for t in rule['titles']}:
            continue
        if 'text' in rule and not any(re.search(p, f"{event.get('title', '')} {event.get('body', '')}", re.I) for p in rule['text']):
            continue
        if 'senders' in rule and not any(s.lower() in str(metadata.get('from', '')).lower() for s in rule['senders']):
            continue
        return index
    return None


# Noise every owner has, on top of their own `exclude` rules. An account's `"default_exclude": false` turns these off.
# Android's own status notices (not storage or security warnings, which still come through).
ANDROID_STATUS_NOTICES = {'packages': ['android'], 'text': [r'is displaying over other apps', r'charging this device via usb',
                                                           r'usb debugging connected', r'wireless debugging connected', r'serial console enabled']}


# Recurring placeholders that weren't moved or canceled: the calendar says nothing new, so no review. They stay on the Calendar.
ROUTINE_CALENDAR = {'routine_recurring': True, 'titles': ['Lunch', 'Block', 'Blocked', 'Busy', 'Focus', 'Focus time', 'Deep work', 'Home',
                                                          'Office', 'Commute', 'Gym', 'Stand up', 'Standup', 'Daily standup', 'Happy birthday!']}


def routine_rules(rules):
    """(dropping, keeping): a `routine_recurring` rule only keeps a meeting out of the review. The meeting is still on the
    owner's day, so it is stored (already reviewed) for the Calendar and Talk. Every other rule means never stored."""
    rules = rules or []
    return [r for r in rules if not r.get('routine_recurring')], [r for r in rules if r.get('routine_recurring')]


# The default rules by name, for what a sync counts as left out by which rule (machine/store/coverage_spans.py)
DEFAULT_RULES = {'android_status_notices': ANDROID_STATUS_NOTICES, 'routine_calendar': ROUTINE_CALENDAR}

# The phone's notifications from an app whose own connection reads the same account (connected_apps). Not an `exclude`
# rule: it is worked out for each page from the connections and their health right then (EventsStore.commit_page), only
# keeps new notifications out (a row already kept stays, and updates), and each one it keeps out is counted with the
# connection and CONNECTED_APPS_VERSION (coverage_spans `default_rule`, ref 'android_connected_apps:<connection id>').
CONNECTED_APPS, CONNECTED_APPS_VERSION = 'android_connected_apps', '5'
# What each app's connection brings in, by Android's notification category (metadata `category`: 'email', 'msg'):
# only those notifications stay out. Anything else (a calendar reminder in Outlook, a Slack reminder) and one with no
# category come in: a copy twice is better than one lost. An app not listed always comes in: Teams (its connection reads
# channel posts only with an admin's OK, often missing, a few channels a run, and a notification doesn't say chat or
# channel, so a channel post would be lost),
# LinkedIn (invites, comments, mentions: its connection reads only messages, which its notifications don't tell apart),
# Salesflare (reminders, tasks), X (likes, follows, posts), GitHub, WhatsApp and WhatsApp Business (which number a
# WhatsApp connection reads is not recorded, and Business holds its own), Google Calendar, Stripe and Intercom (several
# calendars, accounts or workspaces, and an account line that doesn't tell which).
MAIL_ONLY, CHAT_ONLY = frozenset({'email'}), frozenset({'msg'})
COVERS = {'com.google.android.gm': MAIL_ONLY, 'com.google.android.gm.lite': MAIL_ONLY, 'com.microsoft.office.outlook': MAIL_ONLY,
          'com.microsoft.outlooklite': MAIL_ONLY, 'com.Slack': CHAT_ONLY,
          'org.telegram.messenger': CHAT_ONLY, 'org.telegram.messenger.web': CHAT_ONLY, 'org.thunderdog.challegram': CHAT_ONLY,
          'org.thoughtcrime.securesms': CHAT_ONLY}
# Apps that can hold several accounts at once (mailboxes, workspaces, Telegram's accounts): a notification stays out
# only when its account line (Android's subText, metadata `account_line`) is exactly a connected account's address or
# workspace or team name (casefolded, spaces collapsed): a longer line that contains one is another account. Never its
# title or text, which can mention any address or company, and never a person's username or handle, which can be
# someone's first name or another workspace's. No account line, or another account's, and it comes in.
SEVERAL_ACCOUNTS = {'com.google.android.gm', 'com.google.android.gm.lite', 'com.microsoft.office.outlook', 'com.microsoft.outlooklite',
                    'com.Slack', 'org.telegram.messenger', 'org.telegram.messenger.web', 'org.thunderdog.challegram'}
NAME_FIELDS = ('email', 'workspace_name', 'account_name', 'workspace')  # an address, workspace or team: never a username or handle
NAME_MIN = 3  # shorter names are not looked for in a notification
LIVE_MAX = 6 * 3600  # a connection with no good read for this long is not counted on: the phone's copies come in


def account_names(account):
    """What a connection's notifications on the phone can name it by: its address, workspace or team (NAME_FIELDS). Not
    a person's name, username or handle, which a message or another workspace can say too."""
    found = [account.get(field) for field in NAME_FIELDS]
    return sorted({' '.join(str(n).split()).casefold() for n in found if n and len(str(n).strip()) >= NAME_MIN})


def healthy(db):
    """The ids of connections that read without trouble now: a good read within LIVE_MAX and no error since, or a short
    outage (sources.short_outage). A signed-out WhatsApp, an expired Gmail or a sync that stopped is not one: the phone's
    copy comes in then."""
    return healthy_rows(db.execute('SELECT account_id,last_success,error,failures FROM checkpoints').fetchall())


def healthy_rows(rows, at=None):
    """healthy, from (account_id, last_success, error, failures) rows."""
    at = at or dt.datetime.fromisoformat(now())
    return {r[0] for r in rows if recent(r[1], at) and (not r[2] or short_outage(r[2], r[3]))}


def recent(last_success, at):
    """Whether the last good read was within LIVE_MAX of `at`. Unreadable or in the future: no."""
    try:
        when = dt.datetime.fromisoformat(str(last_success))
    except ValueError:
        return False
    when = when if when.tzinfo else when.replace(tzinfo=dt.timezone.utc)
    return 0 <= (at - when).total_seconds() <= LIVE_MAX


def connected_apps(config, account, ok, field='android'):
    """{package: [(connection id, names or None, categories)]} for the phone account `account`: the apps whose notifications repeat
    a connection that is on here, reads (Brings in signals), is the owner's own and is in `ok` (healthy). Names for an
    app with several accounts (SEVERAL_ACCOUNTS), None for one with one; the categories it brings in (COVERS). One
    mapping for every source (machine/services.py `android`).
    field='calls': for the phone's calls (machine/sources/phone_calls.py), their own table: the apps whose calls a
    connection brings in itself (a phone system's, services `calls`, none today, so every call comes in). Never COVERS,
    which is about notifications: no names (a call has no account line) and categories None (every call through it). A
    call the phone made itself (no app) is never one of them."""
    apps = {}
    for a in config.get('accounts') or []:
        if not isinstance(a, dict) or a.get('id') == account.get('id') or a.get('shared') or not signals_on(a) or a.get('id') not in ok:
            continue
        for package in SERVICES.get(account_service(a), {}).get(field, ()):
            if field == 'calls':
                apps.setdefault(package, []).append((a['id'], None, None))
                continue
            if package not in COVERS:
                continue
            names = account_names(a) if package in SEVERAL_ACCOUNTS else None
            if names != []:
                apps.setdefault(package, []).append((a['id'], names, COVERS[package]))
    return apps


def connected_app(apps, event):
    """The id of the connection a notification repeats (connected_apps), None when it is for none, or it can't be told.
    Only a notification of a category the connection brings in (COVERS); an app with several accounts: only by its
    account line (metadata `account_line`), never its title or text."""
    meta = event.get('metadata') or {}
    category = str(meta.get('category') or '')
    line = ' '.join(str(meta.get('account_line') or '').split()).casefold().removeprefix('@')
    for connection, names, categories in apps.get(meta.get('package_name')) or ():
        if categories is not None and category not in categories:  # a reminder, call or event, or no category: not read there
            continue
        # the whole line is the name: "Acme Community" is not workspace "Acme", "Sam Doe" not handle "sam"
        if names is None or line and line in {n.removeprefix('@') for n in names}:
            return connection
    return None


def default_exclusions(config, account):
    if account.get('service') == 'android':
        return [] if account.get('default_exclude') is False else [ANDROID_STATUS_NOTICES]
    if account.get('default_exclude') is False:
        return []
    if account.get('service') in CALENDAR_SERVICES:
        return [ROUTINE_CALENDAR]
    return []


# Calendar invite acceptances are noise in every email source. Subject-only, case-insensitive; config `excluded_email_subjects` overrides.
DEFAULT_EXCLUDED_EMAIL_SUBJECTS = [
    r"^\s*(accepted|geaccepteerd|aanvaard|accepté|acceptée|angenommen|akzeptiert|aceptado|aceptada|aceito|aceita"
    r"|accettato|accettata|zaakceptowano|godkänt|accepteret|godtatt|hyväksytty)\s*:",
]


def email_subject_excluded(config, subject):
    normalized = html.unescape(str(subject or '')).replace('’', "'").replace('‘', "'")
    return any(re.search(pattern, normalized, re.I)
               for pattern in config.get('excluded_email_subjects', DEFAULT_EXCLUDED_EMAIL_SUBJECTS))


def calendar_title_excluded(account, title):
    # Narrow owner-requested title matching; do not suppress birthday-related
    # meetings merely because their descriptions mention someone's birthday.
    normalized = html.unescape(str(title or '')).replace('’', "'").casefold()
    return any(str(term).replace('’', "'").casefold() in normalized
               for term in account.get('excluded_title_terms', []) if term)
