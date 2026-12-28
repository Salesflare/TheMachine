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

CASEY, SAM, ROBIN, ME = 'U0CASEY01', 'U0SAMROWE', 'U0ROBINV1', ACCOUNT['user_id']
ROOM = {'id': 'C0PROJECT1', 'name': 'project-room', 'type': 'channel'}
GROUP = {'id': 'G0PROJECT1', 'name': 'mpdm-sam--casey-1', 'type': 'group'}
DESK = {'id': 'C0DESK0001', 'name': 'fair-desk', 'type': 'channel'}
ODD = {'id': 'C0STAND001', 'name': 'stand-build', 'type': 'channel', 'external': True}
OLD = {'id': 'C0PRIVATE1', 'name': 'launch-room', 'type': 'channel'}
DAY = 1796893200  # 2026-12-10 09:00 UTC


def at(minutes):
    return f'{DAY + round(minutes * 60)}.000001'


PARENT, SECOND, ROOM_ROOT, GROUP_ROOT = at(-900), at(20), at(30), at(5)
SAMPLES, PRINT, VAN = at(-11500), at(12), at(15)  # threads in the desk's channel: one of eight days ago, two at the same time
GONE, FILES, BOT, OWN, HUDDLE = at(6), at(16), at(20), at(24), at(28)
LONG = at(-4300)
# name: (channel, minutes from 9:00, who, text, thread, what else Slack says)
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
    # An older message answered again, two threads answered at the same time, one of the replies also sent to the channel
    'samples': (DESK, -11500, CASEY, 'Did the samples arrive at the *warehouse*? The list is in <https://files.example/samples|the samples sheet>.', None,
                {'reply_count': 6, 'latest_reply': at(47)}),
    'sam1': (DESK, -11400, SAM, 'Two of the four boxes did.', SAMPLES), 'sam2': (DESK, -10000, ME, 'I will ask the courier.', SAMPLES),
    'sam3': (DESK, -1300, SAM, 'Box three came in this afternoon.', SAMPLES), 'sam4': (DESK, 47, CASEY, 'The last box is here. Can you sign for it?', SAMPLES),
    'desk1': (DESK, 2, SAM, 'Good morning, the hall opens at noon.', None),
    'print': (DESK, 12, CASEY, 'Are the banners printed?', None, {'reply_count': 3, 'latest_reply': at(31)}),
    'van': (DESK, 15, SAM, 'Who drives the van?', None, {'reply_count': 2, 'latest_reply': at(29)}),
    'pr1': (DESK, 20, SAM, 'Two are, one is still at the printer.', PRINT), 'van1': (DESK, 22, CASEY, 'I can, from ten.', VAN),
    'pr2': (DESK, 26, ME, 'I can pick it up on the way.', PRINT), 'van2': (DESK, 29, SAM, 'Then I load at half past nine.', VAN),
    'both': (DESK, 31, SAM, 'All three banners are ready, no need to go by the printer.', PRINT, {'subtype': 'thread_broadcast'}),
    'desk2': (DESK, 40, CASEY, 'Please bring your badge tomorrow.', None), 'desk3': (DESK, 52, SAM, 'Parking is behind hall 2.', None),
    # What Slack sends in its own ways
    'gone': (ODD, 6, 'USLACKBOT', 'This message was deleted.', None, {'subtype': 'tombstone', 'reply_count': 2, 'latest_reply': at(9)}),
    'go1': (ODD, 7, SAM, 'I would keep the wall white.', GONE), 'go2': (ODD, 9, CASEY, 'Same here.', GONE),
    'files': (ODD, 16, ROBIN, '', None, {'files': [{'name': 'stand-front.png'}, {'name': 'stand-side.png'}], 'reply_count': 1, 'latest_reply': at(18)}),
    'fi1': (ODD, 18, CASEY, '', FILES, {'files': [{'name': 'stand-front-marked.pdf'}], 'subtype': 'file_share'}),
    'bot': (ODD, 20, None, '', None, {'subtype': 'bot_message', 'bot_id': 'B0FORMS01', 'username': 'Stand forms', 'attachments': [{'title': 'New booking request', 'text': 'Table for six at the stand'}],
                                      'reply_count': 1, 'latest_reply': at(22)}),
    'bo1': (ODD, 22, SAM, 'I will call them.', BOT),
    'own': (ODD, 24, ME, 'The floor plan is final, edited this morning.', None, {'edited': {'ts': at(25)}, 'reply_count': 2, 'latest_reply': at(27)}),
    'ow1': (ODD, 26, ME, 'Sockets are on the left.', OWN), 'ow2': (ODD, 27, ME, 'And the carpet is gray.', OWN),
    'huddle': (ODD, 28, 'USLACKBOT', 'A huddle started', None, {'subtype': 'huddle_thread', 'room': {'id': 'R0HUDDLE1'}, 'reply_count': 1, 'latest_reply': at(36)}),
    'hu1': (ODD, 36, ROBIN, 'Notes: we order the lights today.', HUDDLE),
    'unread': (ODD, 40, ROBIN, 'Who has the key of the storage room?', None, {'reply_count': 4, 'latest_reply': at(42)}),  # none of its replies came in
    'odd1': (ODD, 45, CASEY, 'Can you send Robin the measurements?', None),
    # A thread of days, longer than a page
    'long': (GROUP, -4300, SAM, 'Which songs do we play at the stand?', None, {'reply_count': 130, 'latest_reply': at(0)}),
    **{f'long{i}': (GROUP, -4300 + (i + 1) * 4300 / 130, CASEY if i % 2 else SAM, f'Song {i + 1} for the list', LONG) for i in range(130)},
}
TODOS = {'desk': ('Bring the badge tomorrow', ['desk2']), 'samples': ('Sign for the last box', ['sam4']), 'both': ('Skip the printer', ['both']),
         'odd': ('Send Robin the measurements', ['odd1']), 'long': ('Pick the songs', ['long129']),
         'dm': ('Send Casey the hall layout', ['answer']), 'channel': ('Send Sam the slides', ['r3']),
         'root': ('Find someone for the opening talk', ['root']), 'group': ('Book a table for Thursday', ['g2']),
         'lost': ('Add the new sizes to the price list', ['lost']), 'plain': ('Answer Casey about lunch', ['plain'])}


def commit(t, channel, ts, who, text, thread, more=None):
    t.store.commit_page(ACCOUNT['id'], {}, [slack_event(ACCOUNT, channel, {'ts': ts, 'user': who, 'text': text,
                                                                         **({'thread_ts': thread} if thread else {}), **(more or {})})])


def fixture(t):
    t.app.config.update(accounts=[*t.app.config['accounts'], dict(ACCOUNT)], inbox=True)
    t.store.accounts, t.store.owner_user_ids = t.app.config['accounts'], {ME}
    for channel, minutes, *said in SAID.values():
        commit(t, channel, at(minutes), *said)
    with t.store.connect() as db:
        db.execute("DELETE FROM events WHERE account_id<>?", (ACCOUNT['id'],))
        for user, name in ((CASEY, 'Casey Bloom'), (SAM, 'Sam Rowe'), (ROBIN, 'Robin Vale'), ('USLACKBOT', 'Slackbot')):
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
    api.channels.update({c['id']: {'is_member': True} for c in (DESK, ODD)})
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
                    channel = next(c for c in (DM, ROOM, GROUP, DESK) if c['id'] == sent['channel'])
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
