"""Tell the owner when a source they use stopped and only they can start it again: its sign-in ended, or its access was
taken away. A mailbox that stops says nothing by itself, and an empty list reads as a quiet day.

The delivery worker calls step(). It says so once per stop, WAIT after it was first seen, and once more REMIND_AFTER
later while it still stands: by the owner's channels for Results and questions (kind 'result'), within their hours and
never at night. Sources that share a sign-in (Gmail and Google Calendar) are one stop, told by the mailbox.

Not told, only on the dashboard: a fault of the source itself, a limit or no network (we keep trying: one line in Needs
you after a day, dashboard/shell-needs-you.js), one that never worked, was paused or had nothing new in USED_DAYS, a
Fleet's shared one, and a stop signing in again can't end (its code, an update, a brand).

Whether it stopped is connection_state.of, as Connections says it. What was told is kept in milestones (NAME and the
sign-in's ref): times only, never a name or an address. When it reads again the notice goes, and the stop is over after
SAME_STOP without a new one, so a sign-in that comes and goes is one stop."""
import datetime as dt
import hashlib
import json
import re

import i18n
from machine import abilities, connection_state, names, notify
from machine.config import LOG
from machine.dashboard_link import dashboard_link
from machine.delivery.push import app_wake, push_reach, push_send, quick_web
from machine.delivery.telegram import fleet_telegram
from machine.model_usage import telegram_on
from machine.security_levels import notify_text
from machine.services import SERVICES
from machine.sources.reading import CALENDAR_SERVICES, MAIL_SERVICES
from machine.store import machine_cards
from machine.store.first_look import forget_source_stop, note_source_stop
import timeutil
from timeutil import in_hours, is_work_day, local_tz, next_work_day, quiet_hours

NAME = 'source_stopped:'
WAIT, REMIND_AFTER, SAME_STOP = dt.timedelta(hours=1), dt.timedelta(days=3), dt.timedelta(days=1)
EVERY = dt.timedelta(minutes=5)  # the delivery worker comes by every few seconds
USED_DAYS = 60
REMIND_DAYS = 3  # working days, for what tell_once tells
LINK = '#reconnect='  # opens Connections at that sign-in's Reconnect (dashboard/connections-link.js)
SIGN_IN = re.compile(r'(auth|unauthor|invalid_grant|signin_expired|HTTP_401)')
ACCESS = re.compile(r'(forbidden|permission|HTTP_403)|^imessage_no_access$')
LIMIT = re.compile(r'(limit|quota|not_installed|HTTP_429)', re.I)
GOOGLE, MICROSOFT = ('gmail', 'calendar'), ('outlook', 'outlook_calendar')


def sign_in(account, error=''):
    """What signs this account in, the same for the sources one sign-in serves (accountOf, dashboard/shell-needs-you.js)."""
    service, address = names.account_service(account), str(account.get('email') or '').strip().lower()
    who = 'google' if 'google_signin_expired' in error or service in GOOGLE else \
        'microsoft' if re.search(r'microsoft_signin_(expired|blocked)', error) or service in MICROSOFT else ''
    return f'{who}|{address}' if who and address else account['id']


def ref(account, error=''):
    """That sign-in's own code in links and notifications, which pass through the phone makers: says nothing by itself."""
    return hashlib.sha256(sign_in(account, error).encode()).hexdigest()[:12]


def why(view, account):
    """'signin', 'access' or 'blocked' when only the owner can start this source again, else ''."""
    error, code = str(view.get('error') or ''), connection_state.of(view, account)['code']
    if code == connection_state.SIGNED_OUT:
        return 'signin'
    if code != connection_state.NEEDS_OWNER or LIMIT.search(error):
        return ''
    if error == 'microsoft_signin_blocked':
        return 'blocked'
    return 'signin' if SIGN_IN.search(error) else 'access' if ACCESS.search(error) else ''


def used(db, account, since):
    """Whether anything new came in through it in the USED_DAYS before it stopped."""
    start = (dt.datetime.fromisoformat(since) - dt.timedelta(days=USED_DAYS)).isoformat()
    return bool(db.execute('SELECT 1 FROM events WHERE account_id=? AND history=0 AND ingested_at>=? LIMIT 1', (account['id'], start)).fetchone())


def standing(store, config):
    """({ref: [(why, account, view)]} of the sign-ins that stopped, {ref} of those with any trouble at all)."""
    accounts = [a for a in config.get('accounts') or () if not a.get('shared') and abilities.signals_on(a)]
    with store.connect() as db:
        failing = {r[0] for r in db.execute('SELECT account_id FROM checkpoints WHERE error IS NOT NULL')}
        accounts = [a for a in accounts if a['id'] in failing]
        views = {v['id']: v for v in store.connector_views(db, accounts)} if accounts else {}
        stops, trouble = {}, set()
        for account in accounts:
            view = views.get(account['id']) or {}
            key = ref(account, str(view.get('error') or ''))
            trouble.add(key)
            reason = why(view, account)
            if reason and view.get('last_success'):  # one that never worked is still being set up
                stops.setdefault(key, []).append((reason, account, view))
        for key in [k for k, found in stops.items() if not any(used(db, a, v['last_success']) for _, a, v in found)]:
            del stops[key]  # hardly used: its line on the dashboard is enough
    return stops, trouble


def kept(db, start=NAME):
    """{ref: what was noted of its stop}."""
    out = {}
    for name, detail in db.execute('SELECT name,detail FROM milestones WHERE name>=? AND name<?', (start, start[:-1] + ';')):
        try:
            out[name[len(start):]] = dict(json.loads(detail))
        except (TypeError, ValueError):
            out[name[len(start):]] = {}
    return out


def _moment(value):
    try:
        return dt.datetime.fromisoformat(value) if value else None
    except (TypeError, ValueError):
        return None


def called(found, config, named=True):
    """(the source with whose it is, its kind alone, why, its account and view) of one stop: the mailbox when it is one of its sources."""
    reason, account, view = min(found, key=lambda f: (names.account_service(f[1]) not in MAIL_SERVICES, f[1]['id']))
    service = names.account_service(account)
    label = (SERVICES.get(service) or {}).get('name') or service
    name = names.account_name(account, config.get('accounts') or (), label)
    return f'{label} ({name})' if named and name != label and not names.SLUG.fullmatch(name) else label, label, reason, account, view


def words(found, config, still=False, named=True):
    """(title, short title, what it means) of one stop."""
    full, label, reason, account, view = called(found, config, named)
    service = names.account_service(account)
    t = i18n.t
    if reason == 'blocked':
        say = lambda who: t('Your organization still blocks {}', who) if still else t('Your organization blocks {}', who)  # noqa: E731
    elif reason == 'access':
        say = lambda who: t('{} still needs your help', who) if still else t('{} needs your help', who)  # noqa: E731
    else:
        say = lambda who: t('{} still needs you to sign in again', who) if still else t('{} needs you to sign in again', who)  # noqa: E731
    at = i18n.locale_prefs.at_text(dt.datetime.fromisoformat(view['last_success']).astimezone(local_tz()))
    body = (t('New mail hasn’t come in since {}.', at) if service in MAIL_SERVICES else
            t('Calendar changes haven’t come in since {}.', at) if service in CALENDAR_SERVICES else t('Nothing new has come in since {}.', at))
    if reason == 'blocked':
        body += ' ' + t('Ask your admin to allow The Machine.')
    return say(full), say(label), body


def links(config, key, link=LINK):
    """(for an email or Telegram, for a push): Connections at that Reconnect. A hosted Machine's emails go through the
    account's /open, which asks to sign in first (ai_signin.signin_url); a push opens the dashboard it came from."""
    here, manage = dashboard_link(config, link + key), str(config.get('manage_url') or '')
    there = manage.rsplit('/setup', 1)[0] + '/open' + link + key if manage.startswith('https://') else here
    return there, here or there


def tell(app, key, found, note, still, push, telegram, mail):
    """Says one stop on the owner's channels (say)."""
    return say(app, 'source-' + key, words(found, app.config, still), words(found, app.config, still, False), links(app.config, key),
               note, still, push, telegram, mail)


def say(app, tag, full, plain, to, note, still, push, telegram, mail):
    """One notice about something that stopped, by the owner's channels for Results and questions. full and plain: (title,
    short title, text), plain without a name for an owner who keeps text out of notifications. Returns the channels it went
    to; `note` gets the Telegram message, to end it."""
    config, went = app.config, []
    with app.store.connect() as db:
        title, short, body = full if notify_text(db, True) else plain
    url, push_to = to
    subscriptions, phones = push_reach(app.store, config)
    if subscriptions or phones:
        line = title if len(title) <= notify.APP_LINE else short
        if push(app.store, config, subscriptions, {'title': title, 'body': body, 'url': push_to or './', 'tag': tag, '_line': line, '_body': body,
                                                   '_state': 'needs', 'actions': quick_web('view')}, tag, kind='result', wake='result'):
            went.append('push')
    if telegram_on(config) and app.notify_on('result', 'telegram'):
        try:
            sent = telegram(config, {'text': f'{title}. {body}'.strip(), 'buttons': [[{'text': i18n.t('Open'), 'url': url}]] if url else []})
            message = str((sent or {}).get('messageId') or '')
            note['telegram'] = message if message.isdigit() else ''
            went.append('telegram')
        except Exception as error:  # noqa: BLE001 - the dashboard still says it
            LOG.warning('source stopped telegram error=%s', type(error).__name__)
    target = app.notify_mail_target() if app.notify_on('result', 'email') else None
    if target:
        from machine.app import ai_signin
        text = '\n\n'.join(filter(None, (title, body, url and i18n.t('Open The Machine: {}', url),
                                        (off := ai_signin.off_url(config)) and f"[{i18n.t('Turn these emails off in Settings, Notifications')}]({off})")))
        delivery = hashlib.sha256(f"source-stopped\n{tag.removeprefix('source-')}\n{note['at']}\n{still}".encode()).hexdigest()[:32]
        if (mail or notify.mail)(*target, title, text, delivery=delivery):
            went.append('email')
    LOG.info('source stopped told reminder=%d channels=%s', still, ','.join(went) or '-')
    return went


def at_night(local):
    start, end = quiet_hours()
    return start <= local.hour < end if start <= end else local.hour >= start or local.hour < end


def over(app, key, note, telegram):
    """It reads again: the phone's notification goes, and the Telegram message says so."""
    tag = 'source-' + key
    with app.store.connect() as db:
        notify.app_line_forget(db, tag)
        notify.push_forget(db, tag)
    try:
        app_wake(app.store, app.config, 'clear', tag)
        if note.get('telegram') and telegram_on(app.config):
            telegram(app.config, {'text': i18n.t('Solved: it reads again.'), 'buttons': []}, message_id=note['telegram'])
    except Exception as error:  # noqa: BLE001 - tidying up is best effort
        LOG.warning('source stopped clear error=%s', type(error).__name__)


def remind_at(told, days=REMIND_DAYS):
    """The same time `days` working days later."""
    local = told.astimezone(local_tz())
    for _ in range(days):
        local = next_work_day(local + dt.timedelta(days=1))
    return local


def tell_once(app, name, found, at, push, telegram, mail, clear=True):
    """Tells what else stopped by itself: each once, on a work day within the owner's hours, and once more REMIND_DAYS
    later while it still stands. found: {key: {'full', 'plain', 'links' (say), 'tag'?, 'waits'? (not now), 'said'? (told
    already, elsewhere)}}; name: where it is kept in milestones. What is over is forgotten and its notification goes (not
    clear: the to-do it opens takes it along).
    Returns {key: the channels it went to}."""
    local, went = at.astimezone(local_tz()), {}
    with app.store.connect() as db:
        noted = kept(db, name)
    for key in noted.keys() - found.keys():
        with app.store.connect() as db:
            forget_source_stop(db, name + key)
        if clear:
            over(app, key, {}, None)
    if not is_work_day(local) or not in_hours(local) or at_night(local):
        return went
    for key, stop in found.items():
        note = dict(noted.get(key) or {})
        told = _moment(note.get('told'))
        still = bool(told) and not note.get('reminded') and at >= remind_at(told)
        if stop.get('waits') or told and not still:
            continue
        note['reminded' if still else 'told'] = at.isoformat()
        with app.store.connect() as db:  # kept before it goes, so a restart never says it twice
            note_source_stop(db, name + key, at.isoformat(), note)
        if stop.get('said'):
            continue
        again = lambda w: (i18n.t('Reminder: {}', w[0]), w[1], w[2]) if still else w  # noqa: E731,B023 - used right here
        went[key] = say(app, stop.get('tag') or 'source-' + key, again(stop['full']), again(stop['plain']), stop['links'], {'at': note['told']}, still,
                        push, telegram, mail)
    return went


def step(app, current=None, push=push_send, telegram=fleet_telegram, mail=None):
    """Looks at the sources every EVERY and tells what has to be told. Returns {ref: the channels it went to}."""
    at = current or timeutil.clock()
    last = getattr(app, 'sources_looked_at', None)
    if last and dt.timedelta(0) <= at - last < EVERY:
        return {}
    app.sources_looked_at = at
    stops, trouble = standing(app.store, app.config)
    with app.store.connect() as db:
        noted = kept(db)
    if not stops and not noted:
        return {}
    local, went = at.astimezone(local_tz()), {}
    night = at_night(local)
    with app.store.connect() as db:  # LinkedIn's sign-in, asked for by a to-do about its sequences (sequence_stops.py)
        asked = {c['account'] for c in machine_cards.sequence_cards(db) if c['why'] in ('signed-out', 'security-check')} if stops else set()
    for key, note in noted.items():
        if key in trouble:
            continue
        ended = _moment(note.get('over'))
        if not ended:
            if note.get('told'):
                over(app, key, note, telegram)
            with app.store.connect() as db:
                note_source_stop(db, NAME + key, at.isoformat(), {**note, 'over': at.isoformat(), 'telegram': ''})
        elif at - ended >= SAME_STOP:
            with app.store.connect() as db:
                forget_source_stop(db, NAME + key)
    for key, found in stops.items():
        note = {k: v for k, v in (noted.get(key) or {}).items() if k != 'over'}
        back = _moment((noted.get(key) or {}).get('over'))
        first, told = _moment(note.get('at')), _moment(note.get('told'))
        if not first or back and (at - back >= SAME_STOP or not told):  # a new stop: its hour starts now
            note, first, told = {'at': at.isoformat()}, at, None
        still = bool(told) and not note.get('reminded') and at - told >= REMIND_AFTER
        due = (still or not told and at - first >= WAIT) and in_hours(local) and not night and not any(a['id'] in asked for _, a, _ in found)
        if due:
            note['reminded' if still else 'told'] = at.isoformat()
        if note != noted.get(key):
            with app.store.connect() as db:  # kept before it goes, so a restart never says it twice
                note_source_stop(db, NAME + key, at.isoformat(), note)
        if due:
            went[key] = tell(app, key, found, note, still, push, telegram, mail)
            if note.get('telegram'):
                with app.store.connect() as db:
                    note_source_stop(db, NAME + key, at.isoformat(), note)
    return went
