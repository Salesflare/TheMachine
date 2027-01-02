"""Serving the dashboard (refactor PR 19): its hosts and origin, the CSRF token and cache scope in the page, the page
itself, which answers are compressed and how (brotli, zstd or gzip), ETags, and the status it reports. Moved out of
assistant.py as is."""
import gzip
import hashlib
import hmac
import json
import logging
import re
import subprocess
import time

import dashboard_parts
from machine import locale_prefs
from machine.config import PROXY_KEY_NAME, ROOT, proxy_key_path
from machine.web import comments
from machine import todo_states
import portable

LOG = logging.getLogger('personal-assistant')


_DASHBOARD_VERSION = {}


def dashboard_version():
    """A short hash of the dashboard page being served (dashboard.html with its parts, dashboard_parts): an open page
    that runs another one reloads itself."""
    try:
        mtime = tuple(path.stat().st_mtime_ns for path in dashboard_parts.files(ROOT))
    except OSError:
        return ''
    if _DASHBOARD_VERSION.get('mtime') != mtime:
        try:
            page = dashboard_parts.assemble(ROOT).encode('utf-8')
        except Exception as error:  # noqa: BLE001 - an update put its files here and this process is still the release before it
            LOG.warning('dashboard version kept error=%s', type(error).__name__)
            return _DASHBOARD_VERSION.get('version', '')
        _DASHBOARD_VERSION.update(mtime=mtime, version=hashlib.sha256(page).hexdigest()[:12])
    return _DASHBOARD_VERSION['version']


def dashboard_hosts(config):
    """The dashboard's own origin (`dashboard_host`, used for new links) plus older addresses that
    keep working for existing Telegram links. Port 8443 since 2026-10-13: the OpenClaw web app
    installed on the phone claims every path on :443, so the assistant needs its own origin."""
    return [config['dashboard_host'], *config.get('dashboard_aliases', [])]


_WHOIS = {}


def tailnet_login(ip):
    """Tailscale login of the tailnet peer at `ip`, for requests Caddy forwards (a custom
    domain such as assistant.example.com): Tailscale Serve can't serve a custom domain, so Caddy holds :443 and passes the
    client address in X-Tailnet-Client instead of Tailscale's own identity headers. Cached a minute."""
    hit = _WHOIS.get(ip)
    if hit and hit[0] > time.monotonic():
        return hit[1]
    try:
        out = subprocess.run([portable.tailscale() or 'tailscale', 'whois', '--json', ip], capture_output=True, text=True, timeout=5)
        login = json.loads(out.stdout).get('UserProfile', {}).get('LoginName', '') if out.returncode == 0 else ''
    except (OSError, subprocess.TimeoutExpired, ValueError):
        login = ''
    _WHOIS[ip] = (time.monotonic() + 60, login)
    return login


_PROXY_KEY = {}
# When a request last came in through your own Caddy before it sent a key (handler.py caddy_peer): Needs you says so
older_caddy = {'at': 0.0}


def proxy_key(config):
    """The key your own Caddy proves itself with in X-Tailnet-Proxy: data/tailnet-proxy-key, a key of this Machine's
    own that no export or import carries (machine/export/moving.py). '' while there is none. Read at most every 10 seconds."""
    hit = _PROXY_KEY.get('key')
    if hit and hit[0] > time.monotonic():
        return hit[1]
    try:
        key = proxy_key_path(config).read_text().strip()
    except (KeyError, OSError, TypeError, UnicodeDecodeError):
        key = ''
    _PROXY_KEY['key'] = (time.monotonic() + 10, key)
    return key


def answer(url):
    """The HTTP status this address answers with (a refusal too), or None when nothing answers."""
    import urllib.error
    import urllib.request
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method='HEAD'), timeout=5) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except (OSError, ValueError):
        return None


def serve_holds(config, found, host):
    """Whether Tailscale Serve (found: its status) answers this dashboard host at its path (dashboard_base) with this
    service: the longest of its mounts the path falls under, as Serve matches them, proxies to this port."""
    web = ((found or {}).get('Web') or {}).get(host if ':' in host else host + ':443') or {}
    path, port = dashboard_base(config, host), str(config.get('port', 8787))
    mounts = [m for m in (web.get('Handlers') or {}) if path.startswith(m.rstrip('/') + '/') or path == m]
    target = str(((web.get('Handlers') or {}).get(max(mounts, key=len)) or {}).get('Proxy', '')).rstrip('/') if mounts else ''
    return target.endswith(':' + port) and ('127.0.0.1' in target or 'localhost' in target)


def own_proxy_checks(config, found, data):
    """The doctor's lines for your own proxy (Caddy) on each dashboard host and alias Serve doesn't answer
    (serve_holds): whether anything answers there (any status: a HEAD the app doesn't handle counts too), and, apart
    from that, whether this Machine has the key your own Caddy proves itself with."""
    from machine.dashboard_link import dashboard_link
    if not config.get('dashboard_host'):
        return  # nothing to probe: the doctor says it's empty on its own line
    keyless = not proxy_key(config)
    for host in [h for h in dashboard_hosts(config) if h and not serve_holds(config, found, h)]:
        url = dashboard_link({**config, 'dashboard_host': host, 'dashboard_path': dashboard_base(config, host)})
        yield ('✓', f'{host} answers', '') if answer(url) is not None else \
            ('!', f'{host} doesn\'t answer (your own proxy, not Serve)', 'check Caddy: deploy/Caddyfile')
        if keyless:
            yield ('!', f'{host}: no key for your own Caddy yet. It works; the key makes sure only your Caddy can vouch for you',
                   f'set it up in the order in docs/operations.md, then the key in {data / PROXY_KEY_NAME}')


def dashboard_csrf(token, owner):
    """The dashboard's CSRF token: the same for every page of this owner on this Machine."""
    return hmac.new(token.encode(), owner.encode(), hashlib.sha256).hexdigest()


def tasks_key(token, owner):
    """The Tasks browser extension's key (machine/web/handler.py task_companion), as the dashboard's CSRF token: the
    same for every browser of this owner on this Machine, given only to an extension over the owner's sign-in."""
    return 'tmtk1_' + hmac.new(token.encode(), b'tasks-extension\0' + owner.encode(), hashlib.sha256).hexdigest()


def ai_chats_key(token, owner):
    """The AI chats browser extension's key (machine/web/handler.py ai_chats_post), made as tasks_key is."""
    return 'tmac1_' + hmac.new(token.encode(), b'ai-chats-extension\0' + owner.encode(), hashlib.sha256).hexdigest()


def dashboard_cache_scope(token, owner):
    """Whose last data the dashboard may keep on a device (encrypted, see docs/architecture.md): another owner or a new
    Machine token is another scope, and the device drops what it kept for the old one. It says nothing about either."""
    return hmac.new(token.encode(), b'dashboard-cache\0' + owner.encode(), hashlib.sha256).hexdigest()[:32]


def dashboard_page(token, owner, base):
    """dashboard.html as served (with its parts, dashboard_parts): the release, the base path and the device cache's
    scope filled in. Never the CSRF token: the page asks api/session for it (as a page opened from the app's on-device
    copy always did), so the page holds no secret and can go compressed (compressible below)."""
    return _filled(dashboard_parts.assemble(ROOT), token, owner, base)


def _filled(source, token, owner, base):
    return (source.replace('__CSRF__', '').replace('__UI_VERSION__', dashboard_version()).replace('__BASE__', base)
            .replace('__CACHE_SCOPE__', dashboard_cache_scope(token, owner)))


SCRIPT_NAME = re.compile(r'/(app|lazy-[a-z]+)-[0-9a-f]{16}\.js')  # the main script, a LAZY group's file
SCRIPT_CACHE = 'private, max-age=31536000, immutable'  # its name changes with every change to it
MAP_TILE = re.compile(r'/api/map/(\d{1,2})/(\d{1,7})/(\d{1,7})')  # a piece of the map under an answer (machine/app/answer_places.py)
MAP_LIBRARY = ROOT / 'dashboard' / 'map'
BRAND_CACHE = 'private, max-age=86400'  # brand images and typefaces: same names across releases, so a day, then a 304


def dashboard_script(page):
    """(page, name, script): the dashboard page with its main script (the last one, 1.6 MB) as a file of its own, named
    by its contents. A browser keeps that file and its compiled code between starts, where a script in the page is
    parsed and compiled again on every start. The script holds nothing per owner or request (those are in the page's
    first lines), so the file is the same for every page of a release. (page, None, None) when there is none."""
    start, end = page.rfind('<script>\n'), page.rfind('</script></html>')
    if start < 0 or end < start or page[end:].strip() != '</script></html>':
        return page, None, None
    script = page[start + len('<script>\n'):end]
    name = 'app-' + hashlib.sha256(script.encode()).hexdigest()[:16] + '.js'
    return page[:start] + f'<script src="{name}"></script></html>' + page[end + len('</script></html>'):], name, script


def dashboard_files(token, owner, base):
    """dashboard_bytes as text: (page, {name: script})."""
    page, files = dashboard_bytes(token, owner, base)
    return page.decode(), {name: script.decode() for name, script in files.items()}


def dashboard_bytes(token, owner, base):
    """(page, {name: script}), each in UTF-8: the dashboard as a browser gets it. The page (dashboard_page) without the parts that load
    when first needed (dashboard_parts.LAZY): each group of them is a file of its own, lazy-<group>-<hash>.js, named by
    its contents and named in the page's self.LAZY_FILES, just before its main script, which is a file of its own too
    (dashboard_script). Like the main script, a group's file holds nothing per owner or request. None of them carries
    its comments (comments.py), and every line keeps its number, so an error report's line is the assembled source's.
    Made once per release (the source files' mtimes, as dashboard_version) and page: every script a page asks for came
    here, and assembling and hashing it all again took 40-90 ms each, with a fresh page's parts asked for together.
    Kept as bytes, never as text: one emoji in a text makes each of its characters take 4 bytes."""
    try:
        mtime = tuple(path.stat().st_mtime_ns for path in dashboard_parts.files(ROOT))
    except OSError:
        mtime = None
    key = (token, owner, base)
    if mtime is not None and _DASHBOARD_FILES.get('mtime') == mtime and key in _DASHBOARD_FILES['made']:
        return _DASHBOARD_FILES['made'][key]
    if mtime is not None and _DASHBOARD_FILES.get('mtime') == mtime:
        split = _DASHBOARD_FILES['split']
    else:
        source, lazy = dashboard_parts.assemble_split(ROOT, clean=comments.clean)
        split = source.encode(), {group: script.encode() for group, script in lazy.items()}
    made = _dashboard_files(split, token, owner, base)
    if mtime is not None:
        if _DASHBOARD_FILES.get('mtime') != mtime or len(_DASHBOARD_FILES['made']) >= 8:
            _DASHBOARD_FILES.update(mtime=mtime, split=split, made={})
        _DASHBOARD_FILES['made'][key] = made
    return made


_DASHBOARD_FILES = {}


def _dashboard_files(split, token, owner, base):
    source, lazy = split
    files = {f'lazy-{group}-' + hashlib.sha256(script).hexdigest()[:16] + '.js': script
             for group, script in lazy.items() if script}
    page, name, script = dashboard_script(_filled(source.decode(), token, owner, base))
    if not name:
        return page.encode(), files
    files[name] = script.encode()
    lazy_names = {name.rsplit('-', 1)[0][len('lazy-'):]: name for name in files if name.startswith('lazy-')}
    named = json.dumps(lazy_names)
    early = ''.join(f'<link rel="preload" as="script" href="{lazy_names[group]}" data-lazy="{group}">'
                    for group in dashboard_parts.LAZY_EARLY if group in lazy_names)
    tag = f'<script src="{name}"></script></html>'
    page = page.replace(tag, f'<script>self.LAZY_FILES={named}</script>' + tag)
    # The main script and the early groups are asked for from the page's head, at once: at the page's end they were only
    # asked for once the parser got there (on a phone at 4x CPU and 4G, ~500 ms after the page was in, the fonts and
    # images ahead of them), and the first to-dos waited on them. The main script still runs where its tag is.
    head = f'<link rel="preload" as="script" href="{name}" fetchpriority="high">' + early
    return page.replace('<title>', head + '<title>', 1).encode(), files


def served_file(files, name):
    """(name, script): the file a page asks for by name among dashboard_bytes. A name from another release gets this
    release's file of the same kind (the main script, or the same group's), under its own name, so it isn't kept under
    the old one: the page then sees the new release and loads it. (None, None) when there is none."""
    if name in files:
        return name, files[name]
    kind = name.rsplit('-', 1)[0]
    return next(((other, script) for other, script in files.items() if other.rsplit('-', 1)[0] == kind), (None, None))


# Compressed answers for the dashboard (the page is about 1 MB and api/status close to that; on a phone over 4G that
# was most of the start). Only the answers in COMPRESSIBLE, and only because none of them holds a secret: compressing a
# secret next to text an outsider can influence (an email's words in a card) would let them guess the secret from the
# compressed size (BREACH). The CSRF token is only in api/session, which is never compressed, nor is anything else not
# listed here (file downloads, the browser view, streams). Brotli when the module is there, else zstd (Python 3.14),
# else gzip; the client's Accept-Encoding decides, q=0 refuses one.
COMPRESSIBLE = frozenset({'/', '/map.js', '/sw.js', '/manifest.webmanifest', *(f'/i18n/{code}.json' for code in locale_prefs.LANGUAGES), '/api/status', '/api/learned', '/api/events', '/api/calendar', '/api/meeting-notes', '/api/graph',
                          '/api/graph/list', '/api/graph/timeline', '/api/cards/done', '/api/promise', '/api/deliveries', '/api/inbox'})


COMPRESS_MIN = 1024  # smaller answers fit a packet or two anyway
try:
    import brotli as _brotli
except ImportError:
    _brotli = None
try:
    from compression import zstd as _zstd
except ImportError:
    _zstd = None


def content_codings(accept):
    """The codings this server can send, best first, that the client's Accept-Encoding takes (q > 0)."""
    taken, star = {}, None
    for part in str(accept or '').split(','):
        name, _, params = part.strip().partition(';')
        name, q = name.strip().lower(), 1.0
        for param in params.split(';'):
            key, _, value = param.strip().partition('=')
            if key.strip().lower() == 'q':
                try:
                    q = float(value)
                except ValueError:
                    q = 0.0
        if name == '*':
            star = q
        elif name:
            taken[name] = q
    own = (['br'] if _brotli else []) + (['zstd'] if _zstd else []) + ['gzip']
    return [c for c in own if taken.get(c, star or 0) > 0]


def compress_body(data, coding, best=False):
    """`data` in `coding`; `best` for answers kept and sent many times (the page), else fast enough for every request."""
    if coding == 'br':
        return _brotli.compress(data, quality=9 if best else 5)
    if coding == 'zstd':
        return _zstd.compress(data, 12 if best else 3)
    return gzip.compress(data, 9 if best else 6, mtime=0)


def etag_base(tag):
    """An ETag without the coding it was sent in ("abc-gzip" is "abc"): the page is the same, only its transfer differs."""
    tag = tag.strip()
    tag = tag[2:] if tag.startswith('W/') else tag
    return re.sub(r'-(br|zstd|gzip)"$', '"', tag)


def etag_matches(if_none_match, etag):
    return any(etag_base(t) == etag for t in str(if_none_match or '').split(',') if t.strip())


REVIEWS_SHOWN = 20  # of the status' 100 (mostly their summaries: 88 KB on a busy Machine)


def facts_mark(facts):
    """Another one whenever anything Learning shows of what was learned is."""
    return hashlib.sha256(json.dumps(facts, sort_keys=True, default=str).encode()).hexdigest()[:16]


def dashboard_status(status):
    """api/status as the dashboard needs it: without what it never reads. A finished review's signal list (only its
    count shows, and checked_count has it), its session names, a card's dedupe key and saved pre-close state, a
    delivery's message bookkeeping (its row shows status, to-do, time and error), a card's next_action when next_actions
    has it (the page reads next_actions first), settled promises (To-dos and the Calendar show the open ones), and of a
    connector's sync state (a Slack one is tens of KB of cursors)
    all but what Connections reads, and the newest reviews only. A promise's bookkeeping (its row shows who, what, when
    and where it stands), a run's technical details unless it is blocked (only then shown), and the learnings shared
    with The Machine team (Settings, Activity reads them from api/activity). What was learned is only counted. The status action
    itself (CLI, plugin) keeps everything; copies, never its rows."""
    def without(rows, keys, when=lambda row: True):
        return [{k: v for k, v in row.items() if k not in keys} if isinstance(row, dict) and when(row) else row for row in rows or []]
    status, drop = dict(status), {'analyses': {'owner_session', 'owner_run'}, 'suggestions': {'dedupe_key', 'closed_state'},
                                  'deliveries': {'previous_message_ids', 'notification_message_id', 'last_notified_at',
                                                 'edit_retry_at', 'edit_failures', 'message_id', 'send_kind', 'reminder', 'pushed_at', 'shown_drafts'},
                                  'promises': {'note', 'account_id', 'area', 'event_id','created_at', 'updated_at', 'card_status'}}
    if isinstance(status.get('promises'), list):  # the settled ones are only counted, but for one whose to-do is still open
        shown = [p for p in status['promises'] if p.get('state', 'open') in ('open', 'card') or p.get('card_status') and p['card_status'] not in todo_states.CLOSED]
        status.update(promises_settled=len(status['promises']) - len(shown), promises=shown)
    for name, keys in drop.items():
        if isinstance(status.get(name), list):
            status[name] = without(status[name], keys)
    if isinstance(status.get('analyses'), list):  # the newest REVIEWS_SHOWN: Connections' review history shows 3, then 10 more
        status['analyses'] = without(status['analyses'][:REVIEWS_SHOWN], {'items'}, lambda r: r.get('status') == 'complete' and r.get('checked_count') is not None)
    if isinstance(status.get('suggestions'), list):
        status['suggestions'] = without(status['suggestions'], {'next_action'}, lambda r: 'next_actions' in r)
        status['suggestions'] = without(status['suggestions'], {'preparation_details'}, lambda r: r.get('preparation_status') != 'blocked')
    if isinstance(status.get('facts'), list):  # only Learning reads them: it asks for them (api/learned) when this mark is another
        facts = status.pop('facts')
        status.update(facts_count=len(facts), facts_mark=facts_mark(facts))
    if isinstance(status.get('team_learnings'), dict):
        status['team_learnings'] = {k: v for k, v in status['team_learnings'].items() if k not in ('shared', 'last_shared')}
    if isinstance(status.get('connectors'), list):
        status['connectors'] = [{**c, 'state': sync_state_shown(c['state'])} if isinstance(c, dict) and c.get('state') else c for c in status['connectors']]
    return status


SYNC_STATE_SHOWN = ('mode', 'resync_reason', 'watermark', 'transport', 'reconciliation_error')  # connections-cards.js syncPlain, phone


def sync_state_shown(state):
    """A connector's sync state (checkpoints.state, JSON text) with only the keys the Connections page reads."""
    try:
        state = json.loads(state) if isinstance(state, str) else state
    except ValueError:
        return '{}'
    return json.dumps({k: state[k] for k in SYNC_STATE_SHOWN if k in state} if isinstance(state, dict) else {}, separators=(',', ':'))


def dashboard_base(config, host):
    """The dashboard's own host serves it at `dashboard_path` (for example / on a custom
    domain); ts.net aliases keep it under `dashboard_alias_path` (/assistant/); this computer's own address
    (local_sign_in.py) has it at /."""
    if host.startswith('127.0.0.1:') and host != config.get('dashboard_host'):
        return '/'
    return config.get('dashboard_path', '/') if host == config.get('dashboard_host') else config.get('dashboard_alias_path') or '/assistant/'


def alias_prefix(config, host):
    """The alias path a request on a configured ts.net alias still carries when the proxy in front is mounted at / (it
    passes the path on, where one mounted at the alias path takes it off), e.g. '/assistant'; '' for any other host:
    the dashboard's own host and unknown ones keep exactly the paths they always had."""
    aliases = config.get('dashboard_aliases') if isinstance(config.get('dashboard_aliases'), list) else []
    if not host or host == config.get('dashboard_host') or host.lower() not in {str(a).lower() for a in aliases}:
        return ''
    return dashboard_base(config, host).rstrip('/')
