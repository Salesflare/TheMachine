"""Tell the owner once when the main model's sign-in ends, even if they don't open the dashboard.
The delivery worker sends push, Telegram and one email within work hours, by the owner's choices for Results and
questions (kind 'result'). OpenClaw's OAuth is renewable, so warn only when a check or the broker confirms a lapse.

Claude Code's sign-in can have a fixed end date: send its one email up to three days ahead in that case.
Email uses the control plane's mailer, like the digest, on hosted or paired Machines.

Still signed out REMIND_AFTER later: one more email, with how many messages wait (remind). And one last one
REMIND_AGAIN after that, while nothing was checked in between (remind_again). Never a third."""
import datetime as dt
import hashlib
import json

import i18n
import model_check
from machine import notify
from machine import claude_signin
from machine.config import LOG
from machine.credentials import enabled as broker_enabled, own_chatgpt
from machine.dashboard_link import dashboard_link
from machine.delivery.push import push_reach, push_send, quick_web
from machine.delivery.telegram import fleet_telegram
from machine.model_usage import telegram_on
from machine.store.first_look import note_ai_signin_reminder, note_ai_signin_told
from models import claude_plan_route, oauth_configured, openclaw_model, signin_provider
import timeutil
from timeutil import in_hours, local_tz

TEXT = 'Claude is signed out, so nothing new gets checked or prepared.'
CHATGPT_TEXT = 'ChatGPT is signed out, so nothing new gets checked or prepared.'
OTHER_TEXT = 'Your AI is signed out, so nothing new gets checked or prepared.'
LAPSE_BODY = 'Nothing new gets checked or prepared until you sign in again.'
SOON = ('Your Claude sign-in ends today.', 'Your Claude sign-in ends tomorrow.', 'Your Claude sign-in ends in 2 days.')
SOLVED_WITHIN = dt.timedelta(minutes=30)
REMIND_AFTER = dt.timedelta(days=3)  # after the sign-in's end was told
REMIND_AGAIN = 14  # days after the first reminder went
AGAIN_WITHIN = 7  # and at most this many days later than that: an id is kept a month at the control plane


def soon_solved(config, provider, key, local):
    """A ChatGPT sign-in that ended minutes ago on a hosted Machine: Included AI may take over by itself, so nothing is said yet."""
    if provider != 'chatgpt' or config.get(own_chatgpt.MOVES) is not True:
        return False
    try:
        return local - dt.datetime.fromisoformat(key) < SOLVED_WITHIN
    except (TypeError, ValueError):
        return False


def lapse(found):
    """The key of a sign-in that ended, or None while it holds (or nothing can tell)."""
    if not found or found['signed_in']:
        return None
    return found.get('expires_at') or str(claude_signin.stamp())


def told(db, name):
    row = db.execute('SELECT detail,at FROM milestones WHERE name=?', (name,)).fetchone()
    try:
        detail = json.loads(row[0]) if row else None
    except (TypeError, ValueError):
        detail = None
    return {**detail, 'at': row[1]} if isinstance(detail, dict) else {}


def told_today(db, day):
    """(a first notice, a reminder) went out on this day, about any AI: never both on one."""
    rows = [(at, json.loads(detail or '{}')) for at, detail in db.execute("SELECT at,detail FROM milestones WHERE name LIKE '%_signin_told'")]
    return any(at[:10] == day for at, _ in rows), any(d.get('reminded') and d.get('remind_tried') == day or d.get('again_tried') == day for _, d in rows)


def signout_text(provider):
    if provider == 'chatgpt':
        return 'ChatGPT is signed out', CHATGPT_TEXT
    if provider in ('claude', 'anthropic'):
        return 'Claude is signed out', TEXT
    return 'Your AI is signed out', OTHER_TEXT


def still_text(provider):
    if provider == 'chatgpt':
        return 'ChatGPT is still signed out'
    if provider in ('claude', 'anthropic'):
        return 'Claude is still signed out'
    return 'Your AI is still signed out'


def mail_text(subject, body, url, off=''):
    """The email's headline, effect on work, how to sign in again, and where these emails turn off."""
    lines = [subject, *([body] if body else [])]
    if url:  # its own line: the email's button (the control plane's notify_mail.layout)
        lines.append(i18n.t('Sign in again: {}', url))
    if off:
        lines.append(f"[{i18n.t('Turn these emails off in Settings, Notifications')}]({off})")
    return '\n\n'.join(lines)


def oauth_lapse(config, model, checked, service=None):
    """Provider and stable key of a sign-out, from the model check or the broker's confirmed revocation."""
    provider = model_check.oauth_signed_out(config, checked, model)
    if not provider and signin_provider(model) == 'chatgpt' and (service or {}).get('state') == 'signed_out' and (
            str(model).startswith('openai-codex/') or oauth_configured(config, model)):
        provider = 'chatgpt'
    if provider:
        return provider, model_check.oauth_epoch(checked, provider)
    return None, None


def ai_step(manage):
    """The set-up page on its AI step. Named in the query too: with the #part alone it opens on Mail while no mail is
    connected. An account site that doesn't know the name goes by the #part, as before."""
    return manage + '?step=model#model'


SHEET = '#signin-ai='  # opens the dashboard's own sign-in sheet (dashboard/shell-ai-signin.js)
SHEETS = ('chatgpt', 'claude')  # another AI: 'pick', the window that chooses one (dashboard/shell-ai-pick.js)


def signin_url(config, provider=None):
    """Where the owner signs in again, for an email or Telegram: on a hosted Machine the dashboard with its sign-in sheet
    open, through the account's /open as off_url does; an AI without a sheet has the window that chooses one. Else the dashboard."""
    manage = str(config.get('manage_url') or '')
    if not manage.startswith('https://'):
        return dashboard_link(config)
    return manage.rsplit('/setup', 1)[0] + '/open' + SHEET + (provider if provider in SHEETS else 'pick')


def push_url(config, provider):
    """The same for a push: straight to the dashboard it came from, so the phone's app opens its own page."""
    return str(config.get('manage_url') or '').startswith('https://') and dashboard_link(config, SHEET + (provider if provider in SHEETS else 'pick')) \
        or signin_url(config, provider)


def off_url(config):
    """The email switch of Results and questions on the dashboard (settings-notify.js), through the account's /open on a
    hosted Machine: that one asks to sign in first, and an email's links go to one host (cloud/notify_mail.py)."""
    manage, part = str(config.get('manage_url') or ''), '#settings/resultmail'
    return manage.rsplit('/setup', 1)[0] + '/open' + part if manage.startswith('https://') else dashboard_link(config, part)


def still_out(app, provider, key):
    """Whether this same sign-in is still the one that ended, read again now: not signed in again, nor on another AI."""
    config = app.config
    if claude_plan_route(config):
        claude_signin.stale()
        return provider == 'claude' and lapse(claude_signin.read(config)) == key
    with app.store.connect() as db:
        checked = model_check.last(db)
    # a sign-in that changed since the last check is checked again first
    return provider == signin_provider(openclaw_model(config)) and (checked or {}).get('stamp') in (None, model_check.sign_in_stamp(config))


def remind(app, provider, key, prior, local, mail=None):
    """The one reminder that a sign-in is still ended, by email only (a phone or Telegram already said it to who looks
    there). Tried once a day until the mailer took it, then never again for this sign-in: what was sent is kept here
    and, by the delivery's id, at the control plane, which also holds it back for an account that closed, canceled or
    paused its Machine (cloud/notify_mail.py). Returns the channels it went to."""
    config = app.config
    if not key or prior.get('lapse') != key or prior.get('reminded') == key or prior.get('remind_tried') == local.date().isoformat():
        return []
    waited = local - dt.datetime.fromisoformat(prior['at'])
    if waited < REMIND_AFTER or waited >= REMIND_AFTER + dt.timedelta(days=1) and local.weekday() >= 5:
        return []  # one that is late (the Machine was off, or runs this for the first time) waits for a working day
    target = app.notify_mail_target() if app.notify_on('result', 'email') else None
    if not target or not still_out(app, provider, key):
        return []
    name = f'{provider}_signin_told'
    with app.store.connect() as db:
        if told_today(db, local.date().isoformat())[0]:
            return []
        waiting = app.review_waiting(db)[0] if (config.get('review_worker') or {}).get('enabled') else 0
        note_ai_signin_reminder(db, name, remind_tried=local.date().isoformat())
    subject = i18n.t(still_text(provider))
    body = i18n.t('{} messages are waiting to be checked.', i18n.Number(waiting)) if waiting else ''
    # A control plane from before the reminder refuses an id with this word, so none goes out without its checks
    delivery = 'signin-reminder-' + hashlib.sha256(f'{provider}-signin-reminder\n{key}'.encode()).hexdigest()[:32]
    went = bool((mail or notify.mail)(*target, subject, mail_text(subject, body, signin_url(config, provider), off_url(config)),
                                        delivery=delivery))
    if went:
        with app.store.connect() as db:
            note_ai_signin_reminder(db, name, reminded=key)
    LOG.info('ai signin reminder sent=%d', went)
    return ['email'] if went else []


def again_text(provider):
    if provider == 'chatgpt':
        return 'Sign in to ChatGPT again to get your messages checked'
    if provider in ('claude', 'anthropic'):
        return 'Sign in to Claude again to get your messages checked'
    return 'Sign in to your AI again to get your messages checked'


def remind_again(app, provider, key, prior, local, mail=None):
    """The second and last reminder, REMIND_AGAIN days after the first one went (`remind_tried`, the day of its last try),
    while messages wait and no check finished since the sign-in's end was told. Tried once a day for AGAIN_WITHIN days
    under one id, which the control plane sends once and only for a hosted Machine that is paid for or in its trial."""
    config, today = app.config, local.date()
    if not key or prior.get('reminded') != key or prior.get('again') == key or prior.get('again_tried') == today.isoformat():
        return []
    late = (today - dt.date.fromisoformat(prior['remind_tried'])).days - REMIND_AGAIN
    if not 0 <= late <= AGAIN_WITHIN or late and local.weekday() >= 5:
        return []
    target = app.notify_mail_target() if app.notify_on('result', 'email') else None
    if not target or not (config.get('review_worker') or {}).get('enabled') or not still_out(app, provider, key):
        return []
    name = f'{provider}_signin_told'
    with app.store.connect() as db:
        waiting = app.review_waiting(db)[0]
        checked = db.execute("SELECT max(finished_at) FROM review_runs WHERE status='ok'").fetchone()[0]
        if not waiting or told_today(db, today.isoformat())[0] or (
                checked and dt.datetime.fromisoformat(checked) > dt.datetime.fromisoformat(prior['at'])):
            return []
        note_ai_signin_reminder(db, name, again_tried=today.isoformat())
    subject = i18n.t(again_text(provider))
    body = [i18n.t('Nothing new has been checked for {} days.', i18n.Number((local - dt.datetime.fromisoformat(checked)).days))] if checked else []
    body.append(i18n.t('{} messages are waiting to be checked.', i18n.Number(waiting)))
    delivery = 'signin-reminder-2-' + hashlib.sha256(f'{provider}-signin-reminder-2\n{key}'.encode()).hexdigest()[:32]
    went = bool((mail or notify.mail)(*target, subject, mail_text(subject, ' '.join(body), signin_url(config, provider), off_url(config)), delivery=delivery))
    if went:
        with app.store.connect() as db:
            note_ai_signin_reminder(db, name, again=key)
    LOG.info('ai signin second reminder sent=%d', went)
    return ['email'] if went else []


def step(app, current=None, push=push_send, telegram=fleet_telegram, mail=None):
    """Tells a lapse that wasn't told yet, and emails a sign-in that ends soon or ended once. Returns the channels it
    went to ([] when there was nothing to tell)."""
    config = app.config
    local = (current or timeutil.clock()).astimezone(local_tz())
    if not in_hours(local):
        return []
    left = None
    if claude_plan_route(config):
        provider = 'claude'
        found = claude_signin.read(config, wait=False)  # never waits on `claude auth status`
        key = lapse(found)
        left = claude_signin.days_left(found, local.timestamp())
        mailed = key or (found['expires_at'] if left is not None else None)  # email ahead, else at its end
    else:
        model = openclaw_model(config)
        active = signin_provider(model)
        if not active:
            return []
        from machine.app.status import sign_in_service
        with app.store.connect() as db:
            checked = model_check.last(db)
        service = sign_in_service(config) if active == 'chatgpt' and broker_enabled(config) else None
        provider, key = oauth_lapse(config, model, checked, service)
        mailed = key
    if not mailed or key and soon_solved(config, provider, key, local):
        return []
    target = app.notify_mail_target() if app.notify_on('result', 'email') else None
    name = f'{provider}_signin_told'
    with app.store.connect() as db:
        prior = told(db, name)
        tell = key and prior.get('lapse') != key
        email = target and prior.get('mailed') != mailed
        if (tell or email) and told_today(db, local.date().isoformat())[1]:
            return []  # the reminder said so today: this one tomorrow
        if tell or email:
            note_ai_signin_told(db, name, local.isoformat(), key if tell else prior.get('lapse'), mailed if email else prior.get('mailed'))
    if not tell and not email:
        return remind(app, provider, key, prior, local, mail) or remind_again(app, provider, key, prior, local, mail)
    manage, url = str(config.get('manage_url') or ''), signin_url(config, provider)
    title, text = signout_text(provider)
    title, text = i18n.t(title), i18n.t(text)
    body = i18n.t(LAPSE_BODY) if key else i18n.t('Background work will pause when your sign-in ends.')
    tag = 'ai-signin' if provider == 'claude' else f'ai-signin-{provider}'
    went = []
    subscriptions, phones = push_reach(app.store, config) if tell else ([], 0)
    if subscriptions or phones:
        if push(app.store, config, subscriptions, {'title': title, 'body': body, 'url': push_url(config, provider), 'tag': tag,
                                                   '_line': title, '_body': body, '_state': 'needs',
                                                   'actions': quick_web('view')}, tag, kind='result', wake='result'):
            went.append('push')
    if tell and telegram_on(config) and app.notify_on('result', 'telegram'):
        try:
            telegram(config, {'text': text, 'buttons': [[{'text': i18n.t('Sign in again' if manage else 'Open'), 'url': url}]] if url else []})
            went.append('telegram')
        except Exception as error:  # noqa: BLE001 - the dashboard still says it
            LOG.warning('ai signin telegram error=%s', type(error).__name__)
    if email:
        subject = title if key else i18n.t(SOON[min(2, left)])
        message = mail_text(subject, body, url, off_url(config))
        # the control plane sends one delivery once, whatever happens to this answer (notify_mail_receipts)
        delivery = hashlib.sha256(f'{provider}-signin\n{mailed}'.encode()).hexdigest()[:32]
        if (mail or notify.mail)(*target, subject, message, delivery=delivery):
            went.append('email')
    LOG.info('ai signin %s channels=%s', 'lapse told' if key else 'end told', ','.join(went) or '-')
    return went
