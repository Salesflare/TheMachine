"""Tell the owner once when the main model's sign-in ends, even if they don't open the dashboard.
The delivery worker sends push, Telegram and one email within work hours, by the owner's choices for Results and
questions (kind 'result'). OpenClaw's OAuth is renewable, so warn only when a check or the broker confirms a lapse.

Claude Code's sign-in can have a fixed end date: send its one email up to three days ahead in that case.
Email uses the control plane's mailer, like the digest, on hosted or paired Machines."""
import hashlib
import json

import i18n
import model_check
import notify
from machine import claude_signin
from machine.config import LOG
from machine.credentials import enabled as broker_enabled
from machine.dashboard_link import dashboard_link
from machine.delivery.push import push_reach, push_send, quick_web
from machine.delivery.telegram import fleet_telegram
from machine.model_usage import telegram_on
from machine.store.first_look import note_ai_signin_told
from models import claude_plan_route, oauth_configured, openclaw_model, signin_provider
import timeutil
from timeutil import in_hours, local_tz

TEXT = 'Claude is signed out, so nothing new gets checked or prepared.'
CHATGPT_TEXT = 'ChatGPT is signed out, so nothing new gets checked or prepared.'
OTHER_TEXT = 'Your AI is signed out, so nothing new gets checked or prepared.'
SOON = ('Your Claude sign-in ends today.', 'Your Claude sign-in ends tomorrow.', 'Your Claude sign-in ends in 2 days.')


def lapse(found):
    """The key of a sign-in that ended, or None while it holds (or nothing can tell)."""
    if not found or found['signed_in']:
        return None
    return found.get('expires_at') or str(claude_signin.stamp())


def told(db, name):
    row = db.execute('SELECT detail FROM milestones WHERE name=?', (name,)).fetchone()
    try:
        detail = json.loads(row[0]) if row else None
    except (TypeError, ValueError):
        detail = None
    return detail if isinstance(detail, dict) else {}


def signout_text(provider):
    if provider == 'chatgpt':
        return 'ChatGPT is signed out', CHATGPT_TEXT
    if provider in ('claude', 'anthropic'):
        return 'Claude is signed out', TEXT
    return 'Your AI is signed out', OTHER_TEXT


def mail_text(subject, text, manage, url):
    """The email's headline, optional effect on work, and how to sign in again."""
    lines = [subject]
    if text:
        lines.append(text)
    lines.append(i18n.t('Sign in again to keep things running.'))
    if url:  # its own line: the email's button (the control plane's notify_mail.layout)
        lines.append(i18n.t('Sign in again: {}', url) if manage else i18n.t('Open The Machine: {}', url))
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
    if not mailed:
        return []
    target = app.notify_mail_target() if app.notify_on('result', 'email') else None
    name = f'{provider}_signin_told'
    with app.store.connect() as db:
        prior = told(db, name)
        tell = key and prior.get('lapse') != key
        email = target and prior.get('mailed') != mailed
        if not tell and not email:
            return []
        note_ai_signin_told(db, name, local.isoformat(), key if tell else prior.get('lapse'), mailed if email else prior.get('mailed'))
    manage = str(config.get('manage_url') or '')
    url = manage + '#model' if manage.startswith('https://') else dashboard_link(config)
    title, text = signout_text(provider)
    title, text = i18n.t(title), i18n.t(text)
    tag = 'ai-signin' if provider == 'claude' else f'ai-signin-{provider}'
    went = []
    subscriptions, phones = push_reach(app.store, config) if tell else ([], 0)
    if subscriptions or phones:
        body = i18n.t('Sign in again to keep things running.') if provider == 'claude' else text
        if push(app.store, config, subscriptions, {'title': title, 'body': body, 'url': url, 'tag': tag,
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
        message = mail_text(subject, text if provider != 'claude' else None, manage.startswith('https://'), url)
        # the control plane sends one delivery once, whatever happens to this answer (notify_mail_receipts)
        delivery = hashlib.sha256(f'{provider}-signin\n{mailed}'.encode()).hexdigest()[:32]
        if (mail or notify.mail)(*target, subject, message, delivery=delivery):
            went.append('email')
    LOG.info('ai signin %s channels=%s', 'lapse told' if key else 'end told', ','.join(went) or '-')
    return went
