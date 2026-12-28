"""Tell the owner about other things that stopped by themselves and say nothing: LinkedIn's connections or a paced source's
older messages not read for days, a learned skill that switched itself off, a phone or Mac that brought messages in and
isn't heard from any more. One message per stop and one reminder, the way a stopped source is told
(machine/app/source_stopped.py, tell_once); the delivery worker calls step().

Told from what each keeps itself, nothing is stored here but when it was told. Nothing here for a source whose own sync
fails: that is source_stopped's, or it reads again by itself."""
import datetime as dt
import hashlib

import i18n
from machine import abilities, names
from machine.app import source_stopped
from machine.app.history import connector_pace
from machine.delivery.push import push_send
from machine.delivery.telegram import fleet_telegram
from machine.people import linkedin_connections
from machine.services import SERVICES
from machine.skills import core as skills
from machine.sources.connectors import silent_failure
from machine.store import history
import timeutil
from timeutil import local_tz

NAME = 'silent_stop:'
EVERY = dt.timedelta(minutes=5)
READS_OFF = dt.timedelta(days=2)
AWAKE = dt.timedelta(minutes=70)  # a phone or Mac gets this long after the computer woke: The Machine app checks in every hour
AWAY, BEFORE = dt.timedelta(days=3), dt.timedelta(days=7)  # silent this long, with something new in the week before
SKILL_NEWS = dt.timedelta(days=14)  # one that went off longer ago is no news


def _key(*parts):
    """What a link and a notification carry: says nothing by itself, as source_stopped.ref."""
    return hashlib.sha256('|'.join(map(str, parts)).encode()).hexdigest()[:12]


def _when(value):
    return i18n.locale_prefs.at_text(dt.datetime.fromisoformat(value).astimezone(local_tz()))


def reads_off(db, account, at):
    """What of this account hasn't been read for READS_OFF, while its messages still come in: ({'connections', 'older'}, since),
    or None. Each day's try failed (failed_since); a busy browser doesn't count."""
    pace = connector_pace(account)
    if not pace or account.get('shared') or not abilities.signals_on(account):
        return None
    row = db.execute('SELECT error FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
    if not row or row[0]:
        return None
    walk = (history.get(db, account['id']) or {}).get('state') or {}
    since = {'older': walk.get('failed_since')}
    if account.get('service') == 'linkedin':
        since['connections'] = linkedin_connections.get_state(db, account['id']).get('failed_since')
    found = {k: v for k, v in since.items() if v and at - dt.datetime.fromisoformat(v) > READS_OFF}
    return (set(found), min(found.values())) if found else None


def reads_off_text(account, off):
    """The same in a sentence, for the notice and the source's card."""
    what, since = off
    label, t = (SERVICES.get(names.account_service(account)) or {}).get('name') or account['service'], i18n.t
    return (t('{} connections and older messages haven’t been read since {}. New messages still come in.', label, _when(since)) if len(what) > 1 else
            t('{} connections haven’t been read since {}. New messages still come in.', label, _when(since)) if 'connections' in what else
            t('Older {} messages haven’t been read since {}. New messages still come in.', label, _when(since)))


def _tried(db, account, at):
    """Whether the last day's try of what reads_off tells was made: after a night or weekend asleep it wasn't yet, and may go well."""
    states = [(history.get(db, account['id']) or {}).get('state') or {}]
    if account.get('service') == 'linkedin':
        states.append(linkedin_connections.get_state(db, account['id']))
    return all(s.get('stopped_until', '') > at.isoformat() for s in states if s.get('failed_since'))


def _away(db, account, at):
    """Since when a phone or Mac that brought something in the week before is silent, once that is AWAY; else None."""
    row = db.execute('SELECT * FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
    found = silent_failure(db, account, row, at.isoformat())
    since = found and found['error'] in ('android_offline', 'imessage_offline') and found['silent_since']
    if not since or at - dt.datetime.fromisoformat(since) < AWAY:
        return None
    start = (dt.datetime.fromisoformat(since) - BEFORE).isoformat()
    return since if db.execute('SELECT 1 FROM events WHERE account_id=? AND history=0 AND ingested_at>=? LIMIT 1', (account['id'], start)).fetchone() else None


def standing(app, at):
    """{key: what tell_once says} of everything stopped now. One not tried since the computer woke waits."""
    out, t, woke = {}, i18n.t, at - getattr(app, 'silent_awake_since', at) < AWAKE
    with app.store.connect() as db:
        failing = {r[0] for r in db.execute("SELECT account_id FROM checkpoints WHERE coalesce(error,'')<>''")}
        for account in app.config.get('accounts') or ():
            if account['id'] in failing:  # for now nothing can be said of it: what was told isn't over, and not told again after
                out.update({_key(what, account['id']): {'waits': True} for what in ('reads', 'away')})
                continue
            link = lambda: source_stopped.links(app.config, source_stopped.ref(account))  # noqa: E731,B023 - used right here
            if (off := reads_off(db, account, at)):
                label = (SERVICES.get(names.account_service(account)) or {}).get('name') or account['service']
                title = t('{} is only partly read', label)
                body = reads_off_text(account, off) + ' ' + t('It tries again every day. Open {} in your Machine’s browser to see if it asks you something.', label)
                out[_key('reads', account['id'])] = {'full': (title, title, body), 'plain': (title, title, body), 'links': link(),
                                                     'waits': not _tried(db, account, at)}
            elif account.get('service') in ('android', 'imessage') and not account.get('shared') and (since := _away(db, account, at)):
                mac = account['service'] == 'imessage'
                title = t('Your Mac isn’t connected') if mac else t('Your phone isn’t sending')
                body = t('No iMessages have come in from it since {}. Open The Machine desktop app on your Mac.', _when(since)) if mac else \
                    t('Nothing has come in from its apps since {}. Open {} on your phone and check that notification access is on.', _when(since),
                      'The Machine' if account.get('transport') == 'machine_app' else 'OpenClaw')
                out[_key('away', account['id'])] = {'full': (title, title, body), 'plain': (title, title, body), 'links': link(), 'waits': woke}
        after = (at - SKILL_NEWS).isoformat()
        skills.ensure(db)
        for r in db.execute("SELECT id,name,note,updated_at FROM skills WHERE origin='learned' AND status='off' AND updated_at>=?", (after,)).fetchall():
            tries = str(r['note'] or '').removeprefix('failed:')
            if not tries.isdigit():
                continue
            plain = t('A learned skill is off')
            body = t('Its steps no longer worked on {} to-dos in a row, so it switched itself off. Turn it on again in Learning, Skills.', int(tries))
            out[_key('skill', r['id'], r['updated_at'])] = {'full': (t('Learned skill “{}” is off', r['name']), plain, body), 'plain': (plain, plain, body),
                                                            'links': source_stopped.links(app.config, 'skills', '#learning=')}
    return out


def step(app, current=None, push=push_send, telegram=fleet_telegram, mail=None):
    """Looks every EVERY. Returns {key: the channels it went to}."""
    at = current or timeutil.clock()
    last = getattr(app, 'silent_looked_at', None)
    if last and dt.timedelta(0) <= at - last < EVERY:
        return {}
    if not last or not dt.timedelta(0) <= at - last < 3 * EVERY:  # it started, or was asleep
        app.silent_awake_since = at
    app.silent_looked_at = at
    return source_stopped.tell_once(app, NAME, standing(app, at), at, push, telegram, mail)
