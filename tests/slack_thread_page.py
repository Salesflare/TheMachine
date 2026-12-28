"""The dashboard on the real App with made-up Slack conversations, for tests/test_slack_thread_dashboard.mjs: its
answers are the app's own and Send reaches a stand-in Slack (test_slack_channel_reply.SlackAPI), never Slack. Prints one
line of JSON (port, the to-dos by name, the messages' ids by name), then serves until it is stopped. GET /posts: what
Slack was asked to post. POST /say {channel, ts, text, thread?}: a message Casey writes meanwhile."""
import http.server
import json
import sys
import threading
import urllib.parse
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import next_actions  # noqa: E402
import test_message_reply as reply  # noqa: E402
from machine.owner_error import OwnerError  # noqa: E402
from machine.sources.slack import slack_event  # noqa: E402
from machine.web.serving import dashboard_files  # noqa: E402
from test_message_context import asked  # noqa: E402
from test_slack_channel_reply import ACCOUNT, DM, SlackAPI  # noqa: E402

CASEY, SAM, ME = 'U0CASEY01', 'U0SAMROWE', ACCOUNT['user_id']
ROOM = {'id': 'C0PROJECT1', 'name': 'project-room', 'type': 'channel'}
GROUP = {'id': 'G0PROJECT1', 'name': 'mpdm-sam--casey-1', 'type': 'group'}
OLD = {'id': 'C0PRIVATE1', 'name': 'launch-room', 'type': 'channel'}
DAY = 1796893200  # 2026-12-10 09:00 UTC


def at(minutes):
    return f'{DAY + round(minutes * 60)}.000001'


PARENT, SECOND, ROOM_ROOT, GROUP_ROOT = at(-900), at(20), at(30), at(5)
# name: (channel, minutes from 9:00, who, text, thread)
SAID = {
    **{f'old{i}': (DM, -1100 + i * 9, CASEY if i % 2 else ME, text, None) for i, text in enumerate((
        'Did the samples arrive?', 'They did, all four boxes', 'Great, I will pass that on', 'One label was torn, the rest is fine',
        'Can you send me a photo of it?', 'Sent it by email just now', 'Got it, thanks', 'Anything else you need for the fair?',
        'Not right now', 'Then I will close the list', 'Please do'))},
    'parent': (DM, -900, ME, 'Could you check whether the hall has power on both sides?', None),
    'answer': (DM, 10, CASEY, 'Yes, on both sides. They need our layout by Friday though, can you send it?', PARENT),
    'plain': (DM, 14, CASEY, 'Lunch at noon?', None),
    'room1': (ROOM, 22, SAM, 'The outline is in the shared folder.', None),
    'root': (ROOM, 30, CASEY, 'Who can take the opening talk?', None),
    'r1': (ROOM, 33, SAM, 'I can, if it stays under ten minutes.', ROOM_ROOT),
    'r2': (ROOM, 41, ME, 'Ten is fine.', ROOM_ROOT),
    'r3': (ROOM, 44, CASEY, 'Could you send Sam the slides by tomorrow?', ROOM_ROOT),
    'after1': (ROOM, 50, SAM, 'The room is booked from eight.', None),
    'after2': (ROOM, 52, CASEY, 'Good, I will bring the badges.', None),
    'g1': (GROUP, 5, SAM, 'Shall we meet before the fair?', None),
    'g2': (GROUP, 9, CASEY, 'Thursday works. Can you book a table?', GROUP_ROOT),
    'lost': (OLD, 60, CASEY, 'The price list is still missing the new sizes.', at(-90000)),
}
TODOS = {'dm': ('Send Casey the hall layout', ['answer']), 'channel': ('Send Sam the slides', ['r3']),
         'root': ('Find someone for the opening talk', ['root']), 'group': ('Book a table for Thursday', ['g2']),
         'lost': ('Add the new sizes to the price list', ['lost']), 'plain': ('Answer Casey about lunch', ['plain'])}


def commit(t, channel, ts, who, text, thread):
    t.store.commit_page(ACCOUNT['id'], {}, [slack_event(ACCOUNT, channel, {'ts': ts, 'user': who, 'text': text,
                                                                         **({'thread_ts': thread} if thread else {})})])


def fixture(t):
    t.app.config.update(accounts=[*t.app.config['accounts'], dict(ACCOUNT)], inbox=True)
    t.store.accounts, t.store.owner_user_ids = t.app.config['accounts'], {ME}
    for channel, minutes, who, text, thread in SAID.values():
        commit(t, channel, at(minutes), who, text, thread)
    with t.store.connect() as db:
        db.execute("DELETE FROM events WHERE account_id<>?", (ACCOUNT['id'],))
        for user, name in ((CASEY, 'Casey Bloom'), (SAM, 'Sam Rowe')):
            db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES(?,?,'2026-12-10')", ('slack:' + user, name))
        stored = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
    ids = {name: stored[f"{channel['id']}:{at(minutes)}"] for name, (channel, minutes, *_) in SAID.items()}
    todos = {name: t.store.suggest(name, title, 'Asked in Slack.', [ids[i] for i in said])['id'] for name, (title, said) in TODOS.items()}
    return ids, todos


def main():
    t = reply.MessageReply()
    t.setUp()
    ids, todos = fixture(t)
    api = SlackAPI(name='Casey Bloom')
    transport = next_actions.SlackTransport(t.app.config, None)
    page, scripts = dashboard_files('fixture', 'owner', '/')
    status = {'suggestions': [{'id': todos[n], 'title': title, 'body': '', 'status': 'pending', 'scope': 'work', 'created_at': '2026-12-10T09:55:00Z',
                               'event_ids': [ids[i] for i in said], 'source_line': 'Source: Slack'} for n, (title, said) in TODOS.items()],
              'promises': [], 'suggestion_counts': {}, 'decisions': [], 'analyses': [], 'deliveries': [], 'inbox': True, 'review_health': {},
              'review_runs': [], 'review_live': {'runs': []}, 'connectors': [], 'check': {}, 'fleet': {'on': False, 'fleets': []},
              'locale': {'locale': 'en-US', 'region': 'US', 'language': 'en', 'language_set': True, 'clock': '24', 'hour12': False,
                         'date_locale': 'en-US', 'languages': {'en': 'English'}, 'saveable': True}}
    busy = threading.Lock()  # one request at a time: the stand-in has no order of its own

    class Page(http.server.BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def out(self, body, kind='application/json', code=200):
            data = body if isinstance(body, bytes) else (body if isinstance(body, str) else json.dumps(body)).encode()
            self.send_response(code)
            self.send_header('Content-Type', kind)
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            url = urllib.parse.urlsplit(self.path)
            name, args = url.path.lstrip('/'), dict(urllib.parse.parse_qsl(url.query))
            assets = {'brand/sans.woff2': 'brand/fonts/inter-latin.woff2', 'brand/serif.woff2': 'brand/fonts/source-serif-4-latin.woff2',
                      'brand/avatar.png': 'brand/app-icon-192.png', 'brand/logos/mono/slack.svg': 'dashboard/logos/mono/slack.svg',
                      'i18n/en.json': 'i18n/en.json'}
            with busy:
                if not name:
                    return self.out(page, 'text/html')
                if name in scripts:
                    return self.out(scripts[name], 'text/javascript')
                if name in assets:
                    kind = {'svg': 'image/svg+xml', 'json': 'application/json', 'png': 'image/png'}.get(name.rsplit('.', 1)[1], 'font/woff2')
                    return self.out((ROOT / assets[name]).read_bytes(), kind)
                if name == 'api/inbox':
                    items = t.app.inbox_page({})
                    return self.out({'row': next((r for r in items['items'] if r['id'] == int(args['event'])), None)} if 'event' in args else items)
                if name == 'api/originals':
                    code, body = asked(t.app, url.query)
                    return self.out(body, code=code)
                return self.out({'api/session': {'csrf': 'fixture'}, 'api/status': status, 'api/events': [], 'posts': api.posts}.get(name, {}))

        def do_POST(self):
            sent = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            with busy:
                if self.path == '/say':
                    channel = next(c for c in (DM, ROOM, GROUP) if c['id'] == sent['channel'])
                    commit(t, channel, sent['ts'], CASEY, sent['text'], sent.get('thread'))
                    return self.out({})
                try:
                    out = t.app.action(sent['action'], sent['args'], owner_dashboard=True)
                    if sent['action'] == 'confirm_action':
                        t.app.action_step(transport)
                except (OwnerError, ValueError) as error:
                    return self.out({'error': str(error)}, code=400)
                return self.out(out if out is not None else {})

    with patch.object(next_actions.SlackTransport, 'call', lambda _, *args: api.call(*args)):
        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Page)
        print(json.dumps({'port': server.server_port, 'todos': todos, 'ids': ids}), flush=True)
        threading.Thread(target=lambda: (sys.stdin.read(), server.shutdown()), daemon=True).start()
        server.serve_forever()
    t.doCleanups()


if __name__ == '__main__':
    main()
