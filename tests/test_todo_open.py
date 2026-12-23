"""A to-do's messages open in the window the Inbox opens that conversation in (dashboard/events-todo-open.js): the
dashboard asks for the to-do's originals (api/originals?id=), opens the message they are read around (around's
event_id) and decides by its reply whether that is the reply window. These tests hold the service to what that needs,
and dump_todo_open gives test_todo_open_dashboard.mjs real answers. All names and messages are made up."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from machine.graph import core as graph
import machine.main as machine_main
from machine.store.whats_new import ENTRIES
from test_message_context import asked
from test_message_reply import event

NOW = '2026-12-08T15:00:00+00:00'
OWNER = 'owner@acme.example'
ACCOUNTS = [{'id': 'w', 'service': 'gmail', 'boundary': 'work:Acme', 'email': OWNER, 'transport': 'gog'},
            {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal:me'},
            {'id': 'sl', 'service': 'slack', 'boundary': 'work:Acme'}]
# (minutes ago, from the owner, text); the to-do's are marked with *
SLACK = [(300, False, 'Morning! Did the staging deploy finish?'), (295, True, 'Yes, all green.'), (290, False, 'Great, thanks.'),
         (240, False, 'Quick one: the venue wants the floor plan.'), (238, True, 'I will dig it up.'),
         (200, False, '*Could you send me the booth pricing sheet by Friday?'), (198, False, '*Finance needs it for the budget review.'),
         (150, True, 'Will check where the latest version is.'), (120, False, 'No rush on the floor plan by the way.'),
         (90, False, 'Lunch at the usual place?'), (88, True, 'Sure, 12:30.'), (60, False, 'See you there.'),
         (30, False, 'Also, the badges arrived.'), (25, True, 'Nice, I will pick them up.')]
GROUP = 'Booth crew'
GROUP_SAID = [(260, 'Mira Stone', 'Who brings the banner?'), (255, 'Owen Hart', 'I can, it is in my van.'), (250, None, 'Thanks Owen.'),
              (180, 'Mira Stone', '*Can someone book the parking for Saturday?'), (178, 'Mira Stone', '*We need two spots near the hall.'),
              (170, 'Owen Hart', 'Not me, I am on the train.'), (120, 'Mira Stone', 'Great, see you at eight.'),
              (100, 'Owen Hart', 'Coffee on me.'), (80, None, 'I will bring the extension cords.'), (40, 'Mira Stone', 'Perfect.')]
MAIL = [(600, False, 'Quote for the booth', 'Hi,\n\nCould you send the final quote for the booth?\n\nThanks,\nAvery'),
        (500, False, '*Re: Quote for the booth', 'Hi again,\n\nPlease also add the lighting option and send it before Thursday.\n\nAvery'),
        (400, True, 'Re: Quote for the booth', 'Thanks Avery, working on it.'),
        (300, False, 'Re: Quote for the booth', 'Great, thanks!\n\nAvery')]
TODOS = {'slack': 'Send Rae the booth pricing sheet', 'whatsapp': 'Book parking for Saturday', 'email': 'Send Avery the quote with lighting'}

LONG_MAIL = ('venue-operations-and-exhibition-logistics@events.example',
             'lighting-installation-and-technical-coordination@staging.example')
LONG_URL = 'https://files.example/' + 'floorplan' * 130


def dump_long_conversation(folder):
    app, _, _ = fixture(folder)
    a, b = LONG_MAIL
    app.store.commit_page('w', {}, [
        event('w', 'long-text', 'gmail.message', '2026-12-08T14:00:00+00:00', 'Exhibition floor plan',
              f'Here is the plan for the hall.\n\n{LONG_URL}\n\nThe east doors open at eight.',
              thread_id='long-mail', **{'from': a, 'to': OWNER, 'cc': b, 'labels': ['INBOX'],
                                        'message-id': '<plan@example.com>'}),
        event('w', 'long-html', 'gmail.message', '2026-12-08T14:30:00+00:00', 'Re: Exhibition floor plan',
              'The setup schedule is below.', thread_id='long-mail',
              **{'from': a, 'to': OWNER, 'cc': b, 'labels': ['INBOX'], 'message-id': '<schedule@example.com>'}),
    ])
    with app.store.connect() as db:
        events = dict(db.execute("SELECT source_id,id FROM events WHERE source_id IN ('long-text','long-html')"))
    event_id = events['long-html']
    title = 'Confirm the exhibition setup schedule'
    todo = app.store.suggest('schedule', title, 'Check the proposed times for the hall.', list(events.values()))['id']
    args = {'event': event_id}
    return app, {'id': todo, 'title': title, 'event': event_id, 'plain': events['long-text'], 'url': LONG_URL,
                 'addresses': LONG_MAIL, 'row': app.inbox_page({'event': str(event_id)})['row'],
                 'originals': {query: asked(app, query)[1] for query in (f'id={todo}', f'event={event_id}')},
                 'reply': app.action('message_reply', args, owner_dashboard=True),
                 'info': app.action('message_info', args, owner_dashboard=True)}


def fixture(folder):
    """The store and app with a Slack DM, a WhatsApp group and an email thread, each with a to-do on messages in the
    middle of its conversation: (app, {kind: to-do id}, {kind: [the to-do's event ids]})."""
    at = lambda m: (dt.datetime.fromisoformat(NOW) - dt.timedelta(minutes=m)).isoformat()
    store = machine_main.Store(Path(folder) / 'e.sqlite')
    app = object.__new__(machine_main.App)
    app.store = store
    app.config = {'accounts': [dict(a) for a in ACCOUNTS], 'inbox': True, 'database': str(Path(folder) / 'e.sqlite')}
    store.accounts = app.config['accounts']
    store.owner_user_ids = {'U0OWNER001'}
    marked = {'slack': [], 'whatsapp': [], 'email': []}
    rows = []
    for i, (ago, me, text) in enumerate(SLACK):
        rows.append(event('sl', f'sl{i}', 'slack.message', at(ago), 'DM', text.lstrip('*'), channel_id='D1', channel_name='DM U09RAEFENN',
                          conversation_type='dm', user_id='U0OWNER001' if me else 'U09RAEFENN', message_ts=f'{i + 1}.0',
                          source_url=f'https://acme.slack.com/archives/D1/p{i + 1}000000'))
        if text.startswith('*'):
            marked['slack'].append(f'sl{i}')
    store.commit_page('sl', {}, rows)
    rows = []
    for i, (ago, who, text) in enumerate(GROUP_SAID):
        rows.append(event('wa', f'grp{i}', 'whatsapp.message', at(ago), GROUP, text.lstrip('*'), chat_id='grp1@g.us', chat_name=GROUP,
                          from_me=who is None, sender_display=who or '', message_id=f'grp{i}'))
        if text.startswith('*'):
            marked['whatsapp'].append(f'grp{i}')
    store.commit_page('wa', {}, rows)
    rows = []
    for i, (ago, me, subject, text) in enumerate(MAIL):
        rows.append(event('w', f'm{i}', 'gmail.message', at(ago), subject.lstrip('*'), text, thread_id='T1',
                          **{'from': f'Owner <{OWNER}>' if me else 'Avery Stone <avery@fair.example>', 'to': 'Avery Stone <avery@fair.example>' if me else OWNER,
                             'labels': ['SENT'] if me else ['INBOX'], 'message-id': f'<m{i}@x.example>'}))
        if subject.startswith('*'):
            marked['email'].append(f'm{i}')
    store.commit_page('w', {}, rows)
    with store.connect() as db:
        db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U09RAEFENN','Rae Fenn','2026-12-08')")
        ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        graph.ensure(db)
    marked = {k: [ids[s] for s in v] for k, v in marked.items()}
    todos = {k: store.suggest(f'{k}-todo', TODOS[k], 'Made up.', marked[k])['id'] for k in TODOS}
    return app, todos, marked


def dump_todo_open(folder):
    """What the dashboard asks when a to-do's messages open, as the real handlers answer: the to-do's originals, the
    main message's (the reply window's and a Graph or Search row's), older pages, and its reply window."""
    app, todos, marked = fixture(folder)
    found, reply, main, inbox = {}, {}, {}, {}
    for k, sid in todos.items():
        found[f'id={sid}'] = asked(app, f'id={sid}')[1]
        main[k] = found[f'id={sid}']['around']['event_id']
        query, around = f'event={main[k]}', None
        found[query] = asked(app, query)[1]
        around = found[query]['around']
        while around and around.get('earlier'):
            query = f'event={main[k]}&before={next(o["event_id"] for o in around["before"] if o.get("event_id") is not None)}'
            found[query] = asked(app, query)[1]
            around = found[query]['around']
        reply[main[k]] = app.action('message_reply', {'event': main[k]}, owner_dashboard=True)
        inbox[main[k]] = app.inbox_page({'event': str(main[k])})['row']
    return json.dumps({'todos': todos, 'titles': TODOS, 'marked': marked, 'main': main, 'originals': found,
                       'reply': reply, 'inbox': inbox, 'whats_new': next(e for e in ENTRIES if e['id'] == 'open-conversation-in-inbox')})


class TodoOpen(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.app, self.todos, self.marked = fixture(temp.name)

    def test_a_todos_originals_name_the_message_it_is_read_around_and_whether_it_can_be_answered(self):
        for k, sid in self.todos.items():
            with self.subTest(k):
                status, body = asked(self.app, f'id={sid}')
                self.assertEqual(status, 200)
                self.assertIn(body['around']['event_id'], self.marked[k])
                self.assertEqual({o['event_id'] for o in body['originals']}, set(self.marked[k]))
                self.assertEqual({o['reply'] for o in body['originals']}, {'reply'}, 'the same answer the Inbox gets for it')

    def test_the_main_message_opened_by_itself_holds_every_message_of_the_todo(self):
        # the window reads the conversation around the main message: the to-do's other messages are in it to be marked
        for k, sid in self.todos.items():
            with self.subTest(k):
                main = asked(self.app, f'id={sid}')[1]['around']['event_id']
                body = asked(self.app, f'event={main}')[1]
                shown = {o['event_id'] for o in body['originals'] + body['around']['before'] + body['around']['after']}
                self.assertLessEqual(set(self.marked[k]), shown)

    def test_group_email_uses_graph_names_and_owner_added_contact_addresses(self):
        with tempfile.TemporaryDirectory() as folder:
            app, data = dump_long_conversation(folder)
            self.assertEqual(data['reply']['group'], list(LONG_MAIL), 'unknown addresses are still shown whole')
            a, b = LONG_MAIL
            with app.store.connect() as db:
                db.executemany("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)", [
                    ('p:venue', 'Robin Vale', json.dumps({'identifiers': [f'email:{a}']})),
                    ('p:lighting', 'Morgan Hall', json.dumps({'emails': [{'value': b.upper(), 'by': 'owner'}]})),
                ])
            args = {'event': data['event']}
            self.assertEqual(app.action('message_reply', args, owner_dashboard=True)['group'], ['Robin', 'Morgan'])
            info = app.action('message_info', args, owner_dashboard=True)
            self.assertEqual([(p['name'], p['addr']) for p in info['people']], [('Robin Vale', a), ('Morgan Hall', b)])


if __name__ == '__main__':
    unittest.main()
