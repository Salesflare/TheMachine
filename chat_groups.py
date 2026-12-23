"""A chat group's own picture and member list, as its source has them, for the reply window's head and Conversation info
(machine/app/message_reply.py, message_view.with_members).

Each source's sync asks for the groups it saw a message in over the last week, at most PER_PASS groups a pass and each
group at most once a day (CHECK_DAYS), with the access it already has. Never for a one-to-one chat, never on a page load.
- WhatsApp: the participants wacli's own sync keeps for each group (`groups participants list`, read-only, local: no
  call to WhatsApp). Pictures are asked for separately by the WhatsApp photo worker, with the same budget as people's.
- Telegram: the group's small photo and its members, which the mirror fetches when asked (telegram_store.ask_group),
  for the small groups it reads.
- Slack: the channel's members (conversations.members, which the sign-in's read scopes already cover). Slack channels
  have no picture. A sign-in without the scope keeps the members seen writing, quietly.

Kept in chat_groups, one row per account and chat: when it was last asked, the members (sealed like message contents)
and the picture (served through api/person-photo by its own key, like a person's photo). A member is kept as their name,
their handle or number, and their identifier ("wa:...", "tg:...", "slack:..."); the Graph person is matched when shown,
so a member the Graph learns later links to their page. The owner is never a member here."""
import datetime as dt
import hashlib
import json
import re
import time

import enrichment
from machine.people import forgotten_people

CHECK_DAYS = 1  # a group is asked again a day after its last ask
PER_PASS = 5  # groups asked in one sync pass, at most
RECENT_DAYS = 7  # groups with a message this recent are kept fresh
MEMBERS_MOST = 200  # a bigger group keeps no list: a part of it would mislead
PASS_GAP = 600  # seconds between two passes of one account, in this process
_passes = {}  # (kind, account id) -> when its last pass started (monotonic)
SCHEMA = ('CREATE TABLE IF NOT EXISTS chat_groups(account_id TEXT NOT NULL,chat_id TEXT NOT NULL,checked_at TEXT NOT NULL,'
          'members TEXT,photo_key TEXT,photo_type TEXT,photo BLOB,PRIMARY KEY(account_id,chat_id))')
# The groups of an account with a recent message, newest first, by each service's chat key (fixed statements: no column
# name is ever built into SQL).
RECENT = {
    'whatsapp': "SELECT json_extract(metadata,'$.chat_id'),max(occurred_at) FROM events WHERE account_id=? AND kind='whatsapp.message' "
                        "AND deleted=0 AND occurred_at>=? AND json_extract(metadata,'$.chat_id') LIKE '%@g.us' GROUP BY 1 ORDER BY 2 DESC",
    'telegram': "SELECT json_extract(metadata,'$.chat_id'),max(occurred_at) FROM events WHERE account_id=? AND kind='telegram.message' "
                        "AND deleted=0 AND occurred_at>=? AND json_extract(metadata,'$.chat_id') LIKE '-%' GROUP BY 1 ORDER BY 2 DESC",
    'slack': "SELECT json_extract(metadata,'$.channel_id'),max(occurred_at) FROM events WHERE account_id=? AND kind='slack.message' "
                     "AND deleted=0 AND occurred_at>=? AND json_extract(metadata,'$.channel_id') NOT LIKE 'D%' GROUP BY 1 ORDER BY 2 DESC",
}
GROUP_ID = {'whatsapp': re.compile(r'[0-9]{5,25}(?:-[0-9]{5,15})?@g\.us'), 'telegram': re.compile(r'-[0-9]{1,20}'),
            'slack': re.compile(r'[CG][A-Z0-9]{6,20}')}
WHATSAPP_MEMBER = re.compile(r'([0-9]{5,20})(?::[0-9]+)?@(s\.whatsapp\.net|lid)')


def ensure(db):
    db.execute(SCHEMA)
    db.execute('CREATE INDEX IF NOT EXISTS chat_groups_photo ON chat_groups(photo_key)')


def key(account_id, chat_id):
    """The picture's key in api/person-photo?p=<key>: 32 hex characters, like a person's photo (enrichment.photo_key)."""
    return enrichment.photo_key(f'group:{account_id}:{chat_id}')


def recent(db, account_id, service, stamp):
    since = (stamp - dt.timedelta(days=RECENT_DAYS)).isoformat()
    return (chat for chat, _ in db.execute(RECENT[service], (account_id, since))
            if GROUP_ID[service].fullmatch(str(chat or '')))


def due(db, account_id, service, now):
    """The account's groups to ask now: a message in the last RECENT_DAYS, none asked in the last CHECK_DAYS, newest
    first, at most PER_PASS."""
    ensure(db)
    stamp = dt.datetime.fromisoformat(now)
    again = (stamp - dt.timedelta(days=CHECK_DAYS)).isoformat()
    checked = {r[0]: r[1] for r in db.execute('SELECT chat_id,checked_at FROM chat_groups WHERE account_id=?', (account_id,))}
    found = []
    for chat in recent(db, account_id, service, stamp):
        if checked.get(chat, '') <= again:
            found.append(chat)
            if len(found) == PER_PASS:
                break
    return found


def save(db, account_id, chat_id, now, members=None, picture=...):
    """One group's answer: its members ([{'name', 'handle', 'identifier'}], None when the source gave none) and its
    picture ((bytes, type), None when it has none). A members-only read leaves the picture alone."""
    ensure(db)
    gone = forgotten_people.check(db)  # someone deleted permanently is never kept again, from any source
    kept = [m for m in members or () if isinstance(m, dict) and (m.get('name') or m.get('identifier'))
            and not (m.get('identifier') and gone(str(m['identifier'])))][:MEMBERS_MOST]
    db.execute('INSERT INTO chat_groups(account_id,chat_id,checked_at,members) VALUES(?,?,?,?) '
               'ON CONFLICT(account_id,chat_id) DO UPDATE SET checked_at=excluded.checked_at,members=excluded.members',
               (account_id, chat_id, now, json.dumps(kept) if members is not None else None))
    if picture is not ...:
        save_picture(db, account_id, chat_id, picture)


def save_picture(db, account_id, chat_id, picture):
    """Keep a validated picture (or clear it), without changing the member list or its refresh time."""
    image = picture if picture and enrichment.image_type(picture[0]) == picture[1] and len(picture[0]) <= enrichment.PHOTO_BYTES else None
    db.execute("INSERT INTO chat_groups(account_id,chat_id,checked_at,photo_key,photo_type,photo) VALUES(?,?,'',?,?,?) "
               'ON CONFLICT(account_id,chat_id) DO UPDATE SET '
               'photo_key=excluded.photo_key,photo_type=excluded.photo_type,photo=excluded.photo',
               (account_id, chat_id, key(account_id, chat_id) if image else None, image[1] if image else None, image[0] if image else None))
    return bool(image)


def forget(db, gone):
    """Delete permanently (graph_actions.delete_person_everywhere): every kept member list loses the people deleted
    permanently (gone: identifier -> bool, graph.forgotten), so no export or later read carries them."""
    ensure(db)
    for account_id, chat_id, kept in db.execute('SELECT account_id,chat_id,members FROM chat_groups WHERE members IS NOT NULL').fetchall():
        try:
            listed = json.loads(kept)
        except (TypeError, ValueError):
            listed = None
        if not isinstance(listed, list):
            db.execute('UPDATE chat_groups SET members=NULL WHERE account_id=? AND chat_id=?', (account_id, chat_id))
            continue
        left = [m for m in listed if not (isinstance(m, dict) and m.get('identifier') and gone(str(m['identifier'])))]
        if len(left) != len(listed):
            db.execute('UPDATE chat_groups SET members=? WHERE account_id=? AND chat_id=?', (json.dumps(left), account_id, chat_id))


def checked(db, account_id, chat_id, now):
    """An ask that brought nothing (a sign-in without the scope, a group the source no longer shows): what was kept
    stays, and the group waits its day like any other."""
    ensure(db)
    db.execute('INSERT INTO chat_groups(account_id,chat_id,checked_at) VALUES(?,?,?) '
               'ON CONFLICT(account_id,chat_id) DO UPDATE SET checked_at=excluded.checked_at', (account_id, chat_id, now))


def photo(db, value):
    """(bytes, type) of a group's picture by its key, for api/person-photo, else None."""
    if not re.fullmatch(r'[0-9a-f]{32}', str(value or '')):
        return None
    try:
        row = db.execute('SELECT photo,photo_type FROM chat_groups WHERE photo_key=? AND photo IS NOT NULL', (value,)).fetchone()
    except Exception:  # noqa: BLE001 - no table yet: no picture
        return None
    return (bytes(row[0]), row[1]) if row and row[1] in ('image/jpeg', 'image/png', 'image/webp') else None


def _row(db, account_id, chat_id):
    try:
        return db.execute('SELECT members,photo_key FROM chat_groups WHERE account_id=? AND chat_id=?', (account_id, chat_id)).fetchone()
    except Exception:  # noqa: BLE001 - no table yet
        return None


def pic(db, account_id, chat_id):
    """The group's own picture as the dashboard shows a photo (api/person-photo?p=<key>), None when none is kept."""
    row = _row(db, account_id, chat_id)
    return f'api/person-photo?p={row[1]}' if row and row[1] else None


def members(db, account_id, chat_id, owner=None):
    """The group's members as its source listed them (name, identifier, optional handle and Graph node), each with their Graph person
    ('node') when one has their identifier; never the owner (`owner`: identifier -> bool), nobody deleted permanently,
    nobody without a name. [] when none are kept."""
    row = _row(db, account_id, chat_id)
    try:
        kept = json.loads(row[0]) if row and row[0] else []
    except (TypeError, ValueError):
        kept = []
    kept = [m for m in kept if isinstance(m, dict)]
    gone = forgotten_people.check(db)
    ids = sorted({str(m['identifier']) for m in kept if m.get('identifier')})
    nodes = {}
    if ids:
        try:
            for identifier, node in db.execute("SELECT i.identifier,i.node_id FROM graph_identifiers i JOIN graph_nodes n ON n.id=i.node_id "
                                               "WHERE n.kind='person' AND i.identifier IN (SELECT value FROM json_each(?))", (json.dumps(ids),)):
                nodes.setdefault(identifier, set()).add(node)
        except Exception:  # noqa: BLE001 - no Graph built yet: by name
            nodes = {}
    slack = [i[6:] for i in ids if i.startswith('slack:')]
    named = {}
    if slack:
        from machine.graph import core as graph  # noqa: PLC0415 (graph imports what imports this module)
        named = {'slack:' + i: n for i, n in graph.slack_names(db, slack).items()}
    out = []
    for m in kept:
        identifier = str(m.get('identifier') or '')
        if identifier and ((owner and owner(identifier)) or gone(identifier)):
            continue
        found = nodes.get(identifier) or set()
        name = str(m.get('name') or named.get(identifier) or '').strip() or (m.get('handle') if str(m.get('handle') or '').startswith('+') else '')
        if not name and len(found) != 1:
            continue
        out.append({'name': name, 'identifier': identifier, **({'node': next(iter(found))} if len(found) == 1 else {}),
                    **({'handle': m['handle']} if m.get('handle') else {})})
    return out


def mentionable(db, config, account_id, chat_id):
    """A WhatsApp group's members an @-mention can tag, for the composer's list and the send's tags (whatsapp_send):
    [{'name', 'jid'}], each by the name the owner sees (their Graph person's, else the group's), sorted by name. A name
    two members share is left out (a tag reaches one person), and so is a name with no letter in it (a bare number).
    [] for a one-to-one chat or a group with no kept list."""
    if not GROUP_ID['whatsapp'].fullmatch(str(chat_id or '')):
        return []
    listed = members(db, account_id, chat_id, owner=owner_check(config, db))
    nodes = sorted({m['node'] for m in listed if m.get('node')})
    shown = {}
    if nodes:
        from machine.graph import core as graph  # noqa: PLC0415 (graph imports what imports this module)
        shown = {i: graph.handle_shown(n) for i, n in db.execute(
            "SELECT id,name FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?))", (json.dumps(nodes),))}
    found = []
    for m in listed:
        space, _, digits = m['identifier'].partition(':')
        name = ' '.join(str(shown.get(m.get('node')) or m.get('name') or '').split())[:80]
        if space == 'wa' and digits.isdigit() and re.search(r'[^\W\d_]', name):
            found.append({'name': name, 'jid': digits + ('@s.whatsapp.net' if m.get('handle') else '@lid')})
    count = {}
    for f in found:
        count[f['name']] = count.get(f['name'], 0) + 1
    return sorted((f for f in found if count[f['name']] == 1), key=lambda f: f['name'].casefold())


def owner_check(config, db):
    """identifier -> whether it is the owner's own (graph.Owner: their numbers, their Slack user), for members()."""
    from machine.graph import core as graph  # noqa: PLC0415 (graph imports what imports this module)
    return graph.Owner(config or {}, db).has


def _owned(account, owner, identifier):
    """Whether a member is the owner: the account's own sign-in (its hashed identity: WhatsApp's linked JID, Telegram's
    user, Slack's user id) or one of their identities the Graph knows (`owner`)."""
    space, _, value = identifier.partition(':')
    if owner(identifier) or (space == 'slack' and value == account.get('user_id')):
        return True
    want = account.get('identity_sha256')
    tries = [f'{value}@s.whatsapp.net'] if space == 'wa' else [f'telegram:{value}'] if space == 'tg' else []
    return bool(want) and any(hashlib.sha256(t.encode()).hexdigest() == want for t in tries)


# ---------------------------------------------------------------------------------------------------- each source

def whatsapp_names(db, account_id, chat_id, limit=2000):
    """{'wa:<digits>': name} as the group's own messages name their senders, the newest name first."""
    names = {}
    for (metadata,) in db.execute("SELECT metadata FROM events WHERE account_id=? AND kind='whatsapp.message' AND json_extract(metadata,'$.chat_id')=? "
                                  'ORDER BY occurred_at DESC LIMIT ?', (account_id, chat_id, limit)):
        try:
            m = json.loads(metadata) if isinstance(metadata, str) else metadata
        except ValueError:
            continue
        sender = WHATSAPP_MEMBER.fullmatch(str((m or {}).get('sender_id') or '')) if isinstance(m, dict) else None
        name = str(m.get('from') or '').strip() if sender else ''
        if sender and name and name != 'You' and not name.startswith('+'):
            names.setdefault('wa:' + sender[1], name)
    return names


def refresh_whatsapp(store, config, account, source, now):
    """The participants wacli's sync keeps for the account's recent groups (`groups participants list`, read-only and
    local). A group wacli has no list for keeps what was kept. Returns how many groups were asked."""
    from sources import SourceError  # noqa: PLC0415
    with store.connect() as db:
        groups = due(db, account['id'], 'whatsapp', now)
    for chat in groups:
        try:
            rows = source.read(['groups', 'participants', 'list', '--jid', chat])
        except SourceError:
            rows = None
        with store.connect() as db:
            if not isinstance(rows, list) or not rows:
                checked(db, account['id'], chat, now)
                continue
            names, found, owner = whatsapp_names(db, account['id'], chat), [], owner_check(config, db)
            for row in rows:
                match = WHATSAPP_MEMBER.fullmatch(str((row or {}).get('user_jid') or '')) if isinstance(row, dict) else None
                if not match:
                    continue
                identifier = 'wa:' + match[1]
                if _owned(account, owner, identifier):
                    continue
                found.append({'name': names.get(identifier), 'identifier': identifier,
                              'handle': '+' + match[1] if match[2] == 's.whatsapp.net' else None})
            save(db, account['id'], chat, now, members=found)
    return len(groups)


def refresh_telegram(store, config, account, source, now):
    """The photo and members the Telegram mirror fetched for the account's recent groups (Telegram.group). The first ask
    waits in the mirror's store; a later pass takes the answer. Returns how many groups were answered."""
    from sources import SourceError  # noqa: PLC0415
    with store.connect() as db:
        groups, owner = due(db, account['id'], 'telegram', now), owner_check(config, db)
        keep_out = forgotten_people.keep_out(db)  # the mirror leaves them out as it writes its answer
    answered = 0
    for chat in groups:
        try:
            answer = source.group(chat, keep_out)
        except SourceError:
            break  # the mirror can't answer now: the next pass asks again
        if answer.get('pending'):
            continue
        found = []
        for m in answer.get('members') or ():
            identifier = 'tg:' + str(m.get('id') or '')
            if not str(m.get('id') or '').isdigit() or _owned(account, owner, identifier):
                continue
            handle = str(m.get('username') or '')
            found.append({'name': str(m.get('name') or '').strip() or None, 'identifier': identifier,
                          'handle': '@' + handle if re.fullmatch(r'[A-Za-z0-9_]{3,32}', handle) else None})
        with store.connect() as db:
            if answer:
                save(db, account['id'], chat, now, members=found if answer.get('members') is not None else None, picture=answer.get('photo'))
            else:
                checked(db, account['id'], chat, now)
        answered += 1
    return answered


def refresh_slack(store, config, account, source, now):
    """The members of the account's recent channels (conversations.members, one page). A refusal (no scope, not in the
    channel any more) keeps the members seen writing, quietly; Slack or the network hiccuping waits for the next pass.
    Returns how many channels were asked."""
    from machine.sources.slack import slack_refused  # noqa: PLC0415
    from sources import SourceError  # noqa: PLC0415
    with store.connect() as db:
        groups, owner = due(db, account['id'], 'slack', now), owner_check(config, db)
    asked = 0
    for channel in groups:
        try:
            page = source.get('conversations.members', {'channel': channel, 'limit': MEMBERS_MOST})
        except SourceError as error:
            if not slack_refused(error):
                break  # Slack, the network or a rate limit: the next pass asks again
            page = None
        asked += 1
        with store.connect() as db:
            ids = [i for i in (page or {}).get('members') or () if isinstance(i, str) and re.fullmatch(r'[UW][A-Z0-9]{6,20}', i)]
            if not ids or (page.get('response_metadata') or {}).get('next_cursor'):
                checked(db, account['id'], channel, now)  # none, or more than one page: too big a group to list
                continue
            save(db, account['id'], channel, now, members=[{'identifier': 'slack:' + i} for i in ids if not _owned(account, owner, 'slack:' + i)])
    return asked


def refresh(kind, store, config, account, source, now):
    """A sync's pass over its account's groups (refresh_whatsapp, refresh_telegram, refresh_slack): never failing the
    sync it runs in. Returns how many groups were asked."""
    step = {'whatsapp': refresh_whatsapp, 'telegram': refresh_telegram, 'slack': refresh_slack}[kind]
    if time.monotonic() - _passes.get((kind, account.get('id')), -PASS_GAP) < PASS_GAP:
        return 0  # a sync can run every minute: the groups are looked at every few minutes
    _passes[(kind, account.get('id'))] = time.monotonic()
    try:
        return step(store, config, account, source, now)
    except Exception as error:  # noqa: BLE001 - a group's picture is never worth a failed sync
        from machine.config import LOG  # noqa: PLC0415
        LOG.info('chat groups %s skipped error=%s', kind, type(error).__name__)
        return 0
