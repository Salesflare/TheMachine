"""The owner's booking link for a draft that offers to meet: config's `booking_links`, else the link to a known booking service
(graph/chat_proof.BOOKING) they sent themselves lately to several people. Nothing to set up and nothing kept: read from
their own sent messages, and the answer stays for a while (kept_answer). A line for the prompt of the full run
(preparation.py) and of the quick reply and its change (one_turn.py, one_turn_change.py).

A press never waits for that reading: with nothing kept yet the line is left out, and the link is found beside it. The
ten-minute round (workers.py style_step) has it ready from a few minutes after a start (make_ready)."""
import datetime as dt
import json
import re
import time

from machine import authorship
from machine.config import LOG
from machine.graph.chat_proof import BOOKING, LINK
from machine.kept_answer import Kept
from machine.mail_senders import addresses
from machine.store.evidence_moments import conversation_of
from machine.store.voices import EVENT_CHANNELS, own_predicate, own_text
import timeutil

DAYS, PEOPLE = 90, 3  # sent this lately, to at least this many
READ = 5000  # an account's newest messages in that time, everyone's: how far it looks, however rarely the owner sends one
AFTER_START = 120  # seconds the round leaves a start alone
# An account's messages the owner sent, among its newest: the index gives those, whatever else is stored
_SENT = ('SELECT events.id,kind,source_id,occurred_at,title,body,metadata FROM (SELECT id AS one FROM events INDEXED BY events_account_time '
         'WHERE account_id=? AND occurred_at>=? ORDER BY occurred_at DESC LIMIT ?) CROSS JOIN events ON events.id=one WHERE deleted=0 AND ('
         + ' OR '.join(f"(kind='{kind}' AND {own_predicate(kind)[0]})" for kind in EVENT_CHANNELS) + ')')
RULE = ('Only where the message offers or answers about meeting and nobody named a time yet: give it, as a link, instead of a list of times. '
        'It never replaces a time the owner, a note of theirs or the other person already named.')
_kept = Kept('booking link', 6 * 3600, 7 * 24 * 3600)


def same(url):
    """A link without what differs per message: its query, a last slash, capitals."""
    return re.sub(r'(?i)^https?://(www\.)?', '', re.split(r'[?#]', url)[0]).rstrip('/').casefold()


def sent_link(store):
    """The booking link the owner sent most recently of those they sent to PEOPLE different people or more, or ''."""
    since = (dt.datetime.fromisoformat(timeutil.now()) - dt.timedelta(days=DAYS)).isoformat()
    ids, found = sorted(store.owner_user_ids), {}  # {link: [when it last went, as they wrote it, who got it]}
    whose = [value for kind in EVENT_CHANNELS for value in own_predicate(kind, ids)[1]]
    with store.connect() as db:
        sent, own = authorship.MachineSent.load(db), store.review_own_addresses(db)
        for account in store.accounts:
            for row in db.execute(_SENT, (account['id'], since, READ, *whose)):
                kind = row['kind']
                if '://' not in (row['body'] or ''):
                    continue
                links = [u.rstrip('.,;:!?*_') for u in LINK.findall(own_text(row['body'])) if BOOKING.match(u)]
                if not links or sent.wrote(row, row['body']):
                    continue
                m = json.loads(row['metadata'] or '{}')
                to = {a for _, a in addresses([m.get('to'), m.get('cc')])} - own if kind == 'gmail.message' else {f'{kind}:{conversation_of(kind, m)}'}
                for url in links:
                    last = found.setdefault(same(url), [row['occurred_at'], re.split(r'[?#]', url)[0], set()])
                    last[2] |= to
                    if row['occurred_at'] > last[0]:
                        last[:2] = [row['occurred_at'], re.split(r'[?#]', url)[0]]
    return max(((at, url) for at, url, to in found.values() if len(to) >= PEOPLE), default=('', ''))[1]


def line(app):
    """The line about it for a prompt, or ''. A config with booking_links has them in its own words."""
    links = app.config.get('booking_links') or {}
    if links:
        return '- Booking links for meeting offers: ' + '; '.join(f'{k}: {v}' for k, v in links.items()) + '. ' + RULE
    url = _kept.now(str(app.store.path), lambda: sent_link(app.store), '')
    return f"- The owner's own booking link, as they send it to people: {url}. {RULE}" if url else ''


def make_ready(app):
    """The link found before anyone needs it, again when it is hours old; not while the app still starts."""
    since = app.__dict__.get('workers_since')
    if since is not None and time.monotonic() - since >= AFTER_START:
        line(app)
