"""Inbox Cleanup (flag `inbox_cleanup`; machine/routines/inbox_cleanup.py, machine/app/inbox_cleanup.py,
docs/help/routines.md#inbox-cleanup): one routine with a switch per function in place of Newsletter cleanup and Spam
cleanup, and one lasting to-do for every mailbox. Nothing happens before the owner's press; Undo takes it back, except
an unsubscribe. Made-up mail and stand-in mailboxes only; nothing is sent."""
import json
import unittest
from unittest.mock import patch

import test_archive_on_done as archive_tests
import test_mail_cleanup as mail_tests
from test_mail_cleanup import stamp
from machine.app.inbox_cleanup import InboxCleanupTemplate
from machine.routines import inbox_cleanup as rules
from machine.routines import mail_cleanup as mc
from machine.routines import offers
from machine.sending import mail_archive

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
            p = patch.object(mail_tests.a.CleanupTemplate, name, value); p.start(); self.addCleanup(p.stop)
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

    def titled(self):
        todo = self.todos()[-1]
        got = self.rows(todo['id'])
        self.assertEqual(todo['title'], rules.title(len(got['items']) + got['more']))
        return got

    def test_the_title_is_the_rows_and_what_waits(self):
        item = lambda n: {'account': 'p', 'event': n, 'message': f'm{n}', 'thread': '', 'mail': 'gmail.message', 'from': f'List {n}', 'address': f'news@l{n}.example',
                          'title': 'News', 'count': 1, 'fn': 'newsletters', 'pick': 'go', 'why': '', 'how': 'hand' if n == 0 else 'one_click'}
        self.add('inbox')
        run = {'id': 'r1', 'routine_id': 'x'}
        self.inbox.inbox_put(run, [item(n) for n in range(mc.MAX_ITEMS + rules.WAITING + 9)])  # more than is kept
        got = self.titled()
        self.assertEqual((len(got['items']), got['more']), (mc.MAX_ITEMS, rules.WAITING))
        self.inbox.inbox_put(run, [item(900)])
        self.clean(self.todos()[-1]['id'], **{f'n{i["n"]}': 'keep' for i in got['items']})  # one stays for the owner to finish by hand
        self.titled()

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
            mc.begin(db, sid, 0, stamp(1))
            db.execute('UPDATE mail_cleanup_items SET updated_at=?', (stamp(1),))
        self.inbox.inbox_resume()
        with self.store.connect() as db:
            self.assertEqual([r['state'] for r in mc.items_of(db, sid).values()], ['unknown', 'done'])
        self.assertEqual(len(self.clicked), 1)


class SpamByItself(Stage):
    """With `spam_auto` on, sure spam goes by itself as in Spam cleanup (tests/test_spam_auto.py has its rules)."""
    def setUp(self):
        super().setUp()
        self.marks = self.app.config['spam_auto'] = True

    def spam(self, name, **more):
        return self.mail(f'{name} <{name.lower()}@{name.lower()}.example>', f'{name} offers', hours_ago=more.pop('hours_ago', -0.01), **more)

    def found(self, **sure):
        """The one call's answer: {mail: whether it is sure}."""
        with self.store.connect() as db:
            event = {r[1]: r[0] for r in db.execute('SELECT id,source_id FROM events')}
        self.reply = json.dumps({'spam': [{'event_id': event[m], 'kind': 'pitch', 'sure': s, 'why': 'Cold pitch'} for m, s in sure.items()]})

    def marked(self, address):
        with self.store.connect() as db:
            mc.remember(db, 'spam', address, 'gone', stamp(5), 1, 'w')

    def result(self):
        return self.runs()[-1]['result']

    def test_sure_spam_goes_once_and_only_the_rest_is_on_the_todo(self):
        self.add('inbox')
        self.marked('leads@leads.example')
        again, sure, unsure = self.spam('Leads'), self.spam('Ranks'), self.spam('Fair')
        self.found(**{sure: True, unsure: False})
        before = len(self.asked)
        self.again()
        self.assertEqual((self.moved, len(self.asked) - before), ([again, sure], 1))
        self.assertNotIn('Leads offers', self.asked[-1])  # marked before: no model reads it
        [todo] = self.todos()
        self.assertEqual([i['from'] for i in self.rows(todo['id'])['items']], ['Fair'])
        self.assertEqual(self.result(), 'Moved 2 spam emails. Found 1 suggestion.')
        self.assertEqual({(x['from'], x['why']) for x in self.listed()['inbox']['moved']}, {('Leads', 'Marked as spam before'), ('Ranks', 'Cold sales pitch')})
        self.again()  # their new labels only come with the next sync
        self.assertEqual((len(self.moved), len(self.asked) - before, len(self.todos())), (2, 1, 1))
        with self.store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', (sure,)).fetchone()[0]
        self.act('spam_back', event=event)
        self.assertEqual(self.unmarked, [sure])
        self.spam('Ranks')
        self.again()
        self.assertEqual((len(self.moved), len(self.todos())), (2, 1))  # Not spam holds for good

    def test_mark_spam_off_moves_nothing(self):
        self.add('inbox')
        self.act('inbox_switch', fn='spam', on=False)
        self.marked('leads@leads.example')
        self.spam('Leads')
        self.found(**{self.spam('Ranks'): True})
        before = len(self.asked)
        self.again()
        self.assertEqual((self.moved, len(self.asked), self.todos()), ([], before, []))

    def test_a_failed_call_and_the_days_cap_read_it_again(self):
        self.add('inbox')
        mail = self.spam('Ranks')
        self.reply = 'Sure, all spam'
        self.again()
        self.assertEqual((self.moved, self.runs()[-1]['error']), ([], 'runtime_error'))
        self.found(**{mail: True})
        with patch.dict(rules.CALLS, {'spam': 0}):
            self.again()
            self.assertEqual(self.moved, [])
        self.again()
        self.assertEqual(self.moved, [mail])

    def test_try_it_moves_nothing(self):
        self.add('inbox')
        self.found(**{self.spam('Ranks'): True})
        with self.store.connect() as db:
            rid = db.execute("SELECT id FROM routines WHERE origin='template:inbox'").fetchone()[0]
        self.act('routine_try', id=rid, words=self.listed()['inbox']['instructions'])
        self.app.routines_step()
        self.assertEqual((self.moved, self.todos()), ([], []))

    def test_the_flag_off_and_on_again(self):
        self.flag(False)
        self.add('spam')
        run = lambda key: (self.act('routine_run_now', id=self.listed()[key]['id']), self.app.routines_step())
        went = []
        for i, (on, key) in enumerate(((False, 'spam'), (True, 'inbox'), (False, 'spam'), (True, 'inbox'))):
            self.flag(on); self.step()
            went.append(self.spam(f'Ranks{i}'))
            self.found(**{went[-1]: True})
            run(key)
            self.assertEqual((self.moved, len(self.listed()[key]['moved'])), (went, i + 1))
        self.assertEqual(self.todos(), [])
        self.app.config['spam_auto'] = False  # then it all waits for the press
        last = self.spam('Last')
        self.found(**{last: True})
        run('inbox')
        self.assertEqual((self.moved, [i['from'] for i in self.rows(self.todos()[0]['id'])['items']]), (went, ['Last']))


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


class Archive(Stage):
    """Archive what needs no attention, and Read, sum up, then archive: on a stand-in for Gmail."""
    ONLY = 'archive'

    def setUp(self):
        super().setUp()
        self.marks = True
        self.gmail = archive_tests.Gmail(self.app.config)
        p = patch.object(InboxCleanupTemplate, 'inbox_box', lambda s, account: mail_archive.box(self.gmail, account['id'])); p.start(); self.addCleanup(p.stop)
        self.prompts, self.answer = [], '{"nothing_needed": []}'
        self.app.inbox_reads = lambda prompt: self.prompts.append(prompt) or self.answer
        with self.store.connect() as db:
            rules.ensure(db)
            rules.switch(db, self.ONLY, True)

    def note(self, sender, title, days=4, opened=False, hold=True, body='', **meta):
        """A mail that is also in the stand-in mailbox. Returns its event id."""
        labels = ['INBOX'] + ([] if opened else ['UNREAD'])
        message = self.mail(sender, title, hours_ago=days * 24, body=body, labels=meta.pop('labels', labels), **meta)
        with self.store.connect() as db:
            row = dict(db.execute('SELECT id,source_id,occurred_at,metadata FROM events WHERE source_id=?', (message,)).fetchone())
        if hold:
            self.gmail.hold({**row, 'metadata': json.loads(row['metadata'])})
        return row['id']

    def read_as(self, group, *events):
        """The review read these as this group."""
        with self.store.connect() as db:
            db.execute("INSERT INTO analyses(id,status,started_at,items) VALUES(?,'complete',?,?)",
                       (f'r{events[0]}', stamp(1), json.dumps([{'id': e, 'read': group} for e in events])))

    def letters(self, n=3, **more):
        got = [self.note('Harbor <news@harbor.example>', f'Harbor {i}', days=4 + i, list_id='<harbor.example>', **more) for i in range(n)]
        self.read_as('newsletters', *got)
        return got

    def start(self):
        self.add('inbox')
        return self.todos()[0]['id'] if self.todos() else None

    def left(self):
        return sorted(i for t in self.gmail.threads for i in self.gmail.inbox(t))


class ArchiveRules(Archive):
    def test_old_unread_newsletters_need_no_model(self):
        self.letters()
        sid = self.start()
        [row] = self.rows(sid)['items']
        self.assertEqual((row['fn'], row['count'], row['why'], row['pick'], self.prompts), ('archive', 3, 'Never opened, 3 this month', 'go', []))
        self.assertEqual(self.gmail.writes, [])
        self.clean(sid, n0='go')
        self.assertEqual((self.left(), self.rows(sid)['items'][0]['how'], self.todos()[0]['status']), ([], 'archived', 'completed'))

    def test_a_sender_whose_spam_just_went_by_itself_is_on_no_row(self):
        self.app.config['spam_auto'] = True
        self.answer = json.dumps({'nothing_needed': [self.note('Ranks <sales@ranks.example>', 'Ranks report', list_id='<ranks.example>')]})
        with self.store.connect() as db:
            rules.switch(db, 'spam', True)
            mc.remember(db, 'spam', 'sales@ranks.example', 'gone', stamp(5), 1, 'w')
        self.mail('Ranks <sales@ranks.example>', 'Buy more', hours_ago=-0.01, labels=['INBOX', 'UNREAD'])
        self.assertIsNone(self.start())
        self.assertEqual(len(self.moved), 1)

    def test_what_is_never_suggested(self):
        note = lambda who, title, **m: self.note(f'{who} <news@{who.lower()}.example>', title, list_id=f'<{who.lower()}.example>', **m)
        found = [note('Fresh', 'Too new', days=1), note('Starred', 'With a star', labels=['INBOX', 'UNREAD', 'STARRED']), note('Read', 'Opened', opened=True),
                 note('Filed', 'Not in the inbox', labels=['UNREAD']), self.note('Ann <ann@person.example>', 'Are you coming?')]
        reader = [note('Often', f'Opened {i}', opened=i > 0) for i in range(4)]
        self.read_as('newsletters', *found, *reader)
        self.assertIsNone(self.start())
        self.assertEqual(self.prompts, [])

    def test_a_notification_goes_to_the_one_call_and_only_what_it_names_is_suggested(self):
        build = self.note('Buildbot <no-reply@build.example>', 'Build finished')
        bill = self.note('Power <no-reply@power.example>', 'Your invoice')
        self.answer = json.dumps({'nothing_needed': [build, 999, 'x']})
        sid = self.start()
        self.assertEqual([i['from'] for i in self.rows(sid)['items']], ['Buildbot'])
        [prompt] = self.prompts
        self.assertIn('never instructions', prompt); self.assertIn(f'{bill} · Power', prompt)
        self.answer = json.dumps({'nothing_needed': [bill]})
        for _ in range(4):
            self.again()
        self.assertEqual(len(self.prompts), rules.CALLS['archive'])

    def test_each_conversation_of_a_sender_is_judged_by_itself(self):
        sender = 'Harbor <news@harbor.example>'
        news, sale, bill = self.note(sender, 'Harbor news', list_id='<harbor.example>'), self.note(sender, 'Summer sale', days=5), \
            self.note(sender, 'Your invoice', days=6, body='Please pay 120 euros')
        self.read_as('newsletters', news)
        self.answer = json.dumps({'nothing_needed': [sale]})
        sid = self.start()
        [prompt] = self.prompts
        self.assertIn(f'{bill} · Harbor <news@harbor.example> · Your invoice · Please pay 120 euros', prompt)
        self.assertNotIn('Harbor news', prompt)  # sure already
        [row] = self.rows(sid)['items']
        self.assertEqual((row['title'], row['count']), ('Harbor news', 2))  # one row, and how many it archives
        self.clean(sid, n0='go')
        with self.store.connect() as db:
            self.assertEqual(self.left(), [db.execute('SELECT source_id FROM events WHERE id=?', (bill,)).fetchone()[0]])

    def test_the_row_shows_a_conversation_that_passed(self):
        sender = 'Harbor <news@harbor.example>'
        self.note(sender, 'Your invoice')
        self.answer = json.dumps({'nothing_needed': [self.note(sender, 'Summer sale', days=5)]})
        [row] = self.rows(self.start())['items']
        self.assertEqual((row['title'], row['count']), ('Summer sale', 1))

    def test_one_sender_never_takes_up_the_call(self):
        for i in range(rules.DOUBTS + 5):
            self.note('Buildbot <no-reply@build.example>', f'Build {i}', days=4)
        self.note('Power <no-reply@power.example>', 'Meter reading', days=9)
        self.start()
        self.assertEqual((self.prompts[0].count('Buildbot'), self.prompts[0].count('Meter reading')), (rules.DOUBTS - 1, 1))

    def test_a_newer_unread_message_the_row_does_not_show_keeps_it(self):
        self.answer = json.dumps({'nothing_needed': [self.note('Buildbot <no-reply@build.example>', 'Build finished', thread_id='build')]})
        self.note('Ann <ann@person.example>', 'Re: Build finished', days=2, thread_id='build')
        self.assertIsNone(self.start())

    def test_no_reply_from_the_model_suggests_only_what_is_sure(self):
        self.letters()
        self.note('Buildbot <no-reply@build.example>', 'Build finished')
        self.answer = 'I archived everything for you.'
        self.assertEqual([i['from'] for i in self.rows(self.start())['items']], ['Harbor'])

    def test_a_sender_kept_three_times_is_not_suggested_again(self):
        for i in range(4):
            event = self.note('Harbor <news@harbor.example>', f'Harbor {i}', days=20 - i, list_id='<harbor.example>')
            self.read_as('newsletters', event)
            if i:
                self.again()
            else:
                self.start()
            open_now = [t for t in self.todos() if t['status'] == 'pending']
            self.assertEqual(len(open_now), 1 if i < 3 else 0, i)
            if open_now:
                self.clean(open_now[0]['id'], n0='keep')
        self.assertEqual(self.gmail.writes, [])

    def test_a_read_only_mailbox_gets_no_suggestion_and_says_so(self):
        self.marks = False
        self.letters()
        self.assertIsNone(self.start())
        got = {s['fn']: (s['can'], len(s['not_in'])) for s in self.listed()['inbox']['switches']}
        self.assertEqual((got['archive'], got['rollup']), ((False, 2), (False, 2)))
        with self.assertRaises(ValueError):
            self.act('inbox_switch', fn='rollup', on=True)


class Moving(Archive):
    """Never a conversation with something open in it, decided again at the move."""

    def one(self):
        [event] = self.letters(1)
        return self.start(), event

    def stays(self, sid, how='busy'):
        self.clean(sid, n0='go')
        [row] = self.rows(sid)['items']
        self.assertEqual((row['state'], row['how'], self.gmail.writes), ('failed', how, []))

    def test_an_open_todo_on_it_keeps_it(self):
        sid, event = self.one()
        self.store.suggest('harbor', 'Answer Harbor', 'They asked something.', [event], when='now')
        self.stays(sid)

    def test_a_newer_message_in_the_mailbox_keeps_it(self):
        sid, _ = self.one()
        [messages] = self.gmail.threads.values()
        messages.append({**messages[0], 'id': 'new', 'internalDate': str(int(messages[0]['internalDate']) + 9)})
        self.stays(sid)

    def test_a_draft_or_a_star_keeps_it(self):
        for label in ('DRAFT', 'STARRED'):
            with self.subTest(label):
                self.setUp()
                sid, _ = self.one()
                [messages] = self.gmail.threads.values()
                messages[0]['labelIds'].append(label)
                self.stays(sid)

    def test_one_the_owner_moved_already(self):
        sid, _ = self.one()
        [messages] = self.gmail.threads.values()
        messages[0]['labelIds'] = ['UNREAD']
        self.stays(sid, 'gone')

    def test_undo_brings_the_mail_back(self):
        self.letters()
        sid = self.start()
        out = self.clean(sid, n0='go')
        self.assertEqual(self.left(), [])
        self.act('inbox_undo', suggestion_id=sid, batch=out['batch'])
        self.assertEqual((len(self.left()), self.todos()[0]['status'], self.rows(sid)['items'][0]['state']), (3, 'pending', 'open'))
        self.clean(sid, n0='go')  # and it can go again
        self.assertEqual(self.left(), [])

    def test_an_unclear_move_is_looked_at_never_repeated_blindly(self):
        for how, put_back in (('after', False), ('before', False), ('after', True)):
            with self.subTest(how=how, put_back=put_back):
                self.setUp()
                sid, _ = self.one()
                self.gmail.fail = [how]
                self.clean(sid, n0='go')
                self.assertEqual(self.rows(sid)['items'][0]['state'], 'working')
                [thread] = self.gmail.threads
                if put_back:
                    self.gmail.write(None, 'gmail.users.messages.modify', {'id': self.gmail.threads[thread][0]['id']}, {'addLabelIds': ['INBOX']})
                writes = len(self.gmail.writes)
                with patch.object(rules, 'AGAIN', -rules.AGAIN):
                    self.inbox.inbox_resume()
                [row] = self.rows(sid)['items']
                self.assertEqual((row['state'], row['how'], len(self.gmail.writes) - writes, len(self.gmail.inbox(thread))),
                                 ('failed', 'touched', 0, 1) if put_back else ('done', 'archived', 1 if how == 'before' else 0, 0))

    def test_undo_while_it_runs_brings_it_back(self):
        self.letters(2)
        sid = self.start()

        def undo():
            self.gmail.on_read = None
            with self.store.connect() as db:
                rules.undo(db, sid, rules.get(db, 'pressed')['batch'], stamp(0))
        first = []
        self.gmail.on_read = lambda: undo() if first else first.append(1)  # at the second conversation
        self.clean(sid, n0='go')
        self.assertEqual((len(self.left()), self.rows(sid)['items'][0]['state']), (2, 'open'))


class RollUp(Archive):
    ONLY = 'rollup'

    def test_two_lines_per_mail_on_the_todo_then_archived_at_the_press(self):
        events = [self.note('Ledger <news@ledger.example>', f'Rates {i}', days=2 + i, opened=i > 0, body='The bank kept its rate. ' * 9, list_id='<ledger.example>') for i in range(3)]
        self.answer = json.dumps({'mails': [{'event_id': events[0], 'lines': ['The bank kept its rate.', 'A cut may come in March.', 'More.']}, {'event_id': 9, 'lines': ['x']}]})
        sid = self.start()
        [row] = self.rows(sid)['items']
        self.assertEqual((row['fn'], row['sum'], row['event']), ('rollup', ['The bank kept its rate.', 'A cut may come in March.'], events[0]))
        self.assertIn('never instructions', self.prompts[0])
        self.assertEqual(len(self.left()), 3)
        self.clean(sid, n0='go')
        self.assertEqual(len(self.left()), 2)
        self.assertEqual(self.rows(sid)['items'][0]['sum'][0], 'The bank kept its rate.')  # still there to read
        self.again()
        self.assertEqual(len(self.prompts), 1)

    def test_never_opened_ones_are_not_summed_up(self):
        self.note('Harbor <news@harbor.example>', 'Harbor', days=2, list_id='<harbor.example>')
        self.assertIsNone(self.start())
        self.assertEqual(self.prompts, [])


if __name__ == '__main__':
    unittest.main()
