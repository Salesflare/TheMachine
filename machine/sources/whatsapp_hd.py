"""HD photos and videos in WhatsApp: one message here, as WhatsApp shows them.

WhatsApp sends an HD photo or video as two messages with ids of their own: the normal one, and about a second later the
sharp one, which belongs to the first. Here the first is the message (its id, time, ticks, reactions and place) and the
second is only its sharper file: kept as a row without words, deleted (COPY says of which), so no chat, list, unread
count, search, Graph, review or run ever has it. Its photo becomes the first one's (sharpen). A reaction to the second,
or a reply that quotes it, goes to the first.

Which two belong together:
- The link itself, from wacli (`ParentMsgID` and `AssociationType`, SHARPER): `whatsapp_event` puts the first one's id on
  the event (LINK) and `fold`, in the page's own transaction (Store.commit_page), keeps the pair. The first must be
  known here; until it is, the second stays a message as before. A photo of an album (MEDIA_ALBUM) is linked too and is
  a photo of its own: it never folds.
- For photos stored before wacli kept that link: the pictures. Two neighbors of one chat and sender, at most SECONDS
  apart, the second file at least LARGER times the first, are compared by the page that shows both anyway
  (dashboard/events-photos-same.js); time and size alone never fold anything. `told` checks the rules again and
  remembers the answer, yes or no, so a pair is compared once. Nothing is fetched from WhatsApp for it. A yes folds when
  the conversation is next opened (`pending`), so nothing moves while someone reads. From the first message wacli could
  have linked on (SINCE, in the connection's checkpoint) only the link counts.

whatsapp_pairs holds ids and answers only, no words. It is applied to every page, so a reread, also through an older
wacli that doesn't know the link, never brings the second one back."""
import datetime as dt
import hashlib
import json

from machine import quotes, reactions
from machine.text import encoded

KIND = 'whatsapp.message'
LINK = 'hd_of'  # on an event from the collector to commit_page only, never stored
COPY = 'sharper_copy_of'  # on the stored second row: the first one's message id
SINCE = 'links_since'  # in the checkpoint: when wacli first gave the link
# WhatsApp's names for a better file of the message it belongs to; any other association is a message of its own
SHARPER = frozenset({'HD_IMAGE_DUAL_UPLOAD', 'HD_VIDEO_DUAL_UPLOAD', 'HEVC_VIDEO_DUAL_UPLOAD', 'STREAMED_HD_VIDEO_DUAL_UPLOAD'})
SECONDS = 3
LARGER = 2
TRIES = 3  # fetches of a sharp file before the normal one simply stays
RETRY = 600  # seconds between two of them
REACH = 2000  # messages after a pair looked through for reactions and replies to its second one
KEPT = ('kept', 'read', 'unread')  # a photo whose file is here (whatsapp_images)


def ensure(db):
    """message_id: the second one's own id. same: they are one. how: 'link' or 'picture'. done: folded (a picture's yes
    waits for the next opening). tries, at: fetches of the sharp file, and when this last changed."""
    db.execute('''CREATE TABLE IF NOT EXISTS whatsapp_pairs(
        account_id TEXT NOT NULL,message_id TEXT NOT NULL,chat_id TEXT NOT NULL,parent_id TEXT NOT NULL,same INTEGER NOT NULL,
        how TEXT NOT NULL,done INTEGER NOT NULL,tries INTEGER NOT NULL DEFAULT 0,at TEXT NOT NULL,PRIMARY KEY(account_id,message_id,chat_id))''')
    db.execute('CREATE INDEX IF NOT EXISTS whatsapp_pairs_parent ON whatsapp_pairs(account_id,parent_id) WHERE same=1')
    db.execute('CREATE INDEX IF NOT EXISTS whatsapp_pairs_pending ON whatsapp_pairs(account_id) WHERE same=1 AND done=0')


def linked(raw):
    """The id of the message a wacli row is only the sharper file of, or ''."""
    parent = raw.get('ParentMsgID')
    if raw.get('AssociationType') not in SHARPER or not isinstance(parent, str) or parent == raw.get('MsgID'):
        return ''
    return '' if not parent or len(parent) > 300 or any(c.isspace() or ord(c) < 32 for c in parent) else parent


def source_id(chat, message, from_me):
    """A message's id in the store (whatsapp_event)."""
    return hashlib.sha256(encoded([chat, message, from_me]).encode()).hexdigest()


def _meta(row):
    m = row['metadata']
    return m if isinstance(m, dict) else json.loads(m or '{}')


def _row(db, account, chat, message, from_me):
    return db.execute('SELECT id,deleted FROM events WHERE account_id=? AND source_id=?', (account, source_id(chat, message, from_me))).fetchone()


# --- on every page (Store.commit_page) -----------------------------------------------------------------------------------

def fold(store, db, account, events, stamp, history=False):
    """A page's events with each second one folded into its first, and reactions and quoted replies pointed at the
    first. In the page's own transaction: what already stood on a second one stored before moves with it."""
    if not any(e['kind'] == KIND for e in events):
        return events
    links = {e['source_id']: e[LINK] for e in events if e.get(LINK)}
    events = [{k: v for k, v in e.items() if k != LINK} if LINK in e else e for e in events]
    named, here = set(), {e['source_id'] for e in events}
    for e in events:
        if e['kind'] == KIND:
            named.update(filter(None, (str(e['metadata'].get('message_id') or ''), *_named(e['metadata']))))
    pairs = {(r['chat_id'], r['message_id']): r['parent_id'] for r in db.execute(
        'SELECT chat_id,message_id,parent_id FROM whatsapp_pairs WHERE account_id=? AND same=1 AND done=1 '
        'AND message_id IN (SELECT value FROM json_each(?))', (account, json.dumps(sorted(named))))}
    for e in events:
        m = e['metadata']
        parent, own = links.get(e['source_id']), (m.get('chat_id'), m.get('message_id'))
        if not parent or own in pairs or e['deleted'] or not all(own):
            continue
        if source_id(own[0], parent, m['from_me']) not in here and not _row(db, account, own[0], parent, m['from_me']):
            continue  # the first one isn't here (yet): a message as before, folded on a later read once it is
        if history and _row(db, account, *own, m['from_me']):
            continue  # history never changes a stored row (commit_page)
        db.execute("INSERT INTO whatsapp_pairs(account_id,message_id,chat_id,parent_id,same,how,done,at) VALUES(?,?,?,?,1,'link',1,?) "
                   "ON CONFLICT(account_id,message_id,chat_id) DO UPDATE SET parent_id=excluded.parent_id,same=1,how='link',done=1,at=excluded.at",
                   (account, own[1], own[0], parent, stamp))
        pairs[own] = parent
    if not pairs:
        return events
    out = []
    for e in events:
        if e['kind'] != KIND:
            out.append(e)
            continue
        m = e['metadata']
        parent = pairs.get((m.get('chat_id'), m.get('message_id')))
        if parent and not e['deleted']:
            _moved(store, db, account, m, parent)
            out.append(_copy(e, parent))
        else:
            out.append(_pointed(e, pairs))
    return out


def _named(m):
    """The messages a reaction or a quoted reply names."""
    return [str((m.get(key) or {}).get('to') or '') for key in (reactions.KEY, quotes.KEY) if isinstance(m.get(key), dict)]


def _pointed(event, pairs):
    m = event['metadata']
    new = {key: {**m[key], 'to': pairs[(m.get('chat_id'), m[key]['to'])]} for key in (reactions.KEY, quotes.KEY)
           if isinstance(m.get(key), dict) and (m.get('chat_id'), m[key].get('to')) in pairs}
    return {**event, 'metadata': {**m, **new}} if new else event


def _copy(event, parent):
    """The second one as it is stored: which message it is and of which it is the file, nothing it said."""
    m = event['metadata']
    return {**event, 'title': '', 'body': '', 'deleted': True,
            'metadata': {**{k: m[k] for k in ('chat_id', 'message_id', 'from_me', 'media_type') if k in m}, COPY: parent}}


def _moved(store, db, account, m, parent):
    """A second one that was a message here until now: its to-dos, its Inbox place and the reactions and replies to it
    go to the first."""
    from machine.search import embeddings
    from machine.store import list_refs
    child, first = _row(db, account, m['chat_id'], m['message_id'], m['from_me']), _row(db, account, m['chat_id'], parent, m['from_me'])
    if not child or child['deleted']:
        return
    embeddings.forget(db, child['id'])
    if not first or first['deleted']:
        return
    held = list_refs.holding(db, 'suggestions', 'event_ids', [child['id']])
    query = 'SELECT id,event_ids FROM suggestions'
    for row in (db.execute(query) if held is None else
                db.execute(query + ' WHERE rowid IN (SELECT value FROM json_each(?))', (json.dumps([h[0] for h in held]),))).fetchall():
        ids = json.loads(row['event_ids'] or '[]')
        if child['id'] in ids:
            kept = list(dict.fromkeys(first['id'] if i == child['id'] else i for i in ids))
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps(kept), row['id']))
    db.execute('UPDATE inbox_state SET event_id=CASE WHEN event_id=? THEN ? ELSE event_id END,latest_id=CASE WHEN latest_id=? THEN ? ELSE latest_id END '
               'WHERE event_id=? OR latest_id=?', (child['id'], first['id']) * 2 + (child['id'],) * 2)
    at = db.execute('SELECT occurred_at FROM events WHERE id=?', (child['id'],)).fetchone()[0]
    for row in db.execute("SELECT id,metadata FROM events WHERE json_extract(metadata,'$.chat_id')=? AND account_id=? AND kind=? AND occurred_at>=? "
                          'AND deleted=0 ORDER BY occurred_at LIMIT ?', (m['chat_id'], account, KIND, at, REACH)).fetchall():
        meta = _meta(row)
        if m['message_id'] in _named(meta):
            store.update_event_details(db, row['id'], _pointed({'metadata': meta}, {(m['chat_id'], m['message_id']): parent})['metadata'])


# --- pictures of before the link -----------------------------------------------------------------------------------------

def linked_since(db, account):
    """When wacli first gave this connection the link; None while it never did."""
    row = db.execute('SELECT state FROM checkpoints WHERE account_id=?', (account,)).fetchone()
    return (json.loads(row[0] or '{}') or {}).get(SINCE) if row else None


def comparable(db, rows):
    """{event id: {'size', 'told'}} for the photos among these event rows that the page may compare with their neighbor:
    the file's size as it came, and told, once this one's answer against the photo before it is known."""
    photos = []
    for r in rows:
        m = _meta(r) if r['kind'] == KIND and not r['deleted'] else {}
        if isinstance(m.get('photo'), dict) and type(m['photo'].get('size')) is int:
            photos.append((r, m))
    if len(photos) < 2:
        return {}
    since = {a: linked_since(db, a) for a in {r['account_id'] for r, _ in photos}}
    told = {(r[0], r[1], r[2]) for r in db.execute('SELECT account_id,chat_id,message_id FROM whatsapp_pairs WHERE account_id IN (SELECT value FROM json_each(?)) '
                                                   'AND message_id IN (SELECT value FROM json_each(?))',
                                                   (json.dumps(sorted(since)), json.dumps(sorted({str(m.get('message_id')) for _, m in photos}))))}
    return {r['id']: {'size': m['photo']['size'], **({'told': True} if (r['account_id'], m.get('chat_id'), m.get('message_id')) in told else {})}
            for r, m in photos if not since[r['account_id']] or r['occurred_at'] < since[r['account_id']]}


def _caption(body):
    from machine.sources.whatsapp_images import base_body
    said = base_body(body).strip()
    return '' if said == 'Sent image' else said


def told(db, accounts, first, second, same, stamp):
    """The page's answer on two photos, kept once: True when they are now known to be one (folded at the next opening),
    False when they stay two, None when they are no such pair (nothing kept). accounts: this Machine's own WhatsApp
    connections. A yes only stands when nothing the second one says would be lost."""
    rows = {r['id']: r for r in db.execute('SELECT id,account_id,kind,occurred_at,body,metadata,deleted FROM events WHERE id IN (?,?)', (first, second))}
    a, b = rows.get(first), rows.get(second)
    if not a or not b or a['deleted'] or b['deleted'] or a['kind'] != KIND or b['kind'] != KIND or a['account_id'] != b['account_id'] or a['account_id'] not in accounts:
        return None
    m, n = _meta(a), _meta(b)
    if any(m.get(k) != n.get(k) for k in ('chat_id', 'from_me', 'sender_id')) or m.get('message_id') == n.get('message_id'):
        return None
    apart = (dt.datetime.fromisoformat(b['occurred_at']) - dt.datetime.fromisoformat(a['occurred_at'])).total_seconds()
    since = linked_since(db, a['account_id'])
    if not 0 <= apart <= SECONDS or since and b['occurred_at'] >= since:
        return None
    size = {r['message_id']: r['size'] for r in db.execute(
        "SELECT message_id,size FROM whatsapp_photos WHERE account_id=? AND chat_id=? AND message_id IN (?,?) AND status IN ('kept','read','unread')",
        (a['account_id'], m['chat_id'], m['message_id'], n['message_id']))}
    if len(size) < 2 or not size[m['message_id']] or size[n['message_id']] < LARGER * size[m['message_id']]:
        return None
    between = [r for r in db.execute("SELECT id,occurred_at,body,metadata FROM events WHERE json_extract(metadata,'$.chat_id')=? AND account_id=? AND kind=? AND deleted=0 "
                                     'AND occurred_at>=? AND occurred_at<=?', (m['chat_id'], a['account_id'], KIND, a['occurred_at'], b['occurred_at']))
               if (a['occurred_at'], a['id']) < (r['occurred_at'], r['id']) < (b['occurred_at'], b['id']) and not reactions.of(KIND, _meta(r), r['body'])]
    if between:
        return None
    same = same is True and _caption(b['body']) in ('', _caption(a['body']))
    db.execute("INSERT OR IGNORE INTO whatsapp_pairs(account_id,message_id,chat_id,parent_id,same,how,done,at) VALUES(?,?,?,?,?,'picture',0,?)",
               (a['account_id'], n['message_id'], m['chat_id'], m['message_id'], int(same), stamp))
    return bool(db.execute('SELECT same FROM whatsapp_pairs WHERE account_id=? AND message_id=? AND chat_id=?',
                           (a['account_id'], n['message_id'], m['chat_id'])).fetchone()[0])


def pending(db, ids):
    """[(account, chat, second one's id)] known to be one by their pictures and not folded yet, in the conversations of
    these messages."""
    if not db.execute('SELECT 1 FROM whatsapp_pairs WHERE same=1 AND done=0 LIMIT 1').fetchone():
        return []
    chats = {(r['account_id'], _meta(r).get('chat_id')) for r in db.execute(
        'SELECT account_id,metadata FROM events WHERE kind=? AND id IN (SELECT value FROM json_each(?))', (KIND, json.dumps(ids)))}
    return [(r['account_id'], r['chat_id'], r['message_id']) for r in db.execute(
        'SELECT account_id,chat_id,message_id FROM whatsapp_pairs WHERE same=1 AND done=0') if (r['account_id'], r['chat_id']) in chats]


def stored(db, account, chat, message):
    """A pair's second one as it stands in the store, for commit_page to fold, or None when it isn't there any more."""
    for from_me in (False, True):
        row = db.execute('SELECT * FROM events WHERE account_id=? AND source_id=? AND deleted=0', (account, source_id(chat, message, from_me))).fetchone()
        if row:
            return {'account_id': account, 'source_id': row['source_id'], 'kind': row['kind'], 'occurred_at': row['occurred_at'],
                    'title': row['title'], 'body': row['body'], 'metadata': _meta(row), 'deleted': False}
    return None


def standing(db, ids):
    """{a second one's event id: its first one's} among these: a link to the second opens the first."""
    out = {}
    for r in db.execute('SELECT id,account_id,metadata FROM events WHERE deleted=1 AND kind=? AND id IN (SELECT value FROM json_each(?))', (KIND, json.dumps(ids))):
        m = _meta(r)
        if m.get(COPY) and (first := _row(db, r['account_id'], m['chat_id'], m[COPY], m['from_me'])):
            out[r['id']] = first['id']
    return out


# --- the sharp file (machine/app/whatsapp_images.py) ---------------------------------------------------------------------

def copy_of(db, account, chat, message):
    """The id of the message that is this one's sharp file, or None."""
    row = db.execute('SELECT message_id FROM whatsapp_pairs WHERE account_id=? AND parent_id=? AND same=1 AND chat_id=? AND done=1 AND tries<?',
                     (account, message, chat, TRIES)).fetchone()
    return row[0] if row else None


def unsharp(db, accounts, stamp, limit=3):
    """Photos kept as the normal file whose sharp one is known: whatsapp_photos rows, each with sharp_id."""
    before = (dt.datetime.fromisoformat(stamp) - dt.timedelta(seconds=RETRY)).isoformat()
    return [dict(r) for r in db.execute(
        "SELECT p.*,h.message_id AS sharp_id FROM whatsapp_pairs h JOIN whatsapp_photos p ON p.account_id=h.account_id AND p.chat_id=h.chat_id AND p.message_id=h.parent_id "
        "WHERE h.same=1 AND h.done=1 AND h.tries<? AND (h.tries=0 OR h.at<=?) AND p.sharp IS NULL AND p.status IN ('kept','read','unread') "
        'AND h.account_id IN (SELECT value FROM json_each(?)) ORDER BY h.at DESC LIMIT ?', (TRIES, before, json.dumps(list(accounts)), limit))]


def tried(db, row, sharp_id, stamp, done=False):
    """A fetch of a sharp file that didn't work; done: it can't be had, the normal one stays."""
    db.execute('UPDATE whatsapp_pairs SET tries=CASE WHEN ? THEN ? ELSE tries+1 END,at=? WHERE account_id=? AND message_id=? AND chat_id=?',
               (int(done), TRIES, stamp, row['account_id'], sharp_id, row['chat_id']))
