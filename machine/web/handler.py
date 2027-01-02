"""The dashboard's HTTP handler (refactor PR 20): make_handler(app) returns the Handler class App.serve runs, the same
class that was nested in App.serve, with `app` the same closure. Every route, the owner and CSRF checks, the CSP and
the uploads are here. Moved out of assistant.py as is (one indent level less)."""
import contextlib
import email.utils
import hashlib
import hmac
import html
import http.server
import json
import mimetypes
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import time
import urllib.request

from machine import ai_access
import browser_viewer
from machine.sending import calendar_guests, calendar_writes
from machine import chat_files
from machine.sources import chat_groups, slack_emoji
from machine.people import crm
from machine.search import embed_pace
from machine.search import embeddings, word_ranking
from machine.sources import enrichment
from machine.fleet import core as fleet
from machine.graph import core as graph
from machine.graph import boards as graph_boards
import i18n
from machine import locale_prefs
from machine.setup import login_import
from machine import busy_threads, feature_flags, own_addresses, speed_days
from machine.runs import run_stamp
from machine.actions import DASHBOARD_ACTIONS, OWNER_ACTIONS, UPLOAD_ACTIONS
from machine.browser import browser_link, PANE_QUERY
from machine import answer_size, browser_control, browser_exit, browser_person
from machine.config import BRAND_ASSETS, LOG, ROOT
from machine.delivery import desk
from machine.delivery.push import app_notice, push_key, shown
from machine.faults import fault_frames, fault_message, fault_where, source_url
from machine import omarchy
from machine.sources.calendar import company_domains, invite_people, team_people
from machine.sources.connectors import writable_calendars
from machine.sources import ai_chats, browser_history, gmail, phone_app
from machine.store import message_delivery
from machine.store import card_explanations, conversation, decision_rows, message_view, row_sides
from machine.store.review import own_message
from machine.store.views import DONE_FIRST
from machine.text import ATTACHMENT_INLINE, code_text, encoded, shown_body
from machine.timing import _REQUEST_TIMING, SLOW_REQUEST_SECONDS, aside, close_kept, core_wait, phase, sizes, slow_page, view_is, waited
from machine.web import comments
from machine.web import graph_page
from machine.web import status_delta
from machine.web import local_caller, local_sign_in, newest, passkey
from machine.web import serving
from machine.web.serving import (
    compress_body,
    COMPRESS_MIN,
    COMPRESSIBLE,
    content_codings,
    alias_prefix,
    dashboard_base,
    dashboard_cache_scope,
    dashboard_csrf,
    ai_chats_key,
    tasks_key,
    dashboard_hosts,
    dashboard_bytes,
    dashboard_status, facts_mark,
    dashboard_version,
    MAP_LIBRARY,
    MAP_TILE,
    etag_matches,
    BRAND_CACHE,
    SCRIPT_CACHE,
    SCRIPT_NAME,
    served_file,
    tailnet_login,
)
from machine.meetings import meeting_notes
import next_actions
from machine import notify
from machine.people import places
from machine.todos import priority
from machine.shared_graph import core as shared_graph
from machine.shared_graph import logos as shared_graph_logos
from machine.todos import task_sync
from machine.sources.reading import SourceError
from timeutil import clock, now
from machine.voice import voice_input
from machine.sources import whatsapp_images
from machine.sources import whatsapp_voice
from machine.owner_error import OwnerError


UPLOAD_REQUEST_BYTES = 9 * 1024 * 1024
PHONE_UPLOAD = '/api/phone/notifications'  # The Machine app's notification batches (machine/sources/phone_app.py)
BROWSER_UPLOAD = '/api/browser/history'  # the browser extension's visits (machine/sources/browser_history.py)
BROWSER_PAIR = '/api/browser/pair'  # its pairing code for its token, over the owner's sign-in only
BROWSER_CONTROL = '/api/browser/control'  # The Machine for Chrome lending its Chrome to the browser tool (machine/browser_control.py)
AI_CHATS_EXTENSION = '/api/ai-chats/extension'  # the AI chats browser extension (extension/ai-chats/)
TASKS_EXTENSION = '/api/tasks/extension'  # the Tasks browser extension on a task app's page (extension/tasks/)
TASK_ID = re.compile(r'[A-Za-z0-9_+=/.-]{1,512}')  # a task id as Todoist, Microsoft To Do and Google Tasks spell them
# A browser no person sits at (headless Chrome, PhantomJS, Playwright's own headless shell): its page never counts as
# the owner using the dashboard (notify_active), so it can't wake the night's reviews (machine/night_pause.py)
AUTOMATED_AGENT = re.compile(r'Headless|PhantomJS|Playwright', re.I)

# The page's policy (every answer through output()). blob: is the page's own images and files made in the browser:
# the milestone's share image shows as one (img-src), and the phone app reads it to save it (connect-src). Without it
# the dialog showed a broken image on every Machine. tests/test_milestone_dashboard.mjs serves the page with it.
PAGE_CSP = ("default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; "
            "img-src 'self' https: data: blob:; font-src 'self' https: data:; connect-src 'self' blob:; frame-ancestors 'none'")


# What the dashboard says when an action fails on something other than a ValueError (which says what to do itself)
# What an open page posts by itself: no decision of the owner's, so the next status needn't wait for a build begun after it
# (StatusApp.status_written). Its error and speed reports aren't in the status at all (views.STATUS_QUIET).
PAGES_OWN = ('notify_active', 'todo_ready', 'draft_on_open', 'draft_touched', 'client_error', 'load_speed', 'talk_alive', 'show_there')
# What only looks something up, with the answer on the page itself: the to-do list is no other after it than before
LOOKS_UP = ('ai_connections', 'browser_logins', 'bug_offer_open', 'bug_preview', 'bug_queued', 'chat_file_remove', 'chat_upload', 'compose_from',
            'fleet_contact_options', 'fleet_contact_preview', 'gbrain_status', 'graph_import_ai_status', 'help_article', 'help_ask',
            'linkedin_sequence_get', 'linkedin_sequence_people', 'linkedin_sequences_view', 'linkedin_welcome_view', 'main_chat_view', 'meeting_notes',
            'memory_import_prompt', 'message_info', 'message_mentions', 'message_person', 'message_reply', 'message_reply_status', 'notify_preview', 'picture_read',
            'search_ask', 'search_ask_examples', 'skill_example', 'skill_get', 'talk_status', 'teammate_line', 'voice_prepare', 'voice_status', 'voice_transcribe')
# What shows in the to-dos and nowhere else in the status, without a suggestion_id of its own: the next status makes the
# ones it changed or added again, and doesn't wait for the whole list (StatusApp.status_after_press)
TODOS_ONLY = ('card_new', 'inbox_change', 'message_react', 'message_reply_send')
ACTION_FAILED = 'That didn’t go through. Reload the page and try again.'


class UnreadableRequest(ValueError):
    """An api/action body that arrived whole but isn't a JSON object: a sender's bug. A 400 with ACTION_FAILED, and from
    the dashboard it still reaches the error reports (unmarked_error) under this name, so the sender gets fixed."""

    def __init__(self):
        super().__init__(ACTION_FAILED)


def unmarked_error(store, action, error):
    """A ValueError that isn't an OwnerError (machine/owner_error.py) reached the dashboard: a bug, a request the page
    shouldn't have sent, or an owner message still raised as a plain ValueError. Report only for now: the owner still
    sees its text, and this logs it and counts it for the error reports (machine/error_feed.py), so a missed owner message shows
    up before only OwnerError text reaches the owner."""
    try:
        LOG.warning('action error is no OwnerError action=%s error=%s where=%s message=%s', action, type(error).__name__,
                    fault_where(error), fault_message(error))
        frames = fault_frames(error.__traceback__)
        if frames and hasattr(store, 'record_error'):
            store.record_error('service', type(error).__name__, str(error), frames[-1]['file'], frames[-1]['function'],
                               frames[-1]['line'])
    except Exception:
        pass  # reporting an error must never cause one


# Email, whatever brought it in: api/events?kind=email (New to-do's Message chip searches every kind: new_cards.ATTACH_KINDS)
EMAIL_KINDS = frozenset({'gmail.message', 'ms_graph.message', 'outlook.message', 'salesflare.email', 'fleet.email'})


def browser_embed(config, host=''):
    """The viewer on the dashboard's own address, for the dashboard to show it in its main area on a computer, or
    None: with `browser_vnc` the dashboard's own /browser; on a hosted Machine (its browser_url is the control plane's
    handoff) the Machine's /browser/, which its proxy serves from the viewer files once they have the short page. There
    the browser takes the pane's own size (resize=remote, as on a phone), so it fills the pane without black bars."""
    if config.get('browser_vnc') and config.get('dashboard_host'):
        return browser_viewer.view_link(dashboard_base(config, host), config.get('browser_novnc') or browser_viewer.WEB)
    url = urllib.parse.urlsplit(str(config.get('browser_url') or ''))
    web = Path(config.get('browser_novnc') or browser_viewer.WEB).expanduser()
    if url.scheme == 'https' and url.path == '/open' and url.query == 'to=browser' and (web / 'index.html').is_file():
        return '/browser/?' + PANE_QUERY
    return None


MAIL_HEAD = re.compile(r'(?:(?:From|To|Cc|Date|Subject): [^\n]*\n)+\s*')


SLACK_LINK = re.compile(r'<(https?://[^|>]+)(?:\|([^>]+))?>')


def event_glance(event, accounts, chars=240):
    """An event as a row in the Graph shows it: who wrote it and the start of its text, in one line."""
    m = event.get('metadata') or {}
    account = next((a for a in accounts if a.get('id') == event.get('account_id')), {})
    kind = event.get('kind')
    mine = own_message({'kind': kind, 'metadata': m}, [account['user_id']] if account.get('user_id') else (),
                       own_addresses.mail_primaries(accounts) if kind in gmail.MAIL_KINDS else ())
    if kind not in gmail.MAIL_KINDS:
        mine = mine or bool(m.get('from_me')) or 'SENT' in (m.get('labels') or ())
    sender = str(m.get('sender_display') or m.get('from') or '')
    who = 'You' if mine else (email.utils.parseaddr(sender)[0] or sender if '@' in sender else sender)
    text = shown_body(event.get('body'))[0]
    if event.get('kind') == 'calendar.event':
        text = ' · '.join(v for v in (str(m.get('location') or ''), text) if v)
    text = SLACK_LINK.sub(lambda g: g.group(2) or g.group(1), MAIL_HEAD.sub('', text, count=1) if text.startswith('From: ') else text)
    text = ' '.join(text.split())
    out = {'from': who[:80] or None, 'from_me': mine, 'preview': text[:chars] + ('…' if len(text) > chars else '')}
    reply = ''
    if event.get('kind') == 'slack.message':  # a direct message, or the channel it was said in
        out['dm'] = m.get('conversation_type') == 'dm'
        if not out['dm'] and m.get('channel_name'):
            reply = conversation.slack_reply_to(m)  # a thread is a conversation of its own: its replies are one row, never in with the channel's
            out['place'] = i18n.t('In thread in #{}', str(m['channel_name'])[:80]) if reply else '#' + str(m['channel_name'])[:80]
    # The conversation a chat message is part of, so the Graph shows a run of them as one row. Mail and meetings: none.
    thread = {'whatsapp.message': m.get('chat_id'), 'telegram.message': m.get('chat_id'), 'signal.message': m.get('chat_id'), 'imessage.message': m.get('chat_id'), 'teams.message': m.get('chat_id'), 'slack.message': m.get('channel_id'), 'linkedin.message': m.get('conversation_id'),
              'x.dm': m.get('conversation_id'), 'intercom.conversation': m.get('conversation_id')}.get(event.get('kind'))
    if thread:
        out['thread'] = f"{event.get('account_id')}:{event.get('kind')}:{thread}{':' + reply if reply else ''}"
    return out


def approval_document(proposal):
    # A reviewer-only page, not an approval endpoint or a general file reader.
    title, detail = html.escape(proposal['title']), html.escape(proposal['detail'])
    return f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · The Machine</title><style>
body{{background:#202329;color:#eee9d6;font:17px system-ui;margin:0;padding:20px;line-height:1.5}}
main{{max-width:900px;margin:auto}}h1{{font-size:24px}}pre{{background:#292c33;padding:16px;border-radius:12px;white-space:pre-wrap;overflow-wrap:anywhere;font-size:14px}}
</style></head><body><main><h1>{title}</h1><p>Review the complete change below. Return to Telegram to allow it once or deny it. Nothing runs from this page.</p>
<pre>{detail}</pre></main></body></html>'''


def record_word(node):
    """'person', 'org' or 'project': a Graph record's kind by its id, for the slow-request line."""
    return {'org': 'org', 'project': 'project'}.get(node.partition(':')[0], 'person')


def extension_size(request, most):
    """The size of a browser extension's request over the owner's sign-in (its own Origin; never a web page's), or None
    once it was refused."""
    origin = request.headers.get('Origin') or ''
    if not request.owner() or not origin.startswith(('chrome-extension://', 'moz-extension://')):
        request.output(403, {'error': 'Unauthorized'})
        return None
    try:
        size = int(request.headers.get('Content-Length', '0'))
    except ValueError:
        size = -1
    if 0 < size <= most:
        return size
    request.close_connection = True
    request.output(400, {'error': 'invalid'})
    return None


def make_handler(app):
    """The Handler class for the dashboard server of this App (the closure App.serve had)."""
    searches = newest.Newest()  # Search as you type: the newest only (newest.py)

    class Handler(local_sign_in.LocalPages, passkey.PasskeyPages, http.server.BaseHTTPRequestHandler):
        passkey_app = app
        local = app.local_sign_in = local_sign_in.LocalSignIn(app.config)  # this computer's own address

        def setup(self):
            super().setup()
            # looked up as the connection starts, while its other end is there (local_caller.py)
            self.caller = local_caller.uid_of(self.client_address[:2], self.connection.getsockname()[:2]) if local_caller.looks_up(app.config) else None

        def log_message(self, *_):
            pass  # Access URLs/searches can contain private information.

        def send_response(self, *args, **kwargs):
            self.answered = True
            super().send_response(*args, **kwargs)

        def parse_request(self):
            # the request line is in: the clock starts here, not while a kept-alive connection waits for the next one
            self.started, self.action_name = time.monotonic(), ''
            close_kept(getattr(_REQUEST_TIMING, 'value', None))  # a request before it on this thread that wasn't logged
            _REQUEST_TIMING.value = {'db_wait': 0.0, 'db_held': 0.0, 'db_connections': 0, 'cpu': time.thread_time(),
                                     'app_cpu': time.process_time(), 'core_wait': core_wait(), 'disk': busy_threads.disk_read()}
            busy_threads.look()
            ok = super().parse_request()
            if ok:
                # A ts.net alias's page names dashboard_alias_path as its base, which a proxy mounted there takes off; one
                # mounted at / (tailscale serve --set-path /) passes it on: taken off here once (alias_prefix), so the
                # page's links and the address the phone app saved answer either way, never a 404.
                prefix = alias_prefix(app.config, self.headers.get('Host', ''))
                if prefix and (self.path == prefix or self.path.startswith(prefix + '/') or self.path.startswith(prefix + '?')):
                    rest = self.path[len(prefix):]
                    self.path = rest if rest.startswith('/') else '/' + rest
            _REQUEST_TIMING.value['read'] = ok and self.command == 'GET'  # a read: what it reads twice can be kept (Fleet.meta)
            return ok

        def handle_one_request(self):
            """An unexpected error answers a plain 500 with its reason instead of dropping the connection: a proxy in
            front (Caddy) reads a dropped answer as the service restarting and says so. The traceback goes to the log."""
            self.answered, self.started = False, None
            try:
                self.answer_one_request()
            finally:
                self.log_slow()

        def log_slow(self):
            """A request over SLOW_REQUEST_SECONDS: its path (no query), the action, the total, the CPU its own thread used
            and the database time. A total far over its CPU and database time waited on something else: another thread
            holding the interpreter (a Graph build, the Fleet's rounds), a lock or the network. On a busy Machine the chat's
            and reviews' graph lookups took some 10 s here, while the same lookups on a copy of its database took under
            0.4 s (2026-11-10): this line says which of the two it was. core_wait: it could run and no processor was free;
            app_cpu: what the whole service used meanwhile, so the rest beside a high one is waiting for Python's one lock.
            read: from the disk, for this request. busy and the waits after it: machine/busy_threads.py."""
            timing, _REQUEST_TIMING.value = getattr(_REQUEST_TIMING, 'value', None), None
            close_kept(timing)  # the connections it kept between its store.connect calls
            if self.started is None or timing is None:
                return
            total = time.monotonic() - self.started - timing.get('waited', 0)  # a wait on purpose is not slowness
            embed_pace.answered(urllib.parse.urlsplit(getattr(self, 'path', '') or '').path, total)
            if total < SLOW_REQUEST_SECONDS:
                if line := slow_page(timing, total):
                    LOG.info(line)
                return
            path = urllib.parse.urlsplit(getattr(self, 'path', '') or '').path[:80]
            speed_days.note('slow_list' if path.rstrip('/').endswith('/api/status') else 'slow_other', total)
            phases = ''.join(f' {name}={seconds:.1f}s' for name, seconds in timing.get('phases', {}).items())
            if timing.get('view'):  # which of the pages on one path it was (Graph: mine, team, a person): a fixed word, never whose
                phases = f' view={timing["view"]}' + phases
            phases += sizes(timing)
            read = busy_threads.disk_read()
            phases += f' read={(read - timing["disk"]) / 1e6:.0f}MB' if read is not None and timing.get('disk') is not None else ''
            phases += busy_threads.line(self.started)
            LOG.warning('slow request method=%s path=%s action=%s total=%.1fs cpu=%.1fs app_cpu=%.1fs core_wait=%.1fs db_wait=%.1fs db_held=%.1fs%s db_connections=%d',
                        self.command, path, self.action_name or '-', total, time.thread_time() - timing['cpu'],
                        time.process_time() - timing['app_cpu'], core_wait() - timing['core_wait'], timing['db_wait'], timing['db_held'],
                        phases, timing['db_connections'])

        def answer_one_request(self):
            try:
                super().handle_one_request()
            except Exception as error:
                if isinstance(error, (BrokenPipeError, ConnectionResetError)):
                    raise
                LOG.exception('request failed path=%s', urllib.parse.urlsplit(getattr(self, 'path', '') or '').path)
                self.close_connection = True
                if not self.answered and getattr(self, 'path', None):
                    try:
                        self.output(500, {'error': 'Something went wrong on your Machine. Try again.'})
                        self.wfile.flush()
                    except Exception:  # the connection itself is gone: nothing more to say
                        pass

        def coding(self, data, content_type, status=200):
            """The coding for this answer (compressed answers, COMPRESSIBLE): None when it goes as it is."""
            if (status != 200 or self.command != 'GET' or urllib.parse.urlsplit(self.path).path not in COMPRESSIBLE or
                    len(data) < COMPRESS_MIN or not (content_type.startswith('text/') or content_type.endswith('json') or
                                                     content_type.endswith('javascript'))):
                return None
            return next(iter(content_codings(self.headers.get('Accept-Encoding'))), None)

        def output(self, status, value, content_type='application/json', packed=None, referrer='no-referrer', cache='no-store'):
            """`packed`: the answer already compressed, as (coding, bytes), for the page (kept per release). `referrer`:
            the consent page's is same-origin, since under no-referrer Chrome sends its form's POST with `Origin: null`."""
            data = value if isinstance(value, bytes) else encoded(value).encode() if content_type == 'application/json' else value.encode()
            coding = packed[0] if packed else self.coding(data, content_type, status)
            if coding:
                data = packed[1] if packed else compress_body(data, coding)
            self.send_response(status)
            self.send_header('Content-Type', content_type if content_type.startswith('image/') or content_type=='application/pdf' else content_type + '; charset=utf-8')
            self.send_header('Cache-Control', cache)
            if coding or urllib.parse.urlsplit(self.path).path in COMPRESSIBLE or SCRIPT_NAME.fullmatch(urllib.parse.urlsplit(self.path).path):
                self.send_header('Vary', 'Accept-Encoding')
            if coding:
                self.send_header('Content-Encoding', coding)
            self.send_header('Content-Length', str(len(data)))
            if getattr(self, 'etag', None):
                # One ETag per coding (a strong ETag names the bytes sent); If-None-Match matches any of them
                self.send_header('ETag', self.etag[:-1] + '-' + coding + '"' if coding else self.etag)
                self.etag = None
            if getattr(self, 'cookie', None):
                self.send_header('Set-Cookie', self.cookie)
                self.cookie = None
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Referrer-Policy', referrer)
            self.send_header('Content-Security-Policy', PAGE_CSP)
            self.end_headers()
            try:
                self.wfile.write(data)
            except (BrokenPipeError, ConnectionResetError):
                self.close_connection = True  # client went away; nothing to log

        timeout = app.config.get('http_timeout', 15)  # a stalled client cannot hold a thread forever

        def internal(self):
            return hmac.compare_digest(self.headers.get('Authorization', '').encode(), ('Bearer ' + app.token).encode())

        def caddy_peer(self):
            """The tailnet address your own Caddy passes in X-Tailnet-Client, or None for a request it did not pass.
            Tailscale Serve passes custom headers on, so the header alone proves nothing. With data/tailnet-proxy-key
            (serving.proxy_key) it counts only with that key in X-Tailnet-Proxy. A Caddy set up before the key still
            works, but only as Caddy sends it: no login (Caddy strips it) and the same address last in
            X-Forwarded-For, where Serve puts the caller's real address, and not on an address Serve answers itself.
            On TLS early-data (0-RTT) Caddy leaves the peer empty and still sets X-Forwarded-For itself (it drops
            untrusted values), so that counts then."""
            peer = self.headers.get('X-Tailnet-Client')
            if peer is None:
                return None
            forwarded = self.headers.get('X-Forwarded-For', '').split(',')[-1].strip()
            if key := serving.proxy_key(app.config):
                if not hmac.compare_digest(self.headers.get('X-Tailnet-Proxy', '').encode(), key.encode()):
                    return None
            elif 'Tailscale-User-Login' in self.headers or (peer and peer != forwarded) or local_caller.serve_answers(app.config, self.headers.get('Host', '')):
                return None
            else:
                serving.older_caddy['at'] = time.time()
            return peer or forwarded

        def owner(self):
            # Tailscale Serve (:8443) and a hosted Machine's gate send the login; your own Caddy (:443) sends the peer
            # address instead (caddy_peer). This computer's own address has neither: a session cookie (local_sign_in.py)
            if self.here():
                return self.local.signed_in(self.headers, self.caller)
            with phase('owner_check'):
                peer = self.caddy_peer()
                login = tailnet_login(peer) if peer else self.headers.get('Tailscale-User-Login', '')
                if login and not peer and not local_caller.may_send_login(app.config, self.headers.get('Host', ''), self.caller):
                    login = ''
            # An empty tailscale_owner names nobody: a request without a login (Funnel, a tagged node, a failed whois,
            # another program on this computer) must not match it. Every real login was already refused then.
            owner = app.config.get('tailscale_owner') or ''
            ok = (self.client_address[0] == '127.0.0.1' and bool(owner) and login == owner and
                  self.headers.get('Host', '') in dashboard_hosts(app.config))
            if not ok and not self.internal():
                print(f"dashboard refused: host={self.headers.get('Host', '')!r} peer={peer or ''!r} login={login!r} path={self.path.split('?')[0]!r}"
                      + (' (X-Tailnet-Client not from your own Caddy: ignored)' if 'X-Tailnet-Client' in self.headers and peer is None else ''),
                      file=sys.stderr, flush=True)
            return ok

        def ai(self, method):
            """/mcp, /oauth/token, /oauth/register, /oauth/revoke and the OAuth metadata (machine/app/ai_access.py): a connected AI's own
            token or key, never the owner's sign-in or the service's token. Nothing about the request is logged."""
            try:
                length = int(self.headers.get('Content-Length') or 0) if method == 'POST' else 0
            except ValueError:
                length = -1
            if not 0 <= length <= ai_access.BODY_MAX:
                self.close_connection = True
                self.output(413, {'error': 'Too big'})
                return
            try:
                body = self.rfile.read(length) if length else b''
            except OSError:
                self.close_connection = True
                return
            status, headers, data = app.ai_http(method, urllib.parse.urlsplit(self.path).path, self.headers, body, self.headers.get('Host', ''))
            self.send_response(status)
            for name, value in headers.items():
                self.send_header(name, value)
            self.send_header('Content-Length', str(len(data)))
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.end_headers()
            try:
                self.wfile.write(data)
            except (BrokenPipeError, ConnectionResetError):
                self.close_connection = True

        def do_DELETE(self):
            if urllib.parse.urlsplit(self.path).path == '/mcp':
                self.ai('DELETE')
            else:
                self.output(405, {'error': 'Not allowed'})

        # do_GET's routes: an exact path -> the method that answers it, called as method(path). Patterns (the
        # browser's viewer, the scripts, the i18n catalogs) stay branches of do_GET.
        GET_ROUTES = {
            '/': 'get_page',
            ai_access.AUTHORIZE: 'get_ai_authorize',
            '/manifest.webmanifest': 'get_manifest_webmanifest',
            '/map.js': 'get_map_library',
            '/sw.js': 'get_sw_js',
            '/api/push-key': 'get_api_push_key',
            '/api/omarchy-theme': 'get_api_omarchy_theme',
            **dict.fromkeys(BRAND_ASSETS, 'get_brand_asset'),
            '/api/session': 'get_api_session',
            '/api/exit': 'get_api_exit',
            '/api/notice': 'get_api_notice',
            '/api/status': 'get_api_status',
            '/api/merge-diff': 'get_api_merge_diff',
            '/approval': 'get_approval',
            '/tool-sign-in': 'get_tool_sign_in',
            '/api/events': 'get_api_events',
            '/api/inbox': 'get_api_inbox',
            '/api/account': 'get_api_account',
            '/api/settings': 'get_api_settings',
            '/api/activity': 'get_api_activity',
            '/api/calendar': 'get_api_calendar',
            '/api/routines': 'get_api_routines',
            '/api/meeting': 'get_api_meeting',
            '/api/meeting-notes': 'get_api_meeting_notes',
            '/api/places': 'get_api_places',
            '/api/invitees': 'get_api_invitees',
            '/api/fleet': 'get_api_fleet',
            '/api/promise': 'get_api_promise',
            '/api/deliveries': 'get_api_deliveries',
            '/api/graph/follow-ups': 'get_api_graph_follow_ups',
            '/api/learned': 'get_api_learned',
            '/api/graph/list': 'get_api_graph_list',
            '/api/cards/done': 'get_api_graph_list',
            '/api/graph/timeline': 'get_api_graph_timeline',
            '/api/graph': 'get_api_graph',
            '/api/knowledge-export': 'get_api_knowledge_export',
            '/api/agent-jobs': 'get_api_agent_jobs',
            '/api/agent-diff': 'get_api_agent_diff',
            '/api/agent-file': 'get_api_agent_diff',
            '/api/person-photo': 'get_api_person_photo',
            '/api/reviews/live': 'get_api_reviews_live',
            '/api/progress': 'get_api_progress',
            '/api/browser-now': 'get_api_browser_now',
            '/api/peek': 'get_api_peek',
            '/api/originals': 'get_api_originals',
            '/api/email': 'get_api_email',
            '/api/attachment': 'get_api_attachment',
            '/api/draft-attachment': 'get_api_attachment',
            '/api/team-file': 'get_api_attachment',
            '/api/export-download': 'get_api_export_download',
            '/api/chat-file': 'get_api_chat_file',
            '/api/whatsapp-photo': 'get_api_whatsapp_photo',
            '/api/slack-emoji': 'get_api_slack_emoji',
            '/api/result': 'get_api_result',
            '/result-file': 'get_api_result',
        }

        def do_GET(self):
            path = urllib.parse.urlsplit(self.path)
            if path.path == '/health':
                # for assistant doctor: whether this service can look its callers up (local_caller.py)
                self.output(200, {'ok': True, **({'callers': self.caller is not None} if self.internal() else {})})
                return
            if path.path in ai_access.PUBLIC_GET:
                self.ai('GET')
                return
            if path.path == BROWSER_CONTROL:  # the owner's, or on a hosted Machine its token alone, as the uploads
                self.browser_control()
                return
            if self.local_get(path.path):
                return
            if not self.owner():
                if path.path == ai_access.AUTHORIZE:  # a person in a browser, mid sign-in: a page, never JSON
                    self.output(403, ai_access.refused_page('signin', lang=locale_prefs.language()), 'text/html')
                    return
                self.output(403, {'error': 'Use the owner-authenticated Tailscale dashboard'})
                return
            if (path.path == '/browser' or path.path.startswith('/browser/')) and app.config.get('browser_vnc'):
                self.browser_view(path.path[len('/browser/'):], short=path.path in ('/browser', '/browser/'))
            elif path.path in self.GET_ROUTES:  # one route, one method (GET_ROUTES)
                getattr(self, self.GET_ROUTES[path.path])(path)
            elif SCRIPT_NAME.fullmatch(path.path):
                self.get_script(path)
            elif tile := MAP_TILE.fullmatch(path.path):
                self.get_map_tile(*map(int, tile.groups()))
            elif re.fullmatch(r'/i18n/[a-z]{2}(?:-[A-Z]{2})?\.json', path.path) and path.path[6:-5] in locale_prefs.LANGUAGES:
                self.get_i18n(path)
            else:
                self.output(404, {'error': 'Not found'})

        def get_page(self, path):
            # its main script and the parts that load when first needed are files of their own (/app-<hash>.js and
            # /lazy-<group>-<hash>.js, below)
            page = dashboard_bytes(app.token, app.config['tailscale_owner'], dashboard_base(app.config, self.headers.get('Host', '')))[0]
            # The installed app's service worker keeps a copy of this page and asks again with its ETag: an
            # unchanged page is a short 304 instead of the whole page over a phone's connection.
            etag = '"' + hashlib.sha256(page).hexdigest()[:24] + '"'
            coding = self.coding(page, 'text/html')
            if etag_matches(self.headers.get('If-None-Match'), etag):
                self.send_response(304)
                self.send_header('ETag', etag[:-1] + '-' + coding + '"' if coding else etag)
                self.send_header('Vary', 'Accept-Encoding')
                self.send_header('Cache-Control', 'no-store')
                self.end_headers()
                return
            self.etag = etag
            self.output(200, page, 'text/html', packed=coding and app.packed_page(etag, coding, page))

        def get_ai_authorize(self, path):
            # a connected AI's sign-in: the owner's own consent page (machine/app/ai_access.py)
            status, page = app.ai_consent_page(path.query, dashboard_csrf(app.token, app.config['tailscale_owner']),
                                              self.headers.get(ai_access.GATE_HEADER, ''))
            if status == 303 and not ai_access.location_ok(page):
                self.output(400, ai_access.bad_redirect_page(), 'text/html')
            elif status == 303:
                self.send_response(303)
                self.send_header('Location', page)
                self.send_header('Cache-Control', 'no-store')
                self.send_header('Content-Length', '0')
                self.end_headers()
            else:
                self.output(status, page, 'text/html', referrer='same-origin')

        def get_map_library(self, path):
            """What draws the map under an answer (dashboard/map), one file, asked for when the first one shows."""
            data = b'\n'.join((MAP_LIBRARY / name).read_bytes() for name in ('leaflet.js', 'protomaps-leaflet.js'))
            etag = '"' + hashlib.sha256(data).hexdigest()[:16] + '"'
            if etag_matches(self.headers.get('If-None-Match'), etag):
                self.send_response(304)
                self.send_header('ETag', etag)
                self.send_header('Cache-Control', BRAND_CACHE)
                self.end_headers()
                return
            self.etag = etag
            self.output(200, data, 'text/javascript', cache=BRAND_CACHE)

        def get_map_tile(self, z, x, y):
            """A piece of the map, from files of our own, never from another company (machine/people/map_store.py)."""
            try:
                data = app.map_piece(z, x, y)
            except OSError as error:
                LOG.warning('answer map: no piece error=%s', error)
                self.output(503, {'error': 'Not available'})
                return
            if data is None:
                self.output(404, {'error': 'Not available'})
            elif data:
                self.output(200, data, 'application/octet-stream', packed=('gzip', data), cache='private, max-age=2592000')
            else:
                self.output(200, b'', 'application/octet-stream', cache='private, max-age=2592000')

        def get_script(self, path):
            # The page's main script, or a group of parts that loads when first needed (dashboard_bytes): kept by
            # the browser for a year under its name, which changes with it. A name from another release (a page kept
            # by an older service worker) gets this release's file of that kind, not kept: the page then sees the
            # new release and loads it.
            name, script = served_file(dashboard_bytes(app.token, app.config['tailscale_owner'], '/')[1], path.path[1:])
            if not name:
                self.output(404, {'error': 'Not found'})
                return
            # Bundle sizes change as code moves between parts. Negotiate and cache compression for all of them.
            coding = next(iter(content_codings(self.headers.get('Accept-Encoding'))), None)
            self.output(200, script, 'text/javascript', packed=coding and app.packed_page('"' + name + '"', coding, script),
                        cache=SCRIPT_CACHE if path.path == '/' + name else 'no-store')

        def get_manifest_webmanifest(self, path):
            self.output(200, (ROOT / 'manifest.webmanifest').read_text(), 'application/manifest+json')

        def get_sw_js(self, path):
            self.output(200, comments.cleaned('sw.js', (ROOT / 'sw.js').read_text(encoding='utf-8')), 'text/javascript')

        def get_i18n(self, path):
            self.output(200, (ROOT / 'i18n' / path.path[6:]).read_bytes(), 'application/json')  # the catalogs (i18n.py)

        def get_api_push_key(self, path):
            self.output(200, {'key': push_key(app.config)})

        def get_api_omarchy_theme(self, path):
            # this computer's Omarchy colors, or {} without Omarchy (machine/omarchy.py)
            # The browser's own address as the proxy in front saw it (as owner() reads it); no proxy header: direct.
            peer = self.caddy_peer()
            if not peer:
                peer = self.headers.get('X-Forwarded-For', '').split(',')[-1].strip() or (None if peer == '' or self.headers.get('Tailscale-User-Login') else '')
            here = omarchy.same_host(peer)
            etag = omarchy.tag(here=here)
            if etag and etag_matches(self.headers.get('If-None-Match'), etag):  # asked every 2 s: a stat until the theme changes
                self.send_response(304)
                self.send_header('ETag', etag)
                self.send_header('Cache-Control', 'no-store')
                self.end_headers()
                return
            current = omarchy.theme()
            self.etag = etag if current else None
            self.output(200, {**current, 'here': here} if current else {})

        def get_brand_asset(self, path):
            # Kept by the browser for a day, then asked again with its ETag (a 304 while it's the same): the robot's
            # blink swaps its image every few seconds and every page start asked for the typefaces (0.2 MB) again.
            asset = BRAND_ASSETS[path.path]
            data = asset.read_bytes()
            etag = '"' + hashlib.sha256(data).hexdigest()[:16] + '"'
            if etag_matches(self.headers.get('If-None-Match'), etag):
                self.send_response(304)
                self.send_header('ETag', etag)
                self.send_header('Cache-Control', BRAND_CACHE)
                self.end_headers()
                return
            self.etag = etag
            self.output(200, data, {'.webp': 'image/webp', '.woff2': 'font/woff2', '.mp3': 'audio/mpeg',
                                    '.svg': 'image/svg+xml'}.get(asset.suffix, 'image/png'), cache=BRAND_CACHE)

        def get_api_exit(self, path):
            """The owner's desktop app as the browser's way out (machine/browser_exit.py): an upgrade to tm-exit/1 from
            the Machine's own origin, only while `browser_exit` is on. A web page can't ask for this upgrade."""
            if not app.config.get('browser_exit'):
                self.output(404, {'error': 'Not found'})
                return
            if self.headers.get('Origin') != self.origin():
                self.output(403, {'error': 'This opens from the desktop app.'})
                return
            if (self.headers.get('Upgrade', '').lower() != browser_exit.PROTOCOL
                    or 'upgrade' not in self.headers.get('Connection', '').lower()):
                self.output(426, {'error': 'This opens from the desktop app.'})
                return
            self.close_connection = True
            begun = time.monotonic()
            seen = self.headers.get('X-Forwarded-For', '').split(',')[0]  # the computer's address, as the front saw it
            try:
                browser_exit.carry(self.rfile, self.connection, seen)
            except OSError:
                pass
            finally:
                waited(time.monotonic() - begun)  # as long as the app stays: not a slow request

        def get_api_session(self, path):
            # Asked once by a page: the CSRF token (a page started from the app's on-device copy has none, that
            # copy never keeps it) and whose data the device may keep (dashboard_cache_scope)
            self.local_renew()
            aside(lambda: app.store.note_activity('visit'), 'visit', once=False)  # counted off the request (timing.aside)
            self.output(200, {'csrf': dashboard_csrf(app.token, app.config['tailscale_owner']),
                              'cache_scope': dashboard_cache_scope(app.token, app.config['tailscale_owner']),
                              'compact': 1})  # this dashboard shows one to-do on its own (?compact=1#card=<id>)

        def get_api_notice(self, path):
            # The mobile app, woken by a push without text: what its notification says and which buttons it
            # gets (app_notice), over the owner's own sign-in, so no to-do text passes through the push
            query = urllib.parse.parse_qs(path.query)
            tag, kind = (query.get('tag') or [''])[0], (query.get('kind') or [''])[0]
            key = (query.get('shown') or [''])[0]  # a browser's service worker: it showed this one (push.shown)
            if key or kind:  # the app gives the kind of the wakeup it shows; without one it only asks what it says
                shown(app.store, tag, key, self.headers.get('User-Agent'))
            if key:
                return self.output(200, {})
            version = 2 if (query.get('v') or [''])[0] == '2' else 1  # an app with the quick buttons (QUICK)
            self.output(200, app_notice(app.store, app.config, tag, kind if kind in (*notify.KINDS, 'hand') else None, version,
                                        shared_labels='CFNetwork' in (self.headers.get('User-Agent') or '')))  # the iPhone app's own requests

        def get_api_status(self, path):
            args = urllib.parse.parse_qs(path.query)
            since = (args.get('since') or [''])[0]
            # a page's first read (dashboard.html statusEarly), which may take the status kept a moment ago (StatusApp.status_recent)
            recent = self.headers.get('X-Status-Kept') == '1'
            # the desktop robot (desk=): what waits for it to say, next to the status, never part of its changes
            first = lambda name: (args.get(name) or [''])[0]
            said = app.desk_look(first('desk'), args.get('up') == ['1'], first('got').split(','), first('on'), first('none'), first('hand'), args.get('there') == ['1']) if args.get('look') == ['1'] and 'desk' in args else {}
            said = {**said, **(app.show_there_on() if 'desk' in args else {})}
            full = app.action('status', {'full': True, 'done': DONE_FIRST, 'recent': recent, 'agent': self.headers.get('User-Agent')})
            cards = [dict(c) for c in full.get('suggestions') or []]  # don't add owner-only words to the shared status cache
            with phase('status_explained'):
                card_explanations.attach(app.store, cards)  # before dashboard_status, which drops next_action
            shown = dashboard_status({**full, 'suggestions': cards})  # its own copies of the cards
            if 'desk' in args:
                for card in shown.get('suggestions') or []:
                    card['title'] = code_text(card['title'])  # the robot only displays the title, as plain text
            with phase('status_view'):
                app.goals_helps(shown.get('suggestions') or [])  # "Helps: <goal>", on the owner's dashboard only (goals.helps)
                priority.lift(shown.get('suggestions') or [])  # and those come ahead, out of Older (machine/todos/priority.py)
                view = {**shown, 'talk_ready': app.talk_ready(), **({'main_chat': True} if feature_flags.on(app.config, 'main_chat') else {}), **app.hand_linked(), **app.show_there_on(), 'ui_version': dashboard_version(), 'source_url': source_url(),
                        'meaning': {'on': bool(embeddings.settings(app.config))},
                        'fixed': list(getattr(getattr(app, 'fleet', None), 'fixed_now', None) or ()), 'browser_link': browser_link(app.config),
                        'browser_embed': browser_embed(app.config, self.headers.get('Host', '')),
                        'desktop_app': desk.app(self.headers.get('User-Agent'))}
            with phase('status_response'):
                self.output(200, said | status_delta.changes(view, since))
            # after the answer and off the request: on its thread the next request of this connection would wait
            # (look=1: the desktop robot looking for its dot, the owner opened nothing)
            if args.get('look') != ['1']:
                if recent:
                    app.note_ahead_open()
                aside(lambda: (app.store.note_card_shown(), app.store.note_activity('dashboard')), 'dashboard shown')

        def get_api_merge_diff(self, path):
            args=urllib.parse.parse_qs(path.query)
            try:
                with app.store.connect() as db:
                    row=db.execute('SELECT next_action FROM suggestions WHERE id=?',(args.get('id',[''])[0],)).fetchone()
                action=next_actions.selected(row['next_action'],args.get('revision',[''])[0]) if row else None
                if not action:raise OwnerError('Merge proposal not found')
                self.output(200,next_actions.full_merge_diff(action),'text/plain')
            except (ValueError,OSError,subprocess.TimeoutExpired):
                self.output(404,{'error':'The complete diff for this proposal is not available'})

        def get_tool_sign_in(self, path):
            # a tool's own page sent the owner's browser back (machine/app/tool_sign_ins.py): on to the list, which says how it went, and the
            # one-time code leaves the address. One for a setup under + Add goes back there: it is still going on
            adding = app.connect_came_back(path.query)
            try:
                adding or app.tool_sign_in_answer(path.query)
            except OwnerError:
                LOG.info('tool sign-in came back late')
            self.send_response(303)
            self.send_header('Location', './#connections=add' if adding else './#connections=signins')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.send_header('Content-Length', '0')
            self.end_headers()

        def get_approval(self, path):
            try:
                proposal_id = urllib.parse.parse_qs(path.query).get('id', [''])[0]
                proposal = app.store.tool_approval_document(proposal_id)
                self.output(200, approval_document(proposal), 'text/html')
            except (ValueError, sqlite3.OperationalError):
                self.output(404, {'error': 'Approval proposal not found'})

        def get_api_events(self, path):
            args = urllib.parse.parse_qs(path.query)
            try:
                with searches.only(args.get('turn', [''])[0], 'words' if args.get('words') == ['1'] else ''):
                    self.events_found(args)
            except word_ranking.TypedOver:  # never started, or stopped: nobody reads the answer
                self.output(200, [])

        def typed(self, args, kind, find):
            # A search as you type: the page's newest only. One typed over is an error, so no page keeps it as "nothing found".
            try:
                with searches.only(args.get('turn', ''), kind):
                    found = find()
            except word_ranking.TypedOver:
                self.output(409, {'error': 'Typed over'})
            else:
                self.output(200, found) if found is not None else self.output(404, {'error': 'Not found'})

        def events_found(self, args):
            try:
                query = args.get('q', [''])[0]
                # With words, search by meaning and keywords together; "all" searches every account. kind=message:
                # messages of every kind, by keywords and senders, at once (New to-do's Message chip: message_hits).
                # kind=email: emails only, by keywords (a dashboard from before the Message chip). words=1: the keyword
                # matches alone, at once; the dashboard asks for them next to the full search and shows them first.
                kind = args.get('kind', [''])[0]
                email = kind == 'email'
                rows = app.message_hits(args.get('account', []), query) if kind == 'message' else app.action(
                    'events', {'account_ids': args.get('account', []), 'query': query, 'semantic': bool(query.strip()) and not email,
                               'full': True, 'weigh': not kind, 'words': args.get('words', [''])[0] == '1', **({'kinds': sorted(EMAIL_KINDS)} if email else {})},
                    owner_dashboard=True)  # the owner's own Search: their docs' text too (obsidian.marked)
                if not kind and query.strip() and args.get('account') == ['all']:  # the owner's search: their own browsing too, after the messages
                    rows = rows + app.search_browsing(query)
                rows = [{**r, 'body': whatsapp_voice.listed(whatsapp_images.listed(shown_body(r.get('body'))[0]), r.get('metadata'))} for r in rows]  # read by people: no model marker
                with app.store.connect() as db:  # row: how it reads in Messages, by the viewer's rules for its kind (message_view.list_row)
                    if not kind:  # a meeting's notes and transcript are one row (meeting_notes.fold)
                        rows = meeting_notes.fold(db, rows)
                    shown = message_view.list_rows(db, rows)
                self.output(200, [{**r, 'row': row} for r, row in zip(rows, shown)])
            except (ValueError, sqlite3.OperationalError):
                self.output(400, {'error': 'Select accounts and use a valid search'})

        def get_api_inbox(self, path):
            # the Inbox: every conversation and what came of it, a page at a time (machine/app/inbox.py); the owner's only
            args = {k: v[0] for k, v in urllib.parse.parse_qs(path.query, keep_blank_values=True).items()}
            try:
                self.typed(args, 'inbox', lambda: app.inbox_page(args))
            except (ValueError, sqlite3.OperationalError):
                self.output(400, {'error': 'Not an inbox page'})

        def get_api_account(self, path):
            self.output(200, app.account_view())

        def get_api_settings(self, path):
            # what only Settings shows (StatusApp.settings_views), asked when Settings opens: not part of every status
            self.output(200, app.settings_views())

        def get_api_activity(self, path):
            # Settings, Activity: everything The Machine did, a page at a time (machine/runs/activity_log.py)
            args = {k: v[0] for k, v in urllib.parse.parse_qs(path.query).items()}
            try:
                self.output(200, app.activity_view(args.get('kind', ''), args.get('cursor') or 0, args.get('outcome', ''), args.get('actor', '')))
            except (ValueError, sqlite3.OperationalError):
                self.output(400, {'error': 'Not an activity page'})

        def get_api_calendar(self, path):
            # the Calendar tab: meetings in a window, and the calendars it can add to
            args = {k: v[0] for k, v in urllib.parse.parse_qs(path.query).items()}
            try:
                writable = writable_calendars(app.config, wait=False)  # never gog or Graph inside the ask
                meetings, ahead = app.calendar_window(args, writable, app.owner_emails())
                self.output(200, {'meetings': meetings, 'ahead': ahead,
                                  'notes': [*app.calendar_notes(args.get('from', ''), args.get('to', '')),  # trips as bands, and school days
                                            *app.school_calendar(args.get('from', ''), args.get('to', ''))],
                                  # recordings on no meeting, apart from the meetings; most people have none
                                  **({'talks': talks} if (talks := app.calendar_conversations(args.get('from', ''), args.get('to', ''))) else {}),
                                  'calendars': writable, 'starts': app.calendar_starts(),  # where its meetings begin: the line at the edge
                                  'ends': app.calendar_ends(),  # and up to where it is read: no "Nothing planned" past it
                                  **({'checking': True} if calendar_writes.checking() else {})})  # ask again for the Edit buttons
            except (ValueError, sqlite3.OperationalError):
                self.output(400, {'error': 'Ask for a window of at most 43 days'})

        def get_api_routines(self, path):
            # the Routines page: each routine with its last runs (machine/app/routines.py)
            self.output(200, app.routines_view())

        def get_api_meeting(self, path):
            # one meeting as the Calendar shows it, opened from anywhere in the dashboard
            args = urllib.parse.parse_qs(path.query)
            try:
                writable = writable_calendars(app.config, wait=False)
                self.output(200, {'meeting': app.calendar_meeting(int(args.get('event', [''])[0]), writable, app.owner_emails())})
            except (ValueError, sqlite3.OperationalError):
                self.output(400, {'error': 'That meeting is not there anymore'})

        def get_api_meeting_notes(self, path):
            # a meeting's notes in the Calendar: added ones and Zoom's, read only
            args = urllib.parse.parse_qs(path.query)
            try:
                self.output(200, app.meeting_notes({'event_id': args.get('event', [''])[0] or None}, True, meeting_notes.MAX_CHARS))
            except (ValueError, sqlite3.OperationalError):
                self.output(400, {'error': 'That meeting is not there anymore'})

        def get_api_places(self, path):
            # the Calendar form's Where: the owner's places first, then the map
            args = urllib.parse.parse_qs(path.query)
            with app.store.connect() as db:
                self.output(200, {'places': places.suggest(db, app.config, args.get('q', [''])[0][:200])})

        def get_api_invitees(self, path):
            # the Calendar form's Invite: people from the owner's Graph
            query = urllib.parse.parse_qs(path.query)
            able = writable_calendars(app.config, told=True) if query.get('todo') else []  # may ask Google: before the database is opened
            with app.store.connect() as db:
                if query.get('todo'):  # the form on a to-do opens: whether that event can have guests, and who the owner usually takes along
                    self.output(200, calendar_guests.field(db, app.config, able, query['todo'][0], query.get('revision', [''])[0], query.get('calendar', [''])[0], app.owner_emails(),
                                                           row_sides.todo_side(db, query['todo'][0], app.config.get('accounts', []))))
                    return
                typed = query.get('q', [''])[0][:200]
                self.output(200, {'people': team_people(db, typed, app.owner_emails(), company_domains(app.config), app.teammate_addresses()) if query.get('team')
                                  else invite_people(db, typed, app.owner_emails())})

        def get_api_fleet(self, path):
            if not getattr(app, 'fleet', None):
                self.output(200, {'on': False})
            else:
                try:
                    if urllib.parse.parse_qs(path.query).get('refresh'):
                        app.fleet.directory(refresh=True)
                except (fleet.Off, ValueError, OSError):
                    pass
                self.output(200, app.fleet_view())

        def get_api_deliveries(self, path):
            # Connections, Checks: the deliveries past the newest ones in the status
            try:
                self.output(200, app.store.deliveries_page(urllib.parse.parse_qs(path.query).get('cursor', [''])[0]))
            except (ValueError, OverflowError):
                self.output(400, {'error': 'Not a list'})

        def get_api_promise(self, path):
            # a promise's own page: read-only
            try:
                found = app.store.promise_page(int(urllib.parse.parse_qs(path.query).get('id', [''])[0]))
                # where it came from: the newest message first (one that moved its date), then the one it was made in
                order = found.pop('sources', None) or [found['event_id']]
                rows = sorted(app.store.events([a['id'] for a in app.config['accounts']], event_ids=order),
                              key=lambda r: order.index(r['id']) if r['id'] in order else len(order))
                found['source'] = [{'id': r['id'], 'account_id': r['account_id'], 'kind': r['kind'], 'occurred_at': r['occurred_at'], 'title': r['title'][:200],
                                    'source_url': r['metadata'].get('source_url'), **event_glance(r, app.config['accounts'])} for r in rows][:3]
                self.output(200, found)
            except (ValueError, sqlite3.OperationalError):
                self.output(404, {'error': 'No such promise'})

        def get_api_learned(self, path):
            # Learning's facts and rules, with the mark the status names them by
            facts = app.store.learned()
            self.output(200, {'facts': facts, 'facts_mark': facts_mark(facts)})

        def get_api_graph_follow_ups(self, path):
            # "Follow-ups on", "Next follow-up: Thu": after the board, which they held up
            with app.store.connect() as db:
                self.output(200, app.follow_up_board_views(db))

        def get_api_graph_list(self, path):
            # the long lists, a page at a time
            args = {k: v[0] for k, v in urllib.parse.parse_qs(path.query).items()}
            try:
                if path.path == '/api/cards/done':
                    self.typed(args, 'done', lambda: app.store.done_page(args.get('cursor') or 0, args.get('limit') or 30, args.get('q', ''), args.get('scope', ''), args.get('id', '')))
                elif args.get('ids') == '1':  # the ids its filters keep, for the Projects board
                    self.output(200, app.graph_list_ids(args.get('list', ''), {k: args[k] for k in crm.FILTERS if k in args}))
                else:
                    self.output(200, app.graph_list(args.get('list', ''), args.get('sort', ''), args.get('cursor') or 0, args.get('limit') or 30,
                                                    {k: args[k] for k in crm.FILTERS if k in args}))
            except (ValueError, sqlite3.OperationalError):
                self.output(400, {'error': 'Not a list'})

        def get_api_graph_timeline(self, path):
            # a person's or organization's timeline, a page and a source at a time
            args = {k: v[0] for k, v in urllib.parse.parse_qs(path.query).items()}
            try:
                self.output(200, app.graph_timeline(args.get('node', ''), args.get('source', ''), args.get('cursor') or 0,
                                                    args.get('limit') or 40, whose=args.get('whose', 'team')))
            except (ValueError, sqlite3.OperationalError):
                self.output(404, {'error': 'Not in the graph'})

        def get_api_graph(self, path):
            node = urllib.parse.parse_qs(path.query).get('node', [''])[0]
            query = urllib.parse.parse_qs(path.query).get('q', [''])[0]
            try:
                params = urllib.parse.parse_qs(path.query)
                view, team_node, thread = params.get('view', [''])[0], node.startswith('team:'), params.get('thread', [''])[0]
                if thread and app.fleet:  # a client thread a teammate shared, in full
                    with app.store.connect() as db:
                        self.output(200, app.fleet.team_thread(db, thread))
                elif view == 'shared' and app.fleet:  # What's shared: counts, lists and the first share's look-over
                    self.output(200, app.fleet.graph_overview(params.get('fleet', [''])[0]))
                elif view == 'held' and app.fleet:  # this week's held-back threads, from the weekly report
                    with app.store.connect() as db:
                        self.output(200, {'held': app.fleet.held_back(db)})
                elif team_node and app.fleet:
                    with app.store.connect() as db:
                        found = app.fleet.team_detail(db, node)
                    team = found.get('team') or {}
                    found['timeline'] = app.graph_timeline(node, params.get('source', [''])[0], whose=params.get('whose', ['team'])[0], team=team)
                    found['recent'] = found['timeline'].pop('items')
                    team.pop('rows', None)
                    self.output(200, found)
                elif view == 'team' and app.fleet and not query.strip():
                    lists = params.get('part', [''])[0] == 'lists'  # People or Organizations is on screen, as below
                    view_is('team_lists' if lists else 'team')
                    found = graph_page.SAME.answer(('team', str(app.store.path), lists), lambda: graph_page.team(app, lists))
                    self.output(200, status_delta.changes(found, params.get('since', [''])[0], status_delta.GRAPH))
                elif view == 'projects':  # open projects to put a to-do on (the project picker on a to-do)
                    with app.store.connect() as db:
                        self.output(200, {'projects': graph.project_choices(db)})
                elif query.strip():
                    asked = {k: v[0] for k, v in params.items()}
                    self.typed(asked, 'graph', lambda: app.graph_find(query, asked.get('cursor') or 0, kind=asked.get('kind', '')))
                elif node.startswith('note:'):  # a trip's or an event's page, from its band in Calendar (machine/app/note_pages.py)
                    self.output(200, app.note_page(node))
                elif node and app.about_you_node(node):  # the owner's own record, also by one of their addresses
                    self.output(200, {**app.about_you(), 'birthday': app.own_birthday(), 'can_share': app.contact_shareable()})  # Share my contact
                elif node and params.get('part', [''])[0] == 'head':  # the record's head first; its timeline comes with the whole page
                    view_is(record_word(node) + '_head')
                    found = app.graph_action({'node_id': node, 'limit': 10, 'events': 1})
                    found.update(owners=app.owner_choices(), recent=[], head_only=True)
                    if found.get('kind') == 'person':
                        found['invite'] = app.person_invite(found)  # Invite to The Machine
                    self.output(200, found)
                elif node:
                    view_is(record_word(node))
                    source, whose = params.get('source', [''])[0], params.get('whose', ['team'])[0]
                    self.output(200, graph_page.SAME.answer(('record', str(app.store.path), node, source, whose),
                                                            lambda: graph_page.record(app, node, source, whose)))
                elif params.get('part', [''])[0] == 'pick':  # what a dialog about a project or a person picks from
                    with app.store.connect() as db:
                        self.output(200, {'board_list': graph_boards.board_list(db), 'person_names': graph_boards.person_names(db)})
                else:
                    # part=lists: People or Organizations is on screen, so without every project of every board (most of
                    # the time and of the answer) and the pickers' names. Projects, and a page from before, ask for it all.
                    lists = params.get('part', [''])[0] == 'lists'
                    view_is('mine_lists' if lists else 'mine')
                    found = graph_page.SAME.answer(('mine', str(app.store.path), lists), lambda: graph_page.mine(app, lists))
                    # The Graph tab sends its last token back (?since=, graph-tabs.js): only what changed comes
                    self.output(200, status_delta.changes(found, params.get('since', [''])[0], status_delta.GRAPH))
            except (ValueError, sqlite3.OperationalError):
                self.output(404, {'error': 'Not in the graph'})

        def get_api_knowledge_export(self, path):
            # Knowledge for another AI, downloaded once (machine/app/knowledge_export.py)
            app.knowledge_download(self, urllib.parse.parse_qs(path.query).get('token', [''])[0])

        def get_api_agent_jobs(self, path):
            # polled while a Claude Code or Codex job runs: small, unlike /api/status
            self.output(200, app.agents.live() if getattr(app, 'agents', None) else {'jobs': {}})

        def get_api_agent_diff(self, path):
            args = urllib.parse.parse_qs(path.query)
            try:
                if not getattr(app, 'agents', None):
                    raise ValueError('off')
                if path.path == '/api/agent-diff':
                    self.output(200, app.agents.diff(args.get('job', [''])[0]), 'text/plain')
                    return
                found = app.agents.file(args.get('job', [''])[0], args.get('path', [''])[0])
                data = found.read_bytes()
            except (ValueError, OSError):
                self.output(404, {'error': 'Not available'})
                return
            mime = mimetypes.guess_type(found.name)[0] or 'application/octet-stream'
            inline = mime in ATTACHMENT_INLINE or mime in ('text/plain', 'text/markdown', 'text/csv')
            self.send_response(200)
            self.send_header('Content-Type', (mime + ('; charset=utf-8' if mime.startswith('text/') else '')) if inline else 'application/octet-stream')
            self.send_header('Content-Disposition', ('inline' if inline else 'attachment') + "; filename*=UTF-8''" + urllib.parse.quote(found.name))
            self.send_header('Content-Length', str(len(data)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.send_header('Content-Security-Policy', "default-src 'none'; img-src 'self'; style-src 'unsafe-inline'; frame-ancestors 'none'" + ('' if mime == 'application/pdf' else '; sandbox'))
            self.end_headers()
            try:self.wfile.write(data)
            except (BrokenPipeError, ConnectionResetError):self.close_connection = True

        def get_api_person_photo(self, path):
            # a looked-up photo, saved on this Machine (enrichment.photos_step), a teammate's organization logo thumbnail,
            # checked and drawn again here when it came (shared_graph_logos.photo), or a chat group's own picture
            # (chat_groups.photo)
            key = urllib.parse.parse_qs(path.query).get('p', [''])[0]
            with app.store.connect() as db:
                found = enrichment.photo(db, key) or shared_graph_logos.photo(db, key) or chat_groups.photo(db, key)
            if not found:
                self.output(404, {'error': 'Not available'})
                return
            # A photo keeps its address when it changes (a new one found, the owner's own): the browser shows the one it
            # has at once for a month, and after an hour asks again on the side (stale-while-revalidate), which costs a
            # 304 while it is the same. So a changed photo shows by the next look after that, never a day later.
            etag = '"' + hashlib.blake2b(found[1].encode() + b'\0' + found[0], digest_size=12).hexdigest() + '"'
            cache = 'private, max-age=3600, stale-while-revalidate=2592000'
            if etag in [t.strip() for t in self.headers.get('If-None-Match', '').split(',')]:
                self.send_response(304)
                self.send_header('ETag', etag)
                self.send_header('Cache-Control', cache)
                self.end_headers()
                return
            self.send_response(200)
            self.send_header('Content-Type', found[1])
            self.send_header('Content-Length', str(len(found[0])))
            self.send_header('ETag', etag)
            self.send_header('Cache-Control', cache)
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Security-Policy', "default-src 'none'; sandbox")
            self.end_headers()
            try:self.wfile.write(found[0])
            except (BrokenPipeError, ConnectionResetError):self.close_connection = True

        def get_api_reviews_live(self, path):
            # polled while a review runs: small, unlike /api/status
            self.output(200, app.review_live())

        def get_api_progress(self, path):
            try:
                self.output(200, app.preparation_progress(urllib.parse.parse_qs(path.query).get('id', [''])[0]))
            except (ValueError, sqlite3.OperationalError):
                self.output(404, {'error': 'Progress not available'})

        def get_api_browser_now(self, path):
            # the note in the browser's own viewer: what it is doing now
            self.output(200, {**app.browser_now(), 'lang': locale_prefs.language(), 'person': browser_person.TURNS.state()})  # lang: the viewer's own words

        def get_api_peek(self, path):
            # the live look at a preparing card's browser tab
            try:
                self.output(200, app.preparation_peek(urllib.parse.parse_qs(path.query).get('id', [''])[0]))
            except (ValueError, sqlite3.OperationalError):
                self.output(404, {'error': 'Not available'})

        def get_api_originals(self, path):
            try:
                args = urllib.parse.parse_qs(path.query)
                events = [int(v) for v in args.get('events', [''])[0].split(',') if v.strip()][-60:]  # opened together, the newest last
                card, event = args.get('id', [''])[0], args.get('event', [''])[0]
                near = args.get('near', [event])[0]  # near: the one of `events` to read around
                if not args.get('before', [''])[0] and not args.get('after', [''])[0] and (
                        first := app.whatsapp_opened(card, events or [int(i) for i in {event, near} if i])):  # an HD photo's second message
                    event, near = (str(first.get(int(i), i)) if i else i for i in (event, near))
                    events = list(dict.fromkeys(first.get(i, i) for i in events))
                if (card or event) and args.get('before', [''])[0]:  # Show earlier: older messages of that same conversation
                    self.output(200, {'around': app.message_context(card, int(args['before'][0]), None if card else int(event))})
                    return
                thread, later = (args.get(k, [''])[0] for k in ('thread', 'later'))
                if event and (thread or later):  # a Slack thread, or what the channel said after it, opened in place
                    self.output(200, app.slack_opened(int(event), thread, later))
                    return
                if event and args.get('after', [''])[0]:
                    found = {'after': app.messages_after(int(event), int(args['after'][0])), **app.slack_news(int(event), int(args['after'][0])),
                             **app.phone_context(int(event), wake=args.get('phone_open') == ['1'])}
                    if receipts := args.get('receipts', [''])[0]:
                        ids = [int(i) for i in receipts.split(',', message_delivery.REFRESH_LIMIT)[:message_delivery.REFRESH_LIMIT]]
                        found['receipts'] = app.store.message_delivery(int(event), ids)
                    self.output(200, found)
                    return
                found = {'originals': app.originals(card, event, events)}
                if card or near:  # what was said around it (machine/app/conversation.py)
                    found['around'] = app.message_context_quiet(card, None if card else int(near), events)
                    if card and found['around']:
                        anchor = found['around']['event_id']
                        if all(o['event_id'] != anchor for o in found['originals']):
                            found['originals'][:0] = app.originals('', anchor)
                self.output(200, app.emoji_ask(found))
            except (ValueError, sqlite3.OperationalError):
                self.output(404, {'error': 'Original not available'})

        def get_api_email(self, path):
            args = urllib.parse.parse_qs(path.query)
            try:
                self.output(200, app.email_view(args.get('id', [''])[0], args.get('event', [''])[0]))
            except (ValueError, StopIteration, sqlite3.OperationalError):
                self.output(404, {'error': 'Email not available'})
            except (OSError, SourceError):  # Gmail didn't answer (network, token, rate limit): the viewer offers a retry
                self.output(404, {'error': 'Email not available', 'retry': True})

        def get_api_attachment(self, path):
            args = urllib.parse.parse_qs(path.query)
            try:
                if path.path == '/api/team-file':  # an attachment of a client thread a teammate shared (machine/shared_graph/core.py)
                    if not app.fleet:
                        raise OwnerError('No Fleet')
                    with app.store.connect() as db:
                        data, mime, name = app.fleet.team_file(db, args.get('thread', [''])[0], args.get('file', [''])[0])
                elif path.path == '/api/draft-attachment':
                    data, mime, name = app.draft_attachment(args.get('id', [''])[0], args.get('sha', [''])[0])
                else:
                    data, mime, name = app.attachment(args.get('id', [''])[0], args.get('event', [''])[0], args.get('part', [''])[0])
            except (ValueError, OSError, SourceError, StopIteration, sqlite3.OperationalError):
                self.output(404, {'error': 'Attachment not available'})
                return
            # Only PDFs and plain images open in the browser; anything else downloads,
            # so an attached HTML or SVG file can never run on the dashboard.
            inline = mime in ATTACHMENT_INLINE
            self.send_response(200)
            self.send_header('Content-Type', mime if inline else 'application/octet-stream')
            self.send_header('Content-Disposition', ('inline' if inline else 'attachment') + "; filename*=UTF-8''" + urllib.parse.quote(name))
            self.send_header('Content-Length', str(len(data)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.send_header('Content-Security-Policy', "default-src 'none'; img-src 'self'; style-src 'unsafe-inline'; frame-ancestors 'none'" + ('; sandbox' if mime.startswith('image/') else ''))
            self.end_headers()
            try:self.wfile.write(data)
            except (BrokenPipeError, ConnectionResetError):self.close_connection = True

        def get_api_export_download(self, path):
            # Settings, Export: the finished export (machine/app/export.py)
            app.export_download(self, path.query)

        def get_api_chat_file(self, path):
            # a file the owner added to a chat message (machine/chat_files.py)
            try:
                with app.store.connect() as db:
                    file_id = urllib.parse.parse_qs(path.query).get('id', [''])[0]
                    data, mime, name = chat_files.read(db, app.config, file_id)
                    private = db.execute("SELECT 1 FROM chat_files WHERE id=? AND decision_id LIKE 'ai-context:%'", (file_id,)).fetchone()
            except (ValueError, OSError):
                self.output(404, {'error': 'File not available'})
                return
            inline = mime in ATTACHMENT_INLINE  # images and PDFs open; anything else downloads
            self.send_response(200)
            self.send_header('Content-Type', mime if inline else 'application/octet-stream')
            self.send_header('Content-Disposition', ('inline' if inline else 'attachment') + "; filename*=UTF-8''" + urllib.parse.quote(name))
            self.send_header('Content-Length', str(len(data)))
            self.send_header('Cache-Control', 'private, no-store' if private else 'private, max-age=86400')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.send_header('Content-Security-Policy', "default-src 'none'; img-src 'self'; style-src 'unsafe-inline'; frame-ancestors 'none'" + ('; sandbox' if mime.startswith('image/') else ''))
            self.end_headers()
            try:self.wfile.write(data)
            except (BrokenPipeError, ConnectionResetError):self.close_connection = True

        def get_api_whatsapp_photo(self, path):
            # a WhatsApp photo the Machine kept (machine/sources/whatsapp_images.py)
            try:
                with app.store.connect() as db:
                    data, mime = whatsapp_images.data_of(db, app.config, urllib.parse.parse_qs(path.query).get('id', [''])[0])
            except (ValueError, OSError):
                self.output(404, {'error': 'Photo not available'})
                return
            self.send_response(200)
            self.send_header('Content-Type', mime)
            self.send_header('Content-Disposition', 'inline')
            self.send_header('Content-Length', str(len(data)))
            self.send_header('Cache-Control', 'private, max-age=86400')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.send_header('Content-Security-Policy', "default-src 'none'; img-src 'self'; frame-ancestors 'none'; sandbox")
            self.end_headers()
            try:self.wfile.write(data)
            except (BrokenPipeError, ConnectionResetError):self.close_connection = True

        def get_api_slack_emoji(self, path):
            # a Slack workspace's own emoji (machine/sources/slack_emoji.py); its key changes with its picture, so it is kept long
            args = urllib.parse.parse_qs(path.query)
            found = slack_emoji.picture(app.config, args.get('p', [''])[0], still='still' in args)
            if not found:
                self.output(404, {'error': 'Not available'})
                return
            self.send_response(200)
            self.send_header('Content-Type', found[1])
            self.send_header('Content-Length', str(len(found[0])))
            self.send_header('Cache-Control', 'private, max-age=2592000, immutable')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Security-Policy', "default-src 'none'; sandbox")
            self.end_headers()
            try:self.wfile.write(found[0])
            except (BrokenPipeError, ConnectionResetError):self.close_connection = True

        def get_api_result(self, path):
            args=urllib.parse.parse_qs(path.query)
            try:
                document=app.store.result_document(args.get('id',[''])[0],args.get('file',[''])[0])
                if path.path=='/result-file':
                    self.output(200,document.read_bytes(),'application/pdf' if document.suffix.lower()=='.pdf' else 'text/plain')
                elif document.suffix.lower()=='.pdf':
                    self.output(200,{'name':document.name,'pdf':True})
                else:
                    self.output(200,{'name':document.name,'text':document.read_text()})
            except (ValueError,OSError,UnicodeError):
                self.output(404,{'error':'This result is not available'})

        def browser_view(self, rest, short=False):
            """This computer's screen in noVNC (`browser_vnc`): the viewer's files, and its websocket to the VNC
            server. Only the owner, only from the dashboard's own page (a websocket ignores CORS, so another
            site could otherwise use the owner's tailnet identity). /browser and /browser/ are vnc.html itself,
            with noVNC's settings from this dashboard's defaults.json and mandatory.json."""
            if rest in ('region', 'focus'):  # region: where the browser's window is, for the viewer to open on it. focus
                # (asked often): during a password export's sign-in or master password, where the owner types, on the
                # screen, for a phone's view to zoom to (geometry only); the window is looked up only then
                focus = login_import.export_focus()
                region = browser_viewer.window_region(app.config.get('browser_cdp_url') or browser_viewer.CDP_URL) if rest == 'region' or focus else None
                self.output(200, {'region': region, 'focus': browser_viewer.on_screen(focus, region)} if rest == 'region'
                            else {'focus': browser_viewer.on_screen(focus, region)})
                return
            if self.headers.get('Upgrade', '').lower() != 'websocket':
                web = app.config.get('browser_novnc') or browser_viewer.WEB
                found = browser_viewer.view_file(web, 'vnc.html' if short else rest)
                settings = rest in ('defaults.json', 'mandatory.json')  # also when this noVNC has none of its own
                if not found and not settings:
                    self.output(404, {'error': 'Not found'})
                    return
                data = found.read_bytes() if found else b'{}'
                base = dashboard_base(app.config, self.headers.get('Host', ''))
                if short:
                    data = browser_viewer.short_page(data.decode(), base).encode()
                elif settings:
                    try:
                        own = json.loads(data)
                    except ValueError:
                        own = {}
                    ours = browser_viewer.view_settings(base)[rest == 'mandatory.json']
                    data = json.dumps({**(own if isinstance(own, dict) else {}), **ours}).encode()
                self.send_response(200)
                self.send_header('Content-Type', browser_viewer.file_type(found or Path(rest)))
                self.send_header('Content-Length', str(len(data)))
                self.send_header('Cache-Control', 'no-cache')
                self.send_header('X-Content-Type-Options', 'nosniff')
                self.send_header('Referrer-Policy', 'no-referrer')
                self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; media-src 'self' data:; frame-ancestors 'self'")
                self.end_headers()
                try:
                    self.wfile.write(data)
                except (BrokenPipeError, ConnectionResetError):
                    self.close_connection = True
                return
            self.close_connection = True
            if (self.headers.get('Origin') != self.origin() or self.headers.get('Sec-WebSocket-Version') != '13'
                    or not self.headers.get('Sec-WebSocket-Key')):
                self.output(403, {'error': 'The browser view opens from the dashboard'})
                return
            try:
                with self.local.screen(self.headers, self.connection) if self.here() else contextlib.nullcontext():
                    browser_viewer.bridge(self.rfile, self.connection, app.config['browser_vnc'], self.headers, browser_person.TURNS.view())
            except (OSError, ValueError) as error:
                print(f'browser view: {type(error).__name__}', file=sys.stderr, flush=True)
                try:
                    self.output(502, {'error': 'The screen is not reachable'})
                except OSError:
                    pass

        def consent(self):
            """The owner's Connect or Cancel on the consent page: a plain form, so its CSRF token is a field; the
            dashboard's own origin and the owner's sign-in, as for every owner change."""
            csrf = dashboard_csrf(app.token, app.config['tailscale_owner'])
            try:
                length = int(self.headers.get('Content-Length') or 0)
            except ValueError:
                length = 0
            # A page that was served under no-referrer (an older release's, still open) posts with `Origin: null`;
            # the browser's own Sec-Fetch-Site then says whether it came from this origin. The CSRF field stays required.
            origin = self.headers.get('Origin')
            same = (origin == self.origin()
                    or origin in (None, 'null') and self.headers.get('Sec-Fetch-Site') == 'same-origin')
            if not self.owner():
                self.output(403, ai_access.refused_page('signin', lang=locale_prefs.language()), 'text/html')
                return
            if not same or not 0 < length <= 8192:
                self.output(403, ai_access.refused_page('expired', lang=locale_prefs.language()), 'text/html')
                return
            form = {k: v[0] for k, v in urllib.parse.parse_qs(self.rfile.read(length).decode('utf-8', 'replace')).items()}
            if not hmac.compare_digest(str(form.get('csrf') or '').encode(), csrf.encode()):
                self.output(403, ai_access.refused_page('expired', lang=locale_prefs.language()), 'text/html')
                return
            try:
                where = app.ai_consent_post(form)
            except (ValueError, ai_access.OAuthError) as error:
                self.output(400, ai_access.error_page(str(error)), 'text/html')
                return
            if not ai_access.location_ok(where):
                self.output(400, ai_access.bad_redirect_page(), 'text/html')
                return
            self.send_response(303)
            self.send_header('Location', where)
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Content-Length', '0')
            self.end_headers()

        def phone_upload(self):
            """The Machine app's notifications from the owner's phone (machine/sources/phone_app.py): the dashboard's own
            sign-in (the hosted gate's, or Tailscale) and the phone's token, both; or, on a hosted Machine once the app's
            30-day sign-in ran out, the token alone, as the gate passed it on (phone_app.gate_passed). Nothing from the
            request is logged."""
            if not self.owner() and not phone_app.gate_passed(app.config, self.client_address[0], self.headers):
                self.output(403, {'error': 'Unauthorized'})
                return
            try:
                size = int(self.headers.get('Content-Length', '0'))
            except ValueError:
                size = -1
            if not 0 < size <= phone_app.BATCH_BYTES:
                self.close_connection = True
                self.output(413 if size > 0 else 400, {'error': 'too_big' if size > 0 else 'invalid_batch'})
                return
            token = self.headers.get('X-Phone-Token', '')
            try:  # the token first: an unknown one is answered and the connection closed, its body never read
                device = phone_app.admit(app.store, app.config, token)
            except phone_app.Refused as refused:
                self.close_connection = True
                self.output(refused.status, {'error': refused.reason, **({'retry_after': refused.retry_after} if refused.retry_after else {})})
                return
            except sqlite3.OperationalError:
                self.close_connection = True
                self.output(503, {'error': 'busy', 'retry_after': 60})
                return
            body = phone_app.read_body(self.connection, self.rfile, size)
            if body is None:  # too slow, or it ended early: the phone sends it again
                self.close_connection = True
                return
            try:
                taken = phone_app.accept(app.store, app.config, token, body, device=device)
                account = phone_app.app_account(app.config)
                if account and hasattr(app, 'collector_wake'):  # read at once: the phone pushes, nothing polls it often
                    app.collector_wake(account['id'])
                self.output(200, taken)
            except phone_app.Refused as refused:
                self.output(refused.status, {'error': refused.reason, **({'retry_after': refused.retry_after} if refused.retry_after else {})})
            except sqlite3.OperationalError:  # a busy database: the phone keeps them and tries again
                self.output(503, {'error': 'busy', 'retry_after': 60})

        def browser_upload(self, pairing):
            """The browser extension (machine/sources/browser_history.py), as phone_upload: its visits with the owner's
            sign-in and the browser's token, or on a hosted Machine the token alone as the gate passed it on. Pairing
            takes the owner's sign-in always, and never a web page's request (only an extension's, or one with no
            Origin). Nothing from the request is logged."""
            refuse = lambda r: self.output(r.status, {'error': r.reason, **({'retry_after': r.retry_after} if r.retry_after else {})})
            origin = self.headers.get('Origin') or ''
            if not self.owner() and (pairing or not browser_history.gate_passed(app.config, self.client_address[0], self.headers)) \
                    or pairing and origin.startswith(('http:', 'https:', 'null')):
                self.output(403, {'error': 'Unauthorized'})
                return
            token = browser_history.token_of(self.headers)
            if token is None:  # more than one X-Browser-Token: never guess which
                self.close_connection = True
                self.output(400, {'error': 'one_token'})
                return
            try:
                size = int(self.headers.get('Content-Length', '0'))
            except ValueError:
                size = -1
            if not 0 < size <= (browser_history.PAIR_BYTES if pairing else browser_history.BATCH_BYTES):
                self.close_connection = True
                self.output(413 if size > 0 else 400, {'error': 'too_big' if size > 0 else 'invalid_batch'})
                return
            device = None
            try:
                device = None if pairing else browser_history.admit(app.store, app.config, token)
                body = browser_history.read_body(self.connection, self.rfile, size)
                if body is None:  # too slow, or it ended early: the browser sends it again
                    self.close_connection = True
                    return
                if pairing:
                    request = json.loads(body)
                    if not isinstance(request, dict):
                        raise ValueError('pairing')
                    try:
                        given = request.get('token')  # a browser paired for its history only, turning browsing on
                        device, token, account, control = browser_history.pair(
                            app.store, app.config, request.get('code'), request.get('label'), request.get('control') is True,
                            given if isinstance(given, str) else None)
                    except browser_history.Refused as refused:
                        if refused.status == 401:
                            browser_history.refuse_unknown(browser_history.UNKNOWN, 'unknown_code')
                        raise
                    days = browser_history.backfill_days(app.store, account)  # after a refill: the history dropped, sent again
                    self.output(200, {'id': device, 'token': token, 'account': account, 'batch_max': browser_history.OPS_MAX,
                                      'heartbeat_seconds': browser_history.HEARTBEAT_SECONDS, **({'control': control} if control else {}),
                                      **({'backfill_days': days} if days else {})})
                    return
                taken = browser_history.accept(app.store, app.config, token, body, device)
                if hasattr(app, 'collector_wake'):  # read at once: the browsers push, nothing polls them often
                    app.collector_wake(device['account_id'])
                self.output(200, taken)
            except browser_history.Refused as refused:
                self.close_connection = device is None and not pairing
                refuse(refused)
            except ValueError:
                self.output(400, {'error': 'invalid_batch'})
            except sqlite3.OperationalError:  # a busy database: the browser keeps them and tries again
                self.output(503, {'error': 'busy', 'retry_after': 60})

        def browser_control(self):
            """The Machine for Chrome's one connection (machine/browser_control.py): an upgrade with its browsing key (never
            its history token: browser_history.pair) as the second subprotocol, over the owner's sign-in or, on a hosted Machine, the token alone as the gate passed
            it on (as the uploads, browser_upload). Never a web page's (an extension's Origin or none). Nothing from the
            request is logged."""
            origin = self.headers.get('Origin') or ''
            token = browser_control.token_of(self.headers)
            if origin and not origin.startswith(('chrome-extension://', 'moz-extension://')) or not token \
                    or not self.owner() and not browser_history.gate_passed(app.config, self.client_address[0], self.headers, token):
                self.output(403, {'error': 'Unauthorized'})
                return
            if (self.headers.get('Upgrade', '').lower() != 'websocket' or 'upgrade' not in self.headers.get('Connection', '').lower()
                    or self.headers.get('Sec-WebSocket-Version') != '13' or not self.headers.get('Sec-WebSocket-Key')):
                self.output(426, {'error': 'upgrade'})
                return
            try:
                device = browser_history.admit(app.store, app.config, token, control=True)
            except browser_history.Refused as refused:
                self.close_connection = True
                self.output(refused.status, {'error': refused.reason})
                return

            def still():
                with app.store.connect() as db:
                    found = browser_history.device_for(db, token, control=True)
                account = browser_history.app_account(app.config)
                return bool(found) and bool(account) and account['id'] == found['account_id']
            self.close_connection = True
            begun = time.monotonic()
            try:
                browser_control.answer_upgrade(self.connection, self.headers['Sec-WebSocket-Key'])
                browser_control.serve(self.rfile, self.connection, device['id'], still,
                                      lambda prefer: browser_history.kept_prefer(app.store, device['id'], prefer))
            except OSError:
                pass
            finally:
                waited(time.monotonic() - begun)  # as long as the browser stays: not a slow request

        def task_companion(self):
            """The Tasks browser extension (extension/tasks/): the owner's sign-in always, and only a browser
            extension's request (its own Origin; never a web page's, which can't set one). pair gives it this Machine's
            tasks_key; look and hand take that key back (X-Tasks-Key), so another extension or site that can only send
            blind requests with the owner's cookies can't act. look: what each task id on the page is here; hand: Hand
            to The Machine (TaskSyncApp.task_page). Nothing from the request is logged."""
            size = extension_size(self, 16384)
            if not size:
                return
            try:
                request = json.loads(self.rfile.read(size))
                op, service, ids = request.get('op'), request.get('service'), request.get('ids') or []
                key = tasks_key(app.token, app.config['tailscale_owner'])
                if op == 'pair':
                    self.output(200, {'key': key})
                    return
                if not hmac.compare_digest(self.headers.get('X-Tasks-Key', '').encode(), key.encode()):
                    self.output(401, {'error': 'unknown_key'})
                    return
                if op not in ('look', 'hand', 'detail', 'shown', 'confirm', 'decide') or not isinstance(ids, list) or not 0 < len(ids) <= task_sync.PAGE_IDS_MAX \
                        or not all(isinstance(i, str) and TASK_ID.fullmatch(i) for i in ids):
                    raise ValueError('ids')
                if service not in task_sync.EXTENSION_SERVICES:
                    self.output(200, {'tasks': {}})  # an app this Machine doesn't sync (yet): no buttons
                    return
                if op in ('look', 'hand'):
                    tasks = app.task_page(service, ids, hand=op == 'hand')
                    self.output(200, {'tasks': app.task_badges(tasks), 'strings': app.task_strings()} if request.get('v') == 2 else {'tasks': tasks})
                    return
                if len(ids) != 1:
                    raise ValueError('id')
                if op in ('confirm', 'decide') and not re.fullmatch(r'[a-f0-9-]{36}', str(request.get('nonce', ''))):
                    raise ValueError('nonce')
                if op == 'decide' and (request.get('choice') not in ('accept', 'reject', 'snooze', 'undo')
                                       or request['choice'] == 'snooze' and not isinstance(request.get('option'), str)):
                    raise ValueError('choice')
                if op in ('confirm', 'decide'):
                    app.status_written(ids[0])
                try:
                    result = app.task_popover(service, ids[0], request)
                finally:
                    if op in ('confirm', 'decide'):
                        app.status_written(ids[0])
                self.output(200, result)
            except OwnerError as error:
                self.output(409, {'error': i18n.t(str(error))})
            except (ValueError, AttributeError):
                self.output(400, {'error': 'invalid'})
            except sqlite3.OperationalError:
                self.output(503, {'error': 'busy'})

        def ai_chats_post(self):
            """The AI chats browser extension (extension/ai-chats/, machine/sources/ai_chats.py): the owner's sign-in, an
            extension's own request and its key, as task_companion. Nothing from the request is logged."""
            size = extension_size(self, ai_chats.BODY_MAX)
            if not size:
                return
            try:
                request = json.loads(self.rfile.read(size))
                key = ai_chats_key(app.token, app.config['tailscale_owner'])
                if request.get('op') == 'pair':
                    on = feature_flags.on(app.config, 'ai_chats')
                    self.output(200 if on else 409, {'key': key} if on else {'error': 'off'})
                    return
                if not hmac.compare_digest(self.headers.get('X-Ai-Chats-Key', '').encode(), key.encode()):
                    self.output(401, {'error': 'unknown_key'})
                    return
                self.output(200, ai_chats.answer(app, request, clock()))
            except (ValueError, AttributeError):
                self.output(400, {'error': 'invalid'})
            except sqlite3.OperationalError:
                self.output(503, {'error': 'busy'})

        def do_POST(self):
            route = urllib.parse.urlsplit(self.path).path
            if self.local_post(route) or self.passkey_post(route):
                return
            if route == TASKS_EXTENSION:
                self.task_companion()
                return
            if route == AI_CHATS_EXTENSION:
                self.ai_chats_post()
                return
            if route in ai_access.PUBLIC_POST:
                self.ai('POST')
                return
            if route == ai_access.AUTHORIZE:
                self.consent()
                return
            if route == '/share-target':  # the installed app's Share before sw.js took over (it keeps shares itself): the dashboard, nothing read or kept
                self.close_connection = True
                self.send_response(303)
                self.send_header('Location', './')
                self.send_header('Cache-Control', 'no-store')
                self.send_header('Content-Length', '0')
                self.end_headers()
                return
            if route == PHONE_UPLOAD:
                self.phone_upload()
                return
            if route in (BROWSER_UPLOAD, BROWSER_PAIR):
                self.browser_upload(route == BROWSER_PAIR)
                return
            internal = self.internal()
            csrf = dashboard_csrf(app.token, app.config['tailscale_owner'])
            dashboard = (self.owner() and self.headers.get('Origin') == self.origin() and
                         hmac.compare_digest(self.headers.get('X-CSRF-Token', '').encode(), csrf.encode()))
            if not internal and not dashboard:
                self.output(403, {'error': 'Unauthorized'})
                return
            if route == '/api/import-upload':  # Settings, Export: an export to import, streamed to disk (machine/app/export.py)
                return app.import_upload(self, bool(dashboard))
            request = None
            try:
                size = int(self.headers.get('Content-Length', '0'))
                upload = self.headers.get('X-Upload') in ('skill-import', 'graph-import', 'bug-report', 'meeting-notes')
                chat_file = self.headers.get('X-Upload') == 'chat-file'  # one file added to a chat message
                voice = self.headers.get('X-Upload') == 'voice'  # one recording for voice input (machine/voice/voice_input.py)
                if not 0 < size <= (UPLOAD_REQUEST_BYTES if upload else chat_files.REQUEST_BYTES if chat_file
                                    else voice_input.REQUEST_BYTES if voice else 65536):
                    if voice and size > 0:
                        self.close_connection = True
                        raise OwnerError(f'Recordings can be up to {voice_input.MAX_SECONDS // 60} minutes.')
                    if chat_file and size > 0:
                        self.close_connection = True
                        raise OwnerError(f'That file is too big. Files can be up to {chat_files.human(chat_files.FILE_BYTES)}.')
                    raise ValueError('Invalid request size')
                try:
                    body = self.rfile.read(size)
                except OSError:
                    self.close_connection = True  # stalled or dropped client
                    return
                if len(body) < size:  # the client closed mid-body (a tab or app closed during an upload): no one to answer
                    self.close_connection = True
                    return
                try:
                    request = json.loads(body)
                except ValueError:
                    raise UnreadableRequest() from None
                if not isinstance(request, dict):
                    raise UnreadableRequest()
                if ((upload and request.get('action') not in UPLOAD_ACTIONS) or (chat_file and request.get('action') not in ('chat_upload', 'picture_read'))
                        or (voice and request.get('action') not in ('voice_transcribe', 'wear_meeting_chunk'))):
                    raise ValueError('Invalid request size')
                if isinstance(request, dict) and re.fullmatch(r'[a-z0-9_]{1,60}', str(request.get('action'))):
                    self.action_name = request['action']  # the slow-request log names the action, never its arguments
                if self.path != '/api/action' or (not internal and request['action'] not in DASHBOARD_ACTIONS):
                    self.output(403, {'error': 'Operation is not available here'})
                    return
                owner_key = getattr(app, 'owner_token', '')
                if not dashboard and request['action'] in OWNER_ACTIONS and (
                        self.headers.get('X-Assistant-Client') == 'local-cli' or not owner_key or
                        not hmac.compare_digest(self.headers.get('X-Assistant-Owner', '').encode(), owner_key.encode())):
                    self.output(403, {'error': 'Owner decisions and feedback come from Telegram or the dashboard, not the local CLI'})
                    return
                if dashboard:
                    request.setdefault('args', {})['source'] = 'dashboard'
                    if request['action'] in ('notify_active', 'draft_on_open', 'show_there'):  # a headless browser is never the owner in use
                        request['args']['automated'] = bool(AUTOMATED_AGENT.search(self.headers.get('User-Agent') or ''))
                    if request['action'] == 'show_there':  # two computers in use are told apart by it
                        request['args']['system'] = desk.computer(self.headers.get('User-Agent'))
                    if request['action'] == 'push_subscribe':  # whether it can be the desktop app's computer
                        request['args']['computer'] = desk.computer(self.headers.get('User-Agent'))
                marks_status = dashboard and request['action'] not in PAGES_OWN + LOOKS_UP
                about = ('' if request['action'] in TODOS_ONLY else request['args'].get('suggestion_id') or None) if marks_status else None
                if marks_status:  # the status asked after the owner's action shows it (status_written), as it starts and ends
                    app.status_written(about)
                try:
                    # an agent's call: the run it works for, as the plugin named it (machine/runs/run_stamp.py), out of its arguments
                    with decision_rows.tapped(request.get('args') if dashboard else None, self.headers.get('User-Agent')), \
                            run_stamp.bound(None if dashboard else request.get('args')), \
                            contextlib.nullcontext() if dashboard or self.headers.get('X-Assistant-Client') == 'local-cli' else answer_size.passed_on(app.config, request.get('args')):
                        result = (app.press(request.get('args', {}), self.headers.get('User-Agent')) if dashboard and request['action'] == 'decide' else
                                  app.action(request['action'], request.get('args', {}), owner_dashboard=bool(dashboard)))  # answered within a second (presses.py)
                        # what a review, preparation or other agent reads names Slack members, never their ids
                        result = result if dashboard else answer_size.checked(request['action'], app.store.slack_named_out(result))
                finally:
                    if marks_status:
                        app.status_written(about)
                self.output(200, result)
            except (ValueError, KeyError, TypeError, sqlite3.OperationalError, sqlite3.IntegrityError) as error:
                if not isinstance(error, ValueError):
                    # A request this action can't read (a page from before, a button that sent the wrong action) or a
                    # busy database: what to do about it, never "Invalid request"; the log says which action and why
                    LOG.warning('action failed action=%s error=%s', str(request.get('action') if isinstance(request, dict) else '')[:60],
                                type(error).__name__)
                if isinstance(error, KeyError) and not dashboard and error.args:  # an agent's call: the argument to add
                    self.output(400, {'error': f'Missing argument {str(error.args[0])[:60]}: add it and call again.'})
                    return
                if dashboard and isinstance(error, ValueError) and not isinstance(error, OwnerError):
                    unmarked_error(getattr(app, 'store', None), str(request.get('action') if isinstance(request, dict) else '')[:60], error)
                self.output(400, {'error': str(error) if isinstance(error, ValueError) else ACTION_FAILED,
                                  **({'field': error.field} if getattr(error, 'field', None) else {})})
    return Handler
