"""Versioned intake and local collection for private coding chat notes."""

from collections import Counter
import datetime as dt
import hashlib
import json
import os
from pathlib import Path

import timeutil
from machine import agent_folders, feature_flags, kinds
from machine.config import LOG, WORKSPACE
from machine.sources import coding_chat_reader as reader

TOOL_KINDS = {'claude': 'claude_code.session', 'codex': 'codex.session'}
CHAT_KINDS = {'chatgpt': 'chatgpt.chat', 'claude_ai': 'claude_ai.chat'}  # from the browser (ai_chats.py), kept as the same private notes
ALL_KINDS = {**TOOL_KINDS, **CHAT_KINDS}
SERVICES = {tool: kinds.KINDS[kind]['service'] for tool, kind in TOOL_KINDS.items()}  # what the local reader and the uploader read
ACCOUNT_IDS = frozenset('coding-' + tool for tool in ALL_KINDS)
SESSION_KINDS = frozenset(kinds.CODING_SESSIONS)
DAILY_MAX, FILES_MAX, CURSORS_MAX = 12, 64, 512  # per tool
WIRE_MAX = 3 * 1024 * 1024
NOTE_BYTES = 6000
ERASED_MAX = 2000  # erased sessions per tool the uploader's policy names
INTERVAL = 300
REVIEW_DAY = 8000  # tokens of these notes that reviews may read a day, all sessions together (docs/agents.md)
REVIEW_NOTE = 1400  # characters of one note in a review
FRESH = 86400  # a note whose newest turn is older is for search only
EARLIER_TAIL = 32 * 1024 * 1024  # up to 2026-12 only the end of a longer file was read
REST = 0.25  # seconds at most between two pages of a long file
FIELDS = {'version', 'tool', 'session_id', 'position', 'base_position', 'start', 'last', 'title', 'project', 'turns', 'shortened', 'complete'}


def settings(config):
    value = config.get('coding_chats')
    return value if isinstance(value, dict) else {}


def enabled(config, tool):
    return feature_flags.on(config, 'ai_chats') if tool in CHAT_KINDS else settings(config).get(tool) is True


def accounts(config, store=None):
    retained = set()
    if store is not None:
        with store.connect() as db:
            retained = {r[0] for r in db.execute('SELECT DISTINCT account_id FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND deleted=0',
                                                (json.dumps(sorted(ACCOUNT_IDS)),))}
    return [{'id': 'coding-' + tool, 'service': kinds.KINDS[kind]['service'], 'boundary': 'owner:coding'} for tool, kind in ALL_KINDS.items()
            if enabled(config, tool) or 'coding-' + tool in retained]


def account_ids(config, store=None):
    return [a['id'] for a in accounts(config, store)]


def label(value):
    return ' '.join(reader.scrub(value).split())[:160]


def unpack(raw, current, whole=False):
    """Reject malformed/unknown records without reflecting any submitted values. Accept only bounded JSON bytes.
    whole: turns of any age, from the reader on this computer; an uploaded record holds the last WINDOW only."""
    try:
        if not isinstance(raw, bytes) or len(raw) > WIRE_MAX:
            raise ValueError()
        record = json.loads(raw)
        if not isinstance(record, dict) or set(record) != FIELDS or type(record['version']) is not int or record['version'] != reader.VERSION:
            raise ValueError()
        tool, sid, pos = (record[k] for k in ('tool', 'session_id', 'position'))
        base = record['base_position']
        if (not isinstance(tool, str) or tool not in (ALL_KINDS if whole else SERVICES) or not isinstance(sid, str) or not reader.SESSION_ID.fullmatch(sid)
                or type(pos) is not int or type(base) is not int or not 0 <= base <= pos < 2**63 or not pos or any(type(record[k]) is not bool for k in ('complete', 'shortened'))):
            raise ValueError()
        start, last = reader.stamp(record['start']), reader.stamp(record['last'])
        cutoff = dt.datetime.fromtimestamp(0 if whole else current.timestamp() - reader.WINDOW, dt.timezone.utc)
        if not start or not last or not start <= last <= current or last < cutoff:
            raise ValueError()
        for key in ('title', 'project'):
            if not isinstance(record[key], str) or len(record[key]) > reader.WIRE_TURN_MAX:
                raise ValueError()
            if key == 'project' and ('/' in record[key] or chr(92) in record[key]):
                raise ValueError()
            record[key] = label(record[key])
        record.update(session_id=sid.lower(), start=start.isoformat(), last=last.isoformat())
        turns = record['turns']
        if not isinstance(turns, list) or len(turns) > reader.TURNS_MAX:
            raise ValueError()
        seen, out = set(), []
        for turn in turns:
            if not isinstance(turn, list) or len(turn) != 4:
                raise ValueError()
            place, when, role, value = turn
            at = reader.stamp(when)
            if (type(place) is not int or not base < place <= pos or place in seen or not at or not start <= at <= last
                    or role not in ('owner', 'ai') or not isinstance(value, str) or len(value) > reader.WIRE_TURN_MAX):
                raise ValueError()
            seen.add(place)
            if at < cutoff:
                continue
            value = reader.plain(reader.scrub(value))
            if len(value) > reader.TURN_MAX:
                record['shortened'] = True
            if value:
                out.append([place, at.isoformat(), role, value[:reader.TURN_MAX]])
        record['turns'] = out
        return record
    except (ValueError, TypeError, OverflowError, RecursionError):
        raise ValueError('coding_chat_record') from None


def fit(turns):
    """Keep the newest owner turns and up to two of the final AI turns if the note must be shortened."""
    ordered = sorted(turns, key=lambda t: t[0], reverse=True)
    room = NOTE_BYTES - 256
    chosen, shortened = [], False
    if len(ordered) <= reader.TURNS_MAX and sum(len(t[3].encode('utf-8')) + 16 for t in ordered) <= room:
        return ordered, False
    closing = [t for t in ordered if t[2] == 'ai'][:2]
    favored = closing + [t for t in ordered if t[2] == 'owner']
    for place, when, role, value in favored[:reader.TURNS_MAX]:
        allowance = min(room - 16, 700 if role == 'ai' else room)
        if allowance <= 0:
            break
        data = value.encode('utf-8')[:allowance].decode('utf-8', 'ignore')
        if data:
            room -= len(data.encode('utf-8')) + 16
            chosen.append([place, when, role, data])
    return sorted(chosen, key=lambda t: t[0], reverse=True), True


def owner_quote(metadata, quote):
    """Only an exact owner excerpt can corroborate a modeled promise or completion, and only from a chat this Machine
    read itself: an uploaded one (coding_remote) is for recall only, as its roles are the uploader's word."""
    if metadata.get('coding_remote') or not isinstance(quote, str) or not 8 <= len(quote) <= 500:
        return False
    needle = ' '.join(quote.split())
    return bool(needle) and any(needle in passage for _, _, role, body in new_turns(metadata)
                                if role == 'owner' for passage in reader.owner_passages(body))


def private_evidence(db, event_ids):
    """The private source isn't authority to share, send, or update records for teammates."""
    if not event_ids:
        return []
    return db.execute('SELECT id,metadata FROM events WHERE kind IN (SELECT value FROM json_each(?)) '
                      'AND id IN (SELECT value FROM json_each(?))',
                      (json.dumps(sorted(SESSION_KINDS)), json.dumps(list(event_ids)))).fetchall()


def reviewable(rows):
    """What a review may read (ReviewApp.events_action with _review_read): never an uploaded note (coding_remote), which
    stays for the owner's own recall and search."""
    return [r for r in rows if r['kind'] not in SESSION_KINDS
            or not (r['metadata'] if isinstance(r['metadata'], dict) else json.loads(r['metadata'] or '{}')).get('coding_remote')]


def private_card(db, card):
    return bool(ACCOUNT_IDS.intersection(json.loads(card['account_ids'] or '[]'))
                or private_evidence(db, json.loads(card['event_ids'] or '[]')))


def new_turns(metadata):
    return [t for t in metadata.get('coding_turns', ()) if t[0] > metadata.get('coding_from', 0)]


def note_body(turns, shortened, remote=False):
    """remote: uploaded from another computer, so whose words a turn holds is the uploader's word, not the owner's."""
    body = 'Earlier parts were shortened.\n\n' if shortened else ''
    owner = 'Uploaded chat (unverified): ' if remote else 'Owner: '
    return body + '\n\n'.join((owner if role == 'owner' else 'AI: ') + value
                              for _, _, role, value in turns)


def event_of(record, turns, shortened, old, old_title, remote=False):
    kind = ALL_KINDS[record['tool']]
    # Fresh turns already fit. Use remaining room for older evidence without crowding any of them out.
    used = sum(len(t[3].encode('utf-8')) + 16 for t in turns)
    history = []
    for t in old.get('coding_turns', ()):
        used += len(t[3].encode('utf-8')) + 16
        if used > NOTE_BYTES - 256 or len(turns) + len(history) >= reader.TURNS_MAX:
            break
        history.append(t)
    clipped = shortened or old.get('shortened', False) or len(history) < len(old.get('coding_turns', ()))
    first, remote = next((t[3] for t in reversed(turns) if t[2] == 'owner'), ''), remote or old.get('coding_remote', False)
    # an uploaded note is stored reviewed and never claimed for review (Store.begin_analysis): recall and search only
    return {'account_id': 'coding-' + record['tool'], 'source_id': record['session_id'], 'kind': kind, **({'reviewed': True} if remote else {}),
            'title': record['title'] or old_title or label(first)[:100] or record['project'] or kinds.KINDS[kind]['name'],
            'occurred_at': record['last'], 'body': note_body(turns + history, clipped, remote), 'deleted': False,
            'metadata': {'project_folder': record['project'], 'start_at': record['start'], 'coding_position': record['position'],
                         'coding_from': old.get('coding_position', 0), 'coding_turns': turns + history,
                         'shortened': clipped, 'coding_shortened': shortened,
                         **({'coding_remote': True} if remote else {})}}


def part_number(source_id):
    return int(source_id.partition(':')[2] or 1)


def parts(db, account, sid, since=''):
    """A long session is several notes: its first has the session's id, the next ones `<id>:2`, `<id>:3` and so on.
    Newest first."""
    return sorted(db.execute('SELECT id,source_id,title,metadata,version,analyzed_version,deferrals,history,occurred_at FROM events '
                             'WHERE account_id=? AND source_id>=? AND source_id<? AND occurred_at>=?', (account, sid, sid + ';', since)),
                  key=lambda r: part_number(r['source_id']), reverse=True)


def newest_part(db, account, sid):
    return next(iter(parts(db, account, sid)), None)


def note_size(turns):
    return sum(len(t[3].encode('utf-8')) + 16 for t in turns)


def for_review(metadata):
    """What a review reads of a note: the owner's own new words and the start of the AI's last answer, in short. The
    whole note stays in search."""
    turns = sorted(new_turns(metadata), key=lambda t: t[0], reverse=True)
    answer = next((' '.join(t[3].split())[:300] for t in turns if t[2] == 'ai'), '')
    room, lines, cut = REVIEW_NOTE - len(answer), [], False
    for words in (' '.join(t[3].split()) for t in turns if t[2] == 'owner'):
        if room < 80:
            cut = True
            break
        lines.append('Owner: ' + words[:min(600, room)])
        cut = cut or len(words) > min(600, room)
        room -= len(lines[-1]) + 1
    return '\n'.join([*lines, *(['AI: ' + answer] if answer else []), *(['[shortened]'] if cut else [])])


def review_tokens(row):
    """About what a note costs in a review: its words and what goes around them, at three characters a token."""
    metadata = row['metadata'] if isinstance(row['metadata'], dict) else json.loads(row['metadata'])
    return (len(for_review(metadata)) + 500) // 3


def within_budget(db, rows, current):
    """Of these notes, newest first, the ones that still fit what reviews may read of them today (REVIEW_DAY). The rest
    stays in search; a review tomorrow only takes what is still FRESH then."""
    used = spent(db, current)
    out = []
    for row in rows:
        cost = review_tokens(row)
        if used + cost > REVIEW_DAY:
            break
        used += cost
        out.append(row)
    return out


def spent(db, current):
    day = current.astimezone(dt.timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0).isoformat()
    return sum(item.get('coding') or 0 for r in db.execute(
        "SELECT items FROM analyses WHERE started_at>=? AND instr(items,'coding')>0", (day,)) for item in json.loads(r['items']))


def session_key(sid):
    return hashlib.sha256(sid.lower().encode()).hexdigest()


def checkpoint_state(previous):
    """Upgrade the old text-bearing checkpoint without reading its excerpts or labels."""
    state = previous or {}
    scan = state.get('scan', {})
    if state.get('cursor_version') != 1:
        # Only old skip entries have no labels or text. Other files recheck provenance and
        # resume from the last saved event, including ones that had an uncommitted excerpt.
        scan = {key: {k: v for k, v in cursor.items() if k in ('skip', 'reader_version', 'mtime')}
                for key, cursor in scan.items() if cursor.get('skip')}
    sessions = {sid: {k: v for k, v in entry.items() if k in ('position', 'stored_at', 'last', 'complete')}
                for sid, entry in state.get('sessions', {}).items() if entry.get('complete')}
    return {**state, 'sessions': sessions, 'scan': scan, 'cursor_version': 1}


def erased(state, sid, start=''):
    return session_key(sid) in state.get('erased', {}) or bool(start and start <= state.get('cleared_at', ''))


def intake(store, config, raw, current, *, scan=None, previous=None, remote=False, more=False):
    """Store a versioned record from an authenticated owner transport. The caller authenticates; JSON never does.
    scan is local cursor state, never part of the wire. Cursor and note share the event transaction. remote: from the
    uploader on another computer (upload), so the note is for recall only (owner_quote).
    more: the conversation goes on after this note, so it is full.
    """
    current = current.astimezone(dt.timezone.utc)
    record = unpack(raw, current, whole=scan is not None)
    tool, sid, pos = record['tool'], record['session_id'], record['position']
    if not enabled(config, tool):
        return 'off'
    if scan is None and reader.stamp(record['last']) > current - dt.timedelta(seconds=reader.QUIET):
        return 'active'
    account = 'coding-' + tool
    if scan is None:
        previous = store.checkpoint(account)
    state = checkpoint_state(previous)
    if erased(state, sid, record['start']):
        return 'erased'
    sessions = state['sessions']
    entry = sessions.get(sid, {})
    if pos < entry.get('position', 0) or (pos == entry.get('position') and (not record['complete'] or entry.get('complete'))):
        return 'replay'
    with store.connect() as db:
        old = newest_part(db, account, sid)
        metadata = json.loads(old['metadata']) if old else {}
        if old and pos <= metadata.get('coding_position', 0):
            return 'replay'
        expected = max(entry.get('position', 0), metadata.get('coding_position', 0))
        if record['base_position'] != expected:
            return 'out_of_order'
        if db.execute('SELECT 1 FROM source_deletions WHERE account_id=? AND source_id>=? AND source_id<?', (account, sid, sid + ';')).fetchone():
            return 'erased'
        # read once more from its beginning: what a note holds already isn't new
        known = {(t[1], t[2], t[3][:80]) for r in parts(db, account, sid, min((t[1] for t in record['turns']), default=record['last']))
                 for t in json.loads(r['metadata']).get('coding_turns', ())}
    record['turns'] = [t for t in record['turns'] if (t[1], t[2], t[3][:80]) not in known]
    day = current.date().isoformat()
    count = state.get('count', 0) if state.get('day') == day else 0
    if not record['complete']:
        return 'advanced'  # the submitting reader retains its own uncommitted bytes
    turns, clipped = fit(record['turns'])
    shortened = clipped or record['shortened']
    events = []
    no_owner = not old and not any(t[2] == 'owner' for t in turns)
    if no_owner:
        turns = []  # no owner's own message was visible in the eligible part
    stored_at = entry.get('stored_at')
    if turns:
        newest = max(t[1] for t in turns)
        fresh = (current - dt.timedelta(seconds=FRESH)).isoformat()
        history, full = newest < fresh, more or reader.fills(turns)
        held = metadata.get('coding_turns', ())
        apart = bool(old) and (note_size([*turns, *held]) > NOTE_BYTES - 256 or len(turns) + len(held) > reader.TURNS_MAX
                               or bool(old['history']) != history or newest < old['occurred_at'])
        if not history and not full:
            if count >= DAILY_MAX:
                return 'daily_limit'
            if stored_at and reader.stamp(stored_at) > current - dt.timedelta(seconds=reader.PART):
                return 'session_limit'
        if old and not apart and old['version'] > old['analyzed_version'] and old['deferrals'] < 2 and old['occurred_at'] >= fresh:
            return 'pending_review'
        if apart:
            metadata = {}
        event = event_of(record, turns, shortened, metadata, old['title'] if old else '', remote)
        event['occurred_at'] = newest
        if old:
            event['source_id'] = old['source_id']
        if apart:
            event['source_id'] = f"{sid}:{part_number(old['source_id']) + 1}"
        if history:
            event.update(late=True, reviewed=True)  # context, never news
        elif count >= DAILY_MAX:
            event['reviewed'] = True
        events = [event]
        if not history:
            stored_at = current.isoformat()
            count += 1
    sessions[sid] = {'position': pos, 'last': max(record['last'], entry.get('last', '')), 'complete': True,
                     **({'stored_at': stored_at} if stored_at else {})}
    latest = sorted(sessions, key=lambda k: sessions[k]['last'], reverse=True)[:CURSORS_MAX]
    state = {**state, 'sessions': {k: sessions[k] for k in latest}, 'day': day, 'count': count}
    if scan is not None:
        state['scan'] = scan
    # A replay or overlapping transport cannot replace a checkpoint it did not read.
    accepted = []
    store.commit_page(account, state, events, record_sync=False,
                      guard=lambda db: store.checkpoint(account, db=db) == previous,
                      after=lambda db, rules, left: accepted.append(True))
    return ('stored' if events else 'no_owner' if no_owner else 'advanced') if accepted else 'retry'


def received(store, tool, sid):
    """The position this Machine holds of a session: where the next record of it starts (its base_position)."""
    account = 'coding-' + tool
    entry = checkpoint_state(store.checkpoint(account))['sessions'].get(sid, {})
    with store.connect() as db:
        old = newest_part(db, account, sid)
    return max(entry.get('position', 0), json.loads(old['metadata']).get('coding_position', 0) if old else 0)


def leave_out(config):
    excluded = settings(config).get('leave_out')
    return [x for x in excluded[:256] if isinstance(x, str) and 0 < len(x.strip('/\\ ')) <= 4096] if isinstance(excluded, list) else []


def job_ids(db, tool, current):
    """This Machine's own agent jobs' sessions of the last 8 days: never a coding chat note."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='agent_jobs'").fetchone():
        return set()
    return {r[0] for r in db.execute('SELECT session_id FROM agent_jobs WHERE session_id IS NOT NULL AND tool=? AND updated_at>=?',
                                      (tool, (current - dt.timedelta(days=8)).isoformat()))}


def policy(store, config, current):
    """What the uploader on another computer leaves out before anything leaves it, as local_pass does here: the
    owner's leave_out folders, this Machine's own job sessions, which readers are on, when the owner cleared each tool's
    chats, and the sessions they erased one by one (as session_key hashes, the newest ERASED_MAX)."""
    states = {tool: checkpoint_state(store.checkpoint('coding-' + tool)) for tool in SERVICES}
    with store.connect() as db:
        jobs = {tool: sorted(job_ids(db, tool, current)) for tool in SERVICES}
        gone = {tool: [*states[tool].get('erased', {}), *(session_key(r[0]) for r in db.execute(
            'SELECT source_id FROM source_deletions WHERE account_id=?', ('coding-' + tool,)))] for tool in SERVICES}
    return {'leave_out': leave_out(config), 'jobs': jobs, 'on': {tool: enabled(config, tool) for tool in SERVICES},
            'erased': {tool: list(dict.fromkeys(keys))[-ERASED_MAX:] for tool, keys in gone.items()},
            'cleared_at': {tool: state.get('cleared_at', '') for tool, state in states.items()}}


def upload(app, connection, args):
    """upload_coding_chat (ai_access.UPLOAD_TOOLS): from the owner's uploader on another computer, through its own
    upload-only sign-in with Upload coding chats on. A record goes into the same intake as the local reader's, marked
    remote (recall only); the answer is its outcome and the position this Machine holds, which the uploader keeps its
    cursor at until acknowledged, and always the policy it reads by."""
    current = timeutil.clock()
    answer = {'policy': policy(app.store, app.config, current)}
    if args.get('record') is None:
        return answer, ''
    record = args['record']
    outcome = intake(app.store, app.config, json.dumps(record, ensure_ascii=False).encode('utf-8'), current, remote=True)
    return {**answer, 'outcome': outcome, 'position': received(app.store, record['tool'], record['session_id'].lower())}, ''


def _local_scan(store, account, previous, state):
    accepted = []
    store.commit_page(account, state, [], record_sync=False,
                      guard=lambda db: store.checkpoint(account, db=db) == previous,
                      after=lambda db, rules, left: accepted.append(True))
    return bool(accepted)


def _scan_page(scan, key, cursor, mtime, sid, live=()):
    saved = {**cursor, 'mtime': mtime, 'session': session_key(sid)}
    return dict(sorted({**scan, key: saved}.items(), key=lambda item: (item[0] in live, item[1]['mtime']), reverse=True)[:CURSORS_MAX])


def claude_config_dirs(config, home=None):
    """Claude Code config folders: the defaults, `.claude*` siblings in the home folder and `claude_dirs`."""
    home = Path(home) if home else Path.home()
    claude = (agent_folders.settings(config) or {}).get('claude')
    configured = claude.get('config_dir') if isinstance(claude, dict) else None
    found = [home / '.claude', agent_folders.claude_dir(),
             *([agent_folders.claude_dir(configured)] if isinstance(configured, str) and configured else [])]
    # A shell's CLAUDE_CONFIG_DIR (such as ~/.claude-work) is invisible to the service.
    try:
        with os.scandir(home) as entries:
            found += sorted(Path(e.path) for e in entries if e.name.startswith('.claude') and e.is_dir(follow_symlinks=False)
                            and (Path(e.path) / 'projects').is_dir() and not (Path(e.path) / 'projects').is_symlink())
    except OSError:
        pass
    extra = settings(config).get('claude_dirs')
    found += [Path(os.path.expanduser(x)) for x in extra[:16] if isinstance(x, str) and 0 < len(x) <= 4096] if isinstance(extra, list) else []
    unique = {}
    for path in found:
        unique.setdefault(os.path.realpath(path), path)
    return list(unique.values())


def local_pass(store, config, tool, current, *, claude_dirs=None, codex_home=None):
    """No live connector waits for this. Summaries report counts only, even on parse failures."""
    if not enabled(config, tool):
        return {}
    current = current.astimezone(dt.timezone.utc)
    if claude_dirs is None:
        claude_dirs = claude_config_dirs(config)
    if codex_home is None:
        codex_home = Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex').expanduser()
    left_out = leave_out(config)
    private_roots = (agent_folders.root(config), Path(config.get('openclaw_workspace') or WORKSPACE).expanduser(),
                     Path(config.get('openclaw_config') or WORKSPACE.parent / 'openclaw.json').expanduser().parent)
    account = 'coding-' + tool
    previous = store.checkpoint(account)
    state = checkpoint_state(previous)
    cutoff = (current - dt.timedelta(seconds=reader.WINDOW)).timestamp()
    counts, budget, files = Counter(), reader.PASS_BYTES, 0
    ready = []
    # Never more files than places kept: a file whose place was forgotten would be read again and again.
    candidates = reader.discover(tool, claude_dirs, codex_home, cutoff)[:CURSORS_MAX]
    live = {reader.file_key(path) for _, path, _, _ in candidates}
    with store.connect() as db:
        jobs = job_ids(db, tool, current)
    def remember(key, sid, cursor, mtime):
        nonlocal previous, state
        updated = {**state, 'scan': _scan_page(state['scan'], key, cursor, mtime, sid, live)}
        if _local_scan(store, account, previous, updated):
            previous = state = updated
        else:
            previous = store.checkpoint(account)
            state = checkpoint_state(previous)

    def save(key, cursor, record, mtime):
        nonlocal previous, state
        sid = record['session_id']
        if erased(state, sid, record['start']):
            return
        saved = reader.settled(cursor, record['position'])
        updated = _scan_page(state['scan'], key, saved, mtime, sid, live)
        try:
            outcome = intake(store, config, json.dumps(record, ensure_ascii=False).encode('utf-8'), current,
                             scan=updated, previous=previous)
        except (ValueError, UnicodeError):
            counts[reader.FORMAT] += 1
            remember(key, sid, reader.skip(reader.FORMAT), mtime)
            return
        counts[outcome] += 1
        if outcome in ('stored', 'advanced', 'no_owner', 'retry'):
            previous = store.checkpoint(account)
            state = checkpoint_state(previous)
        elif outcome == 'replay':
            remember(key, sid, saved, mtime)
        elif outcome in ('daily_limit', 'session_limit', 'pending_review'):
            waiting = {**cursor, 'inflight': True}
            if outcome == 'daily_limit':
                midnight = current.replace(hour=0, minute=0, second=0, microsecond=0) + dt.timedelta(days=1)
                waiting.update(retry_at=midnight.timestamp(), wait_reason=outcome)
            elif outcome == 'session_limit':
                stored_at = state['sessions'][sid]['stored_at']
                waiting.update(retry_at=reader.stamp(stored_at).timestamp() + reader.PART, wait_reason=outcome)
            remember(key, sid, waiting, mtime)

    if previous is not None and state != previous and _local_scan(store, account, previous, state):
        previous = state

    for mtime, path, st, sid in candidates:
        if erased(state, sid):
            continue
        key = reader.file_key(path)
        cursor = state['scan'].get(key, {})
        if reader.skipped(cursor):
            continue
        if st.st_size == cursor.get('read_pos', cursor.get('pos')) and st.st_ino == cursor.get('inode') and (
                cursor.get('whole') or st.st_size <= EARLIER_TAIL):
            if not cursor.get('inflight'):
                continue
            if current.timestamp() < cursor.get('retry_at', 0):
                counts[cursor['wait_reason']] += 1
                continue
        if files >= FILES_MAX or budget < reader.FILE_BYTES:
            break
        files += 1
        if not cursor or cursor.get('skip'):
            again, cursor = cursor.get('skip') == 'rewritten', {}
            with store.connect() as db:
                old = newest_part(db, account, sid)
            resume = max(state.get('sessions', {}).get(sid, {}).get('position', 0),
                         json.loads(old['metadata']).get('coding_position', 0) if old else 0)
        else:
            resume, again = 0, st.st_size > EARLIER_TAIL and not cursor.get('whole')
            cursor = {k: v for k, v in cursor.items() if k not in ('mtime', 'session')}
        while True:
            next_cursor, record, used, error = reader.read_on(
                tool, path, st, sid, cursor, 0, budget, left_out, private_roots, jobs, current=current.timestamp(), resume=resume,
                counts=counts, cleared_at=state.get('cleared_at', ''), again=again, rest=REST,
                seen=state.get('sessions', {}).get(sid, {}).get('last', ''))
            budget -= used
            if error:
                counts[error] += 1
            if record is None:
                if next_cursor != cursor:
                    if next_cursor.get('inflight') and next_cursor['read_pos'] > cursor.get('read_pos', cursor.get('pos', 0)):
                        counts['advanced'] += 1
                    remember(key, sid, next_cursor, mtime)
                break
            if not reader.fills(record['turns']):
                ready.append((key, next_cursor, record, mtime))
                break
            save(key, next_cursor, record, mtime)  # a full note, with more of the conversation after it
            cursor = {k: v for k, v in state['scan'].get(key, {}).items() if k not in ('mtime', 'session')}
            resume, again = 0, False
            if cursor.get('pos') != next_cursor['read_pos'] or cursor.get('inflight') or budget < reader.FILE_BYTES:  # not stored, or enough for now
                break
    for key, cursor, record, mtime in sorted(ready, key=lambda result: result[2]['last'], reverse=True):
        save(key, cursor, record, mtime)
    return dict(counts)


def collect(app):
    """The local-only worker, separated from the review and other sources' polling."""
    previous = {}
    while not app.stop.is_set():
        for tool in SERVICES:
            if not enabled(app.config, tool):
                continue
            try:
                counts = local_pass(app.store, app.config, tool, timeutil.clock())
                if counts != previous.get(tool):
                    LOG.info('coding chats tool=%s counts=%s', tool, counts)
                    previous[tool] = counts
            except Exception as error:  # no local path or untrusted record in a log, even on I/O errors
                LOG.warning('coding chats tool=%s error=%s', tool, type(error).__name__)
        if app.stop.wait(INTERVAL):
            break
