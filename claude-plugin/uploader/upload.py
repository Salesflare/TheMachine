"""The Machine's coding chat uploader: the owner's own Claude Code and Codex chats on this computer, into their Machine.

Off until `sign-in` ran here and the owner turned on Upload coding chats for its connection (Settings, Apps). The
plugin's hook and the Codex hook only wake it. It reads each session file with the same reader and exclusions as
the Machine's own (coding_chat_reader.py: credentials removed, pasted text, program runs, sidechains and subagents
left out, and what the Machine says to leave out: the owner's folders, its own jobs, cleared and erased chats, a reader turned off there), waits until the
owner has been quiet, and sends one bounded v1 record per session at a time through its own upload-only sign-in
(OAuth, scope coding_upload: it can't read anything). A session's cursor moves only once the Machine acknowledged that
position. Nothing is read from Claude's or Codex's own sign-ins. docs/agents.md, Getting there from other computers.

    python3 upload.py sign-in [address]   sign in (opens the browser), once per computer
    python3 upload.py codex               add the Codex hook; trust it once with /hooks in Codex
    python3 upload.py status | sign-out
    python3 upload.py hook claude|codex   what the hooks run
    python3 upload.py run                 one round now
"""
import base64
import hashlib
import http.server
import json
import os
from pathlib import Path
import secrets
import shutil
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import coding_chat_reader as reader  # noqa: E402  the same reader as the Machine's (a copy: tests/test_coding_upload.py)

ADDRESS = 'https://mcp.themachine.computer/mcp'
HOME = Path(os.environ.get('THE_MACHINE_UPLOAD_HOME') or Path.home() / '.the-machine')
SIGNIN, STATE, LOCK, WAKE = (HOME / n for n in ('coding-upload.json', 'coding-upload-state.json', 'coding-upload.lock', 'coding-upload.wake'))
COPY = HOME / 'uploader'  # the copy the Codex hook runs, so a plugin update never leaves it pointing nowhere
FILES = ('upload.py', 'coding_chat_reader.py', 'journal_scrub.py')
EVERY, LINGER, LOCK_STALE = 300, 2400, 900  # a round every 5 minutes while a chat waits for quiet, for 40 minutes after a hook
FILES_MAX, BODY_MAX, HOOK_MAX = 64, 56_000, 65_536  # the Machine takes at most 64 KiB per MCP request
ACKED = ('stored', 'advanced', 'no_owner', 'replay')
LATER = {'active': 600, 'pending_review': 1800, 'session_limit': 3600, 'off': 6 * 3600, 'refused': 3600, 'retry': 0}
HOOK = 'upload.py" hook codex'


def save(path, value):
    HOME.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix('.tmp')
    with os.fdopen(os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), 'w', encoding='utf-8') as stream:
        json.dump(value, stream)
    os.replace(temp, path)


def load(path, default=None):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return default


LOOPBACK = ('127.0.0.1', '::1', 'localhost')


def checked(url):
    """The URL if it may be asked: https, or http on this computer only. Never file: or another scheme a Machine's
    metadata could name, and never a sign-in sent in the clear across the network."""
    parts = urllib.parse.urlsplit(str(url or ''))
    if not parts.hostname or not (parts.scheme == 'https' or (parts.scheme == 'http' and parts.hostname in LOOPBACK)):
        raise SystemExit('Not a Machine address: ' + str(url or '')[:200])
    return parts.geturl()


class Redirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        checked(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OPENER = urllib.request.build_opener(Redirects)


def fetch(url, data=None, headers=None, form=False):
    """(status, JSON or None, response headers). data: a dict sent as JSON, or as a form with form=True."""
    url = checked(url)
    body = None
    if data is not None:
        body = urllib.parse.urlencode(data).encode() if form else json.dumps(data, ensure_ascii=False).encode('utf-8')
    request = urllib.request.Request(url, body, {'Accept': 'application/json, text/event-stream', 'User-Agent': 'the-machine-uploader',
                                                 **({'Content-Type': 'application/x-www-form-urlencoded' if form else 'application/json'} if body else {}),
                                                 **(headers or {})})
    try:
        with OPENER.open(request, timeout=60) as answer:
            status, raw, got = answer.status, answer.read(1 << 20), answer.headers
    except urllib.error.HTTPError as error:
        status, raw, got = error.code, error.read(1 << 20), error.headers
    text = raw.decode('utf-8', 'replace')
    if 'text/event-stream' in (got.get('Content-Type') or ''):
        text = next((line[5:] for line in text.splitlines() if line.startswith('data:')), '')
    try:
        return status, json.loads(text) if text.strip() else None, got
    except ValueError:
        return status, None, got


# ------------------------------------------------------------------ the sign-in (OAuth 2.1, PKCE, a loopback return)


def discover(address):
    status, _, got = fetch(address, {'jsonrpc': '2.0', 'id': 1, 'method': 'ping'})
    meta = (got.get('WWW-Authenticate') or '').partition('resource_metadata="')[2].partition('"')[0]
    parts = urllib.parse.urlsplit(address)
    meta = meta or f'{parts.scheme}://{parts.netloc}/.well-known/oauth-protected-resource{parts.path}'
    _, resource, _ = fetch(meta)
    issuer = (resource or {}).get('authorization_servers', [''])[0]
    _, server, _ = fetch(issuer.rstrip('/') + '/.well-known/oauth-authorization-server')
    if status != 401 or not server or 'registration_endpoint' not in server:
        raise SystemExit("This address doesn't look like a Machine's: " + address)
    return (resource or {}).get('resource') or address, server


class Return(http.server.BaseHTTPRequestHandler):
    query = None

    def do_GET(self):  # noqa: N802
        Return.query = urllib.parse.parse_qs(urllib.parse.urlsplit(self.path).query)
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(b'<p>Signed in. You can close this tab.</p>')

    def log_message(self, *args):
        pass


def sign_in(address=ADDRESS):
    resource, server = discover(address)
    listener = http.server.HTTPServer(('127.0.0.1', 0), Return)
    back = f'http://127.0.0.1:{listener.server_port}/callback'
    name = ('Coding chat upload on ' + socket.gethostname().split('.')[0])[:60]
    status, client, _ = fetch(server['registration_endpoint'], {
        'client_name': name, 'redirect_uris': [back], 'token_endpoint_auth_method': 'none',
        'grant_types': ['authorization_code', 'refresh_token'], 'response_types': ['code']})
    if status >= 300 or not client or 'client_id' not in client:
        raise SystemExit('The Machine did not take the registration.')
    verifier, state = secrets.token_urlsafe(48), secrets.token_urlsafe(16)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b'=').decode()
    link = server['authorization_endpoint'] + '?' + urllib.parse.urlencode({
        'response_type': 'code', 'client_id': client['client_id'], 'redirect_uri': back, 'state': state, 'scope': 'coding_upload',
        'code_challenge': challenge, 'code_challenge_method': 'S256', 'resource': resource})
    print('Sign in to your Machine in the browser. If it does not open, open this link:\n' + link)
    webbrowser.open(link)
    listener.timeout = 600
    while Return.query is None:
        listener.handle_request()
    query = Return.query
    if query.get('state', [''])[0] != state or 'code' not in query:
        raise SystemExit('Not signed in: ' + query.get('error', ['the sign-in did not finish'])[0])
    status, tokens, _ = fetch(server['token_endpoint'], {'grant_type': 'authorization_code', 'code': query['code'][0],
                                                        'redirect_uri': back, 'client_id': client['client_id'],
                                                        'code_verifier': verifier, 'resource': resource}, form=True)
    if status != 200 or not tokens or 'access_token' not in tokens:
        raise SystemExit('Not signed in: the Machine did not hand out a sign-in.')
    keep(address, resource, server['token_endpoint'], client['client_id'], tokens)
    print(f'Signed in as "{name}". In The Machine: Settings, Apps, Change on it, turn on Upload coding chats.')


def keep(address, resource, token_endpoint, client_id, tokens):
    save(SIGNIN, {'address': address, 'resource': resource, 'token_endpoint': token_endpoint, 'client_id': client_id,
                  'access_token': tokens['access_token'], 'refresh_token': tokens.get('refresh_token'),
                  'expires_at': time.time() + int(tokens.get('expires_in') or 3600) - 60})


def refresh(signin):
    status, tokens, _ = fetch(signin['token_endpoint'], {'grant_type': 'refresh_token', 'refresh_token': signin['refresh_token'],
                                                        'client_id': signin['client_id'], 'resource': signin['resource']}, form=True)
    if status == 200 and tokens and 'access_token' in tokens:
        tokens.setdefault('refresh_token', signin['refresh_token'])
        keep(signin['address'], signin['resource'], signin['token_endpoint'], signin['client_id'], tokens)
        return load(SIGNIN)
    if status in (400, 401):  # ended in The Machine: sign in again
        save(SIGNIN, {**signin, 'signed_out': True})
    return None


def send(signin, record):
    """The Machine's answer to one record (None: only its policy): {'outcome', 'position', 'policy'}, {'outcome':
    'refused'|'format'} or None (unreachable or signed out). signin is the one sign-in of this run: a refresh updates
    it in place, so the rest of the run never uses a refresh token the Machine already replaced."""
    for attempt in (0, 1):
        if signin.get('expires_at', 0) <= time.time():
            fresh = refresh(signin)
            if not fresh:
                return None
            signin.update(fresh)
        message = {'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call',
                   'params': {'name': 'upload_coding_chat', 'arguments': {'record': record} if record else {}}}
        try:
            status, reply, _ = fetch(signin['address'], message, {'Authorization': 'Bearer ' + signin['access_token']})
        except OSError:
            return None
        if status == 401 and not attempt:
            signin['expires_at'] = 0
            continue
        result = (reply or {}).get('result') if status == 200 else None
        if not isinstance(result, dict):
            return {'outcome': 'refused'} if reply and reply.get('error') else None
        if result.get('isError'):
            said = ' '.join(c.get('text', '') for c in result.get('content') or () if isinstance(c, dict))
            return {'outcome': 'format' if 'coding_chat_record' in said else 'refused'}
        return result.get('structuredContent')
    return None


# ------------------------------------------------------------------ reading and sending


def claude_dirs(state):
    home = Path.home()
    found = [home / '.claude', *([Path(os.environ['CLAUDE_CONFIG_DIR'])] if os.environ.get('CLAUDE_CONFIG_DIR') else [])]
    try:
        found += sorted(p for p in home.iterdir() if p.name.startswith('.claude') and p.is_dir() and not p.is_symlink()
                        and (p / 'projects').is_dir())
    except OSError:
        pass
    found += [Path(p) for p in state.get('claude_dirs', [])]
    return list({os.path.realpath(p): p for p in found}.values())


def fit(record):
    """A record within one request: its labels scrubbed as the Machine does (coding_chats.label), each turn at most what
    a note keeps of it, then the newest turns that fit."""
    record = {**record, **{k: ' '.join(reader.scrub(record[k]).split())[:160] for k in ('title', 'project')}}
    turns = sorted([*t[:3], t[3][:reader.TURN_MAX]] for t in record['turns'])
    shortened = record['shortened'] or any(len(t[3]) > reader.TURN_MAX for t in record['turns'])
    while turns and len(json.dumps({**record, 'turns': turns}, ensure_ascii=False).encode()) > BODY_MAX:
        turns.pop(0)
        shortened = True
    return {**record, 'turns': turns, 'shortened': shortened}


def session_key(sid):
    """As the Machine names a session it erased (coding_chats.session_key), without the session id itself."""
    return hashlib.sha256(sid.lower().encode()).hexdigest()


def round_(signin, state, now=None):
    """One pass over this computer's recent sessions. Returns whether a chat still waits for the owner's quiet."""
    now = now or time.time()
    if state.get('paused_until', 0) > now:  # Upload coding chats was off: ask again in an hour, not at every turn
        return False
    cutoff = now - reader.WINDOW
    files, waiting = state.setdefault('files', {}), False
    codex_home = Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex').expanduser()
    seen, policy = 0, None
    for tool in reader.TOOLS:
        for _, path, st, sid in reader.discover(tool, claude_dirs(state), codex_home, cutoff):
            key = reader.file_key(path)
            entry = files.get(key, {})
            cursor = entry.get('cursor', {})
            if reader.skipped(cursor) or entry.get('retry_at', 0) > now:
                waiting = waiting or entry.get('retry_at', 0) > now
                continue
            if st.st_size == cursor.get('read_pos', cursor.get('pos')) and st.st_ino == cursor.get('inode') and not cursor.get('inflight'):
                continue
            seen += 1
            if seen > FILES_MAX:
                return True
            if policy is None:  # what the Machine leaves out, before anything is read: never sent without it
                answer = send(signin, None)
                policy = (answer or {}).get('policy')
                if not isinstance(policy, dict):
                    if answer:
                        save(STATE, {**state, 'paused_until': now + LATER['refused']})
                    return bool(not answer)
            # a reader the owner turned off on the Machine, or a session they erased there: never read, never sent
            if (policy.get('on') or {}).get(tool) is not True or session_key(sid) in set((policy.get('erased') or {}).get(tool) or ()):
                continue
            cleared = (policy.get('cleared_at') or {}).get(tool) or ''
            if cleared and cursor.get('start') and cursor['start'] <= cleared:  # cleared there while it waited: not reopened
                files[key] = {'cursor': reader.skip('erased'), 'at': now}
                continue
            nxt, record, _, error = reader.read_file(
                tool, path, st, sid, cursor, cutoff, reader.PASS_BYTES, policy.get('leave_out') or (), (),
                set((policy.get('jobs') or {}).get(tool) or ()), current=now, resume=entry.get('resume', 0) if not cursor else 0,
                cleared_at=(policy.get('cleared_at') or {}).get(tool) or '')
            if record is None:
                waiting = waiting or bool(nxt.get('inflight'))
                files[key] = {**{k: v for k, v in entry.items() if k not in ('retry_at', 'why')}, 'cursor': nxt, 'at': now}
                continue
            answer = send(signin, fit(record))
            if answer is None:
                return True  # unreachable or signed out: every cursor stays where the Machine has it
            outcome, position = answer.get('outcome'), answer.get('position')
            if outcome in ACKED and isinstance(position, int) and position >= record['position']:
                kept = {k: v for k, v in nxt.items() if k not in ('pending_since', 'last', 'turn_lines', 'shortened', 'read_pos')}
                files[key] = {'cursor': {**kept, 'wire_pos': record['position'], 'pos': record['position']}, 'at': now}
            elif outcome == 'out_of_order' and isinstance(position, int):
                files[key] = {'resume': position, 'at': now}  # read again from where the Machine is
            elif outcome in ('erased', 'format'):
                files[key] = {'cursor': reader.skip(outcome), 'at': now}
            else:
                later = LATER.get(outcome, 3600) if outcome != 'daily_limit' else 86400 - now % 86400
                files[key] = {**entry, 'retry_at': now + later, 'why': outcome, 'at': now}  # the next hook after it at the latest
                waiting = True
            save(STATE, state)
    state['files'] = {k: v for k, v in files.items() if v.get('at', now) >= cutoff}
    state.pop('paused_until', None)
    save(STATE, state)
    return waiting


def run():
    signin = load(SIGNIN)
    if not signin or signin.get('signed_out'):
        return
    try:
        if time.time() - LOCK.stat().st_mtime < LOCK_STALE:
            return  # another round is on, and it sees this hook's wake
    except OSError:
        pass
    LOCK.write_text(str(os.getpid()), encoding='utf-8')
    try:
        while True:
            LOCK.touch()
            signin = load(SIGNIN) or {}
            if not signin or signin.get('signed_out'):
                break
            waiting = round_(signin, load(STATE, {}))
            woke = WAKE.stat().st_mtime if WAKE.exists() else 0
            if not waiting or time.time() - woke > LINGER:
                break
            time.sleep(EVERY)
    finally:
        LOCK.unlink(missing_ok=True)


def hook(tool):
    """A hook's wake: note where Claude keeps this chat's config, refresh the Codex copy, start a round in the
    background and return at once."""
    if not SIGNIN.exists():
        return
    try:
        given = json.loads(sys.stdin.read(HOOK_MAX) or '{}')
    except ValueError:
        given = {}
    path = given.get('transcript_path') if isinstance(given, dict) else None
    state = load(STATE, {})
    if tool == 'claude' and isinstance(path, str) and len(path) < 4096:
        folder = Path(path).parent.parent
        if folder.name == 'projects' and str(folder.parent) not in state.get('claude_dirs', []):
            state['claude_dirs'] = (state.get('claude_dirs', []) + [str(folder.parent)])[-16:]
            save(STATE, state)
    if COPY.is_dir() and HERE != COPY.resolve():
        for name in FILES:
            if (HERE / name).read_bytes() != ((COPY / name).read_bytes() if (COPY / name).exists() else b''):
                shutil.copyfile(HERE / name, COPY / name)
    WAKE.touch()
    flags = {'start_new_session': True} if os.name != 'nt' else {'creationflags': 0x00000008 | 0x00000200}  # detached, own group
    subprocess.Popen([sys.executable, str(HERE / 'upload.py'), 'run'], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, **flags)


def codex():
    """Copy the uploader to ~/.the-machine/uploader and add its Stop hook to Codex's hooks.json, once."""
    COPY.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        shutil.copyfile(HERE / name, COPY / name)
    where = Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex').expanduser() / 'hooks.json'
    hooks = load(where, {}) or {}
    stops = hooks.setdefault('hooks', {}).setdefault('Stop', [])
    if not any(HOOK in h.get('command', '') for s in stops for h in s.get('hooks', ())):
        stops.append({'hooks': [{'type': 'command', 'command': f'"{sys.executable}" "{COPY / "upload.py"}" hook codex',
                                 'async': True, 'timeout': 30}]})
        where.parent.mkdir(parents=True, exist_ok=True)
        where.write_text(json.dumps(hooks, indent=2) + '\n', encoding='utf-8')
    print('Codex hook added. In Codex, run /hooks once and trust it.')


def status():
    signin, state = load(SIGNIN), load(STATE, {})
    if not signin:
        return print('Not signed in. Run: upload.py sign-in')
    files = state.get('files', {}).values()
    waiting = sorted((f['retry_at'], f.get('why', '')) for f in files if f.get('retry_at'))
    print(('Signed out by The Machine: sign in again.' if signin.get('signed_out') else 'Signed in to ' + signin['address'])
          + f'. Chats sent or followed: {sum(1 for f in files if "cursor" in f)}. Waiting to send: {len(waiting)}.'
          + (' Upload coding chats was off: on again, it goes on within the hour.' if state.get('paused_until', 0) > time.time() else ''))
    if waiting:  # they go with the first Claude Code or Codex turn after this time
        print(f"Next try after {time.strftime('%Y-%m-%d %H:%M', time.localtime(waiting[0][0]))}"
              f" ({', '.join(sorted({why for _, why in waiting if why}))}), with your next turn in Claude Code or Codex.")


def main(args):
    command = args[0] if args else 'status'
    if command == 'sign-in':
        sign_in(args[1] if len(args) > 1 else ADDRESS)
    elif command == 'sign-out':
        SIGNIN.unlink(missing_ok=True)
        print('Signed out here. Remove its connection in The Machine, Settings, Apps.')
    elif command == 'hook' and len(args) > 1 and args[1] in reader.TOOLS:
        hook(args[1])
    elif command == 'run':
        run()
    elif command == 'codex':
        codex()
    else:
        status()


if __name__ == '__main__':
    main(sys.argv[1:])
