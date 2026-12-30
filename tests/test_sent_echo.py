"""A sent message kept at once (machine/store/sent_echo.py): once a send went out it is its conversation's own message
right away, with the provider's id, and a synced copy brought in later takes its place instead of showing twice. One
case per channel the Machine sends through (machine/kinds.py SENDS); a new channel without a case fails the registry
test. No live calls or sends."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
import timeutil
from machine import reply_target
from machine.kinds import SENDS, SENT_IDS
from machine.store import review, sent_echo

AT = '2026-12-10T09:00:00+00:00'
ACCOUNTS = [{'id': 'mail', 'service': 'gmail', 'email': 'owner@acme.example', 'transport': 'gog'},
            {'id': 'out', 'service': 'outlook', 'email': 'owner@north.example', 'transport': 'graph'},
            {'id': 'sl', 'service': 'slack', 'user_id': 'U0OWNER01', 'slack_host': 'acme.slack.com'},
            {'id': 'wa', 'service': 'whatsapp'}, {'id': 'tg', 'service': 'telegram'}, {'id': 'sig', 'service': 'signal'},
            {'id': 'imessage', 'service': 'imessage', 'transport': 'imessage-desktop'},
            {'id': 'tm', 'service': 'teams'}, {'id': 'li', 'service': 'linkedin'}, {'id': 'x', 'service': 'x'},
            {'id': 'ic', 'service': 'intercom', 'reply_admin_id': '77'}, {'id': 'docs', 'service': 'docs'}]


def event(account, source_id, kind, title, body, at=AT, **meta):
    return {'account_id': account, 'source_id': source_id, 'kind': kind, 'occurred_at': at, 'title': title, 'body': body,
            'metadata': meta, 'deleted': False}


# Each channel: the message answered, the send (its action and what its transport returned) and the synced copy of
# what went out, with the metadata each source keeps (machine/sources, connectors).
CASES = {
    'email': (event('mail', 'g1', 'gmail.message', 'Pilot', 'Can we start Monday?', thread_id='t1', **{
        'from': 'Sam <sam@client.example>', 'message-id': '<a1@client.example>'}),
              {'kind': 'email', 'account_id': 'mail', 'to': ['sam@client.example'], 'subject': 'Re: Pilot', 'in_reply_to': '<a1@client.example>'},
              {'message_id': 'g2'}, {'rfc_message_id': '<sent1@acme.example>'},
              event('mail', 'g2', 'gmail.message', 'Re: Pilot', 'Monday works.', thread_id='t1', labels=['SENT'], **{
                  'from': 'owner@acme.example', 'message-id': '<SENT1@acme.example>'})),
    'outlook': (event('out', 'o1', 'outlook.message', 'Quote', 'Any update?', **{'from': 'Ann <ann@client.example>', 'message-id': '<q1@client.example>'}),
                {'kind': 'email', 'account_id': 'out', 'to': ['ann@client.example'], 'subject': 'Re: Quote', 'in_reply_to': '<q1@client.example>'},
                {'message_id': 'AAMk1', 'rfc_message_id': '<o2@north.example>'}, {},
                event('out', 'AAMk1', 'outlook.message', 'Re: Quote', 'Monday works.', **{'from': 'owner@north.example', 'message-id': '<o2@north.example>'})),
    'slack': (event('sl', 'C1:1765000000.000100', 'slack.message', '#DM Sam: lunch?', 'lunch?', channel_id='C1', channel_name='DM Sam',
                    conversation_type='dm', user_id='U0SAM0001', message_ts='1765000000.000100', thread_ts='1765000000.000100'),
              {'kind': 'slack', 'account_id': 'sl', 'user_id': 'U0SAM0001', 'to_name': 'Sam'},
              {'message_id': 'slack:C1:1765000100.000200', 'channel_id': 'C1'}, {},
              event('sl', 'C1:1765000100.000200', 'slack.message', '#DM Sam: Monday works.', 'Monday works.', channel_id='C1',
                    channel_name='DM Sam', conversation_type='dm', user_id='U0OWNER01', message_ts='1765000100.000200', thread_ts='1765000100.000200')),
    'whatsapp': (event('wa', 'w1', 'whatsapp.message', 'Robin', 'Dinner Friday?', chat_id='3161@s.whatsapp.net', chat_name='Robin', message_id='M1', from_me=False),
                 {'kind': 'whatsapp', 'account_id': 'wa', 'chat_id': '3161@s.whatsapp.net'}, {'message_id': 'whatsapp:M2'}, {},
                 event('wa', 'w2', 'whatsapp.message', 'Robin', 'Monday works.', chat_id='3161@s.whatsapp.net', chat_name='Robin', message_id='M2', from_me=True)),
    'telegram': (event('tg', 't1', 'telegram.message', 'Kim', 'Call later?', chat_id='42', chat_name='Kim', message_id=7, from_me=False),
                 {'kind': 'telegram', 'account_id': 'tg', 'chat_id': '42'}, {'message_id': 'telegram:42:8'}, {},
                 event('tg', 't2', 'telegram.message', 'Kim', 'Monday works.', chat_id='42', chat_name='Kim', message_id=8, from_me=True)),
    'signal': (event('sig', 's1', 'signal.message', 'Lou', 'Free Monday?', chat_id='0b5a7c1e-1111-4222-8333-944455556666', chat_name='Lou',
                     message_id='lou:1765000000000', sent_at=1765000000000, from_me=False),
               {'kind': 'signal', 'account_id': 'sig', 'chat_id': '0b5a7c1e-1111-4222-8333-944455556666'},
               {'message_id': 'signal:0b5a7c1e-1111-4222-8333-944455556666:1765000100000'}, {},
               event('sig', 's2', 'signal.message', 'Lou', 'Monday works.', chat_id='0b5a7c1e-1111-4222-8333-944455556666', chat_name='Lou',
                     message_id='me:1765000100000', sent_at=1765000100000, from_me=True)),
    'imessage': (event('imessage', 'i1', 'imessage.message', 'Noa', 'Dinner at 7?', chat_id='iMessage;-;+15555550101', chat_name='Noa',
                       chat_kind='dm', message_id='5A1B', from_me=False),
                 {'kind': 'imessage', 'account_id': 'imessage', 'chat_id': 'iMessage;-;+15555550101'}, {'message_id': 'imessage:5A2C'}, {},
                 event('imessage', 'i2', 'imessage.message', 'Noa', 'Monday works.', chat_id='iMessage;-;+15555550101', chat_name='Noa',
                       chat_kind='dm', message_id='5A2C', from_me=True)),
    'teams': (event('tm', 'teams:a', 'teams.message', 'Ops: ready?', 'ready?', chat_id='19:abc', chat_kind='oneOnOne', chat_name='Ops', message_id='100', from_me=False),
              {'kind': 'teams', 'account_id': 'tm', 'chat_id': '19:abc'}, {'message_id': 'teams:19:abc:101'}, {},
              event('tm', 'teams:b', 'teams.message', 'Ops: Monday works.', 'Monday works.', chat_id='19:abc', chat_kind='oneOnOne', chat_name='Ops',
                    message_id='101', from_me=True)),
    'linkedin': (event('li', 'l1', 'linkedin.message', 'Pat', 'Coffee?', conversation_id='urn:li:msg_conversation:(1,2)', chat_name='Pat',
                       message_id='urn:li:msg_message:(1,3)', from_me=False),
                 {'kind': 'linkedin', 'account_id': 'li', 'conversation_id': 'urn:li:msg_conversation:(1,2)'},
                 {'message_id': 'urn:li:msg_message:(1,4)'}, {},
                 event('li', 'l2', 'linkedin.message', 'Pat', 'Monday works.', conversation_id='urn:li:msg_conversation:(1,2)', chat_name='Pat',
                       message_id='urn:li:msg_message:(1,4)', from_me=True)),
    'x': (event('x', 'x1', 'x.dm', 'Jo', 'Demo?', conversation_id='5-6', chat_name='Jo', message_id='900', from_me=False),
          {'kind': 'x', 'account_id': 'x', 'conversation_id': '5-6'}, {'message_id': 'xdm:901'}, {},
          event('x', 'x2', 'x.dm', 'Jo', 'Monday works.', conversation_id='5-6', chat_name='Jo', message_id='901', from_me=True)),
    'intercom': (event('ic', '555', 'intercom.conversation', 'Login help', 'I cannot log in', conversation_id='555', contact_name='Ali',
                       last_author_type='user', updated_at=1765000000),
                 {'kind': 'intercom', 'account_id': 'ic', 'conversation_id': '555'}, {'message_id': 'intercom:555:9001'}, {},
                 event('ic', '555', 'intercom.conversation', 'Login help', 'I cannot log in\n1765000100 · Owner · comment: Monday works.',
                       at='2026-12-10T09:01:40+00:00', conversation_id='555', contact_name='Ali', last_author_type='admin', last_admin_id='77',
                       updated_at=1765000100)),
    'doc_reply': (event('docs', 'comment:f1c1', 'docs.comment', 'Plan doc', 'Sam: Is this final?', file_id='f1', comment_id='c1', doc_title='Plan doc'),
                  {'kind': 'doc_reply', 'account_id': 'docs', 'file_id': 'f1', 'comment_id': 'c1'}, {'message_id': 'doc:c1:r2'}, {},
                  event('docs', 'comment:f1c1r2', 'docs.comment', 'Plan doc', 'You: Monday works.', file_id='f1', comment_id='c1', reply_id='r2',
                        doc_title='Plan doc')),
}
# a send whose result named no id (LinkedIn or X confirmed it without one): matched on its conversation, words and time
FALLBACK = ('li', {'kind': 'linkedin', 'account_id': 'li', 'conversation_id': 'urn:li:msg_conversation:(1,2)'}, {'message_id': 'linkedin:job-fb'})


class SentEcho(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.config = {'accounts': [dict(a) for a in ACCOUNTS]}
        self.store.accounts = self.config['accounts']

    def answered(self, ev):
        self.store.commit_page(ev['account_id'], {}, [ev])
        with self.store.connect() as db:
            eid = db.execute('SELECT id FROM events WHERE source_id=?', (ev['source_id'],)).fetchone()[0]
        card = self.store.owner_card('Reply', ev['account_id'], attach=[eid], accepted=True)
        return eid, card['id']

    def rows(self, account):
        with self.store.connect() as db:
            return [dict(r, metadata=json.loads(r['metadata'])) for r in db.execute(
                "SELECT id,source_id,kind,body,metadata,analyzed_version,version FROM events WHERE account_id=? AND kind!='owner.card' ORDER BY id", (account,))]

    def test_every_channel_the_machine_sends_through_keeps_and_matches_its_sent_message(self):
        self.assertEqual(sorted(SENT_IDS), sorted(SENDS), 'every send kind has its echo-and-match (machine/kinds.py SENT_IDS)')
        self.assertTrue(all(SENT_IDS.values()), 'and names at least one id to match on')
        self.assertEqual(sorted({c[1]['kind'] for c in CASES.values()}), sorted(SENDS), 'every send kind has a case here')
        for name, (ev, action, result, job, synced) in CASES.items():
            with self.subTest(channel=name):
                eid, sid = self.answered(ev)
                action = {**action, 'body': 'Monday works.'}
                kept = sent_echo.keep(self.store, self.config, action, {'id': 'job-' + name, 'suggestion_id': sid, **job}, result)
                self.assertIsNotNone(kept)
                rows = self.rows(ev['account_id'])
                [mine] = [r for r in rows if r['id'] == kept]
                self.assertIn('Monday works.', mine['body'])
                if name != 'intercom':  # Intercom's is the conversation's newest part, on its own row
                    self.assertTrue(mine['source_id'].startswith(sent_echo.ECHO))
                    self.assertEqual(mine['analyzed_version'], mine['version'])  # the owner's own send: no news to review
                    self.assertTrue(review.owner_wrote(mine['kind'], mine['metadata'], {'U0OWNER01'}))
                else:
                    self.assertEqual(kept, eid)
                    self.assertTrue(review.owner_wrote(mine['kind'], mine['metadata'], intercom_ids={'77'}))
                # sent again (a confirm seen twice): kept once
                if name != 'intercom':
                    self.assertIsNone(sent_echo.keep(self.store, self.config, action, {'id': 'job-' + name, 'suggestion_id': sid, **job}, result))
                # the sync brings the same message in: one message, the kept row now the source's
                self.store.commit_page(ev['account_id'], {}, [synced])
                rows = self.rows(ev['account_id'])
                said = [r for r in rows if 'Monday works.' in r['body']]
                self.assertEqual([r['id'] for r in said], [kept], name)
                self.assertEqual(said[0]['source_id'], synced['source_id'])
                self.assertNotIn('sent_echo', said[0]['metadata'])  # the source's own copy now

    def test_the_owners_kept_send_still_has_someone_to_follow_up_with(self):
        """The owner wrote last (their send, kept before any sync): Reply on it follows up in the same conversation, for
        every channel, never "No one here to reply to" (reply_target.answer, read as the Inbox reads it)."""
        for name, (ev, action, result, job, _) in CASES.items():
            with self.subTest(channel=name):
                _, sid = self.answered(ev)
                kept = sent_echo.keep(self.store, self.config, {**action, 'body': 'Monday works.'},
                                      {'id': 'job-' + name, 'suggestion_id': sid, **job}, result)
                [row] = self.store.events([ev['account_id']], event_ids=[kept])
                found, why = reply_target.answer(row['kind'], row['account_id'], row['metadata'], row['title'], True, self.config['accounts'])
                self.assertEqual(why, '', name)
                self.assertIsNotNone(found, name)

    def test_a_slack_dm_the_owner_answered_last_follows_up_with_its_other_person(self):
        """A DM as Slack's sync keeps it ("DM <their id>"), shown by name: the owner's send keeps the id, so a follow-up
        reaches the other person by id; a send kept by name before (no id) finds them from who wrote in that DM."""
        with self.store.connect() as db:
            db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U0SAM0001','Sam Reed','2026-12-01')")
        ev = event('sl', 'D1:1765000000.000100', 'slack.message', '#DM U0SAM0001: lunch?', 'lunch?', channel_id='D1', channel_name='DM U0SAM0001',
                   conversation_type='dm', user_id='U0SAM0001', message_ts='1765000000.000100', thread_ts='1765000000.000100')
        _, sid = self.answered(ev)
        kept = sent_echo.keep(self.store, self.config, {'kind': 'slack', 'account_id': 'sl', 'user_id': 'U0SAM0001', 'body': 'Monday works.'},
                              {'id': 'job-dm', 'suggestion_id': sid}, {'message_id': 'slack:D1:1765000100.000200', 'channel_id': 'D1'})
        [row] = self.rows('sl')[-1:]
        self.assertEqual(row['id'], kept)
        self.assertEqual(row['metadata']['channel_name'], 'DM U0SAM0001')
        for channel in ('DM U0SAM0001', 'DM Sam Reed'):  # kept now; kept by name alone, as before
            with self.subTest(channel=channel):
                with self.store.connect() as db:
                    db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**row['metadata'], 'channel_name': channel}), kept))
                [shown] = self.store.events(['sl'], event_ids=[kept])
                found, why = reply_target.answer('slack.message', 'sl', shown['metadata'], shown['title'], True, self.config['accounts'])
                self.assertEqual(why, '')
                self.assertEqual((found['user_id'], found['name']), ('U0SAM0001', 'Sam Reed'))

    def test_an_email_gmail_gave_another_message_id_is_one_message(self):
        """Gmail may put its own Message-ID on a sent email: the mailbox's id from the send's result ties the two."""
        ev, action, result, job, synced = CASES['email']
        other = {**synced, 'metadata': {**synced['metadata'], 'message-id': '<CAMade-up@mail.example>'}}
        for order in ('kept first', 'synced first', 'both there from before'):
            with self.subTest(order):
                self.setUp()
                _, sid = self.answered(ev)
                with self.store.connect() as db:
                    db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,source,approval_id,created_at,updated_at,rfc_message_id,message_id) VALUES('job-g',?,'r','{}','sent','dashboard','ok',?,?,?,'g2')",
                               (sid, synced['occurred_at'], synced['occurred_at'], job['rfc_message_id']))
                keep = lambda: sent_echo.keep(self.store, self.config, {**action, 'body': 'Monday works.'}, {'id': 'job-g', 'suggestion_id': sid, **job}, result)
                timeutil.pin(dt.datetime.fromisoformat(synced['occurred_at'].replace('Z', '+00:00')).astimezone(dt.timezone.utc))
                try:
                    if order == 'synced first':
                        self.store.commit_page('mail', {}, [other])
                        self.assertIsNone(keep())
                    else:
                        kept = keep()
                        if order == 'both there from before':
                            with patch.object(sent_echo, 'kept_copy', return_value=None):
                                self.store.commit_page('mail', {}, [other])
                        else:
                            self.store.commit_page('mail', {}, [other])
                finally:
                    timeutil.pin(None)
                rows = [r['id'] for r in self.rows('mail') if 'Monday works.' in r['body']]
                self.assertEqual(len(rows), 2 if order == 'both there from before' else 1)
                self.assertEqual(len(self.store.event_views(rows)), 1)

    def test_a_copy_synced_before_the_send_was_kept_is_never_doubled(self):
        for name, (ev, action, result, job, synced) in CASES.items():
            if name == 'intercom':  # its conversation's own row: the part is added to it, never a second message
                continue
            with self.subTest(channel=name):
                _, sid = self.answered(ev)
                self.store.commit_page(ev['account_id'], {}, [synced])
                timeutil.pin(dt.datetime.fromisoformat(synced['occurred_at'].replace('Z', '+00:00')).astimezone(dt.timezone.utc))
                try:
                    kept = sent_echo.keep(self.store, self.config, {**action, 'body': 'Monday works.'},
                                          {'id': 'job-' + name, 'suggestion_id': sid, **job}, result)
                finally:
                    timeutil.pin(None)
                self.assertIsNone(kept)
                self.assertEqual(len([r for r in self.rows(ev['account_id']) if 'Monday works.' in r['body']]), 1)

    def test_a_send_without_a_provider_id_matches_on_its_conversation_words_and_time(self):
        ev = CASES['linkedin'][0]
        _, sid = self.answered(ev)
        account, action, result = FALLBACK
        kept = sent_echo.keep(self.store, self.config, {**action, 'body': 'See you there'}, {'id': 'job-fb', 'suggestion_id': sid}, result)
        [mine] = [r for r in self.rows(account) if r['id'] == kept]
        self.assertTrue(mine['source_id'].startswith(sent_echo.ECHO + '~'))
        # another conversation's same words, or the same ones from them: not it
        other = event('li', 'l7', 'linkedin.message', 'Pat', 'See you there', conversation_id='urn:li:msg_conversation:(9,9)', message_id='urn:li:msg_message:(9,1)', from_me=True)
        theirs = event('li', 'l8', 'linkedin.message', 'Pat', 'See you there', conversation_id='urn:li:msg_conversation:(1,2)', message_id='urn:li:msg_message:(1,8)', from_me=False)
        self.store.commit_page('li', {}, [other, theirs])
        self.assertEqual(len([r for r in self.rows('li') if r['body'] == 'See you there']), 3)
        synced = event('li', 'l9', 'linkedin.message', 'Pat', 'See  you there', conversation_id='urn:li:msg_conversation:(1,2)',
                       message_id='urn:li:msg_message:(1,9)', from_me=True)
        with self.store.connect() as db:  # a moment after it went
            synced['occurred_at'] = db.execute('SELECT occurred_at FROM events WHERE id=?', (kept,)).fetchone()[0]
        self.store.commit_page('li', {}, [synced])
        mine = [r for r in self.rows('li') if r['id'] == kept]
        self.assertEqual(mine[0]['source_id'], 'l9')
        self.assertEqual(len([r for r in self.rows('li') if ' '.join(r['body'].split()) == 'See you there']), 3)  # not 4

    def test_a_send_with_no_conversation_here_keeps_nothing(self):
        card = self.store.owner_card('New email', 'mail', accepted=True)
        self.assertIsNone(sent_echo.keep(self.store, self.config, {'kind': 'email', 'account_id': 'mail', 'body': 'Hi', 'to': ['a@b.example']},
                                         {'id': 'j', 'suggestion_id': card['id'], 'rfc_message_id': '<n@acme.example>'}, {'message_id': 'g9'}))

    def test_an_intercom_reply_already_in_the_conversation_is_not_appended_again(self):
        ev, action, result, _, synced = CASES['intercom']
        _, sid = self.answered(ev)
        stamp = int(dt.datetime.fromisoformat(synced['occurred_at']).timestamp())
        synced = {**synced, 'body': f'I cannot log in\n{stamp} · Owner · comment: Monday works.',
                  'metadata': {**synced['metadata'], 'team_reply': {'at': stamp, 'admin_id': '77', 'name': 'Owner'}}}
        self.store.commit_page('ic', {}, [synced])
        timeutil.pin(dt.datetime.fromisoformat(synced['occurred_at']))
        try:
            kept = sent_echo.keep(self.store, self.config, {**action, 'body': 'Monday works.'},
                                  {'id': 'intercom-first', 'suggestion_id': sid}, result)
        finally:
            timeutil.pin(None)
        self.assertIsNone(kept)
        [row] = self.rows('ic')
        self.assertEqual(row['body'].count('Monday works.'), 1)

    def test_old_duplicates_are_collapsed_even_when_the_kept_sends_are_read_on_different_pages(self):
        ev, action, _, _, synced = CASES['linkedin']
        _, sid = self.answered(ev)
        jobs = []
        start = dt.datetime.fromisoformat(AT)
        try:
            for i in (1, 2):
                job = f'old-{i}'
                timeutil.pin(start + dt.timedelta(minutes=i))
                jobs.append(sent_echo.keep(self.store, self.config, {**action, 'body': 'Monday works.'},
                                           {'id': job, 'suggestion_id': sid}, {'message_id': 'linkedin:' + job}))
        finally:
            timeutil.pin(None)
        copied_at = (start + dt.timedelta(minutes=3)).isoformat()
        self.store.commit_page('li', {}, [{**synced, 'occurred_at': copied_at}], history=True)
        with self.store.connect() as db:
            actual = db.execute("SELECT id FROM events WHERE source_id='l2'").fetchone()[0]
        self.assertEqual([v['event_id'] for v in self.store.event_views([jobs[0]])], [actual])
        self.assertEqual([v['event_id'] for v in self.store.event_views([jobs[1]])], [jobs[1]])
        views = self.store.event_views([*jobs, actual])
        self.assertEqual([(v['event_id'], v['occurred_at']) for v in views],
                         [(actual, copied_at), (jobs[1], (start + dt.timedelta(minutes=2)).isoformat())])
        self.assertEqual(len([r for r in self.rows('li') if r['body'] == 'Monday works.']), 3, 'reading changes no rows')


class ReplyWindowPath(unittest.TestCase):
    """The reply window's own path: Send, confirm, the outbox sends, and the message is there at once."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal:me'},
                                        {'id': 'li', 'service': 'linkedin', 'boundary': 'work:example'}], 'prepare_ahead': False}
        self.store.accounts = self.app.config['accounts']
        self.store.commit_page('wa', {}, [CASES['whatsapp'][0]])
        with self.store.connect() as db:
            self.eid = db.execute("SELECT id FROM events WHERE source_id='w1'").fetchone()[0]

    def transport(self, result):
        class Transport:
            def preflight(self, action): return None
            def send(self, action, job): return result
            def reconcile(self, action, job): return {}
        return Transport()

    def status(self, sid, event=None):
        return self.app.action('message_reply_status', {'suggestion_id': sid, 'event': event}, owner_dashboard=True)

    def test_the_sent_reply_is_stored_at_once_and_its_synced_copy_never_doubles_it(self):
        sent = self.app.action('message_reply_send', {'event': self.eid, 'body': 'Monday works.'}, owner_dashboard=True)
        self.store.confirm_action(sent['suggestion_id'], sent['revision'], 'tap-1', 'dashboard')
        self.assertEqual(self.status(sent['suggestion_id'])['state'], 'sending')
        self.app.action_step(self.transport({'message_id': 'whatsapp:M2'}))
        self.assertEqual(self.status(sent['suggestion_id'])['state'], 'sent')
        with self.store.connect() as db:
            [row] = [r for r in db.execute('SELECT id,source_id,metadata,body FROM events') if r['body'] == 'Monday works.']
        self.assertTrue(json.loads(row['metadata'])['from_me'])
        self.store.commit_page('wa', {}, [CASES['whatsapp'][4]])
        with self.store.connect() as db:
            self.assertEqual([tuple(r)[:2] for r in db.execute('SELECT id,source_id,body FROM events') if r['body'] == 'Monday works.'], [(row['id'], 'w2')])
        with self.assertRaises(Exception):
            self.app.action('message_reply_status', {'suggestion_id': sent['suggestion_id']}, owner_dashboard=False)

    def test_a_refused_send_says_not_sent(self):
        sent = self.app.action('message_reply_send', {'event': self.eid, 'body': 'Monday works.'}, owner_dashboard=True)
        self.store.confirm_action(sent['suggestion_id'], sent['revision'], 'tap-1', 'dashboard')
        self.app.action_step(self.transport({'rejected': 400}))
        self.assertEqual(self.status(sent['suggestion_id'])['state'], 'not_sent')
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE body='Monday works.'").fetchone()[0], 0)
        self.store.commit_page('wa', {}, [CASES['whatsapp'][4]])
        self.assertEqual(self.status(sent['suggestion_id'], self.eid)['state'], 'not_sent')
        self.assertNotIn('message', self.status(sent['suggestion_id'], self.eid))

    def test_identical_replies_sync_in_reverse_and_a_replayed_page_cannot_claim_the_other_send(self):
        self.store.commit_page('li', {}, [CASES['linkedin'][0]])
        with self.store.connect() as db:
            anchor = db.execute("SELECT id FROM events WHERE source_id='l1'").fetchone()[0]
        start = dt.datetime.fromisoformat(AT)
        sent = []
        try:
            for minute in (1, 2):
                timeutil.pin(start + dt.timedelta(minutes=minute))
                planned = self.app.action('message_reply_send', {'event': anchor, 'body': 'Monday works.'}, owner_dashboard=True)
                sid = planned['suggestion_id']
                self.store.confirm_action(sid, planned['revision'], f'tap-li-{minute}', 'dashboard')
                with self.store.connect() as db:
                    job = db.execute('SELECT id FROM action_jobs WHERE suggestion_id=?', (sid,)).fetchone()[0]
                self.app.action_step(self.transport({'message_id': 'linkedin:' + job}))
                result = self.status(sid, anchor)
                self.assertFalse(result['synced'])
                sent.append((sid, result['message']['event_id']))
        finally:
            timeutil.pin(None)

        def copy(minute, source):
            synced = CASES['linkedin'][4]
            return {**synced, 'source_id': source, 'occurred_at': (start + dt.timedelta(minutes=minute)).isoformat(),
                    'body': 'Monday  works.', 'metadata': {**synced['metadata'], 'message_id': f'urn:li:msg_message:(2,{minute})'}}

        late = copy(5, 'late')
        self.store.commit_page('li', {}, [late, late])
        self.store.commit_page('li', {}, [copy(0, 'already-said')])
        self.assertFalse(self.status(sent[0][0], anchor)['synced'])
        self.assertTrue(self.status(sent[1][0], anchor)['synced'])
        early = copy(3, 'early')
        self.store.commit_page('li', {}, [early])
        for (sid, eid), echo in zip(sent, [early, late]):
            result = self.status(sid, anchor)
            self.assertTrue(result['synced'])
            self.assertEqual((result['message']['event_id'], result['message']['occurred_at']), (eid, echo['occurred_at']))
            self.assertIn(result['job_ref'], result['message']['send_refs'])


if __name__ == '__main__':
    unittest.main()
