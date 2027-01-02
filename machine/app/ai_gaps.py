"""What an answer to a connected AI may miss (docs/ai-connections.md, Gaps): the owner's own sources that this call would
have read and that aren't reading well, with since when, so the AI can say so instead of "nothing found".
With ai_setup off, nothing is added or looked up.

Only a source the call itself would have read (its area, its channel, the person asked about, the thread's own), and
only past its usual rhythm: one read every few minutes counts as behind after LATE, a phone or a Mac after a day away,
and one that only reads in set hours never for resting. One the owner paused counts only when the call named its channel. Never
one shared with them from a Fleet, which isn't theirs to fix, and never an error code. How each is doing comes from
connection_state.py. A source whose last read went well is never looked into, so an ordinary call costs one query."""
import datetime as dt
import json

from machine.people import follow_ups
from machine.graph import core as graph
from machine import own_addresses
import timeutil
from machine import feature_flags, names
from machine import connection_state as cs
from machine.kinds import KINDS
from machine.services import SERVICES

MOST = 3
LATE = {cs.BEHIND: dt.timedelta(hours=1), cs.AWAY: dt.timedelta(days=1)}
ORDER = (cs.SIGNED_OUT, cs.NEEDS_OWNER, cs.WAITING, cs.READING, cs.BEHIND, cs.AWAY, cs.PAUSED)
MAIL, CALENDARS = frozenset(own_addresses.MAIL_SERVICES), frozenset(own_addresses.CALENDAR_SERVICES)
MESSAGES = MAIL | {KINDS[k]['service'] for k in graph.MESSAGE_KINDS if KINDS.get(k, {}).get('service')}


def no_calendar(config, ids):
    """{'note'} for who asks for events where no calendar is connected (flag ask_connect)."""
    if not feature_flags.on(config, 'ask_connect') or any(a['id'] in ids and a.get('service') in CALENDARS for a in config.get('accounts', [])):
        return {}
    return {'note': 'No calendar is connected here: nothing is known of their events, so never say that there are none.'}


def channel_services(channel):
    """The services a search in this channel reads (every message service without one)."""
    if not channel:
        return MESSAGES
    return MAIL if channel == 'email' else frozenset(KINDS[k]['service'] for k, c in follow_ups.OWN_READ_CHANNELS.items() if c == channel)


def _at(stamp):
    return dt.datetime.fromisoformat(str(stamp).replace('Z', '+00:00')) if stamp else None


def maybe(db, accounts, current):
    """The accounts that may not read well, from their checkpoints alone: never read, failing, read long ago, or
    still bringing in their first messages."""
    rows = {r[0]: tuple(r)[1:] for r in db.execute('SELECT account_id,last_success,error,state FROM checkpoints WHERE account_id IN '
                                                   '(SELECT value FROM json_each(?))', (json.dumps([a['id'] for a in accounts]),))}
    out = []
    for a in accounts:
        last, error, state = rows.get(a['id'], (None, None, None))
        if not last or error or current - _at(last) > LATE[cs.BEHIND] or cs.unfinished(state) or not cs.abilities.signals_on(a):
            out.append(a)
    return out


def counts(state, view, named, current):
    """Whether this state is worth saying about an answer."""
    code = state['code']
    if code == cs.READY or code == cs.PAUSED and (not named or view.get('covered_by')):
        return False
    if code == cs.READING:  # its first messages still on their way; a later read that has more pages is nothing to say
        return json.loads(view.get('state') or '{}').get('mode') == 'bootstrap' or bool({'total', 'messages'} & set(cs.progress(view)))
    return code not in LATE or not state['since'] or current - _at(state['since']) > LATE[code]


def found(app, ids, services, named=False, only=None):
    """{'gaps': [{id, source, account, state, says, since, progress}]} to add to an answer that read these services in these
    accounts, or {}. named: the call asked for this channel or thread itself. only: just these account ids."""
    if not feature_flags.on(app.config, 'ai_setup'):
        return {}
    accounts = [a for a in own_addresses.own_accounts(app.config) if a.get('id') in ids and names.account_service(a) in services
                and (only is None or a['id'] in only)]
    current, tz, out = timeutil.clock(), timeutil.local_tz(), []
    with app.store.connect() as db:
        accounts = maybe(db, accounts, current)
        for view in app.store.connector_views(db, accounts) if accounts else []:
            account = next(a for a in accounts if a['id'] == view['id'])
            state = cs.of(view, account, _as_is, tz)
            if not counts(state, view, named, current):
                continue
            service, progress = SERVICES.get(names.account_service(account)) or {}, cs.progress(view)
            out.append({'id': account['id'], 'source': service.get('name') or names.account_service(account),
                        **({'account': account['email']} if account.get('email') and names.account_service(account) in MAIL | CALENDARS else {}),
                        'state': state['code'], 'says': state['words'],
                        **({'since': _at(state['since']).astimezone(tz).isoformat(timespec='minutes')} if state['since'] else {}),
                        **({'progress': progress} if progress else {})})
    out.sort(key=lambda g: ORDER.index(g['state']))
    return {'gaps': out[:MOST]} if out else {}


def _as_is(text, *args):
    import i18n
    return i18n.fill(text, args)
