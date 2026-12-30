"""How one connection is doing, decided in one place for everything that says it in words: an answer in Search
(machine/app/ask_connections.py) and connected AIs. Every kind of source, from its row (Store.connector_views) and its account.

of() gives a code, since when, Connections' own words for it and what it means for an answer. The words are those of
connectorHealth in dashboard/connections-shared.js: tests/fixtures/connection_states.json is the one table both are
checked against (tests/test_connection_state.py and .mjs). Never an error code, a path or an id.

The codes:
- ready: what is new comes in. Also outside a source's reading hours, and while older history is still on its way;
- reading: it is being read and hasn't got to the end yet (a first import, or a read that left messages for the next);
- waiting: nothing came in yet;
- behind: not read for a while, reading fails and is tried again, or part of it was not read yet;
- needs_owner: it can't be read until the owner does something; signed_out: that something is signing in again;
- away: its phone or Mac is off, asleep or out of reach; it catches up by itself;
- paused: the owner stopped it or turned its reading off, or their own connection reads the same."""
import datetime as dt
import json
import re

from machine import abilities
import i18n
from machine import names
from machine.services import SERVICES
from timeutil import local_tz, now

LAYER = 1  # how a connection is doing, plain code over its row

READY, READING, WAITING, BEHIND = 'ready', 'reading', 'waiting', 'behind'
NEEDS_OWNER, SIGNED_OUT, AWAY, PAUSED = 'needs_owner', 'signed_out', 'away', 'paused'
CODES = (READY, READING, WAITING, BEHIND, NEEDS_OWNER, SIGNED_OUT, AWAY, PAUSED)
HELP = re.compile(r'(auth|unauthor|forbidden|permission|invalid_grant|signin_expired|not_installed|HTTP_40[13])')
# what a chat app's own stop says, and an organization's (dashboard/todos-cards.js TELEGRAM_STOP)
STOPS = {'telegram_logged_out': lambda t: t('Logged out of Telegram'), 'telegram_app_blocked': lambda t: t('Telegram stopped accepting the app ID'),
         'signal_unlinked': lambda t: t('Signal unlinked this Machine'), 'whatsapp_unlinked': lambda t: t('WhatsApp unlinked this Machine'),
         'signal_outdated': lambda t: t('Update The Machine for Signal'), 'imessage_no_access': lambda t: t('Needs Full Disk Access on the Mac'),
         'microsoft_signin_blocked': lambda t: t('Blocked by your organization'), 'connector_code': lambda t: t('Its code needs an update'),
         **dict.fromkeys(('rankshift_no_brand', 'trakkr_no_brand'), lambda t: t('No brand to follow')),
         'search_console_site_required': lambda t: t('Choose your sites')}
LINK_AGAIN = frozenset(('telegram_logged_out', 'signal_unlinked', 'whatsapp_unlinked'))  # of those, the ones signing in again fixes
FLAKY_FAILURES, FLAKY_HOURS = 6, 3
UNREAD = 'so anything newer is not known'


def _at(value):
    try:
        at = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except ValueError:
        return None
    return at if at.tzinfo else at.replace(tzinfo=dt.timezone.utc)


def unfinished(state):
    """Whether the last read of a connection left messages for the next one: a first or second import, more pages, or
    messages the service failed to give (its checkpoint's state). A read that ends is still only up to its own time."""
    try:
        state = json.loads(state or '{}') if not isinstance(state, dict) else state
    except ValueError:
        return False
    waiting = state.get('waiting') or ()
    waiting = waiting.values() if isinstance(waiting, dict) else [waiting] if waiting else ()  # one set aside to the next day holds nothing up
    return bool(state.get('page_token') or state.get('catchup') or any(not (isinstance(v, dict) and v.get('next')) for v in waiting) or state.get('coverage_complete') is False
                or state.get('mode') in ('bootstrap', 'resync'))


def progress(view):
    """What has come in so far, as counts only: {'done', 'total'} conversations of a first Slack import, {'messages'} of
    a WhatsApp just linked, {'back_to': 'YYYY-MM', 'kept'} of older history still on its way. {} when there is none."""
    first, history, back = view.get('first_import') or {}, view.get('history'), view.get('backfill') or {}
    out = {'done': first['done'], 'total': first['total']} if first.get('total') else {}
    if isinstance(history, int) and history:
        out['messages'] = history
    if back.get('back_to') and not back.get('done'):
        out.update(back_to=back['back_to'], kept=back.get('kept') or 0)
    return out


def of(view, account, t=i18n.t, tz=None):
    """{'code', 'since', 'words', 'meaning'} of one connection. `since`: the last time it was read, None for one that is
    read or never was (what came after it is what can be missing); `words`: Connections' words for it; `meaning`: what
    that means for an answer, or ''."""
    code, words, meaning = _state(view, account, t, tz or local_tz())
    if code == READY and not meaning and unfinished(view.get('state')):
        code = READING
    if code == WAITING and progress(view):
        code = READING
    quiet = code not in (READY, READING, WAITING)
    return {'code': code, 'since': (view.get('silent_since') or view.get('last_success') or None) if quiet else None, 'words': words, 'meaning': meaning}


def _state(view, account, t, tz):
    error, window, at = view.get('error') or '', view.get('read_window') or {}, _at(now())
    again = _at(window.get('reads_again_at'))
    again = again if again and again > at else None
    service = SERVICES.get(names.account_service(account)) or {}
    short = service.get('short') or service.get('name') or ''
    resting = (READY, t('Reads again at {}', again.astimezone(tz).strftime('%H:%M')), 'it only reads in set hours') if again else None
    fix = f'it can not be read until they fix it on that page, {UNREAD}'
    crm = view.get('salesflare') or {}
    if crm.get('stopped'):
        return PAUSED, t('Stopped'), f'they stopped it, {UNREAD}'
    if view.get('covered_by'):  # a Fleet share the owner also connected
        return PAUSED, t('Rests while your own connection {} reads the same.', view['covered_by']), 'their own connection reads the same'
    if error == 'docs_not_connected':
        return NEEDS_OWNER, t('Waiting for your OK to read docs'), fix
    if error.endswith('_signed_out'):
        return SIGNED_OUT, f'{t("Signed out of")} {short}', fix
    if error == 'microsoft_signin_blocked':  # not theirs to fix, and connecting again changes nothing
        return NEEDS_OWNER, STOPS[error](t), f'their organization’s Microsoft rules keep it out until its admin allows The Machine, {UNREAD}'
    if error in STOPS:
        return SIGNED_OUT if error in LINK_AGAIN else NEEDS_OWNER, STOPS[error](t), fix
    if error == 'android_offline':
        return AWAY, t('Phone disconnected'), f'their phone has not been heard from, {UNREAD}'
    if error == 'imessage_offline':  # its Mac asleep or off: it catches up once the Mac wakes
        return AWAY, t('Your Mac isn’t connected'), f'its Mac is asleep or off, {UNREAD}'
    if error.endswith(':not_set_up'):
        return NEEDS_OWNER, t('Not set up yet'), fix
    if error and HELP.search(error):
        return NEEDS_OWNER, t('Needs your help'), fix
    if error:
        return resting if resting and view.get('last_success') else (BEHIND, t('Reconnecting automatically'), f'reading it fails now and it tries again by itself, {UNREAD}')
    if crm.get('no_access_all') or crm.get('feed_off'):
        return NEEDS_OWNER, t('Needs your help'), fix
    if not abilities.signals_on(account):
        return PAUSED, t('Connected'), f'“{t(abilities.labels(account)[abilities.SIGNALS])}” is off for it, so it is not read, {UNREAD}'
    if view.get('phone_waiting'):  # The Machine app's phones: none heard from yet (phone_app.waiting)
        return WAITING, t('Waiting for the phone'), 'no phone has sent anything yet; it comes in once The Machine app on the phone sends'
    if not view.get('last_success'):
        return WAITING, t('Waiting for first sync'), 'it was not read yet'
    if resting:
        return resting
    since = max(filter(None, (_at(view['last_success']), _at(window.get('reads_again_at') or window.get('opened_at')))))
    if (at - since).total_seconds() > max(900, (view.get('poll_seconds') or 300) * 3):
        return BEHIND, t('Waiting for a fresh sync'), f'it was not read for a while, {UNREAD}'
    if view.get('service') == 'slack' and (view.get('conversation_errors') or view.get('deferred_threads')):
        return READING if view.get('first_import') else BEHIND, t('Connected · some conversations waiting'), 'some conversations were not read yet'
    failed = view.get('last_failure') or {}
    if (view.get('failures_24h') or 0) >= FLAKY_FAILURES and failed and (at - (_at(failed.get('at')) or at)).total_seconds() < FLAKY_HOURS * 3600:
        slow = re.search(r'HTTP_(429|5\d\d)|network|timeout', failed.get('error') or '', re.I)
        return READY, t('Connected · {} is slow at times', short) if slow else t('Connected · some syncs fail'), ''
    return READY, t('Connected'), ''
