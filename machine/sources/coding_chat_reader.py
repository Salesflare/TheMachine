"""Read local coding sessions. No credentials, writes or store."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import stat
import time

from machine import journal_scrub

VERSION = 1
READER_VERSION = 4
FILE_BYTES = 2 * 1024 * 1024
FIRST_BYTES = 2 * 1024 * 1024 * 1024  # the most of one file that is read for its last seven days
LINE_BYTES = 256 * 1024
LONG_BYTES = 8 * 1024 * 1024  # one row of the owner's with pictures in it
PROBE_BYTES, PLACE_BYTES, MARK_BYTES = 32 * 1024, 1024 * 1024, 256
TIMES = re.compile(rb'"timestamp":\s*"(2\d{3}-[^"\\]{6,32})"')
PASS_BYTES = 64 * 1024 * 1024
DISCOVERY_MAX = 20_000
QUIET = 1800
PART = 3 * 3600
WINDOW = 7 * 86400
TURN_MAX, TURNS_MAX, WIRE_TURN_MAX = 3600, 24, 16 * 1024
FULL_TURNS, FULL_BYTES = 12, 1800  # the owner's turns that fill one note, so that none has to be cut from it
SESSION_ID = re.compile(r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}', re.I)
FORMAT = 'coding_chat_format'
VERSIONED_SKIPS = (FORMAT, 'program', 'uncertain', 'rewritten')
TOOLS = ('claude', 'codex')
CLAUDE_OTHER = {'summary', 'file-history-snapshot', 'queue-operation', 'progress', 'system', 'custom-title',
                'agent-name', 'agent-color', 'tag', 'last-prompt', 'pr-link', 'mode', 'permission-mode'}
OWNER_ROW = re.compile(rb'"type":\s*"(?:user|queued_command)"')
CODEX_TYPES = {'session_meta', 'response_item', 'event_msg', 'turn_context', 'compacted', 'world_state',
               'history_base', 'thread_rollback'}
CLAUDE_INTERACTIVE = ('cli', 'claude-desktop', 'claude-vscode')
CODEX_INTERACTIVE = (('cli', 'codex_cli_rs'), ('vscode', 'Codex Desktop'), ('vscode', 'codex_vscode'))
CODEX_TAGS = (r'permissions[ _-]instructions|(?:developer|user)[ _-]instructions|environment_context|'
              r'app[ _-]context|plugin[ _-](?:context|instructions)|skills?[ _-]instructions|skill|'
              r'user_shell_command|turn_aborted|subagent_notification|context_compaction|'
              r'attached[ _-]files?|attachments?|file_contents|document(?:_content)?|local_image|image')
INJECTED = re.compile(r'<(system-reminder|user-prompt-submit-hook|local-command-caveat|local-command-stdout|'
                      r'command-name|command-message|command-args|ide_[a-z_]+|hook[_-][a-z_-]+|pasted_content|'
                      + CODEX_TAGS + r')\b[^>]*>', re.I)
PASTE_ID = re.compile(r'\bid="[^"]*"', re.I)
DIFF = re.compile(r'^(?:diff --git |Index: |@@ |--- (?:a/|/dev/null)|\+\+\+ (?:b/|/dev/null)|\*\*\* (?:Begin|End) Patch)')
CODE = re.compile(r'^\s*(?:[{\[\]};]|(?:def |class |import |from |function |const |let |var |return )\w+[\s(:=.]|'
                  r'<\?xml\b|<!DOCTYPE\b|<[a-z]+[^>]*>[^<]*</[a-z]+>)')
PEM = re.compile(r'-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----[\s\S]*?(?:-----END (?:[A-Z0-9]+ )*PRIVATE KEY-----|\Z)')
CONNECTION = re.compile(r'(?i)\b(?:postgres(?:ql)?|mysql|mariadb|mongodb(?:\+srv)?|rediss?|amqps?|mssql|sqlserver|'
                        r'oracle|jdbc:[a-z]+)://[^\s<>"\x60]+|\b(?:connection[ _-]*string|database_url)[ \t]*[:=][ \t]*[^\n]+')
ASSIGNMENT = re.compile(r"""(?ix)^ \s* (?:export[ \t]+|[-{,][ \t]*)? ["']?
                        ([\w.-]+(?:[ \t]+(?:key|string|secret|token|password))?) ["']? [ \t]* [:=] [ \t]* (.*)$""")
CREDENTIALS = re.compile(r'(?i)^\s*(?:[\w-]+[ \t]+)?credentials(?:[ \t]+(?:block|table))?\s*:?\s*$')
QUOTED_END = re.compile(r'(?i)^(?:-{2,}[ \t]*)?(?:forwarded message|original message)\b|'
                        r'^begin forwarded message:|^from:[ \t]+\S|^[^:\n]{1,200}[ \t]+wrote:(?:[ \t]|$)')
CHAT_EXPORT = re.compile(r'^(?:\[?\d{1,4}[/.-]\d{1,2}[/.-]\d{2,4},?\s+)?'
                         r'\[?\d{1,2}:\d{2}(?::\d{2})?(?:\s*[AP]M)?\]?\s*(?:-\s*)?\S', re.I)
SENDER = re.compile(r'^(?:[A-Z][\w.@-]+(?:[ \t]+[A-Z][\w.@-]+){0,2}|@[\w.-]+):[ \t]+\S')


def _credential(key):
    return journal_scrub.secret_name(key) or key.casefold().replace(' ', '_') in ('database_url', 'connection_string')


def _secret_blocks(value):
    lines = value.splitlines()
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        i += 1
        assignment = ASSIGNMENT.match(line)
        columns = re.split(r'\||\t', line) if '|' in line or '\t' in line.strip() else []
        if len(columns) > 1 and any(_credential(col.strip()) for col in columns):
            delimiter = '|' if '|' in line else '\t'
            while i < len(lines) and delimiter in lines[i].strip():
                i += 1
        elif CREDENTIALS.fullmatch(line):
            # An unlabeled dump has no safe way to tell a credential from the other fields.
            indent = len(line) - len(line.lstrip())
            indented = i < len(lines) and len(lines[i]) - len(lines[i].lstrip()) > indent
            while i < len(lines) and lines[i].strip() and (
                    not indented or len(lines[i]) - len(lines[i].lstrip()) > indent):
                i += 1
        elif assignment and _credential(assignment[1]):
            rest = assignment[2].strip()
            end = i
            indent = len(line) - len(line.lstrip())
            while end < len(lines) and (not lines[end].strip() or len(lines[end]) - len(lines[end].lstrip()) > indent):
                end += 1
            value_line = i
            while value_line < end and not lines[value_line].strip():
                value_line += 1
            following = lines[value_line].lstrip() if value_line < len(lines) else ''
            quoted = rest or following
            close = re.compile(r'(?<!\\)' + quoted[0]) if quoted[:1] in ('"', "'") else None
            if close and (not rest or not close.search(quoted[1:])):
                if not rest:
                    i = value_line + 1
                if close.search(quoted[1:]):
                    i = max(i, end)
                else:
                    while i < len(lines):
                        continuation = lines[i]
                        i += 1
                        if close.search(continuation):
                            break
            elif rest.endswith('\\'):
                while i < len(lines):
                    continuation = lines[i]
                    i += 1
                    if not continuation.rstrip().endswith('\\'):
                        break
            elif end > i and any(part.strip() for part in lines[i:end]):
                i = end
            else:
                out.append(line)
                continue
        else:
            out.append(line)
            continue
        out.append(journal_scrub.mark(journal_scrub.SECRET))
    return '\n'.join(out)


def scrub(value):
    # Run before prose filtering (which removes indentation and delimiters) or size clipping.
    value = ''.join(c for c in value if c in '\n\r\t' or c.isprintable()).replace('\r\n', '\n').replace('\r', '\n')
    value = value.replace('<<<', '').replace('>>>', '')
    return journal_scrub.text(CONNECTION.sub(journal_scrub.mark(journal_scrub.SECRET),
                                           _secret_blocks(PEM.sub(journal_scrub.mark(journal_scrub.SECRET), value))))


def owner_passages(body):
    """Unquoted spans of a turn; never join across a pasted line to match a quote."""
    lines = []
    for line in body.splitlines():
        s = line.lstrip()
        if QUOTED_END.match(s) or CHAT_EXPORT.match(s) or SENDER.match(s):
            break  # a sender or forwarding header can introduce several unmarked lines
        if s.startswith(('>', '[Pasted ', chr(96) * 3, '~~~')):
            if lines:
                yield ' '.join(' '.join(lines).split())
                lines = []
            if not s.startswith('>'):
                break
        else:
            lines.append(line)
    if lines:
        yield ' '.join(' '.join(lines).split())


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
        # Pasted text ends only at the tag with its own id: what was pasted can hold a closing tag itself.
        own = PASTE_ID.search(hit[0]) if hit[1].casefold() == 'pasted_content' else None
        end = re.compile(r'</' + re.escape(hit[1]) + (r'\s+' + re.escape(own[0]) if own else '') + r'\s*>', re.I).search(value, hit.end())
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
            if s.startswith(('>', '![', '[Image ', '[Pasted ', '[Request interrupted by user')) or line.startswith(('    ', '\t')) or (
                    CODE.match(line) and not (s.startswith('[redacted:') or CHAT_EXPORT.match(s))):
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
        # Rows from older versions have no entry point, and Remote Control turns in a terminal session come
        # through the SDK one. read_file stores a session only once one row came from an interactive entry point.
        if info.get('isSidechain') is not False or (info.get('entrypoint') and info.get('userType') != 'external'):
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
        if block['type'] != wanted or (role == 'owner' and _pasted(block)):
            continue
        if not isinstance(value := block.get('text'), str):
            raise ValueError(FORMAT)
        if not INJECTED.match(value.lstrip()):
            blocks.append(value)
    return _turn(role, row, '\n'.join(blocks), pos)


def _pasted(value):
    return any(value.get(k) for k in ('text_elements', 'pastedContents', 'isPasted'))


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
                if _pasted(row) or _pasted(payload):  # expanded pasted content may be part of the display string
                    return None, None
                return None, _turn('owner', row, payload.get('message'), pos)
            if event in ('task_complete', 'turn_complete') and payload.get('last_agent_message') is not None:
                return None, _turn('ai', row, payload['last_agent_message'], pos)
        elif kind == 'response_item' and payload.get('type') == 'message':
            role = payload.get('role')
            if not isinstance(role, str):
                raise ValueError(FORMAT)
            if role == 'user':
                return None, None if _pasted(row) or _pasted(payload) else _response_turn(row, payload, pos, 'owner')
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
    if kind == 'attachment':
        state['recognized'] = True
        return _queued(row, state, sid, pos, leave_out, private_roots, job_ids)
    if kind not in ('user', 'assistant'):
        return None, None
    state['recognized'] = True
    if row.get('sessionId') != sid or not isinstance(msg := row.get('message'), dict):
        raise ValueError(FORMAT)
    if msg.get('role') != kind:
        raise ValueError(FORMAT)
    synthetic = any(row.get(k) for k in ('isMeta', 'isSynthetic', 'isCompactSummary', 'isCompactionSummary',
                                         'sourceToolAssistantUUID', 'toolUseResult', 'subagentId')) or _pasted(row) or _pasted(msg)
    if kind == 'user':
        origin = row.get('origin')
        if row.get('turnOrigin') in ('scheduled', 'task_notification') or (
                isinstance(origin, dict) and origin.get('kind') not in (None, 'human')):
            state['auto'] = True  # what the AI answers to these isn't part of the owner's conversation
        if synthetic or row.get('rowSource') == 'harness' or row.get('scheduledTaskId') or row.get('scheduledFireId') or (('origin' in row or 'promptSource' in row) and (
                not isinstance(origin, dict) or origin.get('kind') != 'human' or row.get('promptSource') == 'system')):
            return None, None
    if not (at := stamp(row.get('timestamp'))):
        raise ValueError(FORMAT)
    if why := provenance(tool, row, sid, leave_out, private_roots, job_ids):
        return why, None
    if row.get('entrypoint') in CLAUDE_INTERACTIVE:
        state['interactive'] = True
    elif row.get('entrypoint'):
        state['program'] = True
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
        blocks = [b.get('text') for b in content if b['type'] == 'text' and (kind != 'user' or not _pasted(b))]
        if not all(isinstance(b, str) for b in blocks):
            raise ValueError(FORMAT)
        content = '\n'.join(blocks)
    if kind == 'user':
        state.pop('auto', None)
    elif state.get('auto'):
        return None, None
    return None, _turn('owner' if kind == 'user' else 'ai', row, content, pos)


def _queued(row, state, sid, pos, leave_out, private_roots, job_ids):
    """What the owner sends while Claude is working is an attachment row, not a user row. Notifications, other agents
    and scheduled prompts come the same way, so only one the program itself marks as a person's counts."""
    sent = row.get('attachment')
    if not isinstance(sent, dict) or sent.get('type') != 'queued_command' or sent.get('commandMode') != 'prompt':
        return None, None
    origin = sent.get('origin')
    if (not state.get('start') or not isinstance(origin, dict) or origin.get('kind') != 'human' or row.get('sessionId') != sid
            or any(x.get(k) for x in (row, sent) for k in ('isMeta', 'isSynthetic', 'scheduledTaskId', 'scheduledFireId'))
            or _pasted(row) or _pasted(sent) or not stamp(row.get('timestamp'))):
        return None, None
    if why := provenance('claude', row, sid, leave_out, private_roots, job_ids):
        return (why, None) if why in ('machine_run', 'left_out') else (None, None)
    if row.get('entrypoint') in CLAUDE_INTERACTIVE:
        state['interactive'] = True
    state.pop('auto', None)
    prompt = sent.get('prompt')
    if isinstance(prompt, list):
        prompt = '\n'.join(b['text'] for b in prompt if isinstance(b, dict) and b.get('type') == 'text'
                           and isinstance(b.get('text'), str) and not _pasted(b))
    return None, _turn('owner', row, prompt, pos) if isinstance(prompt, str) else None


def _turn(role, row, content, pos):
    if not isinstance(content, str) or not (at := stamp(row.get('timestamp'))):
        raise ValueError(FORMAT)
    body = plain(scrub(content))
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


def _codex_turns(row, state, turn, body):
    """Prefer the event copy, including its paste metadata. A response can precede it by a page."""
    kind = row.get('type')
    payload = row.get('payload')
    if kind not in ('response_item', 'event_msg') or not isinstance(payload, dict):
        return []
    event = payload.get('type') if kind == 'event_msg' else None
    if event == 'user_message':
        pending = state.pop('response', None)
        message = payload.get('message')
        digest = _digest(plain(scrub(message)) or message) if isinstance(message, str) else None
        state['event_digest'] = digest if pending is None else None
        state['final'] = False
        return [turn] if turn else []
    if turn and turn[2] == 'owner':
        digest = _digest(body)
        if state.pop('event_digest', None) == digest:
            return []
        pending = state.get('response')
        state['response'] = turn
        state['final'] = False
        return [pending] if pending else []
    if (turn or event in ('task_started', 'turn_started', 'task_complete', 'turn_complete', 'turn_aborted')
            or (kind == 'response_item' and payload.get('role') == 'assistant')):
        pending = state.pop('response', None)
        state.pop('event_digest', None)
        out = [pending] if pending else []
        if event in ('task_started', 'turn_started'):
            state['final'] = False
        if turn and not state.get('final'):
            out.append(turn)
            state['final'] = True
        return out
    return []


def _place(stream, size, after):
    """Where the rows later than this moment begin, or at most about a MiB before it. The rows are in order of time,
    so this takes a few small reads, not the file. Returns (place, bytes read)."""
    low, high, used = 0, size, 0
    while high - low > PLACE_BYTES:
        middle, times = (low + high) // 2, []
        for further in (0, PLACE_BYTES, LONG_BYTES + PLACE_BYTES):  # past one long row
            if middle + further < high and not times:
                stream.seek(middle + further)
                data = stream.read(PROBE_BYTES)
                used += len(data)
                times = [at for t in TIMES.findall(data) if (at := stamp(t.decode('ascii', 'replace')))]
        if times and max(times).isoformat() > after:
            high = middle
        else:
            low = middle
    return max(0, low - PLACE_BYTES), used


def _mark(stream, pos):
    """A hash of the bytes just before a place, to see later that the file is still the same up to there."""
    stream.seek(max(0, pos - MARK_BYTES))
    return hashlib.sha256(stream.read(min(pos, MARK_BYTES))).hexdigest()


def _cost(ref):
    return min(ref[0] - ref[3], LINE_BYTES + 1)


def read_file(tool, path, st, sid, cursor, cutoff, budget, leave_out=(), private_roots=(), job_ids=(), *,
              current=float('inf'), resume=0, counts=None, cleared_at='', seen='', again=False):
    """Return (next cursor, JSON record or None, bytes read, fixed skip code or None).

    A place in the file is a byte offset; a position on the wire is that offset plus `shift`, so that it keeps growing
    when the program writes its own file again, shorter. cutoff 0: the whole file, however long; else only what is later.
    seen: the last time the Machine holds of this session, for a file without a cursor. again: read it all once more."""
    if not stat.S_ISREG(st.st_mode) or skipped(cursor):
        return cursor, None, 0, None
    pos = cursor.get('read_pos', cursor.get('pos', 0))
    base = cursor.get('wire_pos', resume)
    fields = ('start', 'title_line', 'project_line', 'recognized', 'owner_at', 'pending_since', 'last',
              'response', 'event_digest', 'final', 'interactive', 'program', 'first', 'shift', 'after', 'seen', 'jump',
              'auto', 'held', 'whole')
    state = {k: cursor[k] for k in fields if k in cursor}
    refs = [ref for ref in cursor.get('turn_lines', ()) if stamp(ref[1]).timestamp() >= cutoff]
    bodies, labels, used, shortened = {}, {}, 0, cursor.get('shortened', False)
    dropping = cursor.get('dropping', False)
    # A full page may be mostly tool output. Keep line positions for the selected excerpt so the
    # scan can move forward without retaining prose or rereading pages of tool output.
    page = min(budget, FILE_BYTES)

    def keep(turn):
        nonlocal refs, shortened
        at = stamp(turn[1])
        if not stamp(state['start']).timestamp() <= at.timestamp() <= current or at.timestamp() < cutoff:
            return
        if turn[1] <= state.get('after', ''):
            return  # read before the file was written again
        if turn[2] == 'owner':
            state['owner_at'] = max(state.get('owner_at', turn[1]), turn[1])
            state['pending_since'] = min(state.get('pending_since', turn[1]), turn[1])
            count, size = state.get('held', (0, 0))
            state['held'] = [count + 1, size + len(bodies.get(turn[0], '').encode('utf-8', 'replace'))]
        state['last'] = max(state.get('last', turn[1]), turn[1])
        state['seen'] = max(state.get('seen', turn[1]), turn[1])
        refs.append(turn)
        if len(refs) > TURNS_MAX:
            refs = select(refs)
            shortened = True

    def reread(stream, begin, end):
        nonlocal used
        stream.seek(begin)
        data = stream.read(end - begin)
        used += len(data)
        if len(data) != end - begin:
            raise OSError()
        return json.loads(data)

    try:
        flags = os.O_RDONLY | getattr(os, 'O_NONBLOCK', 0) | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_BINARY', 0)
        with os.fdopen(os.open(path, flags), 'rb') as stream:
            actual = os.fstat(stream.fileno())
            if not stat.S_ISREG(actual.st_mode) or (actual.st_dev, actual.st_ino) != (st.st_dev, st.st_ino):
                return cursor, None, 0, 'unreadable'
            if pos and cursor.get('mark'):
                used += min(pos, MARK_BYTES)
            if again or resume > st.st_size or pos and (
                    cursor.get('inode') != st.st_ino or st.st_size < pos
                    or cursor.get('mark') and _mark(stream, pos) != cursor['mark']):
                # Claude Code takes rows out of a long session's own file and writes it again. The old places say
                # nothing any more: find the place back by time, and let positions go on from the last one stored.
                if counts is not None and not again:
                    counts['rewritten'] += 1
                waiting = [ref[1] for ref in refs + ([state['response']] if state.get('response') else [])]
                after = (stamp(min(waiting)) - dt.timedelta(microseconds=1)).isoformat() if waiting else max(
                    state.get('seen', ''), seen, '' if state.get('seen') else state.get('last', ''))
                after = '' if again else after
                place, looked = _place(stream, st.st_size, after) if after else (0, 0)
                used += looked
                first = min((x for x in (state.get('first'), state.get('start')) if x), default='')
                state = {**{k: state[k] for k in ('recognized', 'interactive', 'program') if k in state}, 'shift': base,
                         **({'first': first} if first else {}), **({'after': after, 'seen': after} if after else {})}
                refs, pos, dropping = [], 0, False
                state['jump'] = place if cutoff <= 0 else max(place, st.st_size - FIRST_BYTES)
            elif not pos and cutoff <= 0:
                state.setdefault('jump', resume)
            elif not pos and 'jump' not in state:
                place, looked = _place(stream, st.st_size, dt.datetime.fromtimestamp(cutoff, dt.timezone.utc).isoformat())
                used += looked
                state['jump'] = max(resume, place, st.st_size - FIRST_BYTES)
            state['whole'] = cutoff <= 0
            shift = state.get('shift', 0)

            carried = refs + ([state['response']] if state.get('response') else [])
            reserve = MARK_BYTES + 2 + sum(_cost(ref) for ref in carried)
            reserve += sum(end - begin for begin, end in (state[k] for k in ('title_line', 'project_line') if k in state))
            stream.seek(pos)
            while not is_full(state) and (remaining := min(page - reserve - used, st.st_size - pos)) > 0:
                if remaining < LINE_BYTES + 1 and remaining < st.st_size - pos and not dropping:
                    break
                data = stream.readline(min(LINE_BYTES + 1, remaining))
                if not data:
                    break
                used += len(data)
                long = False
                if data[-1:] != b'\n' and not dropping and len(data) > LINE_BYTES and tool == 'claude' and (
                        OWNER_ROW.search(data, 0, 4096) and b'"tool_result"' not in data[:4096]):
                    # a message with pictures in it: its words count as those of any other
                    more = stream.readline(LONG_BYTES - len(data))
                    used += len(more)
                    if more[-1:] != b'\n' and pos + len(data) + len(more) == st.st_size:
                        break
                    data += more
                    if data[-1:] == b'\n':
                        long = True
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
                if dropping or len(data) > LINE_BYTES and not long:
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
                if 'first' in state and state.get('start'):
                    state['start'] = min(state['start'], state.pop('first'))  # its first rows may be gone from the file
                if why:
                    return skip(why), None, used, why
                if 'title' in state:
                    labels['title'] = state.pop('title')
                    state['title_line'] = [line_start, pos]
                if 'project' in state:
                    labels['project'] = state.pop('project')
                    state['project_line'] = [line_start, pos]
                if cleared_at and 'start' in state and state['start'] <= cleared_at:
                    return skip('erased'), None, used, 'erased'
                if state.get('start') and 'jump' in state:
                    place = state.pop('jump')
                    if place > pos:
                        shortened = shortened or place > resume
                        stream.seek(place - 1)
                        dropping = stream.read(1) != b'\n'
                        used += 1
                        pos = place
                        continue
                if pos + shift <= base or not state.get('start'):
                    continue
                body = turn[3] if turn else ''
                if len(body) > WIRE_TURN_MAX:
                    at = stamp(turn[1])
                    if turn[2] == 'owner' and max(cutoff, stamp(state['start']).timestamp()) <= at.timestamp() <= current:
                        state['owner_at'] = max(state.get('owner_at', turn[1]), turn[1])
                        state['pending_since'] = min(state.get('pending_since', turn[1]), turn[1])
                    turn = None
                    shortened = True
                elif turn:
                    bodies[pos] = body
                    turn = [*turn[:3], line_start]
                if tool == 'codex':
                    for item in _codex_turns(row, state, turn, body):
                        keep(item)
                elif turn:
                    keep(turn)
            final_size = os.fstat(stream.fileno()).st_size
            if final_size < st.st_size:
                return cursor, None, used, 'rewritten'

            at_end = pos == st.st_size and not dropping
            if pending := state.get('response'):
                if at_end and final_size == st.st_size and stamp(pending[1]).timestamp() <= current - QUIET:
                    keep(state.pop('response'))
                    pending = None
            owner_at = stamp(state.get('owner_at'))
            since = stamp(state.get('pending_since'))
            quiet = not owner_at or owner_at.timestamp() <= current - QUIET
            part = since and since.timestamp() <= current - PART
            stuck = at_end or st.st_size - pos <= LINE_BYTES  # nothing left but a row that is still being written
            complete = not pending and not dropping and ((at_end and quiet) or bool(part and stuck)
                                                         or is_full(state))
            if tool == 'claude' and state.get('start') and not state.get('interactive'):
                if at_end and st.st_mtime <= current - QUIET:
                    why = 'program' if state.get('program') else 'uncertain'
                    return skip(why), None, used, why
                complete = False
            turns = []
            if complete and state.get('start') and refs:
                # Reopen only the selected lines. The forward scan reserved room for carried lines;
                # current-page bodies are still in memory. Labels cost at most two bounded lines.
                for end, when, role, begin in sorted(refs):
                    if end not in bodies:
                        try:
                            row = reread(stream, begin, end)
                        except ValueError:
                            row = {}
                        why, turn = _row(tool, row, {'start': state['start']}, sid, end, leave_out, private_roots, job_ids)
                        if why:
                            return skip(why), None, used, why
                        if not turn or turn[1:3] != [when, role]:
                            shortened = True  # no longer the row that was read here
                            continue
                        bodies[end] = turn[3]
                    turns.append([end + shift, when, role, bodies[end]])
                if 'title' not in labels and (labels_at := state.get('title_line')):
                    begin, end = labels_at
                    labels['title'] = reread(stream, begin, end).get('customTitle', '')
                if 'project' not in labels and (labels_at := state.get('project_line')):
                    begin, end = labels_at
                    row = reread(stream, begin, end)
                    info = row.get('payload') if tool == 'codex' else row
                    labels['project'] = project_name(info['cwd']) if isinstance(info, dict) and isinstance(info.get('cwd'), str) else ''
            mark = _mark(stream, pos)
            used += min(pos, MARK_BYTES)
    except (ValueError, OverflowError, RecursionError, TypeError):
        return skip(FORMAT), None, used, FORMAT
    except OSError:
        return cursor, None, used, 'unreadable'
    if not state.get('start') and (at_end or 'jump' in state and state['jump'] > 0):
        if not pos:
            return cursor, None, used, None  # an empty or unfinished new file can still acquire provenance
        why = 'uncertain' if state.get('recognized') else FORMAT
        if why == 'uncertain' and at_end:
            return {**state, 'pos': pos, 'inode': st.st_ino}, None, used, why
        return skip(why), None, used, why
    if state.get('start') and stamp(state['start']).timestamp() > current:
        return cursor, None, used, 'active'
    # Leave room for the next page, an unresolved Codex response, and both labels. Clip only
    # when a selected line's envelope is large enough to crowd out the bounded reread itself.
    kept = select(refs)
    for ref in [ref for ref in kept if ref[0] - ref[3] > LINE_BYTES][2:]:
        kept.remove(ref)  # at most two rows with pictures are read a second time for a note
        shortened = True
    while kept and sum(_cost(ref) for ref in kept) > page - 4 * (LINE_BYTES + 1):
        kept.pop()
        shortened = True
    first = min((turn[3] for turn in kept + ([pending] if pending else [])), default=pos)
    next_cursor = {**state, 'pos': first, 'read_pos': pos, 'wire_pos': base, 'inode': st.st_ino, 'mark': mark, 'dropping': dropping,
                   'inflight': not complete, 'turn_lines': kept, 'shortened': shortened}
    if not state.get('start'):
        return next_cursor, None, used, None
    waiting = not complete and at_end
    if waiting and counts is not None and (pending or state.get('last')):
        counts['active'] += 1
    if not complete or pos + shift <= base:
        return next_cursor, None, used, None
    last = max(state.get('last', state['start']), dt.datetime.fromtimestamp(cutoff, dt.timezone.utc).isoformat())
    return next_cursor, {'version': VERSION, 'tool': tool, 'session_id': sid, 'position': pos + shift,
                         'base_position': base, 'start': state['start'], 'last': last,
                         'title': labels.get('title', ''), 'project': labels.get('project', ''), 'turns': turns,
                         'shortened': shortened, 'complete': complete}, used, None


def read_on(tool, path, st, sid, cursor, cutoff, budget, *args, rest=0, **kwargs):
    """read_file page after page, until a note is due, the file has nothing more, or the budget is used. Between pages
    it rests as long as the page took, or at most `rest` seconds."""
    used = 0
    while True:
        began = time.monotonic()
        nxt, record, read, error = read_file(tool, path, st, sid, cursor, cutoff, budget - used, *args, **kwargs)
        used += read
        if record or error or budget - used < FILE_BYTES or is_full(nxt) or not 0 <= nxt.get('read_pos', -1) < st.st_size or (
                nxt.get('read_pos'), nxt.get('jump')) == (cursor.get('read_pos'), cursor.get('jump')):
            return nxt, record, used, error
        cursor = nxt
        kwargs.update(resume=0, again=False)
        if rest:
            time.sleep(min(rest, time.monotonic() - began))


def settled(cursor, position):
    """The cursor once its note is stored: the place stays, what was waiting for the note goes."""
    kept = {k: v for k, v in cursor.items() if k not in ('pending_since', 'last', 'turn_lines', 'shortened', 'read_pos', 'held')}
    return {**kept, 'wire_pos': position, 'pos': cursor['read_pos']}


def is_full(cursor):
    count, size = cursor.get('held', (0, 0))
    return count >= FULL_TURNS or size >= FULL_BYTES


def fills(turns):
    """Whether these turns were cut off as one full note (is_full), with more of the conversation after them."""
    own = [t for t in turns if t[2] == 'owner']
    return is_full({'held': [len(own), sum(len(t[3].encode('utf-8', 'replace')) for t in own)]})
