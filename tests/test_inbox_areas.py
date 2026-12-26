"""Work or Personal per Inbox conversation, by meaning (machine/store/inbox_areas.py): a work chat on a personal
WhatsApp shows under Work, a family chat under Personal, a mixed group and anything unclear keep their account's side,
a Work mailbox stays Work, and the owner's Move to Work or Move to Personal stays. No model call: the review's to-dos
and the Graph's people decide. Every name and number is made up."""
import datetime as dt
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

from machine.graph import core as graph
from machine import timeutil
from seams import flag_off, patch_everywhere

from machine.app import inbox
from machine.app.inbox_search import search
from machine.store import inbox_areas
from pinned import pinned

spec = importlib.util.spec_from_file_location('inbox_areas_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
NOW = dt.datetime(2026, 12, 21, 10, 0, tzinfo=dt.timezone.utc)
OWNER = 'owner@lumen.example'
ACCOUNTS = [{'id': 'work', 'service': 'gmail', 'boundary': 'work:Lumen', 'email': OWNER, 'transport': 'gog'},
            {'id': 'home', 'service': 'whatsapp', 'boundary': 'personal:me'}]
counter = iter(range(1, 10**6))


def chat(text, chat_id, minutes_ago=30, sender='Ivo Lark'):
    n = next(counter)
    return {'account_id': 'home', 'source_id': f'c{n}', 'kind': 'whatsapp.message', 'occurred_at': (NOW - dt.timedelta(minutes=minutes_ago)).isoformat(),
            'title': 'Chat', 'body': text, 'deleted': False, 'metadata': {'chat_id': chat_id, 'sender_display': sender}}


def mail(sender, title, thread, minutes_ago=30):
    n = next(counter)
    return {'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': (NOW - dt.timedelta(minutes=minutes_ago)).isoformat(),
            'title': title, 'body': 'Body text.', 'deleted': False,
            'metadata': {'from': sender, 'to': OWNER, 'labels': ['INBOX'], 'message-id': f'<{n}@x.example>', 'thread_id': thread}}


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class InboxAreas(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        clock = patch_everywhere(a, 'now', lambda: (timeutil.PINNED or NOW).isoformat())
        clock.start(); self.addCleanup(clock.stop)
        self.store.config = {'accounts': ACCOUNTS}
        self.store.accounts = ACCOUNTS
        self.app = inbox.InboxApp()
        self.app.config, self.app.store, self.app.after_decision = self.store.config, self.store, lambda *_: None
        self.app.owner_emails = lambda: [OWNER]
        with self.store.connect() as db:
            graph.ensure(db)

    def add(self, *events):
        for e in events:
            self.store.commit_page(e['account_id'], {}, [e])
        with self.store.connect() as db:
            return [db.execute('SELECT id FROM events WHERE source_id=?', (e['source_id'],)).fetchone()[0] for e in events]

    def person(self, node, side, *events):
        """Someone the Graph knows, on these messages, with their side (graph.auto_side, or the owner's)."""
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)",
                       (node, node, json.dumps({'side': side})))
            db.executemany('INSERT OR REPLACE INTO graph_events(node_id,event_id,at,direct) VALUES(?,?,?,1)',
                           [(node, e, NOW.isoformat()) for e in events])
            db.execute("INSERT OR REPLACE INTO graph_state(id,built_at,signals,took_ms) VALUES(1,?,1,1)", (timeutil.stamp(),))

    def reviewed(self, *events, **todo):
        """A check reads these messages; with todo, the review makes a to-do of the first, placed as it says."""
        claim = self.store.begin_analysis(['work', 'home'], 120)
        if todo:
            self.store.suggest(f'todo:{events[0]}', 'Send the quote', 'They asked for the quote.', [events[0]], **todo)
        self.store.finish_analysis(claim['analysis_id'], 'Checked.', reviewed_ids=list(events), no_todo=[])

    def ids(self, area='', **args):
        return [r['id'] for r in self.app.inbox_page({'area': area, **args})['items']]

    def move(self, event, area):
        return self.app.inbox_change('inbox_change', {'event': event, 'choice': 'area', 'area': area}, True)

    def test_a_work_chat_on_whatsapp_shows_under_work_by_its_to_do(self):
        with pinned(NOW):
            deal, = self.add(chat('Can you send the quote for the Delta deal today?', 'colleague', sender='Rae Fenn'))
            self.reviewed(deal, company='work:Lumen')  # the review placed it in Work by meaning
            self.assertEqual(self.ids('work'), [deal])
            self.assertEqual(self.ids('personal'), [])
            row = self.app.inbox_page({'area': 'work'})['items'][0]
            self.assertEqual(row['area'], 'work')
            self.assertEqual(self.app.inbox_page({'area': 'work'})['counts']['me'], 1)  # the counts follow the filter

    def test_the_graphs_people_place_a_chat_and_a_mix_keeps_the_account(self):
        with pinned(NOW):
            colleague, family, group, unknown = self.add(
                chat('The client signed, I will update the board', 'c1', 50, 'Rae Fenn'),
                chat('Dinner at ours on Sunday?', 'f1', 40, 'Mum'),
                chat('Who brings the projector and the cake?', 'g1', 30, 'Ana'),
                chat('Hi there', 'u1', 20, 'Someone'))
            self.reviewed(colleague, family, group, unknown)
            self.person('p:rae', 'work', colleague, group)
            self.person('p:mum', 'personal', family, group)
            self.assertEqual(self.ids('work'), [colleague])
            self.assertEqual(self.ids('personal'), [unknown, group, family])  # a mixed group and a stranger: the account's side
            self.assertEqual(self.ids(), [unknown, group, family, colleague])  # All shows every one

    def test_work_mail_stays_work(self):
        with pinned(NOW):
            note, = self.add(mail('Mum <mum@home.example>', 'Sunday', 'sun'))
            self.reviewed(note)
            self.person('p:mum', 'personal', note)
            self.assertEqual(self.ids('work'), [note])  # the company owns work mail
            self.assertEqual(self.ids('personal'), [])

    def test_the_owners_move_sticks_also_after_new_messages(self):
        with pinned(NOW):
            first, = self.add(chat('Lunch with the supplier team next week?', 's1', 50, 'Noor'))
            self.reviewed(first)
            self.assertEqual(self.ids('personal'), [first])
            got = self.move(first, 'work')
            self.assertEqual(got, {'area': 'work', 'line': 'Moved to Work'})
            self.assertEqual(self.ids('work'), [first])
            later, = self.add(chat('Tuesday works', 's1', 10, 'Noor'))
            self.reviewed(later)
            self.person('p:noor', 'personal', first, later)  # what the Graph says never undoes the owner's move
            self.assertEqual(self.ids('work'), [later])
            self.assertEqual(self.ids('personal'), [])
            self.move(later, 'personal')
            self.assertEqual(self.ids('work'), [])
            self.assertEqual(self.ids('personal'), [later])
            with self.store.connect() as db:  # one row per conversation, the owner's
                self.assertEqual(db.execute('SELECT count(*) FROM inbox_areas').fetchone()[0], 1)

    def test_a_judged_conversation_is_kept_and_judged_again_when_its_to_do_moves(self):
        with pinned(NOW):
            chat_id, = self.add(chat('Can we go over the renewal?', 'r1', 20, 'Rae Fenn'))
            self.reviewed(chat_id, company='work:Lumen')
            self.assertEqual(self.ids('work'), [chat_id])
            calls = []
            real = inbox_areas.judged
            with unittest.mock.patch.object(inbox_areas, 'judged', lambda *x: calls.append(1) or real(*x)):
                self.assertEqual(self.ids('work'), [chat_id])
                self.assertEqual(calls, [])  # nothing changed: read from memory, nothing judged again
                with self.store.connect() as db:
                    todo = db.execute('SELECT id FROM suggestions').fetchone()[0]
                self.store.move_card(todo, 'personal', 'move-1')
                self.assertEqual(self.ids('personal'), [chat_id])  # the owner moved its to-do to Personal: it follows
                self.assertEqual(len(calls), 1)

    def test_search_follows_the_conversations_area(self):
        with pinned(NOW):
            deal, family = self.add(chat('The quote for Delta is ready', 'c1', 30, 'Rae Fenn'),
                                    chat('The quote from the plumber is ready', 'f1', 20, 'Mum'))
            self.reviewed(deal, family)
            self.person('p:rae', 'work', deal)
            with self.store.connect() as db:
                found = search(db, ACCOUNTS, [OWNER], (), (), 'quote', area='work')
                self.assertEqual([r['id'] for r in found['names'] + found['messages']], [deal])
                found = search(db, ACCOUNTS, [OWNER], (), (), 'plumber', area='work')
                self.assertTrue(found['elsewhere'])  # it is there, under Personal

    def test_only_work_or_personal_can_be_chosen(self):
        with pinned(NOW):
            first, = self.add(chat('Hello', 'x1'))
            with self.assertRaises(ValueError):
                self.move(first, 'team')


if __name__ == '__main__':
    unittest.main()
