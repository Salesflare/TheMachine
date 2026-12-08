"""The Inbox (machine/app/inbox.py, behind the `inbox` flag): every mail and chat thread, newest first, with what came of
it (its to-do, Answered, Waiting on them for N days, No action and the check's reason), paged by the newest message's
time, with Waiting on me / Waiting on them, a channel and Work or Personal. Off by default: no tab, and api/inbox
answers nothing. Mail no person wrote, spam and a teammate's shared messages never show. A fake review drives the real
begin_analysis, suggest and finish_analysis; no model and nothing is sent. Every name and address is made up."""
import datetime as dt
import importlib.util
import tempfile
import unittest
from pathlib import Path

from seams import patch_everywhere

from machine.app import inbox

spec = importlib.util.spec_from_file_location('inbox_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
NOW = dt.datetime(2026, 11, 9, 15, 11, tzinfo=dt.timezone.utc)
OWNER = 'owner@lumen.example'
ACCOUNTS = [{'id': 'work', 'service': 'gmail', 'boundary': 'work:Lumen', 'email': OWNER, 'transport': 'gog'}, {'id': 'home', 'service': 'whatsapp', 'boundary': 'personal'}]
counter = iter(range(1, 10**6))


def mail(sender, title, thread, minutes_ago=30, to=OWNER, labels=('INBOX',), **meta):
    n = next(counter)
    return {'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': (NOW - dt.timedelta(minutes=minutes_ago)).isoformat(),
            'title': title, 'body': 'Body text.', 'deleted': False,
            'metadata': {'from': sender, 'to': to, 'labels': list(labels), 'message-id': f'<{n}@x.example>', 'thread_id': thread, **meta}}


def chat(text, chat_id, minutes_ago=30, kind='whatsapp.message', account='home', **meta):
    n = next(counter)
    return {'account_id': account, 'source_id': f'c{n}', 'kind': kind, 'occurred_at': (NOW - dt.timedelta(minutes=minutes_ago)).isoformat(),
            'title': 'Chat', 'body': text, 'deleted': False, 'metadata': {'chat_id': chat_id, **meta}}


class Inbox(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        clock = patch_everywhere(a, 'now', lambda: NOW.isoformat())
        clock.start(); self.addCleanup(clock.stop)

    def add(self, *events):
        for e in events:
            self.store.commit_page(e['account_id'], {}, [e])
        with self.store.connect() as db:
            return [db.execute('SELECT id FROM events WHERE source_id=?', (e['source_id'],)).fetchone()[0] for e in events]

    def page(self, **args):
        with self.store.connect() as db:
            return inbox.page(db, ACCOUNTS, [OWNER], current=NOW, **args)

    def rows(self, **args):
        return {r['what']: r for r in self.page(**args)['items']}

    def test_each_thread_shows_once_with_what_came_of_it(self):
        asked, answered, late, todo, why, bare, news, spam, wa, fleet = self.add(
            mail('Mila Under <mila@north.example>', 'Pricing for our team', 'pricing', minutes_ago=50),
            mail(f'Owner <{OWNER}>', 'Re: Pricing for our team', 'pricing', minutes_ago=40, to='Mila Under <mila@north.example>', labels=('SENT',)),
            mail(f'Owner <{OWNER}>', 'Proposal', 'proposal', minutes_ago=60 * 24 * 5, to='Rae Fenn <rae@delta.example>', labels=('SENT',)),
            mail('Yara Oak <yara@salt.example>', 'Contract', 'contract', minutes_ago=20),
            mail('Robin Vale <robin@acme.example>', 'Re: Trial seats', 'seats', minutes_ago=10),
            mail('Sam Ridge <sam@ridge.example>', 'Hello', 'hello', minutes_ago=5),
            mail('Tools Weekly <news@digest.example>', 'This week in tools', 'news', labels=('INBOX', 'CATEGORY_PROMOTIONS')),
            mail('Prize Desk <win@prize.example>', 'You won', 'spam', labels=('SPAM',)),
            chat('Bringing snacks on Friday', 'g1', minutes_ago=15, sender_display='Ivo Lark'),
            chat('Shared by a teammate', 'f1', kind='fleet.message', account='work'))
        claim = self.store.begin_analysis(['work'], 120)  # the chat waits for the next check
        made = self.store.suggest('work:contract', 'Send Yara the signed contract', 'They sent the contract.', [todo])
        self.store.finish_analysis(claim['analysis_id'], 'One to-do.', no_todo=[
            {'event_id': why, 'why': 'Only cc’d, Robin is answering'}, {'event_id': bare, 'why': 'No action.'}])
        got = self.page()
        self.assertEqual([r['id'] for r in got['items']], [bare, why, wa, todo, answered, late])  # newest first, one per thread
        self.assertNotIn(asked, [r['id'] for r in got['items']])  # the thread shows by its newest message
        self.assertTrue({news, spam, fleet}.isdisjoint(r['id'] for r in got['items']))  # no person wrote it, spam, a teammate's
        self.assertIsNone(got['next'])
        self.assertEqual(got['channels'], [['email', 'Email'], ['whatsapp', 'WhatsApp']])
        rows = self.rows()
        self.assertEqual(rows['Re: Pricing for our team'], {**rows['Re: Pricing for our team'], 'state': 'answered', 'who': 'Mila Under', 'mine': True})
        self.assertEqual({k: rows['Proposal'][k] for k in ('state', 'days', 'who', 'reply')}, {'state': 'them', 'days': 5, 'who': 'Rae Fenn', 'reply': 'follow_up'})
        # every row a send can answer has its action, its to-do's too: Follow up where the owner wrote last
        self.assertEqual(rows['Re: Pricing for our team']['reply'], 'follow_up')
        self.assertEqual({k: rows['Contract'][k] for k in ('state', 'todo', 'title', 'reply', 'who')},
                         {'state': 'todo', 'todo': made['id'], 'title': 'Send Yara the signed contract', 'reply': 'reply', 'who': 'Yara Oak'})
        self.assertEqual({k: rows['Re: Trial seats'][k] for k in ('state', 'why', 'reply')}, {'state': 'none', 'why': 'Only cc’d, Robin is answering', 'reply': 'reply'})
        self.assertEqual({k: rows['Bringing snacks on Friday'][k] for k in ('mine', 'reply')}, {'mine': False, 'reply': 'reply'})  # Not checked yet
        self.assertNotIn('why', rows['Hello'])  # quality or nothing: a two-word label is no reason
        self.assertEqual({k: rows['Bringing snacks on Friday'][k] for k in ('state', 'who', 'channel')}, {'state': 'unchecked', 'who': 'Ivo Lark', 'channel': 'whatsapp'})

        # a reply is expected: an open to-do, or a message to the owner no check has read yet; a check's no action is not
        self.assertEqual([r['id'] for r in self.page(show='me')['items']], [wa, todo])
        self.assertEqual([r['id'] for r in self.page(show='them')['items']], [late])
        self.assertEqual([r['id'] for r in self.page(channel='whatsapp')['items']], [wa])
        self.assertEqual([r['id'] for r in self.page(area='personal')['items']], [wa])
        self.assertNotIn('channels', self.page(cursor=f'{NOW.isoformat()}|999999'))  # only the first page lists them

    def test_a_done_to_do_shows_as_done_until_a_newer_message(self):
        first, = self.add(mail('Yara Oak <yara@salt.example>', 'Invoice', 'inv', minutes_ago=50))
        claim = self.store.begin_analysis(['work'], 120)
        made = self.store.suggest('work:inv', 'Pay the invoice', 'Due Friday.', [first])
        self.store.finish_analysis(claim['analysis_id'], 'One to-do.', no_todo=[])
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (made['id'],))
        self.assertEqual({k: self.rows()['Invoice'][k] for k in ('state', 'todo')}, {'state': 'done', 'todo': made['id']})
        self.add(mail('Yara Oak <yara@salt.example>', 'Re: Invoice', 'inv', minutes_ago=5))
        self.assertEqual(self.rows()['Re: Invoice']['state'], 'unchecked')  # what came after has not been read yet

    def test_pages_walk_every_thread_once_and_stay_bounded(self):
        self.add(*[mail(f'P{i} <p{i}@x.example>', f'Note {i}', f't{i % 40}', minutes_ago=i) for i in range(120)])
        seen, cursor, pages = [], '0', 0
        while cursor is not None:
            got = self.page(cursor=cursor)
            self.assertLessEqual(len(got['items']), inbox.PAGE)
            seen += [r['what'] for r in got['items']]
            cursor, pages = got['next'], pages + 1
        self.assertEqual(seen, [f'Note {i}' for i in range(40)])  # each thread once, by its newest message
        self.assertEqual(pages, 2)
        with self.assertRaises(ValueError):
            self.page(cursor='nope')
        with self.assertRaises(ValueError):
            self.page(show='everyone')
        self.assertEqual(set(inbox.THREAD_SQL), {k for keys in inbox.check_now.THREAD_FIELDS.values() for k in keys})  # every thread key has its fixed SQL

    def test_an_automated_message_never_hides_the_conversation_under_it(self):
        person, = self.add(mail('Mila Under <mila@north.example>', 'Pricing', 'p', minutes_ago=100))
        self.add(mail('Tool <no-reply@tool.example>', 'Re: Pricing', 'p', minutes_ago=1))  # a notification on the thread
        self.add(*[mail(f'P{i} <p{i}@x.example>', f'Note {i}', f't{i}', minutes_ago=2 + i) for i in range(inbox.PAGE)])
        first = self.page()
        self.assertNotIn(person, [r['id'] for r in first['items']])  # 30 newer threads fill the first page
        self.assertEqual([r['id'] for r in self.page(cursor=first['next'])['items']], [person])  # the notification after the cursor is no row

    def test_a_slack_channels_row_goes_by_its_own_slack_thread(self):
        older, newer = self.add(
            chat('Can you check the invoice?', 'x', minutes_ago=30, kind='slack.message', account='work', channel_id='C1', message_ts='1.0', user_id='U09RAEFENN', sender_display='Rae Fenn'),
            chat('Lunch at noon?', 'x', minutes_ago=5, kind='slack.message', account='work', channel_id='C1', message_ts='2.0', user_id='U08IVOLARK', sender_display='Ivo Lark'))
        claim = self.store.begin_analysis(['work'], 120)
        self.store.suggest('work:inv', 'Check the invoice for Rae', 'They asked.', [older])
        self.store.finish_analysis(claim['analysis_id'], 'One to-do.', no_todo=[])
        row, = self.page()['items']
        self.assertEqual(row['id'], newer)
        self.assertEqual((row['state'], row['reply']), ('none', 'reply'))  # the other thread's to-do is not this one's
        self.add(chat('Checked, all fine', 'x', minutes_ago=1, kind='slack.message', account='work', channel_id='C1', message_ts='3.0', thread_ts='1.0', user_id='U09RAEFENN', sender_display='Rae Fenn'))
        self.assertEqual(self.page()['items'][0]['state'], 'todo')  # a reply in that thread is

    def test_the_owners_last_word_reads_as_theirs_with_follow_up_in_every_channel(self):
        # their own last message, in mail, a chat and a Slack DM: "mine" (the row's "You: ...") and Follow up to the
        # other person; a Slack DM's other person comes from its channel ("DM U..."), named as the DM is
        ACCOUNTS.append({'id': 'sl', 'service': 'slack', 'boundary': 'work:Lumen'})
        self.addCleanup(ACCOUNTS.pop)
        sent, wa, dm, post = self.add(
            mail(f'Owner <{OWNER}>', 'Quote', 'quote', minutes_ago=40, to='Mila Under <mila@north.example>', labels=('SENT',)),
            chat('ha yes, I thought about that', '3161@s.whatsapp.net', minutes_ago=30, from_me=True),
            chat('Sent it over', 'D1', minutes_ago=20, kind='slack.message', account='sl', channel_id='D1', channel_name='DM U09RAEFENN',
                 conversation_type='dm', message_ts='1.0', user_id='U0OWNER001'),
            chat('Shipped today', 'C1', minutes_ago=10, kind='slack.message', account='sl', channel_id='C1', channel_name='general',
                 message_ts='2.0', user_id='U0OWNER001'))
        with self.store.connect() as db:
            db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U09RAEFENN','Rae Fenn','2026-11-09')")
            got = {r['id']: r for r in inbox.page(db, ACCOUNTS, [OWNER], slack_ids=['U0OWNER001'], current=NOW)['items']}
        self.assertEqual({i: (got[i]['mine'], got[i]['reply']) for i in (sent, wa, dm, post)},
                         {sent: (True, 'follow_up'), wa: (True, 'follow_up'), dm: (True, 'follow_up'), post: (True, '')})  # a channel post names no one
        self.assertEqual((got[dm]['who'], got[post]['who']), ('Rae Fenn', '#general'))  # never "Unknown sender" or an id

    def test_a_row_never_says_its_senders_name_twice(self):
        # "Dana Fox  Dana Fox: Can I..." reads as "Dana Fox  Can I...", on any channel; a name that only starts the same is kept
        ACCOUNTS.append({'id': 'ic', 'service': 'intercom', 'boundary': 'work:Lumen'})
        self.addCleanup(ACCOUNTS.pop)
        ic, wa = self.add(
            {'account_id': 'ic', 'source_id': 'ic1', 'kind': 'intercom.conversation', 'occurred_at': (NOW - dt.timedelta(minutes=5)).isoformat(),
             'title': 'Billing question', 'body': 'Dana Fox: Can I change my plan mid-month?', 'deleted': False,
             'metadata': {'conversation_id': 'ic-1', 'contact_name': 'Dana Fox', 'from_name': 'Dana Fox', 'last_author_type': 'user'}},
            chat('ivo lark: bringing snacks', 'g2', sender_display='Ivo Lark'))
        got = {r['id']: (r['who'], r['what']) for r in self.page()['items']}
        self.assertEqual(got[ic], ('Dana Fox', 'Can I change my plan mid-month?'))
        self.assertEqual(got[wa], ('Ivo Lark', 'bringing snacks'))
        self.assertEqual(inbox.unnamed('Dana Foxworth: hi', 'Dana Fox'), 'Dana Foxworth: hi')
        self.assertEqual(inbox.unnamed('Dana Fox:', 'Dana Fox'), 'Dana Fox:')  # nothing after it: kept as it is

    def test_waiting_on_me_leaves_out_what_only_copied_the_owner(self):
        to_me, cc = self.add(mail('Mila Under <mila@north.example>', 'Quote', 'q'),
                             mail('Rae Fenn <rae@delta.example>', 'Status', 's', to='Kim Low <kim@delta.example>', cc=OWNER))
        self.assertEqual([r['id'] for r in self.page(show='me')['items']], [to_me])
        self.assertEqual({r['id'] for r in self.page()['items']}, {to_me, cc})

    def test_off_by_default_and_the_owners_only(self):
        self.assertFalse(inbox.on({}))
        self.assertFalse(inbox.on({'inbox': 'yes'}))  # only true turns it on
        self.assertTrue(inbox.on({'inbox': True}))
        app = type('App', (inbox.InboxApp,), {'config': {'accounts': ACCOUNTS}, 'store': self.store, 'owner_emails': lambda self: [OWNER]})()
        self.assertIsNone(app.inbox_page({}))
        app.config['inbox'] = True
        self.add(mail('Mila Under <mila@north.example>', 'Hi', 'hi'))
        self.assertEqual([r['what'] for r in app.inbox_page({})['items']], ['Hi'])
        source = Path(__file__).parent.parent.joinpath('machine/web/handler.py').read_text()
        self.assertIn("'/api/inbox': 'get_api_inbox'", source)  # a dashboard GET route: the owner's sign-in only


if __name__ == '__main__':
    unittest.main()
