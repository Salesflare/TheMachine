"""Inbox Cleanup (flag `inbox_cleanup`; machine/routines/inbox_cleanup.py, machine/app/inbox_cleanup.py,
docs/help/routines.md#inbox-cleanup): one routine with a switch per function in place of Newsletter cleanup and Spam
cleanup, and one lasting to-do for every mailbox. Nothing happens before the owner's press; Undo takes it back, except
an unsubscribe. Made-up mail and stand-in mailboxes only; nothing is sent."""
import json
import unittest
from unittest.mock import patch

import test_mail_cleanup as mail_tests
from test_mail_cleanup import stamp
from machine.app.inbox_cleanup import InboxCleanupTemplate
from machine.routines import inbox_cleanup as rules
from machine.routines import mail_cleanup as mc
from machine.routines import offers

MAIL = [{'id': 'w', 'email': 'owner@acme.example', 'boundary': 'work:acme.example'},
        {'id': 'p', 'email': 'owner@home.example', 'boundary': 'personal'}]
CLICK = {'one_click': 'https://news.example/u'}


class Stage(unittest.TestCase):
    """The stand-ins of test_mail_cleanup, with two mailboxes and the flag on."""
    gateway, act, mail, view, runs, add = (getattr(mail_tests.Cleanup, name) for name in ('gateway', 'act', 'mail', 'view', 'runs', 'add'))
    FLAG = True

    def setUp(self):
        mail_tests.Cleanup.setUp(self)
        self.app.config['accounts'] = self.store.accounts = [dict(x) for x in MAIL]
        self.flag(self.FLAG)
        self.unmarked, self.unmark_fails = [], False
        for name, value in (('cleanup_can_mark', lambda s, account: self.marks), ('cleanup_mark', lambda s, account, item: self.mark(item)),
                            ('cleanup_unmark', lambda s, account, item: self.unmark(item))):
            p = patch.object(InboxCleanupTemplate, name, value); p.start(); self.addCleanup(p.stop)
        self.inbox = self.app.template('inbox')

    def flag(self, on):
        self.app.config['inbox_cleanup'] = on
        self.store.config = self.app.config

    def mark(self, item):
        self.moved.append(item['message'])
        return 'done', None, None

    def unmark(self, item):
        if self.unmark_fails:
            raise OSError('no answer')
        self.unmarked.append(item['message'])

    def news(self, name, n=1, account='w', new=False, **meta):
        for i in range(n):
            last = self.mail(f'{name} <news@{name.lower()}.example>', f'{name} issue {i}', hours_ago=0 if new else 3 + i, account=account,
                             labels=['INBOX', 'UNREAD'], list_id=f'<{name.lower()}.example>', **meta)
        self.ways[last] = CLICK
        for i in range(self.n):
            self.ways.setdefault(f'm{i + 1}', CLICK)

    def pitch(self, message):
        """The model finds this mail to be spam."""
        with self.store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', (message,)).fetchone()[0]
        self.reply = json.dumps({'spam': [{'event_id': event, 'why': 'Cold pitch'}]})

    def todos(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT * FROM suggestions WHERE dedupe_key LIKE 'inbox-cleanup:%' ORDER BY created_at,rowid")]

    def step(self):
        self.inbox.inbox_move_over()

    def rows(self, sid):
        return self.view(sid)[1]['cleanup']

    def listed(self):
        return {r['template']: r for r in self.app.routines_view()['routines']}

    def states(self):
        with self.store.connect() as db:
            return {r['origin'].partition(':')[2]: r['state'] for r in db.execute('SELECT origin,state FROM routines')}

    def switches(self):
        with self.store.connect() as db:
            return {k for k, v in rules.switches(db).items() if v}

    def clean(self, sid, **picks):
        return self.act('inbox_clean', suggestion_id=sid, picks={k.lstrip('n'): v for k, v in picks.items()})

    def again(self):
        with self.store.connect() as db:
            rid = db.execute("SELECT id FROM routines WHERE origin='template:inbox'").fetchone()[0]
        self.act('routine_run_now', id=rid)
        self.app.routines_step()


class OneTodo(Stage):
    def test_one_quiet_todo_under_personal_for_every_mailbox(self):
        self.news('Garden', 3)
        self.news('Boats', 1, account='p')
        self.add('inbox')
        [todo] = self.todos()
        self.assertEqual((todo['title'], todo['area']), ('Inbox Cleanup: 2 suggestions', 'personal'))
        got = {i['from']: i for i in self.rows(todo['id'])['items']}
        self.assertEqual({k: (i['fn'], i['area'], i['pick'], i['why']) for k, i in got.items()},
                         {'Garden': ('newsletters', 'work', 'go', 'Never opened, 3 this month'), 'Boats': ('newsletters', 'personal', 'go', 'Not opened')})
        with self.store.connect() as db:
            self.assertTrue(mc.is_cleanup(db, todo['id']))  # quiet: no buzz and no push

    def test_a_newsletter_the_owner_reads_comes_with_keep_picked(self):
        for i in range(3):
            m = self.mail('Boats <news@boats.example>', f'Boats {i}', list_id='<boats.example>')
            self.ways[m] = CLICK
        self.add('inbox')
        [row] = self.rows(self.todos()[0]['id'])['items']
        self.assertEqual((row['pick'], row['why']), ('keep', 'Opened 3 of 3 this month'))

    def test_new_finds_join_and_a_settled_one_closes(self):
        self.news('Garden')
        self.add('inbox')
        sid = self.todos()[0]['id']
        self.news('Boats', new=True)
        self.again()
        self.assertEqual([t['title'] for t in self.todos()], ['Inbox Cleanup: 2 suggestions'])
        out = self.clean(sid, n0='go', n1='keep')
        self.assertEqual((out['n'], out['unsubscribes'], len(self.clicked)), (1, 1, 1))
        self.assertEqual(self.todos()[0]['status'], 'completed')
        self.news('Trains', new=True)
        self.again()
        self.assertEqual([t['status'] for t in self.todos()], ['completed', 'pending'])  # the next find: a new one, never the settled senders
        self.assertEqual([i['from'] for i in self.rows(self.todos()[1]['id'])['items']], ['Trains'])

    def test_more_than_fits_waits_behind_and_follows(self):
        for i in range(mc.MAX_ITEMS + 4):
            self.news(f'List{i}')
        self.add('inbox')
        [todo] = self.todos()
        got = self.rows(todo['id'])
        self.assertEqual((len(got['items']), got['more'], todo['title']), (mc.MAX_ITEMS, 4, f'Inbox Cleanup: {mc.MAX_ITEMS + 4} suggestions'))
        self.clean(todo['id'], **{f'n{i["n"]}': 'keep' for i in got['items']})
        got = self.rows(todo['id'])
        self.assertEqual((len(got['items']), got['more'], self.todos()[0]['title']), (4, 0, 'Inbox Cleanup: 4 suggestions'))
        self.assertEqual(self.todos()[0]['status'], 'pending')

    def test_spam_asks_the_model_at_most_so_often_a_day(self):
        self.marks = True
        self.add('inbox')
        for i in range(rules.CALLS['spam'] + 3):
            self.pitch(self.mail(f'Pat {i} <pat{i}@pitch{i}.example>', 'Grow fast', hours_ago=0))
            self.again()
        self.assertEqual(len(self.asked), rules.CALLS['spam'])
        self.now = self.now.replace(day=10)
        self.again()  # what was left waits for the next day, and is read then
        self.assertEqual(len(self.asked), rules.CALLS['spam'] + 1)

    def test_only_the_owner_and_nothing_before_the_press(self):
        self.news('Garden')
        self.add('inbox')
        sid = self.todos()[0]['id']
        self.assertEqual((self.clicked, self.moved), ([], []))
        for name, args in (('inbox_clean', {'suggestion_id': sid, 'picks': {'0': 'go'}}), ('inbox_undo', {'suggestion_id': sid, 'batch': 'x'}),
                           ('inbox_switch', {'fn': 'spam', 'on': False}), ('inbox_move', {'id': 'x'})):
            with self.assertRaises(ValueError):
                self.act(name, owner=False, **args)


class Undo(Stage):
    def spam_and_news(self):
        self.marks = True
        self.news('Garden')
        self.news('Boats')
        self.pitch(self.mail('Pat <pat@pitch.example>', 'Grow fast'))
        self.add('inbox')
        sid = self.todos()[0]['id']
        return sid, {i['from']: f'n{i["n"]}' for i in self.rows(sid)['items']}

    def test_undo_brings_all_back_but_an_unsubscribe(self):
        sid, n = self.spam_and_news()
        out = self.clean(sid, **{n['Pat']: 'go', n['Garden']: 'go', n['Boats']: 'keep'})
        self.assertEqual((len(self.moved), len(self.clicked), self.todos()[0]['status']), (1, 1, 'completed'))
        self.assertEqual(self.rows(sid)['undo'], out['batch'])
        self.act('inbox_undo', suggestion_id=sid, batch=out['batch'])
        self.assertEqual(self.unmarked, self.moved)
        self.assertEqual({i['from']: i['state'] for i in self.rows(sid)['items'] if i['state'] == 'open'}, {'Pat': 'open', 'Boats': 'open'})
        self.assertEqual((self.todos()[0]['status'], self.todos()[0]['title']), ('pending', 'Inbox Cleanup: 2 suggestions'))
        with self.store.connect() as db:  # and what was remembered of them
            self.assertEqual([r[0] for r in db.execute('SELECT address FROM mail_cleanup_senders')], ['news@garden.example'])
            self.assertFalse(db.execute('SELECT 1 FROM mail_cleanup_spam').fetchone())
        with self.assertRaises(ValueError):
            self.act('inbox_undo', suggestion_id=sid, batch=out['batch'])

    def test_no_undo_when_only_unsubscribes_went(self):
        self.news('Garden')
        self.add('inbox')
        sid = self.todos()[0]['id']
        self.clean(sid, n0='go')
        self.assertIsNone(self.rows(sid)['undo'])

    def test_an_undo_the_mailbox_did_not_answer_is_tried_again(self):
        sid, n = self.spam_and_news()
        out = self.clean(sid, **{n['Pat']: 'go'})
        self.unmark_fails = True
        self.act('inbox_undo', suggestion_id=sid, batch=out['batch'])
        self.assertEqual({i['from']: i['state'] for i in self.rows(sid)['items']}['Pat'], 'working')
        self.unmark_fails = False
        with patch.object(rules, 'AGAIN', -rules.AGAIN):
            self.inbox.inbox_resume()
        self.assertEqual((len(self.unmarked), {i['from']: i['state'] for i in self.rows(sid)['items']}['Pat']), (1, 'open'))

    def test_a_cut_off_unsubscribe_is_never_sent_again(self):
        self.news('Garden')
        self.news('Boats')
        self.add('inbox')
        sid = self.todos()[0]['id']
        with patch.object(InboxCleanupTemplate, 'inbox_spawn', lambda s, work: None):  # the service stopped right after the press
            self.clean(sid, n0='go', n1='go')
        with self.store.connect() as db:
            rules.begin(db, sid, 0, stamp(1))
            db.execute('UPDATE mail_cleanup_items SET updated_at=?', (stamp(1),))
        self.inbox.inbox_resume()
        with self.store.connect() as db:
            self.assertEqual([r['state'] for r in mc.items_of(db, sid).values()], ['unknown', 'done'])
        self.assertEqual(len(self.clicked), 1)


class MovingOver(Stage):
    FLAG = False

    def old(self, *keys):
        for key in keys:
            self.add(key)

    def test_unedited_routines_become_one_and_come_back(self):
        self.marks = True
        self.old('newsletters', 'spam')
        self.flag(True); self.step()
        self.assertEqual(self.states(), {'newsletters': 'paused', 'spam': 'paused', 'inbox': 'on'})
        self.assertEqual((set(self.listed()), self.switches()), ({'inbox'}, {'spam', 'newsletters'}))
        self.flag(False); self.step()
        self.assertEqual(self.states(), {'newsletters': 'on', 'spam': 'on', 'inbox': 'paused'})
        self.assertEqual(set(self.listed()), {'newsletters', 'spam'})
        self.flag(True); self.step()
        self.assertEqual(self.states(), {'newsletters': 'paused', 'spam': 'paused', 'inbox': 'on'})

    def test_only_their_own_switches(self):
        self.old('newsletters')
        self.flag(True); self.step()
        self.assertEqual(self.switches(), {'newsletters'})
        self.act('inbox_switch', fn='newsletters', on=False)
        self.act('inbox_switch', fn='spam', on=True)
        self.flag(False); self.step()
        self.assertEqual(self.states()['newsletters'], 'paused')  # turned off meanwhile: it stays off
        self.assertNotIn('spam', self.states())  # never made by a flag

    def test_paused_stays_paused_and_stopped_stays_stopped(self):
        self.old('newsletters', 'spam')
        ids = {k: r['id'] for k, r in self.listed().items()}
        self.act('routine_state', id=ids['newsletters'], to='pause')
        self.act('routine_state', id=ids['spam'], to='stop')
        self.flag(True); self.step()
        self.assertEqual((self.states()['inbox'], self.switches()), ('paused', {'newsletters'}))
        self.flag(False); self.step()
        self.assertEqual((self.states()['newsletters'], self.states()['spam']), ('paused', 'stopped'))

    def test_nothing_there_makes_nothing(self):
        self.flag(True); self.step()
        self.assertEqual(self.states(), {})

    def test_an_edited_one_is_left_alone_with_an_offer(self):
        self.old('newsletters')
        rid = self.listed()['newsletters']['id']
        self.act('routine_edit', id=rid, words='Every morning, list the newsletters about boats and planes that came in')
        self.flag(True); self.step()
        self.assertEqual((self.states(), self.listed()['newsletters'].get('move_over')), ({'newsletters': 'on'}, True))
        self.act('inbox_move', id=rid)
        self.assertEqual((self.states(), self.switches()), ({'newsletters': 'paused', 'inbox': 'on'}, {'newsletters'}))
        self.flag(False); self.step()
        self.assertEqual(self.states()['newsletters'], 'on')

    def test_choices_stay_and_an_open_todo_is_not_suggested_twice(self):
        self.news('Garden')
        self.news('Boats')
        self.old('newsletters')
        with self.store.connect() as db:
            sid = db.execute("SELECT id FROM suggestions WHERE dedupe_key LIKE 'routine-cleanup:%'").fetchone()[0]
        [first, second] = self.view(sid)[1]['cleanup']['items']
        self.act('routine_cleanup', suggestion_id=sid, picks={str(first['n']): 'keep'})
        self.flag(True); self.step()
        self.news('Garden', new=True); self.news('Boats', new=True); self.news('Trains', new=True)
        self.again()
        self.assertEqual([i['from'] for i in self.rows(self.todos()[0]['id'])['items']], ['Trains'])
        self.act('routine_cleanup', suggestion_id=sid, picks={str(second['n']): 'keep'})  # the old one finishes as it was
        self.assertEqual(self.view(sid)[0]['status'], 'completed')

    def test_offers_and_templates_follow(self):
        with self.store.connect() as db:
            offers.ensure(db)
            db.execute("INSERT INTO routine_offers(key,status,n,created_at,updated_at) VALUES('newsletters','open',30,?,?)", (stamp(1), stamp(1)))
            before = offers.view(db, self.app.config)
        self.assertEqual({t['key'] for t in self.app.routines_view()['templates']} & {'inbox', 'newsletters', 'spam'}, {'newsletters', 'spam'})
        self.flag(True); self.step()
        with self.store.connect() as db:
            after = offers.view(db, self.app.config)
        self.assertEqual((before['name'], after['name'], after['inbox']), ('Newsletter cleanup', 'Inbox Cleanup', True))
        self.assertEqual({t['key'] for t in self.app.routines_view()['templates']} & {'inbox', 'newsletters', 'spam'}, {'inbox'})
        self.act('routine_offer', key='newsletters', choice='yes')
        self.assertEqual((self.switches(), self.states()), ({'newsletters'}, {'inbox': 'on'}))
        with self.store.connect() as db:
            self.assertTrue(offers.had(db, 'spam'))


class Switches(Stage):
    def test_what_a_mailbox_cannot_do_is_said(self):
        self.add('inbox')
        self.inbox.inbox_can()
        got = {s['fn']: s for s in self.listed()['inbox']['switches']}
        self.assertEqual((got['spam']['can'], got['spam']['not_in'], got['newsletters']['can']), (False, ['owner@acme.example', 'owner@home.example'], True))

    def test_flag_off_changes_nothing(self):
        self.flag(False)
        self.assertNotIn('inbox', {t['key'] for t in self.app.routines_view()['templates']})
        with self.assertRaises(ValueError):
            self.act('routine_template', key='inbox')


if __name__ == '__main__':
    unittest.main()
