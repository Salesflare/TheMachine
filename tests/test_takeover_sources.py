"""Recurring work that starts in another conversation (machine/routines/takeover_sources.py): what was there is found by plain code, a test sees only what had come in by then
and never what the owner wrote, and nothing of the other side (Work or Personal), private or deleted is read. Everybody in it is made up."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine import model_reply
from machine.routines import drains, takeover, takeover_offer as offer, takeover_replay as replay, takeover_sources as sources, triggers

OWNER = 'owner@harbor.example'
NOW = dt.datetime(2026, 12, 21, 20, 0, tzinfo=dt.timezone.utc)
NAMES = ('Ann Poel', 'Ben Cole', 'Cara Lund', 'Dirk Maes', 'Elif Kaya', 'Femke Bos', 'Gil Prado', 'Hana Sato', 'Ines Mora', 'Jon Berg', 'Kim Yoon', 'Lena Roth')
CONFIG = {'takeover': True, 'accounts': [{'id': 'w', 'service': 'gmail', 'boundary': 'work:harbor', 'scope': 'work', 'email': OWNER}, {'id': 'sl', 'service': 'slack', 'boundary': 'work:harbor', 'scope': 'work'},
                       {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal', 'scope': 'personal'}, {'id': 'cal', 'service': 'gmail', 'boundary': 'work:harbor', 'scope': 'work', 'email': OWNER}]}


def at(day, hour=9, minute=0):
    return (NOW.replace(hour=hour, minute=minute) - dt.timedelta(days=day)).isoformat()


def chat(key, day, text, hour=9, minute=0, who='Bo Lind', account='sl'):
    meta = {'channel_id': 'D1', 'conversation_type': 'dm', 'user_id': 'U-' + who, 'thread_ts': key} if account == 'sl' else {'chat_id': 'c-' + who, 'chat_name': who, 'from_me': False, 'from': who}
    return {'account_id': account, 'source_id': key, 'kind': 'slack.message' if account == 'sl' else 'whatsapp.message', 'deleted': False, 'occurred_at': at(day, hour, minute), 'title': who, 'body': text, 'metadata': meta}


def mail(key, day, text, who, out=True, hour=12, subject='Your order', **meta):
    them = f"{who} <{who.split()[0].lower()}@buyer.example>"
    return {'account_id': 'w', 'source_id': key, 'kind': 'gmail.message', 'deleted': False, 'occurred_at': at(day, hour), 'title': subject, 'body': text,
            'metadata': {'from': OWNER if out else them, 'to': them if out else OWNER, 'thread_id': key, 'labels': ['SENT' if out else 'INBOX'], **meta}}


def meeting(key, day, title, made=40, changed=None, hour=10):
    return {'account_id': 'cal', 'source_id': key, 'kind': 'calendar.event', 'deleted': False, 'occurred_at': at(day, hour), 'title': title, 'body': '',
            'metadata': {'status': 'confirmed', 'created': at(made), 'updated': at(changed if changed is not None else made), 'end_at': at(day, hour + 1)}}


class Sources(unittest.TestCase):
    def setUp(self):
        folder = self.enterContext(tempfile.TemporaryDirectory())
        self.store = machine_main.Store(Path(folder) / 'a.db')
        self.rows = []

    def orders(self, times=12, gap=4, account='sl', who='Bo Lind'):
        """A colleague says in chat what was agreed, and the owner mails that customer; in between they say other things."""
        for n in range(times):
            day, name = 2 + gap * n, NAMES[n]
            self.rows += [chat(f'b{n}', day, f'{name} wants {20 + n} oak chairs for {300 + 7 * n} euros', who=who, account=account), chat(f'x{n}', day + 1, 'The printer is out again', hour=15, who=who, account=account),
                          mail(f'm{n}', day, f'Hi {name.split()[0]}, I note {20 + n} oak chairs for {300 + 7 * n} euros. Is that right?', name)]

    def keep(self):
        for account in dict.fromkeys(r['account_id'] for r in self.rows):
            self.store.commit_page(account, {}, [r for r in self.rows if r['account_id'] == account], history=True)
        while drains.step(self.store, CONFIG, NOW.replace(tzinfo=None, hour=10)) is not None:
            pass
        with self.store.connect() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            takeover.keep(db, 'work', {f'e:{i}': ('new', 'Confirming orders') for k, i in self.ids.items() if k.startswith('m')})
            self.kind = db.execute('SELECT id FROM work_kinds').fetchone()[0]

    def look(self, what, *given, config=CONFIG):
        with self.store.connect() as db:
            return takeover.look(db, 'sources', what, self.kind, {'w': [OWNER]}, [], NOW.isoformat(), config, *given)

    def run_it(self, when='a colleague writes in chat that a customer wants chairs', fires='oak chairs', write=None):
        """The whole test with a stand-in for the models that reads only what the question holds."""
        self.asked = []

        def ask(prompt, parse):
            self.asked.append(prompt)
            if 'came in:' in prompt and '"times"' in prompt:
                parts = prompt.split('\n--- ')[1:]
                reply = {'times': [{'n': n, 'from': [int(line[1:line.index(']')]) for line in p.splitlines() if line.startswith('[') and fires in line and p.splitlines()[1].split(' oak')[0][-2:] in line]} for n, p in enumerate(parts, 1)]}
            elif prompt.startswith('Learn how'):
                first = int(prompt.split('=> [')[1].split(']')[0])
                reply = {'clear': True, 'when': [{'says': 'When Bo says so.', 'from': [first]}], 'what': [{'says': 'They confirm the order.', 'from': [first]}], 'words': [], 'not': [], 'missing': [],
                         'offer': {'title': 'Prepare your order confirmations?', 'usually': 'The same day, short.', 'when': when, 'if': '', 'fills': ''}, 'already': 0}
            elif '"drafts"' in prompt:
                reply = write(prompt) if write else {'drafts': [self.draft(line, prompt.split('It is ')[1].split(',')[0].split()[1]) for line in prompt.split('This came in now: ')[1].splitlines()[1:2]]}
            elif '"match"' in prompt:
                reply = {'match': [int(part.split(']')[0]) for part in prompt.split('Messages:')[1].split('\n[')[1:] if fires in part]}
            else:
                n = prompt.count('The person wrote:')
                reply = {'pairs': [{'n': k, 'would': 'send', 'serious': False, 'difference': ''} for k in range(1, n + 1)]}
            try:
                return parse(json.dumps(reply))
            except model_reply.Unreadable:
                return None
        found = self.look_plain()
        self.found = found
        return sources.run(found, 'Confirming orders', ask, ask, 'English', lambda what, *given: self.look(what, *given), NOW.isoformat())

    def look_plain(self):
        with self.store.connect() as db:
            return replay.read(db, self.kind, {'w': [OWNER]}, set(), NOW.isoformat())

    def draft(self, line, on):
        name = next((n for n in NAMES if n in line), 'nobody')
        return {'do': True, 'on': on, 'to': name, 'subject': 'Your order', 'text': 'I note the chairs.', 'files': [], 'passes_on': False, 'why': 'It was agreed.'}

    def test_the_message_it_came_from_is_found_by_what_they_share(self):
        self.orders()
        self.keep()
        there = self.look('near')
        self.assertEqual([self.ids[f'b{n}'] for n in range(12)], [n[0]['id'] for n in there['near']])

    def test_nothing_after_it_and_nothing_of_the_other_side_private_or_deleted_is_read(self):
        self.orders(6)
        late = chat('late', 2, 'Ann Poel wants 20 oak chairs for 300 euros, sent it?', hour=13)
        gone = {**chat('gone', 2, 'Ann Poel wants 20 oak chairs for 300 euros (gone)', hour=8), 'deleted': True}
        home = chat('home', 2, 'Ann Poel wants 20 oak chairs for 300 euros (home)', hour=8, who='Mum', account='wa')
        self.rows += [late, gone, home]
        self.keep()
        there = json.dumps(self.look('near'))
        for words in ('sent it?', '(gone)', '(home)'):
            self.assertNotIn(words, there)
        ruled = {**CONFIG, 'accounts': [{**a, 'exclude': [{'text': ['oak chairs']}]} if a['id'] == 'sl' else a for a in CONFIG['accounts']]}  # an exclusion rule of today
        self.assertNotIn('oak chairs', json.dumps(self.look('near', config=ruled)['near']))

    def test_a_meeting_counts_only_as_it_was_known_then(self):
        self.rows = [meeting('known', -1, 'Visit Ann Poel'), meeting('later', -1, 'Visit Ben Cole', made=0), meeting('moved', -1, 'Visit Cara Lund', changed=0)] + [mail(f'm{n}', 1 + n, 'See you', NAMES[n]) for n in range(6)]
        self.keep()
        got = self.look('came', at(9), at(1, 8), [], [], True)
        self.assertEqual(['Visit Ann Poel'], [e['title'] for e in got])

    def test_work_that_starts_on_the_other_side_is_left_and_no_model_reads_it(self):
        self.orders(account='wa', who='Mum')
        self.keep()
        self.assertEqual('elsewhere', self.run_it()['why'])
        self.assertEqual([], self.asked)

    def test_each_newest_time_starts_from_the_message_as_live_and_never_shows_what_they_wrote(self):
        self.orders()
        self.keep()
        made = self.run_it()
        self.assertEqual(['elsewhere', True], [made['procedure']['source']['mode'], made['result']['good']])
        replays = [p for p in self.asked if 'this is all there is' in p]
        self.assertTrue(replays)
        for prompt in replays:
            self.assertNotIn('Is that right?', prompt.split('this is all there is:')[1])
        self.assertEqual('answer', made['how'])  # takeover_offer.plan makes a trigger of it
        self.assertIn(self.ids['b0'], [i for e in made['examples'] for i in e['moment']['events']])

    def test_a_start_that_nobody_noticed_is_a_miss_and_one_followed_by_nothing_was_left_alone(self):
        self.orders()
        self.rows += [chat('tease', 5, 'Ann Poel wants 99 oak chairs, just kidding', hour=16)]
        self.keep()
        made = self.run_it()
        self.assertIn('would_write', [e['verdict']['what'] for e in made['examples']])
        self.assertEqual(1, made['result']['of'] - made['result']['same'])

    def test_one_message_about_two_customers_makes_two(self):
        did = [{'id': 1, 'at': at(2), 'to': 'Ann Poel <ann@buyer.example>'}, {'id': 2, 'at': at(2, 13), 'to': 'Ben Cole <ben@buyer.example>'}]
        drafts = [{'do': True, 'to': 'Ben Cole', 'why': ''}, {'do': True, 'to': 'ann@buyer.example', 'why': ''}]
        pairs = sources._paired({'id': 9, 'at': at(2), 'events': [9]}, did, drafts)
        self.assertEqual([(1, 'ann@buyer.example'), (2, 'Ben Cole')], [(m['did']['id'], r['to']) for m, r in pairs])
        extra = sources._paired({'id': 9, 'at': at(2), 'events': [9]}, did[:1], drafts)
        self.assertEqual([1, None], [m['did'] and m['did']['id'] for m, _ in extra])

    def test_a_yes_starts_from_that_same_message(self):
        self.orders()
        self.keep()
        made = self.run_it()
        with self.store.connect() as db:
            plan = offer.plan(db, self.kind, {**made, 'learned': made['procedure']}, CONFIG['accounts'], NOW, 'work')
            row = db.execute('SELECT * FROM events WHERE id=?', (self.ids['b0'],)).fetchone()
        self.assertTrue(triggers.passes(plan['trigger'], row, []))
        self.assertEqual(['work:harbor'], plan['trigger']['areas'])

    def test_what_the_routine_would_never_look_at_starts_nothing_in_the_test_either(self):
        self.orders()
        self.rows[0]['metadata']['routine'] = 'r1'  # The Machine's own notice
        self.keep()
        self.assertEqual([self.ids['b1']], self.look('passes', 'a colleague says that a customer wants chairs', '', [self.ids['b0'], self.ids['b1'], self.ids['m0']]))

    def test_the_messages_that_started_it_are_kept_as_numbers_only(self):
        self.orders()
        self.keep()
        self.assertNotIn('oak chairs for', json.dumps(self.run_it()['procedure']['source']))

    def test_most_times_need_a_start(self):
        c = {'id': 1, 'at': at(3), 'place': 'sl:D1', 'calendar': False, 'score': 9}
        m = {'at': at(2), 'did': {'at': at(2)}}
        self.assertIsNone(sources.regular([(m, [c])] * 3 + [(m, [])] * 3, 'new'))
        self.assertEqual({'mode': 'elsewhere', 'places': ['sl:D1']}, sources.regular([(m, [c])] * 5 + [(m, [])], 'new'))
        cal = [({'at': at(n + 1), 'did': {'at': at(n + 1)}}, [{'id': n, 'at': at(n), 'place': 'calendar.event', 'calendar': True, 'score': 9}]) for n in range(5)]
        self.assertEqual({'mode': 'calendar', 'places': [], 'before': -1}, sources.regular(cal, 'new'))


if __name__ == '__main__':
    unittest.main()
