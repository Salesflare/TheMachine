"""Ask links: one thing a connected AI asked for that only the owner can do, like connecting WhatsApp, behind a link it
gives them in the chat (docs/ai-connections.md, Ask links). On unless ai_setup is false. connect_source makes
them (machine/app/ai_connect.py).

An ask is a random id in the link (only its hash is kept), which AI asked, what kind it is and exactly what, for
MINUTES. A propose_* answer also gives an id for it (proposal_id): when the owner says no in the chat,
decline_suggestion with that id ends the link (decline). Opening the link changes nothing: the dashboard (dashboard/connections-ask.js) says who asked for what and
shows the one button that does it. That press is a dashboard action like any other of the owner's: their sign-in, this
Machine's own origin and the CSRF token (machine/web/handler.py do_POST). It works once, and it does what is kept here,
never anything from the link.

find() gives an ask only while it is open, not expired, and its AI is still connected and may still ask for it (its
kind's check). Anything else is the same answer, gone, without saying why. take() uses it up and does it in one
transaction, whoever pressed: the page finds it by the link's id today, and a button inside a chat card can come to the
same take() with a proof of its own. The page's actions are in machine/app/ai_asks.py.

KINDS: what can be asked, by name, each with
- check(app, connection, what): whether this AI may ask for this now; ValueError when not;
- view(app, connection, what): what the page shows, as data;
- apply(app, db, connection, what): does it, in take()'s transaction; or
- act(app, connection, what): does it through the dashboard's own action, which has a transaction of its own
  (AiAsksApp.ai_ask_act uses the ask up first). ai_propose.py has those.
STARTS, 'connect' and 'reconnect' (ai_connect.py), have no apply: the source's own form or sign-in on the page is the
press, so there is no second one, and what starts it uses the ask up (AiAsksApp.ai_ask_start). A hosted Machine's
account runs the sign-in, so there the press is only noted before the page goes (left): canceled at the provider, the
link works again until it expires. Any AI that is still connected may ask for any source: the
owner presses it themselves and picks Work or Personal.

Table (this module owns it): ai_asks, made with the store's other tables, so a sealed Machine seals its first row too."""
from __future__ import annotations

import datetime as dt
import json
import re
import secrets

from machine import ai_access
import timeutil
from machine.owner_error import OwnerError

MINUTES = 15
OPEN = 3  # open at once per connection: a new one ends the oldest, so an AI made to ask over and over fills no list
DAY = 20  # new ones a day per connection, as the other daily limits
KEPT_DAYS = 7  # how long a used or expired one is kept, so its AI can hear how it went
ID = re.compile(r'[A-Za-z0-9_-]{32}')  # as token_urlsafe(24) makes it; the hosted opener checks the same (to=ask)
SOURCE = re.compile(r'[a-z][a-z0-9_]{1,31}')
PROPOSAL = 'proposal:'  # before a propose_* answer's id (proposal_id)


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS ai_asks(hash TEXT PRIMARY KEY,connection_id TEXT NOT NULL,kind TEXT NOT NULL,asked_for TEXT NOT NULL,'
               "state TEXT NOT NULL DEFAULT 'open',created_at TEXT NOT NULL,expires_at TEXT NOT NULL,decided_at TEXT)")


def stamp(current):
    return current.astimezone(dt.timezone.utc).isoformat(timespec='seconds')


class Connect:
    """Connect a source: the page opens its form or sign-in, as + Add does. what: {'source': its name in + Add}, and for
    one more account of it 'had': the ids it had in the AI's area when it asked, so the AI can hear which one is new."""

    @staticmethod
    def check(app, connection, what):
        if set(what) - {'had'} != {'source'} or not SOURCE.fullmatch(str(what['source'])):
            raise ValueError('Unknown source')

    @staticmethod
    def view(app, connection, what):
        area = connection['area']  # an AI that sees one area only: that one is picked on the form, and the owner can change it
        return {'source': what['source'], **({'area': area} if area in ('work', 'personal') else {})}

KINDS = {'connect': Connect}
STARTS = ('connect', 'reconnect')


OWN = {**ai_access.OWNERS, 'voice': 'Talk'}


def live(db, connection_id, at):
    """The AI's connection while it is on and not expired, else None. What the owner asked for in Chat, Talk, Telegram or Slack is their own (owner_tools.connection)."""
    if connection_id.startswith('owner:'):
        name = OWN.get(connection_id.removeprefix('owner:'))
        return {'id': connection_id, 'name': name, 'area': 'both', 'messages': 0} if name else None
    row = db.execute("SELECT * FROM ai_connections WHERE id=? AND level!='off' AND expires_at>?", (connection_id, at)).fetchone()
    return dict(row) if row else None


def make(app, db, connection, kind, what, current):
    """A new ask of this AI's: the id for its link, said once. The same one asked again gets a second link beside the
    first, which the owner may be about to open: both work until one is answered (settle)."""
    KINDS[kind].check(app, connection, what)
    at, what = stamp(current), json.dumps(what, sort_keys=True, ensure_ascii=False)
    db.execute('DELETE FROM ai_asks WHERE created_at<?', (stamp(current - dt.timedelta(days=KEPT_DAYS)),))
    since = stamp(current - dt.timedelta(days=1))
    if db.execute('SELECT count(*) FROM ai_asks WHERE connection_id=? AND created_at>?', (connection['id'], since)).fetchone()[0] >= DAY:
        raise ValueError(f'At most {DAY} of these a day. The owner can do it on the dashboard.')
    db.execute("UPDATE ai_asks SET state='replaced',decided_at=? WHERE connection_id=? AND state='open' AND hash NOT IN "
               "(SELECT hash FROM ai_asks WHERE connection_id=? AND state='open' ORDER BY created_at DESC,rowid DESC LIMIT ?)",
               (at, connection['id'], connection['id'], OPEN - 1))
    ident = secrets.token_urlsafe(24)
    db.execute('INSERT INTO ai_asks(hash,connection_id,kind,asked_for,created_at,expires_at) VALUES(?,?,?,?,?,?)',
               (ai_access.digest(ident), connection['id'], kind, what, at, stamp(current + dt.timedelta(minutes=MINUTES))))
    return ident


def find(app, db, ident, current):
    """The open ask behind a link's id, as {hash, kind, what, created_at, connection}, or None: never made, used,
    expired, its AI turned off, or no longer its to ask."""
    if not ID.fullmatch(str(ident or '')):
        return None
    at = stamp(current)
    row = db.execute("SELECT * FROM ai_asks WHERE hash=? AND state='open' AND expires_at>?", (ai_access.digest(ident), at)).fetchone()
    connection = row and live(db, row['connection_id'], at)
    if not connection or row['kind'] not in KINDS:
        return None
    what = json.loads(row['asked_for'])
    try:
        KINDS[row['kind']].check(app, connection, what)
    except ValueError:
        return None
    return {'hash': row['hash'], 'kind': row['kind'], 'what': what, 'created_at': row['created_at'], 'connection': connection}


def settle(db, ask, state, current):
    """Close an open ask, and its AI's other links to the very same thing: their hashes, none when another press was first."""
    if db.execute("UPDATE ai_asks SET state=?,decided_at=? WHERE hash=? AND state='open'", (state, stamp(current), ask['hash'])).rowcount != 1:
        return []
    twins = [row['hash'] for row in db.execute("SELECT hash,asked_for FROM ai_asks WHERE connection_id=? AND kind=? AND state='open'",
                                               (ask['connection']['id'], ask['kind'])).fetchall() if json.loads(row['asked_for']) == ask['what']]
    db.executemany('UPDATE ai_asks SET state=?,decided_at=? WHERE hash=?', [(state, stamp(current), h) for h in twins])  # asked_for is sealed: compared here, not in SQL
    return [ask['hash'], *twins]


def proposal_id(ident):
    """The id a propose_* answer gives for its link, which decline_suggestion takes: the kept hash, never the link's own id."""
    return PROPOSAL + ai_access.digest(ident)


def decline(db, connection, key, current):
    """The owner said no in the chat to what this AI proposed: its link, and its links to the very same thing, end now.
    Returns what was proposed, or None when there is no such open one of this AI's."""
    key = str(key or '')
    row = key.startswith(PROPOSAL) and db.execute("SELECT * FROM ai_asks WHERE hash=? AND connection_id=? AND state='open' AND expires_at>?",
                                                  (key.removeprefix(PROPOSAL), connection['id'], stamp(current))).fetchone()
    if not row or row['kind'] in STARTS:
        return None
    what = json.loads(row['asked_for'])
    settle(db, {'hash': row['hash'], 'kind': row['kind'], 'what': what, 'connection': connection}, 'declined', current)
    return what


def left(db, ask, current):
    """The owner went on to the provider from a hosted Machine's page: noted, and the link still works."""
    db.execute('UPDATE ai_asks SET decided_at=? WHERE hash=?', (stamp(current), ask['hash']))


def went_on(db, connection_id, kind, since):
    """What this AI asked for that its owner pressed since then, the latest first."""
    return [json.loads(r['asked_for']) for r in db.execute("SELECT asked_for FROM ai_asks WHERE connection_id=? AND kind=? AND state IN ('pressed','open') "
                                                           'AND decided_at>? ORDER BY decided_at DESC', (connection_id, kind, stamp(since)))]


def reopen(db, hashes):
    """What the press was for could not start: the links it used up work again, until they expire."""
    db.executemany("UPDATE ai_asks SET state='open',decided_at=NULL WHERE hash=? AND state='pressed'", [(h,) for h in hashes])


def take(app, db, ask, current):
    """The owner's press: uses it up and does it, in the caller's transaction (an error leaves it open)."""
    if not settle(db, ask, 'pressed', current):
        raise OwnerError('Ask your AI again')
    return KINDS[ask['kind']].apply(app, db, ask['connection'], ask['what'])
