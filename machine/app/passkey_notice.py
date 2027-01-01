"""The owner is told when a passkey is added for their Machine's address for AIs (machine/web/passkey.py): someone who
got to their computer could have added it. A notification on their phones and computers and a Telegram message, by
their choices for Results and questions (kind 'result'), the way a model sign-in that ended is told (ai_signin.py).
The dashboard always says it: Settings, Apps, under the address (machine.app.ai_access.ai_reach's `passkey`)."""
import i18n
from machine.config import LOG
from machine.dashboard_link import dashboard_link
from machine.delivery.push import push_reach, push_send, quick_web
from machine.delivery.telegram import fleet_telegram
from machine.model_usage import telegram_on

TAG = 'ai-passkey'
PLACE = '#settings/apps'  # where the dashboard says it; the phone app by its tag (pushRoute, dashboard/shell-tabs.js)


def tell(app, push=push_send, telegram=fleet_telegram):
    """What went out: 'push', 'telegram', both or neither. Never raises: the passkey is kept either way."""
    return notice(app, TAG, i18n.t('Passkey added'), i18n.t('For connecting AIs to your Machine. Not you? Run: assistant passkey reset'), push, telegram, fragment=PLACE)


def notice(app, tag, title, body, push=push_send, telegram=fleet_telegram, *, fragment=''):
    """One owner notice, through their usual result channels, optionally opening a dashboard section."""
    config, went = app.config, []
    url = dashboard_link(config, fragment)
    try:
        subscriptions, phones = push_reach(app.store, config)
        if (subscriptions or phones) and push(app.store, config, subscriptions, {
                'title': title, 'body': body, 'url': url, 'tag': tag, '_line': title, '_body': body, '_state': 'needs',
                'actions': quick_web('view')}, tag, kind='result', wake='result'):
            went.append('push')
    except Exception as error:  # noqa: BLE001 - the dashboard still says it
        LOG.warning('%s notice push error=%s', tag, type(error).__name__)
    try:
        if telegram_on(config) and app.notify_on('result', 'telegram'):
            telegram(config, {'text': title + '. ' + body, 'buttons': [[{'text': i18n.t('Open'), 'url': url}]] if url else []})
            went.append('telegram')
    except Exception as error:  # noqa: BLE001 - the dashboard still says it
        LOG.warning('%s notice telegram error=%s', tag, type(error).__name__)
    LOG.info('%s notice told=%s', tag, ','.join(went) or 'dashboard')
    return went
