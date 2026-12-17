"""Whether a message to the bot is really a fresh request of its person's to this bot (docs/slack-bot.md#checked). The
cloud only passes messages on, so before anything is worked the Machine looks the message up in Slack itself, with its
person's own Slack connection to that workspace: there at that channel and ts, written by them, not edited, saying what
the job says, written to The Machine's bot (a mention of it, the direct message with it, or a reply in a thread it
already confirmed), and new when the job came. What the collector kept may spare the read, never decide against it.
Slack's own words and ids are what is worked from then on; the cloud's are only compared."""
import datetime as dt
import html
import json
import re

from machine.bot import jobs
from machine.sources import slack_bot
from machine.sources.slack import slack_hiccup, slack_name_table
from sources import SourceError, rate_limited, transient

OK, CONNECT, UNCONFIRMED, OLD = 'ok', 'connect', 'unconfirmed', 'old'
FRESH, AHEAD = 300, 60  # seconds a message may be older than its job's arrival here, or ahead of it (clocks)
LOCAL = ('alone', 'open', 'points', 'refers', 'looked', 'files')  # what this Machine decides about a message, never the cloud
PERSON = '\x00'
WRITTEN = (None, 'thread_broadcast', 'file_share')  # a person's own message, also one sent to the channel too or with a file
MEMBER = r'<@([UW][A-Z0-9]{2,20})(?:\|[^>]*)?>'
LEADING = re.compile(r'^\s*' + MEMBER + r'[\s,:]*')
TS = re.compile(r'\d{1,20}\.\d{1,10}')


def account(config, body):
    """This person's own Slack connection to the job's workspace, or None."""
    tenant, person = str(body.get('tenant') or '').lower(), str(body.get('person') or '').lower()
    return next((a for a in (config or {}).get('accounts') or () if isinstance(a, dict) and a.get('service') == 'slack' and not a.get('shared')
                 and tenant and person and str(a.get('team_id') or '').lower() == tenant and str(a.get('user_id') or '').lower() == person), None)


def plain(text, name=lambda member: PERSON):
    """Slack's markup as the cloud passes a message on (cloud slack_bot._names). name: what a person mentioned becomes."""
    text = re.sub(MEMBER, lambda m: name(m[1]), text)
    text = re.sub(r'<#[CG][A-Z0-9]+\|([^>]*)>', r'#\1', text)
    text = re.sub(r'<!(?:subteam\^[A-Z0-9]+\|)?@?([a-z]+)(?:[|^][^>]*)?>', r'@\1', text)
    text = re.sub(r'<((?:https?|mailto):[^|>]+)\|([^>]*)>', r'[\2](\1)', text)
    return html.unescape(re.sub(r'<((?:https?|mailto):[^|>]+)>', r'\1', text))


def same(slack_text, said):
    """Whether the job's text is this Slack message's as the cloud renders it (people named as it knows them), a
    leading mention left out."""
    said = ' '.join(str(said or '').split())
    for text in {slack_text, LEADING.sub('', slack_text)}:
        parts = ' '.join(plain(text).split()).split(PERSON)
        if re.fullmatch(r'@[^\n]{1,100}?'.join(re.escape(p) for p in parts), said, re.S):
            return True
    return False


def stored(store, account_id, message):
    """The message as the collector kept it, in the shape of Slack's own record, or None. Only ever a hint."""
    with store.connect() as db:
        row = db.execute("SELECT body,metadata FROM events WHERE account_id=? AND source_id=? AND kind='slack.message' AND deleted=0",
                         (account_id, message)).fetchone()
    if not row:
        return None
    meta = json.loads(row['metadata'])
    return {'ts': meta.get('message_ts'), 'user': meta.get('user_id'), 'text': row['body'], 'subtype': meta.get('subtype'),
            'bot_id': meta.get('bot_id'), 'thread_ts': meta.get('thread_ts'), **({'edited': {'ts': meta['edited_at']}} if meta.get('edited_at') else {})}


def live(source, channel, ts, thread):
    """Slack's own record of the message: a thread's reply is asked for under its thread, as the collector asks."""
    page = source.first('conversations.replies', {'channel': channel, 'ts': thread, 'oldest': ts, 'latest': ts, 'inclusive': 'true', 'limit': 2})
    found = next((m for m in page.get('messages') or () if isinstance(m, dict) and m.get('ts') == ts), None)
    return found if found and (thread == ts or found.get('thread_ts') == thread) else None


def theirs(record, person, said):
    return bool(record) and record.get('subtype') in WRITTEN and not record.get('bot_id') and not record.get('edited') \
        and str(record.get('user') or '').lower() == person and same(str(record.get('text') or ''), said)


def ours(app, source, account_id, member):
    """Whether this member is The Machine's bot: from what the collector learned, else Slack's users.info, kept."""
    known = app.__dict__.setdefault('bot_members', {})
    if (account_id, member) not in known:
        learned = (app.store.checkpoint(account_id) or {}).get('bot_users') or {}
        known[(account_id, member)] = learned[member] is True if member in learned else \
            slack_bot.the_app(source.get('users.info', {'user': member}).get('user') or {})
    return known[(account_id, member)]


def with_bot(app, source, account_id, channel):
    """Whether this direct message is the one with the bot."""
    other = app.__dict__.setdefault('bot_dms', {})
    if (account_id, channel) not in other:
        found = source.get('conversations.info', {'channel': channel}).get('channel') or {}
        other[(account_id, channel)] = found.get('user') if found.get('is_im') else None
    return bool(other[(account_id, channel)]) and ours(app, source, account_id, other[(account_id, channel)])


def to_the_bot(app, source, entry, account_id, channel, record):
    """A mention of this bot or the direct message with it (a reply without a mention: alone_with_bot)."""
    if entry['kind'] == 'mention':
        return any(ours(app, source, account_id, m) for m in re.findall(MEMBER, record['text']))
    return entry['kind'] == 'dm' and channel.startswith('D') and with_bot(app, source, account_id, channel)


def alone_with_bot(app, source, account_id, channel, ts, thread, person):
    """A reply without a mention, for the bot only while its thread holds just them and the bot since they last asked
    it there (a message of theirs this Machine confirmed): Slack's record of the reply, else None. One read: the thread
    from that message to this one."""
    with app.store.connect() as db:
        last = jobs.last_asked(db, f'{channel}:{thread}')
    if not last or thread == ts or float(last) >= float(ts):
        return None
    page = source.first('conversations.replies', {'channel': channel, 'ts': thread, 'oldest': last, 'latest': ts, 'inclusive': 'true', 'limit': 50})
    since = [m for m in page.get('messages') or () if isinstance(m, dict) and float(last) <= float(m.get('ts') or 0) <= float(ts)]
    if page.get('has_more') or not all(str(m.get('user') or '').lower() == person and not m.get('bot_id')
                                       or m.get('bot_id') and ours(app, source, account_id, m.get('user')) for m in since):
        return None  # someone else is in it now: a fresh mention asks the bot again
    return next((m for m in since if m.get('ts') == ts and m.get('thread_ts') == thread), None)


def named(store, text):
    """Slack's words as this Machine reads them: people by its own names for them, a leading mention left out."""
    text = LEADING.sub('', text)
    with store.connect() as db:
        names = slack_name_table(db, re.findall(MEMBER, text))
    return plain(text, lambda member: '@' + (names.get(member) or 'someone')).strip()


def confirm(app, entry):
    """(OK and what Slack says: {'message', 'thread', 'text', 'files'}), or (CONNECT, OLD or UNCONFIRMED, None), or (the
    seconds to wait before looking again, None)."""
    body = entry['body']
    found = account(app.config, body)
    if not found:
        return CONNECT, None
    if entry['kind'] == 'action':  # its message is the bot's own, which holds the button
        return (OK if (body.get('action') or {}).get('name') == 'stop' else UNCONFIRMED), None  # Stop: run.press, only on their own run
    message = jobs.place(body.get('message'))
    if not message:
        return UNCONFIRMED, None
    channel, ts = message.split(':')
    if not -AHEAD <= dt.datetime.fromisoformat(entry['created_at']).timestamp() - float(ts) <= FRESH:
        return OLD, None
    thread = str((body.get('message') or {}).get('thread') or ts)
    person, said, source = str(body['person']).lower(), body.get('text'), app.slack_source(found)
    try:
        record = stored(app.store, found['id'], message)
        if entry['kind'] == 'followup':
            thread = thread if thread != ts else str((record or {}).get('thread_ts') or ts)  # the collector knows the thread too
            record = alone_with_bot(app, source, found['id'], channel, ts, thread, person) if TS.fullmatch(thread) else None
            if not theirs(record, person, said):
                return UNCONFIRMED, None
        elif not (theirs(record, person, said) and to_the_bot(app, source, entry, found['id'], channel, record)):
            thread = thread if thread != ts else str((record or {}).get('thread_ts') or ts)  # the collector knows the thread too
            record = live(source, channel, ts, thread if TS.fullmatch(thread) else ts)
            if not (theirs(record, person, said) and to_the_bot(app, source, entry, found['id'], channel, record)):
                return UNCONFIRMED, None
    except SourceError as error:
        if rate_limited(error) or transient(error) or slack_hiccup(error):
            return max(5, min(600, int(error.retry_after or 60))), None
        return UNCONFIRMED, None
    text = named(app.store, str(record.get('text') or ''))
    return OK, {'message': message, 'thread': f"{channel}:{record.get('thread_ts') or ts}", 'text': text,
                'files': bool(record.get('files')) and not text}


def conversation(db, entry, found):
    """The cloud's conversation id while it fits what this Machine confirmed itself: new here, or used before only in this
    same thread (in a channel) or direct message, or, in a direct message, private work or work that waits for their
    answer (what the cloud links a reply there to). Otherwise the conversation of the message's own thread."""
    given, channel = entry['conversation'], found['message'].split(':')[0]
    threads = {r[0] for r in db.execute('SELECT thread FROM bot_jobs WHERE fleet=? AND conversation=? AND message IS NOT NULL', (entry['fleet'], given))}
    if threads <= ({t for t in threads if t.split(':')[0] == channel} if channel.startswith('D') else {found['thread']}):
        return given
    now = jobs.current(db, entry) if channel.startswith('D') else None
    waits = now and db.execute("SELECT 1 FROM preparations WHERE suggestion_id=? AND status='blocked'", (now['suggestion_id'],)).fetchone()
    return given if now and (now['alone'] or waits) else found['thread']
