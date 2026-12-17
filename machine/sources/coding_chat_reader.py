"""Read local coding sessions. Only the standard library; no credentials, writes or store."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import stat

VERSION = 1
FILE_BYTES = 2 * 1024 * 1024
LINE_BYTES = 256 * 1024
PASS_BYTES = 8 * 1024 * 1024
DISCOVERY_MAX = 20_000
QUIET = 1800
WINDOW = 7 * 86400
TURN_MAX, TURNS_MAX, WIRE_TURN_MAX = 3600, 24, 16 * 1024
SESSION_ID = re.compile(r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}', re.I)
FORMAT = 'coding_chat_format'
TOOLS = ('claude', 'codex')
CLAUDE_OTHER = {'summary', 'file-history-snapshot', 'queue-operation', 'progress', 'system', 'custom-title',
                'agent-name', 'agent-color', 'tag', 'last-prompt', 'pr-link', 'attachment', 'mode', 'permission-mode'}
CODEX_TYPES = {'session_meta', 'response_item', 'event_msg', 'turn_context', 'compacted', 'world_state',
               'history_base', 'thread_rollback'}
INJECTED = re.compile(r'<(system-reminder|user-prompt-submit-hook|local-command-caveat|local-command-stdout|'
                      r'command-name|command-message|command-args|environment_context|app-context|'
                      r'ide_[a-z_]+|attached_file|file_contents|document(?:_content)?|hook[_-][a-z_-]+)\b[^>]*>', re.I)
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
    """Only positive evidence of interactive CLI use. App server caller names are not proof of a human."""
    if sid in job_ids:
        return 'machine_run'
    cwd = info.get('cwd')
    if tool == 'claude':
        if info.get('isSidechain') is True or info.get('agentId'):
            return 'subagent'
        if info.get('entrypoint') != 'cli':
            return 'program' if info.get('entrypoint') else 'uncertain'
        if info.get('isSidechain') is not False or info.get('userType') != 'external':
            return 'uncertain'
    else:
        source = info.get('source')
        if (isinstance(source, dict) and 'subagent' in source) or any(info.get(k) for k in (
                'agent_role', 'agent_nickname', 'agent_path', 'parent_thread_id', 'forked_from_id', 'subagent_history_start_ordinal')):
            return 'subagent'
        if source != 'cli' or info.get('originator') != 'codex_cli_rs':
            return 'program' if source else 'uncertain'
        if info.get('thread_source') not in (None, 'user') or info.get('session_id', sid) != sid:
            return 'subagent'
    if not isinstance(cwd, str) or not cwd or len(cwd) > 4096 or '\x00' in cwd:
        return 'uncertain'
    if not (Path(cwd).is_absolute() or PureWindowsPath(cwd).is_absolute()):
        return 'uncertain'
    return omitted(os.path.normpath(cwd), leave_out, private_roots)


def _row(tool, row, state, sid, pos, leave_out, private_roots, job_ids):
    kind = row.get('type')
    if tool == 'codex':
        if kind not in CODEX_TYPES or not isinstance(payload := row.get('payload'), dict):
            raise ValueError(FORMAT)
        if not state.get('start') or kind == 'session_meta':
            if kind != 'session_meta' or payload.get('id') != sid or not (start := stamp(payload.get('timestamp'))):
                raise ValueError(FORMAT)
            if why := provenance(tool, payload, sid, leave_out, private_roots, job_ids):
                return why, None
            state.update(start=start.isoformat(), project=project_name(payload['cwd']))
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
        elif kind == 'turn_context' and isinstance(payload.get('cwd'), str):
            if why := omitted(os.path.normpath(payload['cwd']), leave_out, private_roots):
                return why, None
        return None, None
    if kind in CLAUDE_OTHER:
        if kind in ('custom-title', 'summary'):
            title = row.get('customTitle' if kind == 'custom-title' else 'summary')
            if isinstance(title, str) and len(title) <= WIRE_TURN_MAX:
                state['title'] = title
        return None, None
    if kind not in ('user', 'assistant') or row.get('sessionId') != sid or not isinstance(msg := row.get('message'), dict):
        raise ValueError(FORMAT)
    if not (at := stamp(row.get('timestamp'))) or msg.get('role') != kind:
        raise ValueError(FORMAT)
    if why := provenance(tool, row, sid, leave_out, private_roots, job_ids):
        return why, None
    if not state.get('start'):
        state.update(start=at.isoformat(), project=project_name(row['cwd']))
    if any(row.get(k) for k in ('isMeta', 'isSynthetic', 'sourceToolAssistantUUID', 'toolUseResult', 'subagentId', 'pastedContents')):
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


def read_file(tool, path, st, sid, cursor, cutoff, budget, leave_out=(), private_roots=(), job_ids=()):
    """Return (next cursor, JSON record or None, bytes read, fixed skip code or None)."""
    if not stat.S_ISREG(st.st_mode) or cursor.get('skip'):
        return cursor, None, 0, None
    pos = cursor.get('pos', 0)
    if pos and (cursor.get('inode') != st.st_ino or st.st_size < pos):
        return {'skip': FORMAT}, None, 0, FORMAT
    state = {k: cursor[k] for k in ('start', 'title', 'project') if k in cursor}
    turns, used, shortened = [], 0, False
    dropping = cursor.get('dropping', False)
    try:
        flags = os.O_RDONLY | getattr(os, 'O_NONBLOCK', 0) | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_BINARY', 0)
        with os.fdopen(os.open(path, flags), 'rb') as stream:
            actual = os.fstat(stream.fileno())
            if not stat.S_ISREG(actual.st_mode) or (actual.st_dev, actual.st_ino) != (st.st_dev, st.st_ino):
                return cursor, None, 0, 'unreadable'
            stream.seek(pos)
            remaining = min(budget, FILE_BYTES, st.st_size - pos)
            while remaining:
                if remaining < LINE_BYTES + 1 and remaining < st.st_size - pos and not dropping:
                    break
                data = stream.readline(min(LINE_BYTES + 1, remaining))
                if not data:
                    break
                used += len(data)
                remaining -= len(data)
                if data[-1:] != b'\n':
                    if not dropping and len(data) <= LINE_BYTES:
                        break
                    if not state.get('start'):
                        raise ValueError(FORMAT)
                    dropping = shortened = True
                    pos += len(data)
                    continue
                pos += len(data)
                if dropping or len(data) > LINE_BYTES:
                    if not state.get('start'):
                        raise ValueError(FORMAT)
                    dropping, shortened = False, True
                    continue
                row = json.loads(data)
                if not isinstance(row, dict):
                    raise ValueError(FORMAT)
                why, turn = _row(tool, row, state, sid, pos, leave_out, private_roots, job_ids)
                if why:
                    return {'skip': why}, None, used, why
                if turn and stamp(turn[1]).timestamp() >= cutoff:
                    if len(turn[3]) > WIRE_TURN_MAX:
                        shortened = True  # do not send a partial secret for the receiver to guess at
                        continue
                    turns.append(turn)
                    if len(turns) > TURNS_MAX:
                        turns = select(turns)
                        shortened = True
            complete = pos == st.st_size and not dropping and os.fstat(stream.fileno()).st_mtime_ns == st.st_mtime_ns
    except (ValueError, OverflowError, RecursionError, TypeError):
        return {'skip': FORMAT}, None, used, FORMAT
    except OSError:
        return cursor, None, used, 'unreadable'
    if not state.get('start') and complete:
        return {'skip': 'uncertain'}, None, used, 'uncertain'
    if pos == cursor.get('pos', 0) and not cursor.get('inflight'):
        return cursor, None, used, None
    next_cursor = {**state, 'pos': pos, 'inode': st.st_ino, 'dropping': dropping, 'inflight': not complete}
    if not state.get('start'):
        return next_cursor, None, used, None
    return next_cursor, {'version': VERSION, 'tool': tool, 'session_id': sid, 'position': pos,
                         'base_position': cursor.get('pos', 0) if cursor.get('start') else 0, 'start': state['start'],
                         'last': dt.datetime.fromtimestamp(st.st_mtime, dt.timezone.utc).isoformat(),
                         'title': state.get('title', ''), 'project': state['project'], 'turns': turns,
                         'shortened': shortened, 'complete': complete}, used, None
