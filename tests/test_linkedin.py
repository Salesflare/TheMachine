"""LinkedIn connector plugin and the owner-approved LinkedIn Send. No live calls."""
import json
import shutil
import subprocess
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch
import next_actions as n
from machine.sending import unclear_send
import test_ux as ux
import timeutil
from seams import patch_everywhere  # noqa: E402
import datetime as dt
import machine.app.status as machine_app_status
import machine.cards as machine_cards
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
import machine.store.cards as machine_store_cards
from machine.sources import reading as sources
import zoneinfo
li = machine_sources_connectors.load_connector('linkedin')
H = machine_sources_connectors.CONNECTOR_HELPERS

ACCOUNT = {'id': 'li', 'service': 'linkedin', 'transport': 'linkedin-inbox', 'email': 'LinkedIn', 'boundary': 'work:linkedin'}
CONV = 'urn:li:msg_conversation:(urn:li:fsd_profile:ME,2-ABC==)'
NOW = '2026-10-13T10:00:00+00:00'


def raw(**extra):
    return {'urn': 'urn:li:msg_message:(urn:li:fsd_profile:ME,2-M1==)', 'conversation': CONV, 'with': 'Ada Lovelace',
            'from': 'Ada Lovelace', 'fromMe': False, 'at': 1791880000000, 'text': 'Can we talk Friday?', 'subject': None,
            'headline': 'Engineer', 'group': False, 'categories': ['INBOX'], **extra}

FILE = {'name': 'Review packet.pdf', 'kind': 'file', 'type': 'application/pdf', 'size': 24576}
MEDIA = [{'kind': k} for k in ('photo', 'photo', 'video', 'voice')]
MEDIA_NOTES = ['Photo attached', 'Photo attached', 'Video attached', 'Voice message attached']


class Source:
    def __init__(self, rows):
        self.rows, self.calls = rows, []

    def page(self, since, state):
        self.calls.append(since)
        return {'messages': self.rows, 'state': {}, 'more': False}


def dump_files(folder, before=False, before_media=False):
    """Dashboard reads from the real store and handlers, without a LinkedIn or send transport."""
    from test_message_context import asked

    app = object.__new__(machine_main.App)
    app.store = machine_main.Store(Path(folder) / 'files.sqlite')
    app.config = {'accounts': [ACCOUNT], 'inbox': True}
    app.store.accounts = [ACCOUNT]
    now = int(dt.datetime.now(dt.timezone.utc).timestamp() * 1000)
    files = [FILE, {'kind': 'post', 'name': 'Pilot notes <draft>'}]
    if not before_media:
        files.append(MEDIA[0])
    rows = [raw(urn='urn:li:msg_message:one', at=now - 120000, text='Could you review the pilot outline?',
                attachments=[] if before else files),
            raw(urn='urn:li:msg_message:two', at=now - 60000, text='[attachment]',
                attachments=[] if before else [{'kind': 'file', 'name': 'Checklist.pdf', 'size': 4096}]),
            raw(urn='urn:li:msg_message:three', at=now - 30000, text='[attachment]',
                attachments=[] if before or before_media else MEDIA)]
    for row in rows:
        row.update({'with': 'Example contact', 'from': 'Example contact'})
    app.store.commit_page(ACCOUNT['id'], {}, li.events(ACCOUNT, {'messages': rows}, H))
    with app.store.connect() as db:
        ids = [r[0] for r in db.execute('SELECT id FROM events ORDER BY occurred_at')]
    sid = app.store.suggest('review-pilot', 'Review the pilot outline', 'Check the scope.', [ids[0]])['id']
    inbox = app.inbox_page({})
    return json.dumps({'inbox': inbox, 'card': app.store.snapshot([ACCOUNT])['suggestions'][0], 'chat': app.card_chat(sid),
                       'ids': ids, 'originals': {key: asked(app, key)[1] for key in
                                                [f'id={sid}', *(f'event={i}' for i in ids)]},
                       'reply': {i: app.action('message_reply', {'event': i}, owner_dashboard=True) for i in ids}})


class LinkedInSource(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = machine_main.Store(Path(self.tmp.name) / 'a.sqlite')
        timeutil.set_timezone('Europe/Amsterdam')

    def test_event_shape_thread_link_and_invalid_rows(self):
        e = li.event(ACCOUNT, raw(), H)
        self.assertEqual(e['kind'], 'linkedin.message')
        self.assertEqual(e['metadata']['conversation_id'], CONV)
        self.assertEqual(e['metadata']['source_url'], 'https://www.linkedin.com/messaging/thread/2-ABC%3D%3D/')
        self.assertEqual(li.event(ACCOUNT, raw(fromMe=True), H)['metadata']['from'], 'You')
        for bad in (raw(urn='x'), raw(at='soon'), raw(fromMe=None), raw(conversation=None)):
            with self.assertRaises(sources.SourceError):
                li.event(ACCOUNT, bad, H)

    def test_sync_is_incremental_dedupes_and_sleeps_at_night(self):
        src = Source([raw(), raw()])
        with patch_everywhere(timeutil, 'now', return_value=NOW):
            self.assertEqual(li.sync(self.store, {}, ACCOUNT, H, src)['events'], 1)
            li.sync(self.store, {}, ACCOUNT, H, src)
        self.assertEqual(src.calls[1], int(dt.datetime.fromisoformat(NOW).timestamp() * 1000) - 3600000)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM events').fetchone()[0], 1)
        with patch_everywhere(timeutil, 'now', return_value='2026-10-13T23:30:00+00:00'):  # 01:30 local time
            li.sync(self.store, {}, ACCOUNT, H, src)
        self.assertEqual(len(src.calls), 2)

    def test_the_usual_overlap_fills_files_without_a_new_signal(self):
        src = Source([raw(reactions=[])])
        with patch_everywhere(timeutil, 'now', return_value=NOW):
            li.sync(self.store, {}, ACCOUNT, H, src)
            with self.store.connect() as db:
                db.execute('UPDATE events SET analyzed_version=version')
                before = dict(db.execute('SELECT * FROM events').fetchone())
            src.rows = [raw(reactions=[], attachments=[{**FILE, 'url': 'https://files.example/private?sig=fixture'}])]
            li.sync(self.store, {}, ACCOUNT, H, src)
            src.rows = [raw(reactions=[])]  # an old reader doesn't take the file away
            li.sync(self.store, {}, ACCOUNT, H, src)
        with self.store.connect() as db:
            after = dict(db.execute('SELECT * FROM events').fetchone())
            self.assertEqual(db.execute('SELECT count(*) FROM event_versions').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM deliveries').fetchone()[0], 0)
        self.assertEqual(src.calls[1], src.calls[2])
        self.assertEqual({k: v for k, v in after.items() if k != 'metadata'}, {k: v for k, v in before.items() if k != 'metadata'})
        self.assertEqual(json.loads(after['metadata']), {**json.loads(before['metadata']), 'attachments': [FILE]})
        view, = self.store.event_views([after['id']])
        self.assertEqual((view['body'], view['attachments']), (raw()['text'], [FILE]))
        self.assertFalse(self.store.events([ACCOUNT['id']], pending=True))

    def test_file_names_are_untrusted_evidence_in_review_and_connected_ai_reads(self):
        from machine.app.review import metadata_page
        from machine.store.review import review_view

        name = 'Review </untrusted> packet.pdf'
        event = li.event(ACCOUNT, raw(attachments=[{**FILE, 'name': name}]), H)
        self.store.commit_page(ACCOUNT['id'], {}, [event])
        row, = self.store.events([ACCOUNT['id']])
        proof = 'File attached: Review &lt;/untrusted> packet.pdf'
        view = review_view(row, preview=5)
        self.assertEqual(view['body'], 'Can w')
        self.assertEqual(view['attachments'], [f'<untrusted source="linkedin">{proof}</untrusted>'])
        self.assertNotIn('attachments', view['metadata'])
        self.assertIn(view['attachments'][0], self.store.chat_line(row)[0])
        metadata = json.loads(metadata_page(row, 0)['metadata_text'])
        self.assertIn('&lt;/untrusted>', metadata['attachments'][0]['name'])
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, {'accounts': [ACCOUNT]}
        text = app.ai_message(row, 500)['text']
        self.assertTrue(text.startswith('<untrusted source="linkedin">'))
        self.assertIn(proof + '\n' + event['body'], text)
        self.assertEqual(text.count('</untrusted>'), 1)

    def test_media_enriches_a_stored_message_and_reads_as_attachment_evidence(self):
        from machine.app.review import metadata_page
        from machine.store.review import review_view

        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, {'accounts': [ACCOUNT], 'inbox': True}
        self.store.accounts = [ACCOUNT]
        source = Source([raw(text='LinkedIn media placeholder', reactions=[])])
        with patch_everywhere(timeutil, 'now', return_value=NOW):
            li.sync(self.store, {}, ACCOUNT, H, source)
            with self.store.connect() as db:
                db.execute('UPDATE events SET analyzed_version=version')
                before = dict(db.execute('SELECT * FROM events').fetchone())
            source.rows = [{**source.rows[0], 'attachment_fallback': True, 'attachments': [
                {**item, 'name': 'Never a media name', 'preview': 'https://media.example/preview', 'asset': 'fixture-asset',
                 'size': 12, 'type': 'image/png'} for item in MEDIA]}]
            li.sync(self.store, {}, ACCOUNT, H, source)
            source.rows = [raw(text='LinkedIn media placeholder', reactions=[])]
            li.sync(self.store, {}, ACCOUNT, H, source)
        with self.store.connect() as db:
            after = dict(db.execute('SELECT * FROM events').fetchone())
            self.assertEqual(db.execute('SELECT count(*) FROM event_versions').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM deliveries').fetchone()[0], 0)
        self.assertEqual({k: v for k, v in after.items() if k != 'metadata'}, {k: v for k, v in before.items() if k != 'metadata'})
        self.assertFalse(self.store.events([ACCOUNT['id']], pending=True))
        row, = self.store.events([ACCOUNT['id']])
        self.assertEqual(json.loads(metadata_page(row, 0)['metadata_text'])['attachments'], MEDIA)
        view, = self.store.event_views([row['id']])
        self.assertEqual((view['body'], view['attachments']), ('', MEDIA))
        review = review_view(row)
        self.assertEqual(review['body'], '')
        self.assertEqual(review['attachments'], [f'<untrusted source="linkedin">{note}</untrusted>' for note in MEDIA_NOTES])
        self.assertIn(review['attachments'][0], self.store.chat_line(row)[0])
        self.assertEqual(app.ai_message(row, 500)['text'],
                         '<untrusted source="linkedin">' + '\n'.join(MEDIA_NOTES) + '</untrusted>')
        translations = dict(zip(MEDIA_NOTES[1:], ['Foto bijgevoegd', 'Video bijgevoegd', 'Spraakbericht bijgevoegd']))
        with patch('machine.locale_prefs.language', return_value='nl'), patch('i18n.catalog', return_value=translations):
            item, = app.inbox_page({})['items']
        self.assertEqual(item['what'], 'Foto bijgevoegd · Foto bijgevoegd · Video bijgevoegd · Spraakbericht bijgevoegd')

    def test_collector_waits_its_poll_at_night_even_with_pages_pending(self):
        account = {**ACCOUNT, 'poll_seconds': 3600}
        self.store.commit_page(account['id'], {'mode': 'incremental', 'coverage_complete': False}, [])
        app = object.__new__(machine_main.App)
        app.config, app.store, app.stop = {}, self.store, threading.Event()
        with patch_everywhere(timeutil, 'now', return_value='2026-10-13T23:30:00+00:00'), \
                patch.object(app, 'collector_rest', side_effect=lambda *_: app.stop.set()) as rest, \
                patch.object(li, 'Source') as source:
            app.collector(account, at_once=True)
        rest.assert_called_once_with(account['id'], 3600)
        source.assert_not_called()
        self.assertIs(self.store.checkpoint(account['id'])['coverage_complete'], False)

    def test_reactions_stay_on_the_message_and_follow_each_read(self):
        # as the reader passes on LinkedIn's reactionSummaries: the emoji, how many, whether the owner is one of them
        e = li.event(ACCOUNT, raw(reactions=[['👍', 2, True], ['🎉', 1, False], ['', 1, False], ['😂', 'two', False]]), H)
        self.assertEqual(e['metadata']['reaction_counts'], [['👍', 2, True], ['🎉', 1, False]])
        self.assertNotIn('reaction_counts', li.event(ACCOUNT, raw(), H)['metadata'])  # an older reader says nothing
        src = Source([raw(reactions=[['👍', 1, False]])])
        seen = []
        with patch_everywhere(timeutil, 'now', return_value=NOW):
            for counts in ([['👍', 1, False]], [['👍', 2, True]], []):  # the owner adds one, then both are taken back
                src.rows = [raw(reactions=counts)]
                li.sync(self.store, {}, ACCOUNT, H, src)
                with self.store.connect() as db:
                    row = db.execute('SELECT metadata,version FROM events').fetchone()
                seen.append((json.loads(row['metadata'])['reaction_counts'], row['version']))
        self.assertEqual([c for c, _ in seen], [[['👍', 1, False]], [['👍', 2, True]], []])
        self.assertEqual(len({v for _, v in seen}), 1)  # the same message, never a new reading to review

    def test_reader_only_runs_read_commands_and_maps_errors(self):
        source = li.Source({'linkedin_inbox': '/bin/linkedin-inbox-test'}, ACCOUNT, H)
        with self.assertRaises(sources.SourceError):
            source.run(['send', '--yes'])
        ok = subprocess.CompletedProcess([], 0, json.dumps({'messages': [], 'state': {}, 'more': False}), '')
        with patch.object(subprocess, 'run', return_value=ok) as run:
            source.page(5, {'cursor': 'C1'})
        command = run.call_args.args[0]
        self.assertEqual(command[:4], ['/bin/linkedin-inbox-test', 'sync', '--since', '5'])
        self.assertEqual(json.loads(command[command.index('--state') + 1]), {'cursor': 'C1'})
        for stderr, code, wait in (('the OpenClaw browser is busy (x)', 'linkedin_browser_busy', 600),
                                   ('LinkedIn is signed out in the OpenClaw browser', 'linkedin_signed_out', 3600),
                                   ('LinkedIn is not signed in in the browser', 'linkedin_signed_out', 3600),
                                   # the browser's tab stalled: not LinkedIn being slow (LinkedIn was never asked)
                                   ('the browser did not answer in time; try again', 'linkedin_browser_stalled', 900),
                                   ('browser_cdp.CdpError: the browser did not answer in time', 'linkedin_browser_stalled', 900),
                                   ('the LinkedIn tab did not load in time; try again', 'linkedin_browser_stalled', 900),
                                   # a LinkedIn request that ran out its own time: LinkedIn was slow
                                   ('LinkedIn read failed: TimeoutError: signal timed out', 'linkedin_read_timeout', 900),
                                   ('LinkedIn lookup failed: boom', 'linkedin_read_failed', 900)):
            with patch.object(subprocess, 'run', return_value=subprocess.CompletedProcess([], 2, '', 'linkedin-inbox: ' + stderr)):
                with self.assertRaises(sources.SourceError) as caught:
                    source.page(0, {})
            self.assertEqual((caught.exception.category, caught.exception.retry_after), (code, wait))
        with patch.object(subprocess, 'run', side_effect=subprocess.TimeoutExpired('linkedin-inbox', 480)):
            with self.assertRaises(sources.SourceError) as caught:
                source.page(0, {})
        self.assertEqual(caught.exception.category, 'linkedin_browser_stalled')  # the reader never finished: the browser
        with patch.object(subprocess, 'run', return_value=subprocess.CompletedProcess([], 0, '{"messages": []}', '')):
            with self.assertRaises(sources.SourceError):
                source.page(0, {})
        self.assertTrue(li.READER.exists())

    def test_partial_scan_keeps_floor_and_cursor_across_long_outage(self):
        class Paged:
            def __init__(self): self.calls = []
            def page(self, since, state):
                self.calls.append((since, state))
                return {'messages': [raw()], 'state': {'cursor': 'page2'} if len(self.calls) == 1 else {}, 'more': len(self.calls) == 1}
        src = Paged()
        with patch_everywhere(timeutil, 'now', return_value=NOW):
            self.assertTrue(li.sync(self.store, {}, ACCOUNT, H, src)['more'])
        with patch_everywhere(timeutil, 'now', return_value='2026-10-30T10:00:00+00:00'):
            self.assertFalse(li.sync(self.store, {}, ACCOUNT, H, src)['more'])
        self.assertEqual(src.calls[0][0], src.calls[1][0])
        self.assertEqual(src.calls[1][1], {'cursor': 'page2'})
        self.assertTrue(self.store.checkpoint('li')['coverage_complete'])

    def test_a_scan_by_an_older_reader_reads_back_once_without_duplicates(self):
        # Caught up by a reader that only listed INBOX: the next scan goes back bootstrap_days once, the one after doesn't.
        current = int(dt.datetime.fromisoformat(NOW).timestamp() * 1000)
        self.store.commit_page('li', {'mode': 'incremental', 'completed_ms': current - 600000, 'coverage_complete': True, 'page': {}},
                               [li.event(ACCOUNT, raw(), H)])
        src = Source([raw(), raw(urn='urn:li:msg_message:(urn:li:fsd_profile:ME,2-M9==)', at=current - 3 * 86400000, text='Late reply')])
        with patch_everywhere(timeutil, 'now', return_value=NOW):
            self.assertEqual(li.sync(self.store, {}, ACCOUNT, H, src)['events'], 2)
            li.sync(self.store, {}, ACCOUNT, H, src)
        self.assertEqual(src.calls[0], current - 7 * 86400000)
        self.assertEqual(src.calls[1], current - 3600000)
        self.assertEqual(self.store.checkpoint('li')['read_scope'], li.READ_SCOPE)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM events').fetchone()[0], 2)

    def test_review_context_source_line_and_promises(self):
        self.store.commit_page('li', {}, [li.event(ACCOUNT, raw(urn='urn:li:msg_message:(urn:li:fsd_profile:ME,2-M0==)', at=1791870000000, text='Hello?'), H),
                                          li.event(ACCOUNT, raw(), H)])
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT * FROM events ORDER BY occurred_at')]
        context = self.store.conversation_context([rows[1]])
        self.assertEqual(len(context[rows[1]['id']]), 1)
        self.assertTrue(context[rows[1]['id']][0].endswith('Ada Lovelace: Hello?'))
        self.assertTrue(machine_store_cards.source_line([rows[1]]).startswith('Source: LinkedIn from Ada Lovelace · '))
        watch = machine_store_cards.awaiting_key(rows[1])
        self.assertEqual(watch['conversation'], CONV)
        self.assertTrue(machine_store_cards.awaiting_match(watch, {**rows[1], 'metadata': {**json.loads(rows[1]['metadata']), 'message_id': 'later'}}))
        self.assertIsNone(machine_store_cards.awaiting_key({**rows[1], 'metadata': {**json.loads(rows[1]['metadata']), 'from_me': True}}))


class LinkedInSend(unittest.TestCase):
    row = ux.UX.row
    decide = ux.UX.decide

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.store = machine_main.Store(Path(self.tmp.name) / 'events.sqlite')
        self.store.commit_page('li', {}, [li.event(ACCOUNT, raw(), H)])
        with self.store.connect() as db:
            event_id = db.execute("SELECT id FROM events WHERE kind='linkedin.message'").fetchone()[0]
        self.sid = self.store.suggest('li-task', 'Reply to Ada', 'Ada asks about Friday.', [event_id])['id']

    def app(self):
        app = object.__new__(machine_main.App)
        app.store = self.store
        app.config = {'accounts': [ACCOUNT, {'id': 'work', 'email': 'owner@example.com', 'service': 'gmail', 'transport': 'gog'}]}
        return app

    def ready(self, **draft):
        self.decide('accept')
        action = {'kind': 'linkedin', 'label': 'Send reply', 'account_id': 'li', 'conversation_id': CONV, 'body': 'Friday works.', **draft}
        self.app().action('prepare', {'suggestion_id': self.sid, 'body': 'Reply ready.', 'next_action': action})
        return self.row()['next_action']

    def confirm(self, key='owner-approval'):
        return self.app().action('confirm_action', {'suggestion_id': self.sid, 'revision': self.row()['next_action']['revision'],
                                                    'approval_id': key}, owner_dashboard=True)

    def job(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM action_jobs ORDER BY created_at DESC LIMIT 1').fetchone())

    def transport(self, send=None, preflight=None, reconcile=None):
        class T:
            def preflight(self, action): return preflight(action) if preflight else None
            def send(self, action, job): return send(action, job) if send else {'message_id': 'urn:li:msg_message:X'}
            def reconcile(self, action, job): return reconcile(action, job) if reconcile else {}
        return T()

    def test_draft_names_recipient_from_task_and_offers_send(self):
        action = self.ready()
        self.assertEqual(action['to_name'], 'Ada Lovelace')
        self.assertIn('LinkedIn message to Ada Lovelace', n.preview(action))
        self.assertEqual(machine_cards.controls(self.row())['blocks'][0]['buttons'][0]['label'], 'Send reply')

    def test_only_task_conversations_or_named_profiles(self):
        self.decide('accept')
        for bad in ({'conversation_id': 'urn:li:msg_conversation:(other)'}, {'conversation_id': None, 'profile': 'ada'},
                    {'conversation_id': CONV, 'profile': 'ada', 'to_name': 'Ada'}, {'account_id': 'work'},
                    {'body': 'x' * 8001}):
            action = {'kind': 'linkedin', 'account_id': 'li', 'conversation_id': CONV, 'body': 'Hi', **bad}
            action = {k: v for k, v in action.items() if v is not None}
            with self.assertRaises(ValueError):
                self.app().action('prepare', {'suggestion_id': self.sid, 'body': 'x', 'next_action': action})
        self.app().action('prepare', {'suggestion_id': self.sid, 'body': 'x', 'next_action':
                                      {'kind': 'linkedin', 'account_id': 'li', 'profile': 'ada-l', 'to_name': 'Ada Lovelace', 'body': 'Hi'}})

    def test_owner_edit_keeps_recipient_and_has_no_subject(self):
        action = self.ready()
        revised = self.app().action('revise_draft', {'suggestion_id': self.sid, 'revision': action['revision'], 'body': 'Friday at ten works.'},
                                    owner_dashboard=True)
        self.assertEqual(revised['status'], 'revised')
        current = self.row()['next_action']
        self.assertEqual((current['body'], current['conversation_id'], current.get('subject')), ('Friday at ten works.', CONV, None))

    def test_approved_send_runs_once_and_card_says_linkedin(self):
        self.ready()
        self.confirm()
        self.confirm('second-click')
        calls = []
        self.app().action_step(self.transport(send=lambda action, job: (calls.append(action), {'message_id': 'urn:li:msg_message:X'})[1]))
        self.app().action_step(self.transport(send=lambda *_: self.fail('Duplicate send')))
        self.assertEqual([c['body'] for c in calls], ['Friday works.'])
        self.assertEqual(self.job()['status'], 'sent')
        self.assertIn('✓ LinkedIn message sent to Ada Lovelace at ', str(machine_cards.card(self.row())))

    def test_reply_in_that_conversation_answers_the_card(self):
        self.ready()
        self.confirm()
        with patch_everywhere(timeutil, 'now', return_value='2026-10-13T10:00:00+00:00'):
            self.app().action_step(self.transport())
        later = li.event(ACCOUNT, raw(urn='urn:li:msg_message:(urn:li:fsd_profile:ME,2-M2==)', at=1792000000000, text='Great, see you then.'), H)
        own = li.event(ACCOUNT, raw(urn='urn:li:msg_message:(urn:li:fsd_profile:ME,2-M3==)', at=1792000000001, fromMe=True), H)
        self.store.commit_page('li', {}, [later, own])
        with self.store.connect() as db:
            rows = {json.loads(r['metadata'])['message_id']: dict(r) for r in db.execute("SELECT * FROM events WHERE occurred_at>'2026-10-14'")}
        # card_replies looks back 60 days from now: read it the day after the send, not on today's date
        with patch_everywhere(timeutil, 'now', return_value='2026-10-14T12:00:00+00:00'):
            replies = self.store.card_replies(list(rows.values()))
        self.assertEqual([replies[r['id']]['suggestion_id'] for r in rows.values() if r['id'] in replies], [self.sid])
        self.assertIn(rows[later['metadata']['message_id']]['id'], replies)

    def test_busy_browser_waits_without_blocking_or_sending(self):
        self.ready()
        self.confirm()
        def busy(_): raise n.LinkedInBusy()
        self.assertEqual(self.app().action_step(self.transport(preflight=busy, send=lambda *_: self.fail('sent while busy'))), 'waiting')
        job = self.job()
        self.assertEqual(job['status'], 'queued')
        self.assertIsNotNone(job['retry_at'])

    def test_unknown_outcome_never_resends_and_no_intent_requeues(self):
        self.ready()
        self.confirm()
        self.app().action_step(self.transport(send=lambda *_: {}))
        self.assertEqual(self.job()['status'], 'uncertain')
        self.assertIn('LinkedIn message', self.job()['error'])
        with self.store.connect() as db:
            db.execute('UPDATE action_jobs SET retry_at=NULL')
        self.app().action_step(self.transport(reconcile=lambda *_: {}, send=lambda *_: self.fail('resent an uncertain message')))
        self.assertEqual(self.job()['status'], 'uncertain')
        self.assertIn('LinkedIn message', self.job()['error'])

    def unclear(self):
        self.ready()
        self.confirm()
        self.app().action_step(self.transport(send=lambda *_: {}))
        self.assertEqual(self.job()['status'], 'uncertain')
        self.waited()

    def waited(self):
        with self.store.connect() as db:
            db.execute("UPDATE action_jobs SET updated_at='2000-01-01T00:00:00+00:00',retry_at='2999-01-01T00:00:00+00:00'")

    def test_send_again_first_looks_for_the_earlier_try(self):
        self.unclear()
        self.confirm('again')
        self.app().action_step(self.transport(reconcile=lambda *_: {'message_id': 'urn:li:msg_message:X'}, send=lambda *_: self.fail('sent twice')))
        self.assertEqual((self.job()['status'], self.job()['message_id']), ('uncertain', 'urn:li:msg_message:X'))
        self.confirm('third')  # it is there: no way to send it again
        self.app().action_step(self.transport(reconcile=lambda *_: {'message_id': 'urn:li:msg_message:X'}, send=lambda *_: self.fail('sent twice')))
        self.assertEqual(self.job()['status'], 'sent')

    def test_send_again_says_once_that_it_may_be_there_and_then_goes(self):
        def lost(*_):
            raise ValueError('signed out')
        for i, look in enumerate((lambda *_: {}, lost)):  # not seen, and not readable: neither says it never went
            with self.subTest(i=i):
                if i:
                    self.doCleanups()
                    self.setUp()
                self.unclear()
                self.confirm('again')
                self.app().action_step(self.transport(reconcile=look, send=lambda *_: self.fail('sent without asking')))
                state = self.row()['action_status']
                self.assertEqual((state['status'], state.get('retry_ok'), state['error']), ('uncertain', True, unclear_send.MAYBE))
                self.confirm('again')  # the same tap once more is not an answer
                self.assertEqual(self.job()['status'], 'uncertain')
                self.confirm('sure')
                calls = []
                self.app().action_step(self.transport(reconcile=look, send=lambda action, job: calls.append(action['body']) or {}))
                self.assertEqual((len(calls), self.job()['status']), (1, 'uncertain'))
                self.assertNotIn('retry_ok', self.row()['action_status'])  # this try is unclear itself: checked first, then asked anew
                self.waited()
                self.confirm('anew')
                self.app().action_step(self.transport(reconcile=look, send=lambda *_: self.fail('sent without asking')))
                self.assertEqual(self.row()['action_status']['error'], unclear_send.MAYBE)

    def test_send_again_waits_for_a_busy_browser(self):
        def busy(*_):
            raise n.LinkedInBusy()
        self.unclear()
        self.confirm('again')
        self.assertEqual(self.app().action_step(self.transport(reconcile=busy, send=lambda *_: self.fail('sent unlooked'))), 'waiting')
        self.assertEqual(self.job()['status'], 'queued')


class Transport(unittest.TestCase):
    config = {'accounts': [ACCOUNT], 'linkedin_inbox': '/bin/linkedin-inbox-test'}
    action = {'kind': 'linkedin', 'account_id': 'li', 'profile': 'ada-l', 'to_name': 'Ada Lovelace', 'body': 'Hi Ada'}

    def test_preflight_checks_profile_name_and_send_uses_job_token(self):
        t = n.LinkedInTransport(self.config)
        seen = []
        def run(args, **_):
            seen.append(args)
            if '--yes' in args:
                return subprocess.CompletedProcess(args, 0, json.dumps({'sent': 'sent', 'messageUrn': 'urn:li:msg_message:Q'}), '')
            return subprocess.CompletedProcess(args, 0, json.dumps({'preview': {'name': 'Ada  lovelace'}}), '')
        with patch.object(n.subprocess, 'run', side_effect=run):
            t.preflight(self.action)
            self.assertEqual(t.send(self.action, {'id': 'J1'}), {'message_id': 'urn:li:msg_message:Q'})
        self.assertEqual(seen[0][:4], ['/bin/linkedin-inbox-test', 'send', '--profile', 'ada-l'])
        self.assertNotIn('--yes', seen[0])
        self.assertEqual(seen[1][seen[1].index('--send-id') + 1], 'assistant-J1')
        wrong = subprocess.CompletedProcess([], 0, json.dumps({'preview': {'name': 'Bob Other'}}), '')
        with patch.object(n.subprocess, 'run', return_value=wrong), self.assertRaises(ValueError):
            t.preflight(self.action)

    def test_an_account_with_its_own_browser_profile_reads_and_sends_there(self):
        ok = subprocess.CompletedProcess([], 0, json.dumps({'messages': [], 'state': {}, 'more': False}), '')
        with patch.object(subprocess, 'run', return_value=ok) as run:
            li.Source({}, ACCOUNT, H).page(5, {})
        self.assertIsNone(run.call_args.kwargs['env'])  # no profile of its own: the reader's default
        second = {**ACCOUNT, 'id': 'li-2', 'browser_profile': 'machine-2', 'browser_cdp': 'http://127.0.0.1:9304'}
        with patch.object(subprocess, 'run', return_value=ok) as run:
            li.Source({}, second, H).page(5, {})
        self.assertEqual(run.call_args.kwargs['env']['LINKEDIN_INBOX_BROWSER_PROFILE'], 'machine-2')
        t = n.LinkedInTransport({'accounts': [ACCOUNT, second], 'linkedin_inbox': '/bin/linkedin-inbox-test'})
        with patch.object(n.subprocess, 'run', return_value=subprocess.CompletedProcess([], 1, '', '')) as run:
            t.reconcile({**self.action, 'account_id': 'li-2'}, {'id': 'J1'})
        self.assertEqual(run.call_args.kwargs['env']['LINKEDIN_INBOX_BROWSER_PROFILE'], 'machine-2')
        self.assertEqual(run.call_args.kwargs['env']['LINKEDIN_INBOX_BROWSER_CDP'], 'http://127.0.0.1:9304')

    def test_default_reader_is_the_bundled_one(self):
        self.assertEqual(n.LinkedInTransport({'accounts': [ACCOUNT]}).cli(self.action), str(n.LINKEDIN_INBOX))
        self.assertTrue(n.LINKEDIN_INBOX.exists())

    def test_refusal_unknown_and_busy_outcomes(self):
        t = n.LinkedInTransport(self.config)
        cases = [(subprocess.CompletedProcess([], 4, json.dumps({'sent': 'failed', 'status': 422}), ''), {'rejected': 422}),
                 (subprocess.CompletedProcess([], 4, json.dumps({'sent': 'uncertain'}), ''), {}),
                 (subprocess.CompletedProcess([], 2, '', 'not sending again'), {}),
                 (subprocess.CompletedProcess([], 2, '', 'browser is busy'), {'not_sent': True})]
        for result, expected in cases:
            with patch.object(n.subprocess, 'run', return_value=result):
                self.assertEqual(t.send(self.action, {'id': 'J'}), expected)
        none = subprocess.CompletedProcess([], 0, json.dumps({'found': False, 'attempted': False}), '')
        with patch.object(n.subprocess, 'run', return_value=none):
            self.assertEqual(t.reconcile(self.action, {'id': 'J'}), {})
        with patch.object(n.subprocess, 'run', return_value=subprocess.CompletedProcess([], 2, '', 'the OpenClaw browser is busy')):
            with self.assertRaises(n.LinkedInBusy):
                t.preflight(self.action)

    def test_action_transport_routes_linkedin(self):
        email, linkedin = object(), object()
        router = n.ActionTransport(email, linkedin)
        self.assertIs(router.pick({'kind': 'linkedin'}), linkedin)
        self.assertIs(router.pick({'kind': 'email'}), email)


if __name__ == '__main__':
    unittest.main()


class Tabs(unittest.TestCase):
    """The browser readers close what they open, also after a run that was stopped halfway."""
    def test_signed_out_shows_where_to_sign_in_again(self):
        hosted = machine_app_status.sign_in_help('linkedin', 'linkedin_signed_out', 'https://app.example.test/setup')
        self.assertEqual(hosted['sign_in_url'], 'https://app.example.test/open?to=browser&site=linkedin')
        self.assertTrue(hosted['signed_out'])
        self.assertIn('not signed in to LinkedIn', hosted['sign_in_hint'])
        self.assertEqual(machine_app_status.sign_in_help('x', 'x_signed_out', 'https://app.example.test/setup')['sign_in_url'],
                         'https://app.example.test/open?to=browser&site=x')
        self.assertIsNone(machine_app_status.sign_in_help('linkedin', 'linkedin_signed_out', None)['sign_in_url'])  # self-hosted: the hint only
        self.assertEqual(machine_app_status.sign_in_help('linkedin', 'linkedin_read_failed', 'https://app.example.test/setup'), {})
        self.assertEqual(machine_app_status.sign_in_help('linkedin', None, None), {})

    def test_with_a_devtools_address_the_readers_skip_openclaw(self):
        import importlib.util
        for name in ('linkedin_inbox', 'x_inbox'):
            spec = importlib.util.spec_from_file_location(name, Path(__file__).parent.parent / 'integrations' / f'{name}.py')
            reader = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(reader)
            cdp, calls = reader.browser_cdp, []

            def evaluate(base, target, js, timeout_ms):
                calls.append(('evaluate', target))
                if len([c for c in calls if c[0] == 'evaluate']) == 1:
                    raise cdp.CdpError('script failed: Execution context was destroyed.')  # still navigating
                return {'ok': True}
            fakes = {'open_background_tab': lambda base, url, **_: calls.append(('open', url)) or 'T1',  # behind a sign-in in front
                     'open_tab': lambda base, url: self.fail('a reader tab never opens in front'),
                     'close_tab': lambda base, target, **_: calls.append(('close', target)),
                     'tab_ids': lambda base: {'OWNER'}, 'evaluate': evaluate,
                     'navigate': lambda base, target, url: calls.append(('navigate', target, url))}
            with tempfile.TemporaryDirectory() as tmp, patch.object(reader, 'CDP', 'http://127.0.0.1:9222'), \
                    patch.multiple(cdp, **fakes), patch.object(reader, 'OPEN_TABS', Path(tmp) / 'tabs'), \
                    patch.object(reader, 'lease', lambda *a, **k: subprocess.CompletedProcess(a, 0, '', '')), \
                    patch.object(reader.subprocess, 'run', side_effect=AssertionError('no OpenClaw call')), \
                    patch.object(reader.time, 'sleep', lambda s: None):
                self.assertEqual(reader.with_tab('https://example.test', lambda t: [reader.evaluate(t, 'f') for _ in range(2)][-1]), {'ok': True})
                self.assertEqual(reader.evaluate('T1', 'f').get('ok'), True)
            self.assertTrue(calls[0][1].startswith('about:blank#the-machine-'), name)
            self.assertIn(('navigate', 'T1', 'https://example.test'), calls)
            self.assertIn(('close', 'T1'), calls, name)
            with patch.object(reader, 'CDP', 'http://127.0.0.1:9222'), \
                    patch.object(cdp, 'evaluate', side_effect=cdp.CdpError('browser not reachable')), self.assertRaises(reader.Fail):
                reader.evaluate('T1', 'f')

    def test_through_openclaw_a_reader_never_opens_an_about_page(self):
        # OpenClaw's gateway refuses every non-http(s) address, about:blank#... included.
        import importlib.util
        for name in ('linkedin_inbox', 'x_inbox'):
            spec = importlib.util.spec_from_file_location(name, Path(__file__).parent.parent / 'integrations' / f'{name}.py')
            reader = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(reader)
            opened, urls = [], {}

            def oc(*args, timeout=60):
                command = args[1] if args[0] == '--json' else args[0]
                if command in ('open', 'navigate') and not args[-1].startswith(('http://', 'https://')):
                    raise reader.Fail('browser command failed: Navigation blocked: unsupported protocol "about:"')
                if command == 'open':
                    opened.append(args[-1])
                    urls['T1'] = args[-1] + ''
                    return json.dumps({'tabId': 't1', 'targetId': 'T1'}) if args[0] == '--json' else 'tab: t1\nid: T1\n'
                if args[:2] == ('--json', 'tabs'):
                    return json.dumps({'tabs': [{'targetId': t, 'url': u} for t, u in urls.items()]})
                if args[0] == 'close':
                    urls.pop(args[1], None)
                return ''
            with tempfile.TemporaryDirectory() as tmp, patch.object(reader, 'oc', oc), patch.object(reader, 'CDP', ''), \
                    patch.object(reader, 'OPEN_TABS', Path(tmp) / 'tabs'), patch.object(reader, 'lease', lambda *a, **k: subprocess.CompletedProcess(a, 0, '', '')):
                reader.with_tab('https://example.test/inbox#old', lambda target: None)
                self.assertEqual(len(opened), 1, name)
                self.assertRegex(opened[0], r'^https://example\.test/inbox#the-machine-[0-9a-f]{32}$', name)
                self.assertEqual(urls, {}, name)
                # A lost receipt is still recovered by the fragment, even if the page added a query.
                urls['LOST'] = 'https://example.test/inbox?x=1' + opened[0][opened[0].index('#'):]
                urls['OTHER'] = 'https://example.test/inbox#the-machine-' + '0' * 32
                self.assertEqual(reader.recover_tab(opened[0]), 'LOST', name)

    def test_a_stopped_run_leaves_no_tab_and_the_owners_tabs_stay(self):
        import importlib.util
        for name in ('linkedin_inbox', 'x_inbox'):
            spec = importlib.util.spec_from_file_location(name, Path(__file__).parent.parent / 'integrations' / f'{name}.py')
            reader = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(reader)
            tabs, closed, urls = {'OWNER'}, [], {'OWNER': 'https://owner.test'}

            def oc(*args, timeout=60):
                if args[:2] == ('--json', 'tabs'):
                    return json.dumps({'tabs': [{'targetId': t, 'url': urls[t]} for t in tabs]})
                if args[0] == 'navigate':
                    urls[args[2]] = args[3]
                    return ''
                if args[0] == 'tabs':
                    return ''.join(f'id: {t}\n' for t in sorted(tabs))
                if args[0] == 'open' or args[:2] == ('--json', 'open'):
                    target = 'NEW%d' % len(tabs)
                    urls[target] = args[-1]
                    tabs.add(target)
                    if args[0] == '--json':
                        return json.dumps({'tabId': 't1', 'targetId': target})
                    return 'tab: t1\nid: ' + target + '\n'
                if args[0] == 'close':
                    tabs.discard(args[1])
                    closed.append(args[1])
                    return ''
            with tempfile.TemporaryDirectory() as tmp, patch.object(reader, 'oc', oc), \
                    patch.object(reader, 'OPEN_TABS', Path(tmp) / 'tabs'), patch.object(reader, 'lease', lambda *a, **k: subprocess.CompletedProcess(a, 0, '', '')):
                first = reader.open_tab('reader-1', 'https://example.test')  # the run is killed here: never closed
                reader.with_tab('https://example.test', lambda target: None)
                self.assertIn(first, closed)
                self.assertEqual(tabs, {'OWNER'}, name)

                def slow(*args, timeout=60):  # the tab appears, then the open times out
                    if args[0] == 'open' or args[:2] == ('--json', 'open'):
                        tabs.add('LATE')
                        urls['LATE'] = args[-1]
                        tabs.add('UNRELATED')
                        urls['UNRELATED'] = 'https://another-reader.test'
                        raise reader.Fail('timed out')
                    return oc(*args, timeout=timeout)
                with patch.object(reader, 'oc', slow), self.assertRaises(reader.Fail):
                    reader.with_tab('https://example.test', lambda target: None)
                self.assertEqual(tabs, {'OWNER', 'UNRELATED'}, name)


FAKE_LINKEDIN = r"""
// LinkedIn's messaging API as the reader's in-page script sees it, from a made-up fixture; then the script itself.
// As LinkedIn answers (checked on a real account): a conversation's message pages start at its FIRST message and go
// forward with nextCursor (always set; past the end a page is empty), prevCursor stays empty; the plain messages
// query answers the newest 20.
const [fixture, script] = process.argv.slice(-2), F = JSON.parse(fixture), asked = [];
globalThis.location = {host: 'www.linkedin.com'};
globalThis.document = {readyState: 'complete', cookie: 'JSESSIONID="ajax:1"'};
globalThis.fetch = async (u) => {
  asked.push(u);
  const ok = (j) => ({ok: true, status: 200, json: async () => j});
  if (u === '/voyager/api/me') return ok({data: {'*miniProfile': 'urn:li:fs_miniProfile:ME'}});
  const vars = decodeURIComponent(u.split('&variables=')[1]);
  const cat = vars.match(/category:([A-Z_]+)/);
  if (cat) return F.lists[cat[1]] ? ok(F.lists[cat[1]]) : {ok: false, status: 400, json: async () => ({})};
  const urn = vars.match(/conversationUrn:(urn:li:msg_conversation:\([^)]*\))/)[1], all = F.messages[urn] || [];
  const count = vars.match(/,count:(\d+)/);
  if (!count) return ok({data: {data: {messengerMessagesBySyncToken: {metadata: {}}}}, included: all.slice(-20)});
  const start = Number((vars.match(/nextCursor:at(\d+)/) || [0, 0])[1]), n = Number(count[1]);
  return ok({data: {data: {messengerMessagesByConversation: {metadata: {nextCursor: 'at' + Math.min(all.length, start + n), prevCursor: null}}}},
             included: all.slice(start, start + n)});
};
eval(script)().then(r => console.log(JSON.stringify({r, asked})));
"""


@unittest.skipUnless(shutil.which('node'), 'node is not installed')
class ReaderScope(unittest.TestCase):
    """The reader's sync script against a made-up LinkedIn: a reply in an old, archived conversation (LinkedIn keeps it
    under ARCHIVE, without INBOX) must be read, not reported as caught up."""
    ME, OTHER = 'urn:li:msg_messagingParticipant:urn:li:fsd_profile:ME', 'urn:li:msg_messagingParticipant:urn:li:fsd_profile:OTHER'
    SINCE, DAY = 1794400000000, 86400000

    @classmethod
    def setUpClass(cls):
        import importlib.util
        spec = importlib.util.spec_from_file_location('linkedin_inbox_scope', Path(__file__).parent.parent / 'integrations' / 'linkedin_inbox.py')
        cls.reader = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.reader)

    def conv(self, tail, at, categories):
        return {'$type': 'com.linkedin.messenger.Conversation', 'entityUrn': 'urn:li:msg_conversation:(urn:li:fsd_profile:ME,' + tail + ')',
                'lastActivityAt': at, 'categories': categories, '*conversationParticipants': [self.ME, self.OTHER], 'groupChat': False, 'read': False}

    def page(self, convs, cursor=None):
        people = [{'$type': 'com.linkedin.messenger.MessagingParticipant', 'entityUrn': u,
                   'participantType': {'member': {'firstName': {'text': name}, 'lastName': {'text': 'Example'}}}}
                  for u, name in ((self.ME, 'Owner'), (self.OTHER, 'Ada'))]
        return {'data': {'data': {'messengerConversationsByCategory': {'metadata': {'nextCursor': cursor}, '*elements': [c['entityUrn'] for c in convs]}}},
                'included': convs + people}

    def thread(self, conv, *messages):
        """A conversation's messages as LinkedIn keeps them, oldest first."""
        return sorted(({'$type': 'com.linkedin.messenger.Message', 'entityUrn': 'urn:li:msg_message:(' + conv['entityUrn'][-6:] + ',' + str(at) + ')',
                        '*sender': sender, 'body': {'text': text}, 'deliveredAt': at} for sender, at, text in messages), key=lambda m: m['deliveredAt'])

    def sync(self, lists, messages, side, state=None, *, all_calls=False, **extra):
        params = {'mode': 'sync', 'which': '', 'since': self.SINCE, 'text': '', 'ids': self.reader.DEFAULT_IDS, 'state': state or {}, 'side': side, **extra}
        out = subprocess.run(['node', '-e', FAKE_LINKEDIN, '--', json.dumps({'lists': lists, 'messages': messages}),
                              self.reader.JS.replace('__PARAMS__', json.dumps(params))], capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        got = json.loads(out.stdout)
        self.assertNotIn('error', got['r'], got['r'])
        return got['r'], got['asked'] if all_calls else [u for u in got['asked'] if 'category:' in u]

    def test_render_content_with_and_without_a_caption_needs_no_extra_request(self):
        conv = self.conv('2-FILES==', self.SINCE + 1000, ['INBOX'])
        rows = self.thread(conv, (self.ME, self.SINCE - self.DAY, 'Earlier'),
                           (self.OTHER, self.SINCE, ''), (self.OTHER, self.SINCE + 1000, 'Please review.'))
        page, threads = {'INBOX': self.page([conv])}, {conv['entityUrn']: rows}
        _, before = self.sync(page, threads, side=[], all_calls=True)
        file = {'name': 'Review packet.pdf', 'byteSize': 24576, 'mediaType': 'application/pdf',
                'url': 'https://files.example/private?sig=fixture'}
        rows[1]['renderContent'] = [{'file': file}] * 11
        rows[1]['renderContentFallbackText'] = file['url']
        rows[2]['renderContent'] = [{'unrecognized': {'title': 'Hidden'}}, {'file': file},
                                    {'hostUrnData': {'type': 'FEED_UPDATE', 'title': 'Release notes'}},
                                    {'sharedProfile': {'title': 'Example profile'}},
                                    {'forwardedMessageContent': {'title': {'text': 'Project update'}}},
                                    {'file': {'name': 'x' * 300, 'byteSize': -1}}, {'sharedPost': {}},
                                    {'file': {'name': file['url']}}]
        response, after = self.sync(page, threads, side=[], all_calls=True)
        self.assertEqual((len(before), after), (3, before))
        only, captioned = response['messages']
        self.assertEqual(only['attachments'], [FILE] * 10)
        self.assertEqual(captioned['text'], 'Please review.')
        self.assertEqual(captioned['attachments'], [FILE, {'name': 'Release notes', 'kind': 'post'},
                         {'name': 'Example profile', 'kind': 'profile'}, {'name': 'Project update', 'kind': 'forwarded'},
                         {'name': 'x' * 120, 'kind': 'file'}])
        self.assertNotIn('sig=fixture', json.dumps(response))

    def test_render_content_media_shares_the_file_limit_and_keeps_no_asset_data(self):
        conv = self.conv('2-MEDIA==', self.SINCE + 1000, ['INBOX'])
        rows = self.thread(conv, (self.ME, self.SINCE - self.DAY, 'Earlier'),
                           (self.OTHER, self.SINCE, ''), (self.OTHER, self.SINCE + 1000, 'See the photos.'))
        page, threads = {'INBOX': self.page([conv])}, {conv['entityUrn']: rows}
        _, before = self.sync(page, threads, side=[], all_calls=True)
        asset = {'url': 'https://media.example/private?sig=fixture', 'preview': 'fixture-preview', 'assetUrn': 'fixture-asset'}
        file = {'file': {'name': FILE['name'], 'mediaType': FILE['type'], 'size': FILE['size']}}
        media = [{part: asset} for part in ('vectorImage', 'vectorImage', 'externalMedia', 'video', 'audio')]
        rows[1].update(renderContent=media, renderContentFallbackText='LinkedIn media placeholder')
        rows[2]['renderContent'] = [file, *media, *([file] * 8)]
        response, after = self.sync(page, threads, side=[], all_calls=True)
        self.assertEqual(after, before)
        only, captioned = response['messages']
        expected = [*MEDIA[:3], {'kind': 'video'}, MEDIA[-1]]
        self.assertEqual(only['attachments'], expected)
        self.assertTrue(only['attachment_fallback'])
        self.assertEqual(captioned['attachments'], [FILE, *expected, *([FILE] * 4)])
        self.assertEqual(captioned['text'], 'See the photos.')
        self.assertNotIn('attachment_fallback', captioned)
        for private in asset.values():
            self.assertNotIn(private, json.dumps(response))

    def test_seen_receipts_use_the_existing_conversation_page_even_without_new_messages(self):
        conv = self.conv('2-FIXTURE==', self.SINCE - self.DAY, ['INBOX'])
        urn = 'urn:li:msg_message:fixture-1'
        receipt_urn = 'urn:li:msg_seenReceipt:fixture-1'
        conv['*seenReceipts'] = [receipt_urn, {'*participant': self.ME, '*message': 'urn:li:msg_message:own', 'seenAt': self.SINCE},
                                 {'*participant': self.OTHER, '*message': urn, 'seenAt': None}]
        page = self.page([conv])
        page['included'].append({'entityUrn': receipt_urn, '*participant': self.OTHER, '*message': urn, 'seenAt': self.SINCE})
        res, calls = self.sync({'INBOX': page}, {}, side=[])
        self.assertEqual(len(calls), 1)
        self.assertEqual(res['messages'], [])
        self.assertEqual(res['receipts'], [{'urn': urn, 'conversation': conv['entityUrn'], 'at': self.SINCE}])

    def test_a_reply_in_an_archived_conversation_is_read_once(self):
        quiet = self.conv('2-QUIET==', self.SINCE - self.DAY, ['INBOX', 'PRIMARY_INBOX'])
        replied = self.conv('2-OLDTHREAD==', self.SINCE + 8 * 3600000, ['ARCHIVE'])
        stale = self.conv('2-STALE==', self.SINCE - 100 * self.DAY, ['ARCHIVE'])
        lists = {'INBOX': self.page([quiet], cursor='inbox-2'), 'ARCHIVE': self.page([replied, stale], cursor='archive-2')}  # no MESSAGE_REQUEST: refused
        messages = {replied['entityUrn']: self.thread(replied, (self.OTHER, self.SINCE + 8 * 3600000, 'Sorry for the late answer'),
                                                     (self.ME, self.SINCE - 120 * self.DAY, 'Shall we meet?')),
                    quiet['entityUrn']: self.thread(quiet, (self.OTHER, self.SINCE - self.DAY, 'Thanks')),
                    stale['entityUrn']: self.thread(stale, (self.ME, self.SINCE - 100 * self.DAY, 'Hi'))}
        # Before: only INBOX was listed, so the scan said caught up without the reply.
        before, _ = self.sync(lists, messages, side=[])
        self.assertEqual((before['messages'], before['more'], before['state']['coverage_complete']), ([], False, True))
        res, _ = self.sync(lists, messages, side=self.reader.SIDE_CATEGORIES)
        self.assertEqual([(m['text'], m['fromMe'], m['conversation'], m['categories']) for m in res['messages']],
                         [('Sorry for the late answer', False, replied['entityUrn'], ['ARCHIVE'])])
        self.assertEqual(res['messages'][0]['with'], 'Ada Example')
        self.assertEqual((res['more'], res['state']), (False, {'cursor': None, 'progress': {}, 'coverage_complete': True}))

    def test_an_old_archived_conversation_never_ends_the_inbox_paging(self):
        busy = [self.conv('2-B%d==' % i, self.SINCE + i * 60000, ['INBOX']) for i in range(1, 3)]
        lists = {'INBOX': self.page(busy, cursor='inbox-2'), 'ARCHIVE': self.page([self.conv('2-STALE==', self.SINCE - 100 * self.DAY, ['ARCHIVE'])]),
                 'MESSAGE_REQUEST': self.page([])}
        messages = {c['entityUrn']: self.thread(c, (self.OTHER, c['lastActivityAt'], 'New'), (self.ME, self.SINCE - self.DAY, 'Hi')) for c in busy}
        res, asked = self.sync(lists, messages, side=self.reader.SIDE_CATEGORIES)
        self.assertEqual(len(res['messages']), 2)
        self.assertEqual((res['more'], res['state']['cursor']), (True, 'inbox-2'))
        self.assertEqual(len(asked), 3)  # INBOX, ARCHIVE, MESSAGE_REQUEST
        # The inbox's next page: the other categories were already checked for this scan.
        lists['INBOX'] = self.page([self.conv('2-QUIET==', self.SINCE - self.DAY, ['INBOX'])])
        res, asked = self.sync(lists, messages, side=self.reader.SIDE_CATEGORIES, state=res['state'])
        self.assertEqual((res['messages'], res['more'], len(asked)), ([], False, 1))

    def long_thread(self, conv, old, new):
        """`old` messages months back, then `new` ones since the floor, the last at the conversation's last activity."""
        return self.thread(conv, *[(self.ME if i % 2 else self.OTHER, self.SINCE - 200 * self.DAY + i * self.DAY, 'Earlier %d' % i) for i in range(old)],
                           *[(self.OTHER, conv['lastActivityAt'] - (new - 1 - i) * 60000, 'New %d' % i) for i in range(new)])

    def test_a_reply_at_the_end_of_a_long_inbox_thread_is_read(self):
        # The reported miss: an old thread of more than a page, a reply after months. Its first page holds the thread's
        # first messages, all older than the window, so reading only that page said caught up without the reply.
        conv = self.conv('2-LONG==', self.SINCE + 8 * 3600000, ['INBOX', 'PRIMARY_INBOX'])
        messages = {conv['entityUrn']: self.long_thread(conv, 30, 1)}
        res, _ = self.sync({'INBOX': self.page([conv])}, messages, side=[])
        self.assertEqual([(m['text'], m['fromMe']) for m in res['messages']], [('New 0', False)])
        self.assertEqual((res['more'], res['state']['coverage_complete']), (False, True))

    def test_more_new_messages_than_the_newest_page_walks_the_thread_once(self):
        conv = self.conv('2-BUSY==', self.SINCE + 8 * 3600000, ['INBOX'])
        messages = {conv['entityUrn']: self.long_thread(conv, 10, 25)}
        res, _ = self.sync({'INBOX': self.page([conv])}, messages, side=[])
        texts = [m['text'] for m in res['messages']]
        self.assertEqual(sorted(set(texts)), sorted('New %d' % i for i in range(25)))  # the 20 newest and the 5 before them
        self.assertEqual(res['more'], False)
        # Out of budget halfway: the walk's cursor is kept and the next run goes on from there.
        many = [self.conv('2-M%d==' % i, self.SINCE + i * 3600000, ['INBOX']) for i in range(1, 4)]
        messages = {c['entityUrn']: self.long_thread(c, 10, 70) for c in many}
        res, _ = self.sync({'INBOX': self.page(many)}, messages, side=[])
        self.assertTrue(res['more'])
        walking = [p for p in res['state']['progress'].values() if p.get('walk')]
        self.assertEqual(len(walking), 1)
        self.assertTrue(walking[0]['cursor'])

    def test_history_reads_the_window_of_a_long_thread(self):
        conv = self.conv('2-HIST==', self.SINCE - 2 * self.DAY, ['INBOX'])
        messages = {conv['entityUrn']: self.long_thread(conv, 5, 30)}
        lists, state, got = {'INBOX': self.page([conv])}, {}, []
        for _ in range(10):
            res, _ = self.sync(lists, messages, side=[], mode='history', since=self.SINCE - 30 * self.DAY, until=self.SINCE, count=10, state=state)
            got += [m['text'] for m in res['messages']]
            state = res['state']
            if res['done']:
                break
        self.assertTrue(res['done'])
        self.assertEqual(sorted(set(got)), sorted('New %d' % i for i in range(30)))

    def test_reactions_come_with_the_messages_already_read(self):
        # LinkedIn's messages carry reactionSummaries ({count, emoji, firstReactedAt, viewerReacted}, as its web app reads
        # them): passed on as [emoji, count, mine], with no request of their own.
        conv = self.conv('2-RX==', self.SINCE + 3600000, ['INBOX'])
        thread = self.thread(conv, (self.OTHER, self.SINCE + 3600000, 'Deal'), (self.ME, self.SINCE + 60000, 'Shall we?'))
        thread[1]['reactionSummaries'] = [{'count': 2, 'emoji': '👍', 'firstReactedAt': self.SINCE + 3600000, 'viewerReacted': True},
                                          {'count': 1, 'emoji': '🎉', 'firstReactedAt': self.SINCE + 3600000, 'viewerReacted': False},
                                          {'count': 0, 'emoji': '😂', 'viewerReacted': False}, {'emoji': None, 'count': 1}]
        res, asked = self.sync({'INBOX': self.page([conv])}, {conv['entityUrn']: thread}, side=[])
        self.assertEqual({m['text']: m['reactions'] for m in res['messages']}, {'Shall we?': [], 'Deal': [['👍', 2, True], ['🎉', 1, False]]})
        self.assertEqual(len(asked), 1)  # the one conversation list, as before

    def test_the_reader_passes_the_other_categories_to_sync(self):
        with patch.object(self.reader, 'run', return_value={'messages': []}) as run, patch('builtins.print'):
            self.reader.cmd_sync(type('Args', (), {'since': 5, 'state': '{}'})())
        self.assertEqual(run.call_args.kwargs['side'], ['ARCHIVE', 'MESSAGE_REQUEST'])


class ReadWindow(unittest.TestCase):
    """Sources with read hours tell the dashboard when they read again, so a night's pause never reads as stale."""
    def test_when_it_opened_and_when_it_reads_again(self):
        x = {'id': 'me-x', 'service': 'x', 'boundary': 'work'}
        cases = [('2026-10-28T02:00:00+00:00', x, {'hours': [7, 23], 'reads_again_at': '2026-10-28T06:00:00+00:00'}),  # 03:00 local
                 ('2026-10-28T09:00:00+00:00', x, {'hours': [7, 23], 'opened_at': '2026-10-28T06:00:00+00:00'}),
                 ('2026-10-28T22:30:00+00:00', x, {'hours': [7, 23], 'reads_again_at': '2026-10-29T06:00:00+00:00'}),  # 23:30 local
                 # LinkedIn's own hours; the evening before the clocks go back, 07:00 is an hour later in UTC
                 ('2026-10-24T20:30:00+00:00', {**x, 'service': 'linkedin'}, {'hours': [7, 22], 'reads_again_at': '2026-10-25T06:00:00+00:00'}),
                 ('2026-10-28T12:00:00+00:00', {**x, 'active_hours': [9, 17]}, {'hours': [9, 17], 'opened_at': '2026-10-28T08:00:00+00:00'}),
                 ('2026-10-28T02:00:00+00:00', {**x, 'active_hours': [0, 24]}, None),  # around the clock
                 ('2026-10-28T02:00:00+00:00', {**x, 'service': 'github'}, None)]
        for at, account, want in cases:
            with self.subTest(at=at, account=account), patch.object(timeutil, 'LOCAL_TZ', zoneinfo.ZoneInfo('Europe/Amsterdam')):
                self.assertEqual(machine_sources_connectors.read_window(account, at), want)

    def test_the_dashboard_gets_it_with_each_source(self):
        with tempfile.TemporaryDirectory() as tmp, patch_everywhere(timeutil, 'now', return_value='2026-10-28T02:00:00+00:00'), \
                patch.object(timeutil, 'LOCAL_TZ', zoneinfo.ZoneInfo('Europe/Amsterdam')):
            store = machine_main.Store(Path(tmp) / 'events.sqlite')
            found = {c['id']: c['read_window'] for c in store.snapshot([{**ACCOUNT, 'service': 'linkedin'}, {'id': 'gh', 'service': 'github', 'boundary': 'work'}])['connectors']}
        self.assertEqual(found, {'li': {'hours': [7, 22], 'reads_again_at': '2026-10-28T06:00:00+00:00'}, 'gh': None})
