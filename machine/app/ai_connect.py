"""connect_source: a connected AI helps its owner connect a source, or sign one in again that stopped
(docs/ai-connections.md, Connecting a source). On unless ai_setup is false.

It connects nothing. It gives a link (machine/store/ai_asks.py) to that source's own form or sign-in on this Machine's dashboard, and
the button there is the one press. Called again, it says how that went: the same tool is how an AI picks up the owner's
request once they are back. Keys, passwords and codes go on that page; no argument here takes one.

The answer's state: waiting_for_owner (the link is theirs to open), connecting (they pressed, nothing came in yet),
failed (the last try stopped: a new link), or, once it is connected, how that connection is doing (connection_state.py).
One that is already connected and works gets no link. Nothing here says a connection outside the AI's area exists."""
import datetime as dt
import urllib.parse

from machine import timeutil
from machine.app import ai_connections
from machine import connection_state as cs
from machine.dashboard_link import dashboard_link
from machine.store import ai_asks

WAITING, CONNECTING, FAILED = 'waiting_for_owner', 'connecting', 'failed'
PRESSED = dt.timedelta(minutes=30)  # how long a press counts as this connecting: a sign-in, then the first read
FIXABLE = (cs.NEEDS_OWNER, cs.SIGNED_OUT)
# What the owner does on the page, by how the source is added (ai_connections.way_in)
STEPS = {'signin': 'Press the sign-in button there and approve it at {}.', 'key': 'Fill in what {} asks for on that page, never in this chat.',
         'code': 'Press the button there and link {} with the code it shows.', 'app': 'The page says how to add {} from its app or extension.',
         'address': 'Check the address on that page and press the button.'}
BACK = 'When they say it is done, call connect_source again the same way, then go on with what they asked.'


class Reconnect:
    """Sign one of the owner's own connections in again, as Reconnect on its card does. what: {'account': its id}."""

    @staticmethod
    def check(app, connection, what):
        if not ai_connections.own(app, app.ai_accounts(connection)[0] & {what['account']}):
            raise ValueError('No such connection here')

    @staticmethod
    def view(app, connection, what):
        return {'account': what['account']}


ai_asks.KINDS['reconnect'] = Reconnect


def link(config, ident):
    """Where the owner opens an ask: a hosted Machine's through the account's sign-in, any other's on its dashboard."""
    manage = urllib.parse.urlsplit(str(config.get('manage_url') or ''))
    if manage.scheme == 'https' and manage.netloc:
        return f'https://{manage.netloc}/open?to=ask&q={ident}'
    return dashboard_link(config, '#ask=' + ident)


def plain(text):
    return ' '.join(str(text or '').replace('_', ' ').split()).casefold()


def is_for(app, entry, source):
    """Whether this connection of the owner's is one of this source's in + Add."""
    if entry['service'] == source['service']:
        return True
    account = next((a for a in app.config.get('accounts', []) if a['id'] == entry['id']), {})
    return source['service'] == 'google_docs' and account.get('service') == 'docs' and account.get('provider') == 'google'


def made(app, connection, kind, what, db, current, steps, state=WAITING, back=BACK, **more):
    """A new link and what to tell the owner about it."""
    if not dashboard_link(app.config):
        raise ValueError('This Machine has no address for its dashboard. The owner can do this there, under Connections.')
    ident = ai_asks.make(app, db, connection, kind, what, current)
    until = (current + dt.timedelta(minutes=ai_asks.MINUTES)).astimezone(timeutil.local_tz()).isoformat(timespec='minutes')
    near = '' if app.config.get('manage_url') else ' It opens where their dashboard does: on that computer or their own network.'
    proposal = {} if kind in ai_asks.STARTS else {'id': ai_asks.proposal_id(ident)}  # propose_*: decline_suggestion takes it
    return {'state': state, **more, **proposal, 'url': link(app.config, ident), 'expires_at': until,
            'steps': f'Give the owner this link.{near} {steps} {back}'.strip()}


def as_is(entry, **more):
    """A connection that is there: how it is doing, as list_connections says it, without a link."""
    return {'state': entry['state'], 'connection': {k: entry[k] for k in ('id', 'service', 'name', 'area', 'says', 'since', 'progress') if k in entry}, **more}


def again(app, connection, entry, db, current):
    """One of the owner's connections signed in again, when that is what it needs."""
    if entry['state'] not in FIXABLE:
        return as_is(entry, steps='Nothing for the owner to fix here.' if entry['state'] in (cs.READY, cs.READING, cs.WAITING) else 'Signing in again does not change this.')
    out = made(app, connection, 'reconnect', {'account': entry['id']}, db, current, 'Press Reconnect or the sign-in button there.')
    return {**as_is(entry), **out}


def setup_of(app, name):
    """How this Machine's latest setup of a source stands: running, failed, or None."""
    runs = [v for v in list(app.__dict__.get('connect_sessions', {}).values()) if v.get('source') == name]
    return max(runs, key=lambda v: v['at'])['state'] if runs else None


def pressed(db, connection, name, another, current):
    """What was asked when the owner last pressed this AI's link to this source, a moment ago, or None."""
    return next((what for what in ai_asks.went_on(db, connection['id'], 'connect', current - PRESSED)
                 if what['source'] == name and ('had' in what) == another), None)


def asked(app, connection, service=None, account=None, another=False):
    """(connect_source's answer, the words for its Activity line)."""
    if bool(service) == bool(account):
        raise ValueError('Give service to connect a source, or account (an id from list_connections) to sign one in again')
    ids, _ = app.ai_accounts(connection)
    current = timeutil.clock()
    with app.store.connect() as db:
        have = ai_connections.connected(app, db, ai_connections.own(app, ids))
    if account:
        entry = next((x for x in have if x['id'] == account), None)
        if not entry:
            raise ValueError('No such connection here. list_connections has them.')
        with app.store.connect() as db:
            return again(app, connection, entry, db, current), entry['service']
    source = next((x for x in ai_connections.available(app) if plain(service) in (plain(x['service']), plain(x['name']))), None)
    if not source:
        raise ValueError('The Machine has no such source to add here. list_connections has the ones it can.')
    name, label = source['service'], source['name']
    mine = [x for x in have if is_for(app, x, source)]
    with app.store.connect() as db:
        was = pressed(db, connection, name, another, current)
        if another and was:  # the one that came in since
            mine = [x for x in mine if x['id'] not in was['had']]
        if mine and (not another or was):
            broken = next((x for x in mine if x['state'] in FIXABLE), None)
            if broken:
                return again(app, connection, broken, db, current), name
            return as_is(mine[0], steps='It is connected. Go on with what the owner asked. For one more account of it, set another.'), name
        if not source['can_add']:
            raise ValueError(source.get('needs') or 'This one cannot be added here.')
        setup = setup_of(app, name) if was else None
        if setup == 'running':
            return {'state': CONNECTING, 'steps': 'The owner is connecting it now, on the page they opened. ' + BACK}, name
        what = {'source': name, **({'had': sorted(x['id'] for x in mine)} if another else {})}
        more = {}
        if was:
            more = {'state': FAILED, 'says': 'The last try stopped before it was connected.'} if setup == 'failed' else \
                {'state': CONNECTING, 'says': 'The owner started it and nothing came in yet. It can take a minute; one they put outside the area this connection sees never shows here.'}
        return made(app, connection, 'connect', what, db, current, STEPS[source['how']].format(label), **more), name
