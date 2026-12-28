"""Salesflare: what is read, how it reads on, meetings, and its connection card. What it does when it is refused or answers
too slowly: test_salesflare_access.py."""
import sqlite3
from contextlib import closing
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from seams import patch_everywhere  # noqa: E402

from machine.search import embeddings
from salesflare_case import a, ACCOUNT, NOW, iso, listed, FakeCRM, Connected


class SalesflareConnector(Connected):
    def test_plain_email_keeps_paragraphs(self):
        crm = FakeCRM()
        crm.feeds[10, 'email'][0]['email']['body'] = [{
            'type': 'text/plain', 'content': '\r\nHi,\r\n\r\n \r\n\r\nHere is the update.\r\nThanks,\r\nExample team\r\n\r\n',
        }]
        self.run_to_completion(crm)
        mail = next(r for r in self.store.events(['work-crm']) if r['source_id'] == 'email:e1')
        self.assertEqual(mail['body'].split('\n\n', 1)[1], 'Hi,\n\nHere is the update.\nThanks,\nExample team')

    def test_a_reread_restores_spacing_in_place(self):
        from machine.sources.salesflare import salesflare_email_event
        store = a.Store(Path(self.temp.name) / 'sealed.sqlite', protect=True)
        crm = FakeCRM()
        [item, *_] = crm.feeds[10, 'email']
        item['email']['body'] = [{'type': 'text/html', 'content': '<p>Can you send a quote?</p><p>We need five seats.</p>'}]
        event = salesflare_email_event(ACCOUNT, crm.accounts[10], {}, item)
        old = {**event, 'body': event['body'].replace('quote?\n\n', 'quote?\n')}
        store.commit_page(ACCOUNT['id'], None, [old], record_sync=False)
        store.read_through(store.events([ACCOUNT['id']])[0]['id'])
        self.assertEqual(store.commit_page(ACCOUNT['id'], None, [event], record_sync=False), 0)
        [row] = store.events([ACCOUNT['id']])
        self.assertEqual(row['body'], event['body'])
        self.assertEqual((row['version'], row['analyzed_version']), (1, 1))
        with closing(sqlite3.connect(store.path)) as db:
            self.assertIsInstance(db.execute('SELECT body FROM events').fetchone()[0], bytes)

    def test_compact_html_does_not_join_the_signature_and_quote(self):
        crm = FakeCRM()
        crm.feeds[10, 'email'][0]['email']['body'] = [{
            'type': 'text/html',
            'content': '<div>Here is the update.</div><span>Example team</span><blockquote>Earlier message.</blockquote>',
        }]
        self.run_to_completion(crm)
        mail = next(r for r in self.store.events(['work-crm']) if r['source_id'] == 'email:e1')
        self.assertEqual(mail['body'].split('\n\n', 1)[1], 'Here is the update.\nExample team\n\nEarlier message.')

    def test_a_reread_separates_a_glued_quote_without_reviewing_again(self):
        from machine.sources.salesflare import salesflare_email_event
        crm = FakeCRM()
        [item, *_] = crm.feeds[10, 'email']
        item['email']['body'] = [{
            'type': 'text/html',
            'content': 'Thanks,<br><b>Example team</b><blockquote>Earlier message.</blockquote>',
        }]
        event = salesflare_email_event(ACCOUNT, crm.accounts[10], {}, item)
        header, _ = event['body'].split('\n\n', 1)
        old = {**event, 'body': header + '\n\nThanks,\nExample teamEarlier message.'}
        store = self.store
        store.commit_page(ACCOUNT['id'], None, [old], record_sync=False)
        event_id = store.events([ACCOUNT['id']])[0]['id']
        store.read_through(event_id)
        with store.connect() as db:
            db.execute('INSERT INTO event_vectors(event_id,version,model,dims,vector) VALUES(?,?,?,?,?)',
                       (event_id, 1, 'example', 1, embeddings.pack([1.0])))
        self.assertEqual(store.commit_page(ACCOUNT['id'], None, [event], record_sync=False), 0)
        [row] = store.events([ACCOUNT['id']])
        self.assertEqual(row['body'], header + '\n\nThanks,\nExample team\n\nEarlier message.')
        self.assertEqual((row['version'], row['analyzed_version']), (1, 1))
        with store.connect() as db:
            self.assertIsNone(db.execute('SELECT 1 FROM event_vectors WHERE event_id=?', (event_id,)).fetchone())

    def test_imports_recent_accounts_only_other_peoples_email_and_noted_meetings(self):
        crm = FakeCRM()
        self.run_to_completion(crm)
        rows = {r['source_id']: r for r in self.store.events(['work-crm'])}
        self.assertEqual(set(rows), {'email:e1', 'meeting:7'})  # cc'd owner, owner mailbox, empty notes all skipped
        self.assertNotIn(30, {int(p.split('/')[2]) for p, _ in crm.calls if p.startswith('/accounts/')})  # out-of-window account
        email = rows['email:e1']
        self.assertEqual(email['metadata']['crm_account'], {'id': 10, 'name': 'Acme', 'domain': 'acme.com'})
        self.assertEqual(email['metadata']['contacts'], [{'id': 100, 'name': 'Ann Acme', 'email': 'ann@acme.example', 'role': 'CEO'}])
        self.assertIn('Can you send a quote?', email['body'])
        self.assertEqual(email['metadata']['source_url'], 'https://app.example/#/accounts/10/feed')
        self.assertEqual(rows['meeting:7']['metadata']['source_url'], 'https://app.example/#/accounts/20/feed')
        meeting = rows['meeting:7']
        self.assertIn('They want SSO by Q1.', meeting['body'])
        self.assertEqual(meeting['metadata']['contacts'], [{'id': 200, 'name': 'Gail Globex', 'email': 'gail@globex.example', 'role': 'Buyer'}])
        state = self.store.checkpoint('work-crm')
        self.assertEqual(state['mode'], 'incremental')
        self.assertNotIn('window', state)

    def test_a_contacts_picture_on_salesflares_own_host_is_kept_for_people_in_what_was_read(self):
        """A contact's picture from the account read anyway: only links on Salesflare's own image host, only for people
        in a kept message or meeting, kept as a contact's photo link (not chosen by them), never fetched here."""
        crm = FakeCRM()
        crm.accounts[10]['customers'][0]['picture'] = 'https://lib.salesflare.com/pictures/ann.png'
        crm.accounts[10]['customers'][1]['picture'] = 'https://lib.salesflare.com/pictures/bob.png'  # only in skipped mail
        crm.accounts[20]['customers'][0]['picture'] = 'https://img.enrich.example/gail.png'  # another service's host
        self.run_to_completion(crm)
        with self.store.connect() as db:
            rows = db.execute('SELECT identifier,url,chosen,source FROM contact_photo_links').fetchall()
        self.assertEqual([tuple(r) for r in rows], [('email:ann@acme.example', 'https://lib.salesflare.com/pictures/ann.png', 0, 'salesflare')])
        rows = {r['source_id']: r for r in self.store.events(['work-crm'])}
        self.assertNotIn('picture', rows['email:e1']['metadata']['contacts'][0])  # the link stays out of the message
        from machine.sources.salesflare import salesflare_picture
        self.assertEqual(salesflare_picture('https://staginglib.salesflare.com/p/x.jpg'), 'https://staginglib.salesflare.com/p/x.jpg')
        for other in ('http://lib.salesflare.com/p.png', 'https://lib.salesflare.com.evil.example/p.png', None, 5):
            self.assertIsNone(salesflare_picture(other))

    def test_each_batch_commits_with_its_progress_and_replay_is_idempotent(self):
        crm = FakeCRM()
        first = a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        self.assertTrue(first['more'])
        self.assertEqual(len(self.store.checkpoint('work-crm')['window']['pending']), 1)
        self.run_to_completion(crm)
        self.store.commit_page('work-crm', self.store.checkpoint('work-crm'), [])
        before = len(self.store.events(['work-crm']))
        self.run_to_completion(FakeCRM())  # next window rereads with overlap
        self.assertEqual(len(self.store.events(['work-crm'])), before)

    def test_inaccessible_account_is_recorded_not_fatal(self):
        crm = FakeCRM(forbidden={10})
        self.run_to_completion(crm)
        self.assertEqual({r['source_id'] for r in self.store.events(['work-crm'])}, {'meeting:7'})
        self.assertEqual(self.store.checkpoint('work-crm')['inaccessible_accounts'], [10])

    def test_failed_feed_keeps_the_batch_pending(self):
        crm = FakeCRM()
        a.sync_salesflare(self.store, {}, ACCOUNT, crm)  # first account committed
        pending = self.store.checkpoint('work-crm')['window']['pending']
        with patch.object(crm, 'get', side_effect=a.SourceError('network:TimeoutError:salesflare_read')):
            self.assertTrue(a.sync_salesflare(self.store, {}, ACCOUNT, crm)['more'])  # one hiccup: back of the round
            self.assertEqual(self.store.checkpoint('work-crm')['window']['pending'], pending)
            with self.assertRaises(a.SourceError):  # two in a row: Salesflare is down, the sync fails and backs off
                a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        self.assertEqual(self.store.checkpoint('work-crm')['window']['pending'], pending)

    def test_dates_as_epoch_milliseconds_or_text_parse(self):
        expected = a.dt.datetime(2026, 11, 1, 3, 49, 11, tzinfo=a.dt.timezone.utc)
        for value in (1793504951000, 1793504951000.0, '1793504951000', 1793504951, '2026-11-01T03:49:11.000Z',
                      '2026-11-01T04:49:11+01:00'):
            self.assertEqual(a.salesflare_time(value), expected, value)
        for value in (None, '', 'yesterday', True):
            with self.assertRaises(a.SourceError):
                a.salesflare_time(value)
        with self.assertRaises(a.SourceError):
            a.salesflare_time('2026-11-01T03:49:11')  # no timezone

    def test_an_email_dated_in_epoch_milliseconds_is_imported(self):
        crm = FakeCRM()
        email = crm.feeds[(10, 'email')][0]['email']
        email['date'] = int(a.dt.datetime.fromisoformat(email['date'].replace('Z', '+00:00')).timestamp() * 1000)
        self.run_to_completion(crm)
        rows = {r['source_id']: r for r in self.store.events(['work-crm'])}
        self.assertEqual(set(rows), {'email:e1', 'meeting:7'})
        self.assertNotIn('window', self.store.checkpoint('work-crm'))

    def test_one_unreadable_record_is_skipped_and_logged_not_the_round(self):
        crm = FakeCRM()
        crm.feeds[(10, 'email')].insert(0, {'id': 'bad', 'time': 'not a date', 'email': {
            'user_id': 7, 'date': None, 'subject': 'Broken', 'body': [],
            'addresses': {'from': {'email': 'ann@acme.example'}, 'to': [{'email': 'rep@example.com'}]}}})
        crm.feeds[(20, 'meeting-live')].append({'id': 9, 'time': None, 'subject': 'Broken', 'notes': 'Has notes', 'participants': []})
        with self.assertLogs('personal-assistant', 'WARNING') as logs:
            self.run_to_completion(crm)
        self.assertEqual({r['source_id'] for r in self.store.events(['work-crm'])}, {'email:e1', 'meeting:7'})
        state = self.store.checkpoint('work-crm')
        self.assertNotIn('window', state)  # the round finished and the watermark moved on
        self.assertIsNotNone(state['watermark'])
        joined = '\n'.join(logs.output)
        self.assertIn('item=email:bad error=salesflare_invalid_timestamp', joined)
        self.assertIn('item=meeting:9 error=salesflare_invalid_timestamp', joined)
        self.assertNotIn('Broken', joined)  # no subjects or bodies in the log

    def test_an_unreadable_account_date_still_lists_the_account(self):
        crm = FakeCRM()
        crm.accounts[10]['last_email_date'] = 'garbage'
        self.assertIn(10, a.salesflare_recent_accounts(crm, 'last_email_date', NOW - a.dt.timedelta(days=1)))

    def test_only_read_routes_and_exact_identity(self):
        client = a.Salesflare({}, ACCOUNT)
        for path in ['/accounts/10/contacts', '/accounts/10/users', '/me/settings']:
            with self.assertRaises(a.SourceError):
                client.get(path)
        for me in [{'id': 2, 'email': 'owner@example.com', 'team': {'id': 1}},
                   {'id': 1, 'email': 'other@example.com', 'team': {'id': 1}},
                   {'id': 1, 'email': 'owner@example.com', 'team': {'id': 9}}]:
            with patch.object(client, 'get', return_value=me), self.assertRaises(a.SourceError):
                client.profile()

    def test_unbounded_account_listing_fails_visibly(self):
        crm = FakeCRM()
        with patch_everywhere(a, 'salesflare_time', return_value=NOW):
            with self.assertRaises(a.SourceError):
                a.salesflare_recent_accounts(crm, 'last_email_date', NOW, page=1, max_pages=2)

    def test_joins_only_pipeline_linked_accounts_then_reads_their_timeline(self):
        joining = {**ACCOUNT, 'join_pipelines': [1, 318]}
        crm = FakeCRM(forbidden={10, 20}, opportunities={(10, 318)})
        for _ in range(10):
            if not a.sync_salesflare(self.store, {}, joining, crm)['more']:
                break
        self.assertEqual(crm.joined, [10])  # Globex has no Customers/Larger prospects opportunity
        self.assertEqual({r['source_id'] for r in self.store.events(['work-crm'])}, {'email:e1'})
        state = self.store.checkpoint('work-crm')
        self.assertEqual([j['id'] for j in state['joined_accounts']], [10])
        self.assertEqual(state['inaccessible_accounts'], [20])

    def test_join_is_off_without_explicit_pipelines(self):
        crm = FakeCRM(forbidden={10}, opportunities={(10, 1)})
        self.run_to_completion(crm)
        self.assertEqual(crm.joined, [])
        with self.assertRaises(a.SourceError):
            a.Salesflare({}, ACCOUNT).join_account(10)

    def test_join_posts_only_the_owner_to_one_account(self):
        client = a.Salesflare({}, {**ACCOUNT, 'join_pipelines': [1]})
        with patch.object(client, 'send') as send:
            client.join_account(10)
        send.assert_called_once_with('/accounts/10/users', None, [{'id': 1}])

    def due_now(self, *meetings):
        """Time passes until the next notes check of these watched meetings."""
        state = self.store.checkpoint('work-crm')
        for key in meetings:
            state['notes_watch'][key]['next'] = iso(0.01)
        self.store.commit_page('work-crm', state, [], record_sync=False)

    def test_late_notes_are_picked_up_by_rechecking_only_meetings_without_them(self):
        crm = FakeCRM()
        self.run_to_completion(crm)  # first window
        watch = self.store.checkpoint('work-crm')['notes_watch']
        # No notes yet (8), and notes on a meeting less than a day old (7): both watched, from 2 hours, a day, ... after
        self.assertEqual(set(watch), {'7', '8'})
        self.assertEqual(a.dt.datetime.fromisoformat(watch['8']['next']),
                         a.dt.datetime.fromisoformat(iso(6).replace('Z', '+00:00')) + a.dt.timedelta(days=1))
        crm.feeds[(20, 'meeting-live')][1]['notes'] = '<p>Notes added later</p>'  # the meeting's date stays the same
        crm.calls.clear()
        self.run_to_completion(crm)  # nothing due, nothing changed: two short list pages and no account read
        self.assertEqual([p for p, _ in crm.calls], ['/accounts', '/accounts'])
        self.assertNotIn('meeting:8', {r['source_id'] for r in self.store.events(['work-crm'])})
        self.due_now('8')
        crm.calls.clear()
        self.run_to_completion(crm)
        self.assertIn('meeting:8', {r['source_id'] for r in self.store.events(['work-crm'])})
        feeds = [(p, q['types']) for p, q in crm.calls if p.endswith('/feed')]
        # One read for both meeting kinds (each is a full meetings query on Salesflare's side), no email
        self.assertEqual(feeds, [('/accounts/20/feed', ['meeting-live', 'meeting-phone'])])
        self.assertIn('8', self.store.checkpoint('work-crm')['notes_watch'])  # under a day old: its notes may still grow

    def test_a_meeting_is_checked_for_notes_at_most_a_week(self):
        state, stamp = {}, NOW
        old = {'id': 1, 'time': iso(24 * 6), 'notes': ''}
        settled = {'id': 2, 'time': iso(30), 'notes': '<p>Done</p>'}
        fresh = {'id': 3, 'time': iso(1), 'notes': '<p>Draft</p>'}
        planned = {'id': 4, 'time': iso(-48), 'notes': ''}
        from machine.sources.salesflare import salesflare_notes_due, salesflare_watch_notes
        salesflare_watch_notes(state, 20, [old, settled, fresh, planned], stamp)
        watch = state['notes_watch']
        self.assertEqual(set(watch), {'1', '3', '4'})
        at = a.dt.datetime.fromisoformat(watch['1']['at'])
        self.assertEqual(a.dt.datetime.fromisoformat(watch['1']['next']), at + a.dt.timedelta(days=7))  # its last check
        due = salesflare_notes_due(state, stamp + a.dt.timedelta(days=1, hours=1))
        self.assertEqual({entry['at'] for entry in due}, {watch['1']['at'], watch['3']['at']})
        self.assertNotIn('1', state['notes_watch'])  # the week is over: no more checks, read or not
        self.assertEqual(a.dt.datetime.fromisoformat(state['notes_watch']['3']['next']),
                         a.dt.datetime.fromisoformat(watch['3']['at']) + a.dt.timedelta(days=3))
        salesflare_watch_notes(state, 20, [], stamp)  # read again and gone from the feed: not watched any more
        self.assertNotIn('notes_watch', state)

    def test_a_quiet_round_lists_one_page_per_field_and_reads_no_account(self):
        crm = FakeCRM()
        for n in range(25):  # more than two pages of accounts with email today
            crm.accounts[1000 + n] = {'id': 1000 + n, 'name': f'Co {n}', 'domain': f'co{n}.example',
                                      'last_email_date': iso(1 + n / 10), 'last_meeting_date': None, 'customers': []}
        self.run_to_completion(crm)
        self.assertEqual(listed(crm), [('last_email_date', 0), ('last_meeting_date', 0)])  # one filtered page each
        crm.calls.clear()
        self.store.commit_page('work-crm', {**self.store.checkpoint('work-crm'), 'notes_watch': {}}, [], record_sync=False)
        last_round = self.store.checkpoint('work-crm')['last_round']
        self.run_to_completion(crm)
        self.assertEqual([p for p, _ in crm.calls], ['/accounts', '/accounts'])
        self.assertEqual(listed(crm), [('last_email_date', 0), ('last_meeting_date', 0)])
        state = self.store.checkpoint('work-crm')
        self.assertEqual(state['last_round'], last_round)  # the card keeps the last round that read accounts
        self.assertGreater(state['watermark'], last_round['at'])
        crm.accounts[1020]['last_email_date'] = iso(0)  # one new email, on an account well down the list
        crm.calls.clear()
        self.run_to_completion(crm)
        self.assertEqual([(p, q.get('types')) for p, q in crm.calls if p != '/accounts'],
                         [('/accounts/1020', None), ('/accounts/1020/feed', 'email'),
                          ('/accounts/1020/feed', ['meeting-live', 'meeting-phone'])])
        self.assertEqual(len([p for p, _ in crm.calls if p == '/accounts']), 2)

    def test_the_list_pages_on_until_it_reaches_the_last_rounds_mark(self):
        crm = FakeCRM()
        self.run_to_completion(crm)
        mark = self.store.checkpoint('work-crm')['marks']['last_email_date']
        self.assertEqual(mark['id'], 10)
        for n in range(15):  # more new activity than one page holds
            crm.accounts[2000 + n] = {'id': 2000 + n, 'name': f'New {n}', 'domain': f'new{n}.example',
                                      'last_email_date': iso(0.5 + n / 100), 'last_meeting_date': None, 'customers': []}
        crm.calls.clear()
        self.run_to_completion(crm)
        [query] = [q for p, q in crm.calls if p == '/accounts' and 'last_email_date' in q['q']]
        lowest = a.salesflare_time(a.json.loads(query['q'])['rules'][0]['value'][0])
        self.assertEqual(lowest, a.salesflare_time(mark['at']).replace(microsecond=0) - a.dt.timedelta(minutes=1))
        read = {int(p.split('/')[2]) for p, _ in crm.calls if p.startswith('/accounts/') and not p.endswith('/feed')}
        self.assertEqual(read, set(range(2000, 2015)))  # Acme, at the mark, is not read again
        self.assertEqual(self.store.checkpoint('work-crm')['marks']['last_email_date']['id'], 2000)

    def test_the_filtered_list_pages_by_id_and_answers_newest_first(self):
        from machine.sources.salesflare import salesflare_recent_stamps
        crm = FakeCRM()
        for n in range(15):  # more than one page; IDs in the opposite order of their dates
            crm.accounts[3000 - n] = {'id': 3000 - n, 'name': f'New {n}', 'domain': f'new{n}.example',
                                      'last_email_date': iso(0.5 + n / 100), 'last_meeting_date': None, 'customers': []}
        crm.accounts[3001] = {'id': 3001, 'name': 'Just below', 'domain': 'below.example',
                              'last_email_date': iso(48.01), 'last_meeting_date': None, 'customers': []}  # in the margin
        mark = {'at': iso(2), 'id': 10}  # Acme, read last round
        found = salesflare_recent_stamps(crm, 'last_email_date', NOW - a.dt.timedelta(hours=48), mark, page=10)
        self.assertEqual(listed(crm), [('last_email_date', 0), ('last_email_date', 10)])
        self.assertEqual(list(found), list(range(3000, 2985, -1)))  # newest first; not Acme at the mark, nor Globex
        found = salesflare_recent_stamps(crm, 'last_email_date', NOW - a.dt.timedelta(hours=48), page=100)
        self.assertNotIn(3001, found)  # older than the window, though within the filter's margin
        self.assertEqual(list(found)[-1], 10)

    def test_a_weekly_full_round_rereads_the_week_whatever_the_dates_say(self):
        crm = FakeCRM()
        self.run_to_completion(crm)
        state = self.store.checkpoint('work-crm')
        self.assertAlmostEqual(state['next_full'] - a.time.time(), 7 * 86400, delta=600)
        crm.feeds[(10, 'email')].append({'id': 'late', 'time': iso(30), 'email': {
            'user_id': 7, 'date': iso(30), 'subject': 'Taken in late', 'body': [],
            'addresses': {'from': {'email': 'ann@acme.example'}, 'to': [{'email': 'rep@example.com'}]}}})
        self.run_to_completion(crm)
        self.assertNotIn('email:late', {r['source_id'] for r in self.store.events(['work-crm'])})  # Acme's date didn't move
        self.store.commit_page('work-crm', {**self.store.checkpoint('work-crm'), 'next_full': 0}, [], record_sync=False)
        self.run_to_completion(crm)
        self.assertIn('email:late', {r['source_id'] for r in self.store.events(['work-crm'])})

    def test_noise_subjects_are_excluded_in_every_language_and_purged(self):
        for subject in ["Accepted: Demo @ Tue", "Geaccepteerd: Call",
                        "Accepté : Réunion", "Angenommen: Termin", "Aceptado: Llamada", "ACCEPTED: sync"]:
            self.assertTrue(a.email_subject_excluded({}, subject), subject)
        for subject in ["Re: Pricing", "Your offer was accepted: next steps", "Not accepted yet", "Dana's notes"]:
            self.assertFalse(a.email_subject_excluded({}, subject), subject)
        crm = FakeCRM()
        crm.feeds[(10, 'email')][0]['email']['subject'] = 'Accepted: Demo'
        self.run_to_completion(crm)
        self.assertNotIn('email:e1', {r['source_id'] for r in self.store.events(['work-crm'])})
        self.store.commit_page('work-gmail', {}, [{'account_id': 'work-gmail', 'source_id': 'g1', 'kind': 'gmail.message',
            'occurred_at': a.now(), 'title': "Accepted: Weekly sync", 'body': 'x', 'metadata': {}, 'deleted': False},
            {'account_id': 'work-gmail', 'source_id': 'g2', 'kind': 'gmail.message', 'occurred_at': a.now(),
             'title': 'Real customer question', 'body': 'x', 'metadata': {}, 'deleted': False}])
        self.assertEqual(self.store.purge_email_subject_exclusions({}), {'work-gmail': 1})
        self.assertEqual([r['source_id'] for r in self.store.events(['work-gmail'])], ['g2'])

    def meeting_events(self, store):
        """Each Salesflare meeting kept, as what a person sees and what links it: never the ingestion bookkeeping."""
        return {r['source_id']: (r['title'], r['body'], r['occurred_at'], r['metadata'])
                for r in store.events(['work-crm']) if r['source_id'].startswith('meeting:')}

    def with_more_meetings(self, crm):
        crm.feeds[(20, 'meeting-phone')] = [{'id': 11, 'time': iso(7), 'type': 'meeting-phone', 'subject': 'Call',
                                             'notes': '<p>Budget approved.</p>', 'person': {'email': 'rep@example.com'},
                                             'participants': [{'id': 200, 'name': 'Gail Globex', 'email': 'gail@globex.example',
                                                               'type': 'contact'}]}]
        crm.feeds[(10, 'meeting-live')] = [{'id': 12, 'time': iso(30), 'type': 'meeting-live', 'subject': 'Kickoff',
                                            'notes': '<p>Next step: <a href="https://example.com/plan">plan</a></p>',
                                            'description': '<p>Agenda</p>', 'person': {'email': 'rep@example.com'},
                                            'participants': [{'id': 100, 'name': 'Ann Acme', 'email': 'ann@acme.example',
                                                              'type': 'contact'}, {'id': 3, 'name': 'Rep', 'type': 'user'}]}]
        return crm

    def test_the_list_of_meetings_brings_the_same_events_as_the_feeds(self):
        feeds = self.with_more_meetings(FakeCRM())
        self.run_to_completion(feeds)
        listing = self.with_more_meetings(FakeCRM())
        listing.meetings_api = True
        other = a.Store(Path(self.temp.name) / 'listed.sqlite')
        for _ in range(40):
            if not a.sync_salesflare(other, {}, ACCOUNT, listing)['more']:
                break
        self.assertEqual(set(self.meeting_events(self.store)), {'meeting:7', 'meeting:11', 'meeting:12'})
        self.assertEqual(self.meeting_events(other), self.meeting_events(self.store))
        # One list for every account's meetings: no meeting feed read, no account listed by its meeting date
        self.assertEqual([p for p, _ in listing.calls].count('/meetings'), 1)
        self.assertEqual([q['types'] for p, q in listing.calls if p.endswith('/feed')], ['email'])
        self.assertEqual({field for field, _ in listed(listing)}, {'last_email_date'})
        self.assertNotIn('notes_watch', other.checkpoint('work-crm'))

    def test_late_notes_come_in_from_the_list_with_no_account_date_changing(self):
        crm = FakeCRM()
        crm.meetings_api = True
        self.run_to_completion(crm)
        self.assertNotIn('meeting:8', self.meeting_events(self.store))  # no notes yet
        crm.calls.clear()
        self.run_to_completion(crm)  # a quiet round: the email list and the list of meetings, nothing else
        self.assertEqual(sorted(p for p, _ in crm.calls), ['/accounts', '/meetings'])
        crm.feeds[(20, 'meeting-live')][1].update(notes='<p>Notes added later</p>', modified=iso(0))
        crm.calls.clear()
        self.run_to_completion(crm)
        self.assertIn('meeting:8', self.meeting_events(self.store))
        self.assertEqual(sorted(p for p, _ in crm.calls), ['/accounts', '/accounts/20', '/meetings'])  # its account, no feed
        crm.calls.clear()
        self.run_to_completion(crm)  # taken once: unchanged since, so its account isn't read again
        self.assertEqual(sorted(p for p, _ in crm.calls), ['/accounts', '/meetings'])

    def test_without_the_list_of_meetings_it_reads_the_feeds_and_asks_again_a_day_later(self):
        from machine.sources import salesflare as sf
        crm = FakeCRM()  # a Salesflare without GET /meetings answers 404
        self.run_to_completion(crm)
        self.assertIn('meeting:7', self.meeting_events(self.store))
        state = self.store.checkpoint('work-crm')
        self.assertIn('off_at', state['meetings_api'])
        crm.calls.clear()
        crm.accounts[20]['last_meeting_date'] = iso(0.5)
        self.run_to_completion(crm)
        self.assertNotIn('/meetings', [p for p, _ in crm.calls])  # not asked again the same day
        self.assertIn('/accounts/20/feed', [p for p, _ in crm.calls])
        state = self.store.checkpoint('work-crm')
        state['meetings_api']['off_at'] -= sf.SALESFLARE_MEETINGS_RECHECK
        self.store.commit_page('work-crm', state, [], record_sync=False)
        crm.meetings_api, crm.calls = True, []  # it ships
        self.run_to_completion(crm)
        self.assertEqual([p for p, _ in crm.calls].count('/meetings'), 1)
        self.assertNotIn('meetings_api', self.store.checkpoint('work-crm'))
        self.assertFalse([q for p, q in crm.calls if p.endswith('/feed') and q['types'] != 'email'])

    def test_live_and_phone_meetings_come_in_from_one_read(self):
        from machine.sources import salesflare as sf
        crm = FakeCRM()
        crm.feeds[(20, 'meeting-phone')] = [{'id': 11, 'time': iso(7), 'type': 'meeting-phone', 'subject': 'Call',
                                             'notes': '<p>Budget approved.</p>', 'participants': []}]
        self.run_to_completion(crm)
        self.assertTrue({'meeting:7', 'meeting:11'} <= {r['source_id'] for r in self.store.events(['work-crm'])})
        kinds = [q['types'] for p, q in crm.calls if p == '/accounts/20/feed']
        self.assertEqual(kinds, [['meeting-live', 'meeting-phone']])
        # On the wire: the types key repeated, which Salesflare reads as one list
        source = sf.Salesflare({}, {**ACCOUNT, 'credential': 'salesflare', 'credential_variable': 'K'})
        with patch('machine.sources.salesflare.credential', return_value='K=secret'), \
                patch('machine.sources.salesflare.urllib.request.urlopen', side_effect=TimeoutError) as opened, \
                self.assertRaises(sf.SourceError):
            source.get('/accounts/20/feed', {'types': sf.SALESFLARE_MEETING_TYPES})
        self.assertIn('types=meeting-live&types=meeting-phone', opened.call_args[0][0].full_url)

    def test_a_5xx_logs_its_route_with_ids_masked(self):
        from machine.sources import salesflare as sf
        self.assertEqual(sf.route_of('/accounts/123/feed'), '/accounts/{id}/feed')
        self.assertEqual(sf.route_of('/accounts/123'), '/accounts/{id}')
        self.assertEqual(sf.route_of('/accounts'), '/accounts')
        source = sf.Salesflare({}, {**ACCOUNT, 'credential': 'salesflare', 'credential_variable': 'K'})
        error = sf.urllib.error.HTTPError('https://crm.example/accounts/7/feed', 504, 'Gateway Timeout', {}, None)
        with patch('machine.sources.salesflare.credential', return_value='K=secret'), \
                patch('machine.sources.salesflare.urllib.request.urlopen', side_effect=error), \
                self.assertLogs(sf.LOG, 'WARNING') as logged, self.assertRaises(sf.SourceError) as raised:
            source.get('/accounts/7/feed', {'types': 'email'})
        self.assertEqual((raised.exception.status, raised.exception.route, str(raised.exception)),
                         (504, '/accounts/{id}/feed', 'salesflare:HTTP_504'))
        self.assertRegex(logged.output[0], r'salesflare answered route=/accounts/\{id\}/feed status=504 after=\d+s$')
        self.assertNotIn('7', logged.output[0].split('route=')[1].split()[0])
        # The sync's own failure line names the route too, not only salesflare:HTTP_504
        from machine.app.sync import error_route
        self.assertEqual(error_route(raised.exception), ' route=/accounts/{id}/feed')
        self.assertEqual(error_route(a.SourceError('salesflare', 504)), '')

    def test_a_feed_read_waits_a_minute_not_three(self):
        # A feed answers in about a second; a hang lasts until the gateway's 504 at 120 s. Account lists keep 180 s.
        import urllib.parse
        from machine.sources import salesflare as sf
        source = sf.Salesflare({}, {**ACCOUNT, 'credential': 'salesflare', 'credential_variable': 'K'})
        waits = []
        def urlopen(request, timeout):
            waits.append((sf.route_of(urllib.parse.urlsplit(request.full_url).path), timeout))
            raise TimeoutError()
        with patch('machine.sources.salesflare.credential', return_value='K=secret'), \
                patch('machine.sources.salesflare.urllib.request.urlopen', side_effect=urlopen):
            for path in ('/accounts/7/feed', '/accounts', '/accounts/7', '/me'):
                with self.assertRaises(sf.SourceError) as raised:
                    source.get(path, {'limit': 1})
                self.assertEqual(raised.exception.route, sf.route_of(path))
        self.assertEqual(waits, [('/accounts/{id}/feed', 60), ('/accounts', 180), ('/accounts/{id}', 180), ('/me', 60)])

    def test_a_profile_hiccup_after_a_recent_confirmation_does_not_fail_the_sync(self):
        # On a large team /me hangs now and then until Salesflare's gateway answers 504, like the other reads. A key
        # confirmed minutes before goes on; a first check, a refusal, another user or a changed key still fail.
        from machine.sources import salesflare as sf
        self.addCleanup(sf.SALESFLARE_CONFIRMED.clear)
        crm = FakeCRM()
        crm.key_fingerprint = lambda: 'key-1'
        hang = sf.SourceError('salesflare', 504, route='/me')
        with patch.object(crm, 'profile', side_effect=hang), self.assertRaises(sf.SourceError):
            a.sync_salesflare(self.store, {}, ACCOUNT, crm)  # never confirmed: fails as before
        self.assertTrue(a.sync_salesflare(self.store, {}, ACCOUNT, crm)['more'])  # confirmed
        with patch.object(crm, 'profile', side_effect=hang), self.assertLogs(sf.LOG, 'WARNING') as logged:
            self.assertFalse(a.sync_salesflare(self.store, {}, ACCOUNT, crm)['more'])  # the round goes on and ends
        self.assertRegex(logged.output[0], r'salesflare profile check skipped account=work-crm error=salesflare:HTTP_504 route=/me confirmed=\d+s ago')
        with patch.object(crm, 'profile', side_effect=sf.SourceError('network:TimeoutError:salesflare_read', route='/me')):
            a.sync_salesflare(self.store, {}, ACCOUNT, crm)  # a timeout is a hiccup too
        for error in (sf.SourceError('salesflare', 401, route='/me'), sf.SourceError('account_identity_mismatch')):
            with patch.object(crm, 'profile', side_effect=error), self.assertRaises(sf.SourceError):
                a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        crm.key_fingerprint = lambda: 'key-2'  # the owner pasted another key
        with patch.object(crm, 'profile', side_effect=hang), self.assertRaises(sf.SourceError):
            a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        crm.key_fingerprint = lambda: 'key-1'
        sf.SALESFLARE_CONFIRMED['work-crm'] = ('key-1', sf.time.monotonic() - sf.SALESFLARE_PROFILE_TRUSTED - 1)
        with patch.object(crm, 'profile', side_effect=hang), self.assertRaises(sf.SourceError):
            a.sync_salesflare(self.store, {}, ACCOUNT, crm)  # confirmed too long ago

    def test_the_key_fingerprint_is_the_keys_and_never_the_key(self):
        from machine.sources import salesflare as sf
        source = sf.Salesflare({}, {**ACCOUNT, 'credential': 'salesflare', 'credential_variable': 'K'})
        with patch('machine.sources.salesflare.credential', return_value='K=secret'):
            first = source.key_fingerprint()
        with patch('machine.sources.salesflare.credential', return_value='K=other'):
            self.assertNotEqual(source.key_fingerprint(), first)
        self.assertNotIn('secret', first)


class SalesflareStopAndRestart(unittest.TestCase):
    """The Salesflare card: Stop, Start and Restart (App.connector_sync), and what the card shows of a round."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        self.soon = []
        import threading
        lock = threading.Lock()
        self.app = type('App', (), {'config': {'accounts': [ACCOUNT, {'id': 'work-mail', 'service': 'gmail'}]}, 'store': self.store,
                                    'sync_lock': lambda _, account: lock, 'sync_soon': lambda _, account: self.soon.append(account),
                                    'connector_sync': a.App.connector_sync, 'collector_retired': a.App.collector_retired})()

    def test_the_card_shows_the_round_and_a_round_running_too_long_as_stuck(self):
        a.sync_salesflare(self.store, {}, ACCOUNT, FakeCRM())
        view = a.salesflare_progress(ACCOUNT, self.store.checkpoint('work-crm'))
        self.assertEqual((view['round']['accounts'], view['round']['done'], view['round']['stuck'], view['stopped']), (2, 1, False, None))
        self.assertEqual(view['keys_url'], 'https://app.example/#/settings/apikeys')
        state = self.store.checkpoint('work-crm')
        state['window']['until'] = (NOW - a.dt.timedelta(hours=3)).isoformat()
        self.assertTrue(a.salesflare_progress(ACCOUNT, state)['round']['stuck'])
        self.assertEqual(a.salesflare_progress({}, {})['keys_url'], 'https://app.salesflare.com/#/settings/apikeys')

    def test_stop_reads_nothing_until_start_which_goes_on_where_it_was(self):
        crm = FakeCRM()
        a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        pending = self.store.checkpoint('work-crm')['window']['pending']
        self.app.connector_sync({'account': 'work-crm', 'do': 'stop'})
        calls = len(crm.calls)
        self.assertEqual(a.sync_salesflare(self.store, {}, ACCOUNT, crm), {'mode': 'bootstrap', 'events': 0, 'stopped': True})
        self.assertEqual(len(crm.calls), calls)  # not even a profile read
        self.assertEqual(self.soon, [])
        self.app.connector_sync({'account': 'work-crm', 'do': 'start'})
        self.assertEqual((self.store.checkpoint('work-crm')['window']['pending'], self.soon), (pending, ['work-crm']))
        self.assertFalse(a.sync_salesflare(self.store, {}, ACCOUNT, crm).get('stopped'))

    def test_restart_drops_a_stuck_round_its_errors_and_wait_and_rereads_the_week(self):
        crm = FakeCRM()
        a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        self.store.failed('work-crm', a.SourceError('network:TimeoutError:salesflare_read', retry_after=3600))
        result = self.app.connector_sync({'account': 'work-crm', 'do': 'restart'})
        self.assertIsNone(result['salesflare']['round'])
        with self.store.connect() as db:
            row = db.execute('SELECT error,retry_at,failures FROM checkpoints WHERE account_id=?', ('work-crm',)).fetchone()
        self.assertEqual(tuple(row), (None, None, 0))
        self.assertEqual(self.store.checkpoint('work-crm')['next_full'], 0)
        a.sync_salesflare(self.store, {}, ACCOUNT, crm)
        self.assertEqual(len(self.store.checkpoint('work-crm')['window']['pending']), 1)  # a new round of the same accounts

    def test_try_now_reads_any_failed_connection_unless_it_asked_for_rest(self):
        self.app.read_now = self.soon.append
        self.store.failed('work-mail', a.SourceError('gmail_http', 400, retry_after=3600))
        self.assertEqual((self.app.connector_sync({'account': 'work-mail', 'do': 'now'}), self.soon), ({'ok': True, 'do': 'now'}, ['work-mail']))
        self.store.failed('work-mail', a.SourceError('gmail_http', 429, retry_after=3600))
        with self.assertRaisesRegex(ValueError, 'asked for a pause'):
            self.app.connector_sync({'account': 'work-mail', 'do': 'now'})
        self.assertEqual(self.soon, ['work-mail'])

    def test_only_a_salesflare_connection_and_only_these_three(self):
        for args in ({'account': 'work-mail', 'do': 'stop'}, {'account': 'nope', 'do': 'stop'}, {'account': 'work-crm', 'do': 'wipe'}):
            with self.assertRaises(ValueError):
                self.app.connector_sync(args)
        self.assertIn('connector_sync', a.DASHBOARD_ACTIONS)
        self.assertIn('connector_sync', a.OWNER_ACTIONS)


class SalesflareOldLinks(unittest.TestCase):
    """Schema step 16 (machine/store/salesflare_links.py): Salesflare emails and meetings stored with the old account
    link open the account's feed; anything else stays as it was, nothing becomes a new version, and a second run
    changes nothing. Plain and sealed databases."""
    OLD = 'https://app.example/#/accounts/{}/info/view'

    def event(self, source_id, kind, url, account='work-crm'):
        return {'account_id': account, 'source_id': source_id, 'kind': kind, 'occurred_at': iso(2), 'title': 'Pricing question',
                'body': 'From: ann@acme.example\n\nCan you send a quote?', 'metadata': {'thread_id': 't-' + source_id, 'source_url': url},
                'deleted': False}

    def events(self):
        return {'crm': [self.event('email:e1', 'salesflare.email', self.OLD.format(10)),
                        self.event('meeting:7', 'salesflare.meeting', self.OLD.format(20)),
                        self.event('email:e2', 'salesflare.email', self.OLD.format(10) + '?tab=1')],  # not the exact pattern
                'mail': [self.event('m1', 'gmail.message', self.OLD.format(10), account='work-mail')]}  # not Salesflare's

    def stored(self, store):
        with store.connect() as db:
            return {r['source_id']: (a.json.loads(r['metadata'])['source_url'], r['version'], r['content_hash'])
                    for r in db.execute('SELECT source_id,metadata,version,content_hash FROM events')}

    def step_again(self, path):
        """The database as one from before step 16, opened again: the step runs."""
        with closing(sqlite3.connect(path)) as db, db:
            db.execute('DELETE FROM schema_migrations WHERE version=16')
            db.execute('PRAGMA user_version=15')
        store = a.Store(path)
        with closing(sqlite3.connect(path)) as db:
            return store, db.execute('SELECT note FROM schema_migrations WHERE version=16').fetchone()[0]

    def test_old_links_open_the_feed_once_without_a_new_version(self):
        for protect in (False, True):
            with self.subTest(sealed=protect), tempfile.TemporaryDirectory() as temp:
                path = Path(temp) / 'events.sqlite'
                store = a.Store(path, protect=protect)
                for account, rows in self.events().items():
                    store.commit_page('work-' + account, {}, rows)
                before = self.stored(store)
                store, note = self.step_again(path)
                self.assertEqual(note, 'salesflare links: 2 of 3 moved to the feed')
                after = self.stored(store)
                self.assertEqual({k: v[0] for k, v in after.items()},
                                 {'email:e1': 'https://app.example/#/accounts/10/feed', 'meeting:7': 'https://app.example/#/accounts/20/feed',
                                  'email:e2': self.OLD.format(10) + '?tab=1', 'm1': self.OLD.format(10)})
                self.assertEqual({k: v[1] for k, v in after.items()}, {k: 1 for k in after})  # not a version
                self.assertEqual({k: after[k] for k in ('email:e2', 'm1')}, {k: before[k] for k in ('email:e2', 'm1')})
                # the hash moved along: the same messages read again with the new link are no news
                fresh = [{**e, 'metadata': {**e['metadata'], 'source_url': a.salesflare_link(ACCOUNT, e['source_id'] == 'email:e1' and 10 or 20)}}
                         for e in self.events()['crm'][:2]]
                store.commit_page('work-crm', {}, fresh)
                self.assertEqual(self.stored(store), after)
                if protect:
                    with closing(sqlite3.connect(path)) as db:
                        raw = db.execute("SELECT metadata FROM events WHERE source_id='email:e1'").fetchone()[0]
                    self.assertNotIn('/feed', raw)  # sealed again, not stored in the clear
                self.assertEqual(self.step_again(path)[1], 'salesflare links: 0 of 3 moved to the feed')
                self.assertEqual(self.stored(store), after)

    def test_only_the_exact_old_pattern_moves(self):
        from machine.store import salesflare_links
        self.assertEqual(salesflare_links.moved('https://app.example/#/accounts/10/info/view'), 'https://app.example/#/accounts/10/feed')
        for url in ('https://app.example/#/accounts/10/feed', 'https://app.example/#/accounts/10/info/view?x=1',
                    'https://app.example/#/accounts/x/info/view', 'https://app.example/#/contacts/10/info/view', None, 7):
            self.assertIsNone(salesflare_links.moved(url))


if __name__ == '__main__':
    unittest.main()
