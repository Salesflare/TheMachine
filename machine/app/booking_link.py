"""The owner's booking link for a draft that offers to meet: config's `booking_links`, else the link to a known booking service
(graph/chat_proof.BOOKING) they sent themselves lately to several people. Nothing to set up and nothing kept: read from
their own sent messages, and the answer stays for a while (kept_answer). A line for the prompt of the full run
(preparation.py) and of the quick reply and its change (one_turn.py, one_turn_change.py)."""
import datetime as dt
import json
import re

from machine import authorship
from machine.config import LOG
from machine.graph.chat_proof import BOOKING, LINK
from machine.kept_answer import Kept
from machine.mail_senders import addresses
from machine.store.evidence_moments import conversation_of
from machine.store.voices import _OWN, EVENT_CHANNELS, own_predicate, own_text
import timeutil

DAYS, PEOPLE, SCAN = 90, 3, 400  # sent this lately, to at least this many, in the newest messages of each channel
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
    with store.connect() as db:
        db.execute('BEGIN')
        sent, own = authorship.MachineSent.load(db), store.review_own_addresses(db)
        for kind in EVENT_CHANNELS:
            for row in db.execute(_OWN[kind], (kind, *own_predicate(kind, ids)[1], SCAN)):
                if row['occurred_at'] < since:
                    break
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
    try:
        url = _kept.get(str(app.store.path), lambda: sent_link(app.store))
    except Exception as error:  # noqa: BLE001 - a draft never waits or fails for it
        LOG.warning('booking link error=%s', type(error).__name__)
        return ''
    return f"- The owner's own booking link, as they send it to people: {url}. {RULE}" if url else ''
