"""Read local coding sessions. Only the standard library; no credentials, writes or store."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import stat

VERSION = 1
READER_VERSION = 2
FILE_BYTES = 2 * 1024 * 1024
TAIL_BYTES = 32 * 1024 * 1024
LINE_BYTES = 256 * 1024
PASS_BYTES = 8 * 1024 * 1024
DISCOVERY_MAX = 20_000
QUIET = 1800
PART = 3 * 3600
WINDOW = 7 * 86400
TURN_MAX, TURNS_MAX, WIRE_TURN_MAX = 3600, 24, 16 * 1024
SESSION_ID = re.compile(r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}', re.I)
FORMAT = 'coding_chat_format'
VERSIONED_SKIPS = (FORMAT, 'program', 'uncertain')
TOOLS = ('claude', 'codex')
CLAUDE_OTHER = {'summary', 'file-history-snapshot', 'queue-operation', 'progress', 'system', 'custom-title',
                'agent-name', 'agent-color', 'tag', 'last-prompt', 'pr-link', 'attachment', 'mode', 'permission-mode'}
CODEX_TYPES = {'session_meta', 'response_item', 'event_msg', 'turn_context', 'compacted', 'world_state',
               'history_base', 'thread_rollback'}
CLAUDE_INTERACTIVE = ('cli', 'claude-desktop', 'claude-vscode')
CODEX_INTERACTIVE = (('cli', 'codex_cli_rs'), ('vscode', 'Codex Desktop'), ('vscode', 'codex_vscode'))
CODEX_TAGS = (r'permissions[ _-]instructions|(?:developer|user)[ _-]instructions|environment_context|'
              r'app[ _-]context|plugin[ _-](?:context|instructions)|skills?[ _-]instructions|skill|'
              r'user_shell_command|turn_aborted|subagent_notification|context_compaction|'
              r'attached[ _-]files?|attachments?|file_contents|document(?:_content)?|local_image|image')
INJECTED = re.compile(r'<(system-reminder|user-prompt-submit-hook|local-command-caveat|local-command-stdout|'
                      r'command-name|command-message|command-args|ide_[a-z_]+|hook[_-][a-z_-]+|'
                      + CODEX_TAGS + r')\b[^>]*>', re.I)
DIFF = re.compile(r'^(?:diff --git |Index: |@@ |--- (?:a/|/dev/null)|\+\+\+ (?:b/|/dev/null)|\*\*\* (?:Begin|End) Patch)')
CODE = re.compile(r'^\s*(?:[{\[\]};]|(?:def |class |import |from |function |const |let |var |return )\w+[\s(:=.]|'
                  r'<\?xml\b|<!DOCTYPE\b|<[a-z]+[^>]*>[^<]*</[a-z]+>)')


def stamp(value):
    if not isinstance(value, str) or len(value) > 40:
        return None
    try:
        moment = dt.datetime.fromisoformat(value)
        return moment.astimezone(dt.timezone.utc) if moment.tzinfo and 1970 <= moment.year <= 9998 else None
    except (ValueError, OverflowError):
        return None


def project_name(cwd):
    return (PureWindowsPath(cwd).name if '\\' in cwd else Path(cwd).name)


def omitted(cwd, leave_out, private_roots):
    parts = tuple(p.casefold() for p in cwd.replace('\\', '/').strip('/').split('/'))
    if any(p in ('.openclaw', 'agent-jobs') for p in parts):
        return 'machine_run'
    for root in private_roots:
        prefix = tuple(p.casefold() for p in str(root).replace('\\', '/').strip('/').split('/'))
        if parts[:len(prefix)] == prefix:
            return 'machine_run'
    for folder in leave_out:
        match = tuple(p.casefold() for p in os.path.expanduser(folder).replace('\\', '/').strip('/').split('/'))
        if any(parts[i:i + len(match)] == match for i in range(len(parts))):
            return 'left_out'
    return None


def plain(value):
    """Keep prose, leaving out structured context and recognizable pasted code."""
    if not isinstance(value, str):
        raise ValueError(FORMAT)
    start, parts = 0, []
    for hit in INJECTED.finditer(value):
        if hit.start() < start:
            continue
        parts.append(value[start:hit.start()])
        end = re.compile(r'</' + re.escape(hit[1]) + r'\s*>', re.I).search(value, hit.end())
        start = end.end() if end else len(value)
    parts.append(value[start:])
    value = '\n'.join(parts)
    if any(marker in value for marker in ('# AGENTS.md instructions for ', '<INSTRUCTIONS>', '<permissions instructions>')):
        return ''
    out, block, diff = [], '', False
    for line in value.splitlines():
        s = line.lstrip()
        if s.startswith((chr(96) * 3, '~~~')):
            fence = s[:3]
            block = '' if block == fence else block or fence
        elif block:
            continue
        elif DIFF.match(s):
            diff = True
        elif diff and (not s or s.startswith(('+', '-')) or line.startswith(' ')):
            continue
        else:
            diff = False
            if s.startswith(('>', '![', '[Image ', '[Pasted ')) or line.startswith(('    ', '\t')) or CODE.match(line):
                continue
            out.append(line)
    return '\n'.join(out).strip()


def discover(tool, claude_dirs, codex_home, cutoff):
    """Recent records in the two known layouts. Do not descend through symlinks or subagent directories."""
    found, remaining = [], DISCOVERY_MAX
    roots = [p / 'projects' for p in claude_dirs] if tool == 'claude' else [codex_home / 'sessions']

    def walk(root, depth):
        nonlocal remaining
        try:
            if root.is_symlink():
                return
            with os.scandir(root) as entries:
                for entry in entries:
                    if remaining <= 0:
                        return
                    remaining -= 1
                    if depth and entry.is_dir(follow_symlinks=False) and (tool == 'claude' or entry.name.isdigit()):
                        walk(Path(entry.path), depth - 1)
                    elif not depth and entry.name.endswith('.jsonl') and entry.is_file(follow_symlinks=False):
                        name = entry.name[:-6]
                        sid = name if tool == 'claude' else name[-36:] if name.startswith('rollout-') else ''
                        if SESSION_ID.fullmatch(sid):
                            st = entry.stat(follow_symlinks=False)
                            if st.st_mtime >= cutoff:
                                found.append((st.st_mtime, Path(entry.path), st, sid))
        except OSError:
            return

    for root in dict.fromkeys(roots):
        walk(root, 1 if tool == 'claude' else 3)
    return sorted(found, key=lambda f: (-f[0], str(f[1])))


def file_key(path):
    return hashlib.sha256(os.fsencode(path)).hexdigest()


def provenance(tool, info, sid, leave_out, private_roots, job_ids):
    """Require a known interactive entry point and exclude delegated runs."""
    if sid in job_ids:
        return 'machine_run'
    cwd = info.get('cwd')
    if tool == 'claude':
        if info.get('isSidechain') is True or info.get('agentId'):
            return 'subagent'
        if info.get('entrypoint') not in CLAUDE_INTERACTIVE:
            return 'program' if info.get('entrypoint') else 'uncertain'
        if info.get('isSidechain') is not False or info.get('userType') != 'external':
            return 'uncertain'
    else:
        source = info.get('source')
        if (isinstance(source, dict) and 'subagent' in source) or any(info.get(k) for k in (
                'agent_role', 'agent_nickname', 'agent_path', 'parent_thread_id', 'forked_from_id', 'subagent_history_start_ordinal')):
            return 'subagent'
        if (source, info.get('originator')) not in CODEX_INTERACTIVE:
            return 'program' if source else 'uncertain'
        if info.get('thread_source') not in (None, 'user') or info.get('session_id', sid) != sid:
            return 'subagent'
    if not isinstance(cwd, str) or not cwd or len(cwd) > 4096 or '\x00' in cwd:
        return 'uncertain'
    if not (Path(cwd).is_absolute() or PureWindowsPath(cwd).is_absolute()):
        return 'uncertain'
    return omitted(os.path.normpath(cwd), leave_out, private_roots)


def _response_turn(row, payload, pos, role):
    if not isinstance(content := payload.get('content'), list):
        raise ValueError(FORMAT)
    wanted = 'input_text' if role == 'owner' else 'output_text'
    blocks = []
    for block in content:
        if not isinstance(block, dict) or not isinstance(block.get('type'), str):
            raise ValueError(FORMAT)
        if block['type'] != wanted:
            continue
        if not isinstance(value := block.get('text'), str):
            raise ValueError(FORMAT)
        if not INJECTED.match(value.lstrip()):
            blocks.append(value)
    return _turn(role, row, '\n'.join(blocks), pos)


def _row(tool, row, state, sid, pos, leave_out, private_roots, job_ids):
    """Return an exclusion reason and at most one visible turn. Unknown envelopes are ignored."""
    kind = row.get('type')
    if not isinstance(kind, str):
        return None, None
    if tool == 'codex':
        if kind not in CODEX_TYPES:
            return None, None
        state['recognized'] = True
        if not isinstance(payload := row.get('payload'), dict):
            raise ValueError(FORMAT)
        if kind == 'session_meta':
            if payload.get('id') != sid or not (start := stamp(payload.get('timestamp'))):
                raise ValueError(FORMAT)
            if why := provenance(tool, payload, sid, leave_out, private_roots, job_ids):
                return why, None
            state.update(start=start.isoformat(), project=project_name(payload['cwd']))
        elif not state.get('start'):
            return None, None  # do not interpret messages without provenance
        elif kind == 'event_msg':
            event = payload.get('type')
            if not isinstance(event, str):
                raise ValueError(FORMAT)
            if event == 'user_message':
                if payload.get('text_elements'):  # expanded pasted content may be part of the display string
                    return None, None
                return None, _turn('owner', row, payload.get('message'), pos)
            if event in ('task_complete', 'turn_complete') and payload.get('last_agent_message') is not None:
                return None, _turn('ai', row, payload['last_agent_message'], pos)
        elif kind == 'response_item' and payload.get('type') == 'message':
            role = payload.get('role')
            if not isinstance(role, str):
                raise ValueError(FORMAT)
            if role == 'user':
                return None, _response_turn(row, payload, pos, 'owner')
            if role == 'assistant' and payload.get('phase') == 'final_answer':
                return None, _response_turn(row, payload, pos, 'ai')
        elif kind == 'turn_context' and isinstance(payload.get('cwd'), str):
            if why := omitted(os.path.normpath(payload['cwd']), leave_out, private_roots):
                return why, None
        return None, None
    if kind in CLAUDE_OTHER:
        state['recognized'] = True
        if kind == 'custom-title':
            title = row.get('customTitle')
            if isinstance(title, str) and len(title) <= WIRE_TURN_MAX:
                state['title'] = title
        return None, None
    if kind not in ('user', 'assistant'):
        return None, None
    state['recognized'] = True
    if row.get('sessionId') != sid or not isinstance(msg := row.get('message'), dict):
        raise ValueError(FORMAT)
    if msg.get('role') != kind:
        raise ValueError(FORMAT)
    synthetic = any(row.get(k) for k in ('isMeta', 'isSynthetic', 'isCompactSummary', 'isCompactionSummary',
                                         'sourceToolAssistantUUID', 'toolUseResult', 'subagentId', 'pastedContents'))
    if kind == 'user':
        origin = row.get('origin')
        if synthetic or (('origin' in row or 'promptSource' in row) and (
                not isinstance(origin, dict) or origin.get('kind') != 'human' or row.get('promptSource') == 'system')):
            return None, None
    if not (at := stamp(row.get('timestamp'))):
        raise ValueError(FORMAT)
    if why := provenance(tool, row, sid, leave_out, private_roots, job_ids):
        return why, None
    if not state.get('start'):
        state.update(start=at.isoformat(), project=project_name(row['cwd']))
    if synthetic:
        return None, None
    content = msg.get('content')
    if isinstance(content, list):
        if any(not isinstance(b, dict) or not isinstance(b.get('type'), str) for b in content):
            raise ValueError(FORMAT)
        if kind == 'user' and any(b['type'] == 'tool_result' for b in content):
            return None, None
        blocks = [b.get('text') for b in content if b['type'] == 'text']
        if not all(isinstance(b, str) for b in blocks):
            raise ValueError(FORMAT)
        content = '\n'.join(blocks)
    return None, _turn('owner' if kind == 'user' else 'ai', row, content, pos)


def _turn(role, row, content, pos):
    if not (at := stamp(row.get('timestamp'))):
        raise ValueError(FORMAT)
    body = plain(content)
    return [pos, at.isoformat(), role, body] if body else None


def select(turns, maximum=TURNS_MAX):
    newest = sorted(turns, key=lambda t: t[0], reverse=True)
    if len(newest) <= maximum:
        return newest
    closing = [t for t in newest if t[2] == 'ai'][:2]
    keep = closing + [t for t in newest if t[2] == 'owner'][:maximum-len(closing)]
    return sorted(keep, key=lambda t: t[0], reverse=True)


def skipped(cursor):
    why = cursor.get('skip')
    return why and (why not in VERSIONED_SKIPS or cursor.get('reader_version', 1) == READER_VERSION)


def skip(why):
    return {'skip': why, **({'reader_version': READER_VERSION} if why in VERSIONED_SKIPS else {})}


def _digest(value):
    return hashlib.sha256(' '.join(value.split()).encode('utf-8', 'surrogatepass')).hexdigest()


def _codex_turns(row, state, turn, line_start):
    """Prefer the event copy, including its paste metadata. A response can precede it by a page."""
    kind = row.get('type')
    payload = row.get('payload')
    if kind not in ('response_item', 'event_msg') or not isinstance(payload, dict):
        return []
    event = payload.get('type') if kind == 'event_msg' else None
    if event == 'user_message':
        pending = state.pop('response', None)
        message = payload.get('message')
        digest = _digest(plain(message) or message) if isinstance(message, str) else None
        state['event_digest'] = digest if pending is None else None
        state['final'] = False
        return [turn] if turn else []
    if turn and turn[2] == 'owner':
        digest = _digest(turn[3])
        if state.pop('event_digest', None) == digest:
            return []
        pending = state.get('response')
        state['response'] = [line_start, turn]
        state['final'] = False
        return [pending[1]] if pending else []
    if (turn or event in ('task_started', 'turn_started', 'task_complete', 'turn_complete', 'turn_aborted')
            or (kind == 'response_item' and payload.get('role') == 'assistant')):
        pending = state.pop('response', None)
        state.pop('event_digest', None)
        out = [pending[1]] if pending else []
        if event in ('task_started', 'turn_started'):
            state['final'] = False
        if turn and not state.get('final'):
            out.append(turn)
            state['final'] = True
        return out
    return []


def read_file(tool, path, st, sid, cursor, cutoff, budget, leave_out=(), private_roots=(), job_ids=(), *,
              current=float('inf'), resume=0, counts=None):
    """Return (next cursor, JSON record or None, bytes read, fixed skip code or None)."""
    if not stat.S_ISREG(st.st_mode) or skipped(cursor):
        return cursor, None, 0, None
    pos = cursor.get('pos', 0)
    if (pos and (cursor.get('inode') != st.st_ino or st.st_size < pos)) or st.st_size < resume:
        return skip('rewritten'), None, 0, 'rewritten'
    fields = ('start', 'title', 'project', 'recognized', 'owner_at', 'pending_since', 'last',
              'response', 'event_digest', 'final')
    state = {k: cursor[k] for k in fields if k in cursor}
    turns, used, shortened = [], 0, False
    dropping = cursor.get('dropping', False)
    page = min(budget, FILE_BYTES)
    tail = max(0, st.st_size - TAIL_BYTES) if not pos else 0
    peek = int(tail > resume)
    base = cursor.get('wire_pos', cursor.get('pos', 0) if cursor.get('start') else resume)

    def keep(turn):
        nonlocal turns, shortened
        at = stamp(turn[1])
        if not stamp(state['start']).timestamp() <= at.timestamp() <= current or at.timestamp() < cutoff:
            return
        if turn[2] == 'owner':
            state['owner_at'] = max(state.get('owner_at', turn[1]), turn[1])
            state['pending_since'] = min(state.get('pending_since', turn[1]), turn[1])
        if len(turn[3]) > WIRE_TURN_MAX:
            shortened = True  # do not send a partial secret for the receiver to guess at
            return
        state['last'] = max(state.get('last', turn[1]), turn[1])
        turns.append(turn)
        if len(turns) > TURNS_MAX:
            turns = select(turns)
            shortened = True

    try:
        flags = os.O_RDONLY | getattr(os, 'O_NONBLOCK', 0) | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_BINARY', 0)
        with os.fdopen(os.open(path, flags), 'rb') as stream:
            actual = os.fstat(stream.fileno())
            if not stat.S_ISREG(actual.st_mode) or (actual.st_dev, actual.st_ino) != (st.st_dev, st.st_ino):
                return cursor, None, 0, 'unreadable'
            stream.seek(pos)
            while (remaining := min(page - used - peek, st.st_size - pos)) > 0:
                if remaining < LINE_BYTES + 1 and remaining < st.st_size - pos and not dropping:
                    break
                data = stream.readline(min(LINE_BYTES + 1, remaining))
                if not data:
                    break
                used += len(data)
                if data[-1:] != b'\n':
                    if not dropping and len(data) <= LINE_BYTES:
                        break
                    if not dropping and counts is not None:
                        counts['malformed'] += 1
                    dropping = shortened = True
                    pos += len(data)
                    continue
                line_start = pos
                pos += len(data)
                if dropping or len(data) > LINE_BYTES:
                    if not dropping and counts is not None:
                        counts['malformed'] += 1
                    dropping, shortened = False, True
                    continue
                try:
                    row = json.loads(data)
                    if not isinstance(row, dict) or not isinstance(row.get('type'), str):
                        raise ValueError()
                except (ValueError, RecursionError):
                    if counts is not None:
                        counts['malformed'] += 1
                    shortened = True
                    continue
                why, turn = _row(tool, row, state, sid, pos, leave_out, private_roots, job_ids)
                if why:
                    return skip(why), None, used, why
                if state.get('start') and max(tail, resume) > pos:
                    if tail > resume:
                        pos = tail
                        stream.seek(pos - 1)
                        dropping = stream.read(1) != b'\n'
                        used += 1
                        shortened = True
                    else:
                        pos = resume
                        stream.seek(pos)
                    tail = resume = 0
                    peek = 0
                    continue
                if pos <= base or not state.get('start'):
                    continue
                if tool == 'codex':
                    if turn and turn[2] == 'owner' and len(turn[3]) > WIRE_TURN_MAX and row['type'] == 'response_item':
                        turn = None
                        shortened = True
                    for item in _codex_turns(row, state, turn, line_start):
                        keep(item)
                elif turn:
                    keep(turn)
            final_size = os.fstat(stream.fileno()).st_size
            if final_size < st.st_size:
                return cursor, None, used, 'rewritten'
    except (ValueError, OverflowError, RecursionError, TypeError):
        return skip(FORMAT), None, used, FORMAT
    except OSError:
        return cursor, None, used, 'unreadable'
    at_end = pos == st.st_size and not dropping
    if not state.get('start') and (at_end or tail or resume):
        if not pos:
            return cursor, None, used, None  # an empty or unfinished new file can still acquire provenance
        why = 'uncertain' if state.get('recognized') else FORMAT
        if why == 'uncertain' and at_end:
            return {**state, 'pos': pos, 'inode': st.st_ino}, None, used, why
        return skip(why), None, used, why
    if state.get('start') and stamp(state['start']).timestamp() > current:
        return cursor, None, used, 'active'
    pending = state.get('response')
    if pending and at_end and final_size == st.st_size and stamp(pending[1][1]).timestamp() <= current - QUIET:
        keep(state.pop('response')[1])
        pending = None
    owner_at = stamp(state.get('owner_at'))
    since = stamp(state.get('pending_since'))
    quiet = not owner_at or owner_at.timestamp() <= current - QUIET
    part = since and since.timestamp() <= current - PART
    complete = not pending and not dropping and ((at_end and quiet) or bool(part))
    wire_pos = pending[0] if pending else pos
    next_cursor = {**state, 'pos': pos, 'wire_pos': wire_pos, 'inode': st.st_ino, 'dropping': dropping,
                   'inflight': not complete}
    if not state.get('start'):
        return next_cursor, None, used, None
    waiting = not complete and at_end
    if waiting and counts is not None and (pending or state.get('last')):
        counts['active'] += 1
    if not wire_pos or wire_pos < base or (wire_pos == base and (not complete or not cursor.get('inflight'))):
        return next_cursor, None, used, None
    last = max(state.get('last', state['start']), dt.datetime.fromtimestamp(cutoff, dt.timezone.utc).isoformat())
    return next_cursor, {'version': VERSION, 'tool': tool, 'session_id': sid, 'position': wire_pos,
                         'base_position': base, 'start': state['start'], 'last': last,
                         'title': state.get('title', ''), 'project': state['project'], 'turns': turns,
                         'shortened': shortened, 'complete': complete}, used, None
