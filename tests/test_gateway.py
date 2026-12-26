from pathlib import Path
import contextlib,datetime as dt,json,sqlite3,tempfile,unittest
import hashlib
import hmac
from unittest.mock import patch
from seams import flag_off, patch_everywhere  # noqa: E402
from machine.search import embeddings
import machine.main as machine_main
from machine.prompts import batch_review, review
import machine.sources.gateway as machine_sources_gateway
import machine.text as machine_text
from machine.sources import reading as sources
from machine import timeutil
account={'id':'openclaw-gateway','service':'gateway'}
T=dt.datetime(2026,10,10,15,14,tzinfo=dt.timezone.utc)
RUN='2026-10-10T17:14:40.572+02:00 [telegram] embedded run agent end: runId=0b1e2c3d-1111-2222-3333-444455556666 isError=true model=gpt-6.1-sol provider=example-openai error=LLM request failed: DNS lookup failed'
HANDOFF='2026-10-10T17:14:40.572+02:00 [tools] openclaw failed: Gateway client authority closed before dispatching openclaw.chat. raw_params={"message":"how are the embeddings?"}'
SEND="2026-10-10T17:14:40.572+02:00 [telegram] sendRichMessage failed: Network request for 'sendRichMessage' failed!"
FINAL_SEND="[telegram] telegram final reply failed: OutboundDeliveryError: fixture rejection"
RUN_ID='0b1e2c3d-1111-2222-3333-444455556666'
SECOND_RUN_ID='0b1e2c3d-1111-2222-3333-444455556667'
PRIVATE_TEXT='Fixture: confidential lunch plans'
PINNED = json.loads((Path(__file__).parent / 'fixtures/openclaw-telegram-delivery.json').read_text())
AUDIT_COLUMNS = (*PINNED['audit'][0], 'source_id')

@contextlib.contextmanager
def opened(path):
    """A fixture database, committed and closed on leaving: `with sqlite3.connect()` alone only commits, so the file
    stays open until the garbage collector runs, and Windows can't remove the test's temporary folder."""
    with contextlib.closing(sqlite3.connect(path)) as db, db:
        yield db


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class FakeJournal:
 def __init__(self):self.entries=[];self.calls=[]
 def read(self,cursor=None,since=None):
  self.calls.append((cursor,since))
  if cursor=='bad':raise sources.SourceError('journal_read_failed')
  start=0 if cursor is None else int(cursor)+1
  return [(str(i),at,m) for i,(at,m) in enumerate(self.entries) if i>=start]

class GatewayTests(unittest.TestCase):
 def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.store=machine_main.Store(Path(self.tmp.name)/'a.sqlite')
 def tearDown(self):self.tmp.cleanup()
 def rows(self):
  with self.store.connect() as db:return [dict(r) for r in db.execute('SELECT source_id,title,body,version,metadata FROM events ORDER BY source_id')]

 def test_only_selected_kinds_are_collected(self):
  self.assertEqual(machine_sources_gateway.gateway_classify(RUN)[0],'agent_run_failed')
  self.assertEqual(machine_sources_gateway.gateway_classify(HANDOFF)[0],'handoff_failed')
  self.assertEqual(machine_sources_gateway.gateway_classify(SEND)[0],'telegram_send_failed')
  self.assertEqual(machine_sources_gateway.gateway_classify(FINAL_SEND)[0],'telegram_send_failed')
  self.assertEqual(machine_sources_gateway.gateway_classify('[tools] tool_call failed: Gateway caller authority is no longer active.')[0],'handoff_failed')
  self.assertEqual(machine_sources_gateway.gateway_classify('[telegram] spooled update 257985001 failed; keeping for retry')[0],'telegram_send_failed')
  for noise in ['[telegram] embedded run agent end: runId=x isError=false model=m',
                '[telegram] reconnect delivery drain failed: gateway is draining for restart',
                '[telegram] fetch fallback: primary connection path failed; trying alternative Telegram API IP',
                '[diagnostics/memory] memory pressure: level=warning reason=rss_threshold',
                '[ws] ⇄ res ✗ chat.history 3ms errorCode=UNAVAILABLE errorMessage=chat.history unavailable during gateway restart',
                '[agent/embedded] transient same-model retry 1/2 for example-openai/gpt-6.1-sol reason=timeout']:
   self.assertIsNone(machine_sources_gateway.gateway_classify(noise),noise)

 def test_lines_are_cleaned_and_secrets_redacted(self):
  line=machine_sources_gateway.gateway_line("2026-10-10T17:14:40.572+02:00 [telegram] sendMessage failed: https://api.telegram.org/bot123456789:AAbbCCddEEffGGhhIIjjKKllMMnn/sendMessage token=abc123")
  self.assertTrue(line.startswith('[telegram]'));self.assertNotIn('AAbbCC',line);self.assertNotIn('abc123',line)
  self.assertIn('<id>',machine_sources_gateway.gateway_line(RUN))

 def test_burst_groups_and_grows_across_polls_then_resumes_from_cursor(self):
  j=FakeJournal();j.entries=[(T,RUN),(T+dt.timedelta(minutes=1),'[ws] noise'),(T+dt.timedelta(minutes=2),RUN),(T+dt.timedelta(minutes=3),HANDOFF)]
  with patch_everywhere(timeutil,'now',return_value=(T+dt.timedelta(minutes=5)).isoformat()):
   self.assertEqual(machine_sources_gateway.sync_gateway(self.store,{},account,j)['events'],2)
   rows=self.rows();self.assertEqual(len(rows),2)
   run=[r for r in rows if r['source_id'].startswith('agent_run_failed')][0]
   self.assertIn('(2×)',run['title']);self.assertIn('17:14:00',run['body'])
   j.entries.append((T+dt.timedelta(minutes=4),RUN))
   self.assertEqual(machine_sources_gateway.sync_gateway(self.store,{},account,j)['events'],1)
  self.assertEqual(j.calls[-1][0],'3')
  run=[r for r in self.rows() if r['source_id'].startswith('agent_run_failed')][0]
  self.assertIn('(3×)',run['title']);self.assertEqual(run['version'],2)
  self.assertEqual(len(self.rows()),2)

 def test_an_openclaw_that_is_not_used_is_not_read_and_our_own_errors_still_come_in(self):
  j=FakeJournal();j.entries=[(T,SEND)];config={'accounts':[{**account,'service':'gateway'}],'openclaw_off':'unused'}
  with patch_everywhere(timeutil,'now',return_value=T.isoformat()):
   with patch.object(self.store,'unreported_faults',return_value=[]) as ours:machine_sources_gateway.sync_gateway(self.store,config,account,j)
  self.assertEqual((j.calls,self.rows(),ours.call_count),([],[],1))
  later=T+dt.timedelta(hours=2)
  with patch_everywhere(timeutil,'now',return_value=later.isoformat()):machine_sources_gateway.sync_gateway(self.store,{**config,'openclaw_off':None},account,j)
  self.assertEqual(j.calls[-1],(None,f'@{int(T.timestamp())}'))  # used again: from then on

 def test_closed_windows_are_pruned_and_new_window_is_separate(self):
  j=FakeJournal();j.entries=[(T,SEND)]
  with patch_everywhere(timeutil,'now',return_value=T.isoformat()):machine_sources_gateway.sync_gateway(self.store,{},account,j)
  later=T+dt.timedelta(hours=2);j.entries.append((later,SEND))
  with patch_everywhere(timeutil,'now',return_value=later.isoformat()):machine_sources_gateway.sync_gateway(self.store,{},account,j)
  self.assertEqual(len(self.rows()),2)
  self.assertEqual(len(self.store.checkpoint('openclaw-gateway')['open_buckets']),1)

 def test_invalid_cursor_falls_back_to_last_seen_time(self):
  j=FakeJournal();j.entries=[(T,SEND)]
  with patch_everywhere(timeutil,'now',return_value=T.isoformat()):machine_sources_gateway.sync_gateway(self.store,{},account,j)
  state=self.store.checkpoint('openclaw-gateway');state['cursor']='bad'
  with self.store.connect() as db:db.execute('UPDATE checkpoints SET state=? WHERE account_id=?',(machine_text.encoded(state),'openclaw-gateway'))
  with patch_everywhere(timeutil,'now',return_value=T.isoformat()):machine_sources_gateway.sync_gateway(self.store,{},account,j)
  self.assertEqual(j.calls[-1],(None,f'@{int(T.timestamp())}'))

 def test_first_read_uses_bootstrap_window(self):
  j=FakeJournal()
  machine_sources_gateway.sync_gateway(self.store,{},{**account,'bootstrap_hours':6},j)
  self.assertEqual(j.calls[0],(None,'-6h'))


class GatewayReviewTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.native = Path(tmp.name) / 'state/openclaw.sqlite'
        self.native.parent.mkdir()
        self.agent = Path(tmp.name) / 'agents/main/agent/openclaw-agent.sqlite'
        self.agent.parent.mkdir(parents=True)
        with opened(self.agent) as db:
            db.execute('CREATE TABLE transcript_event_identities(session_id,seq,event_id)')
            db.execute('CREATE TABLE transcript_events(session_id,seq,message_role,event_json)')
        with opened(self.native) as db:
            db.execute('''CREATE TABLE plugin_state_entries(plugin_id TEXT NOT NULL, namespace TEXT NOT NULL,
                       entry_key TEXT NOT NULL, value_json TEXT NOT NULL, created_at INTEGER NOT NULL, expires_at INTEGER,
                       PRIMARY KEY(plugin_id, namespace, entry_key)) STRICT''')
            db.execute('CREATE TABLE audit_identity_keys(id INTEGER PRIMARY KEY, key_id TEXT, key BLOB)')
            db.execute('INSERT INTO audit_identity_keys VALUES(1,?,?)', ('1'*32, bytes(32)))
            db.execute(f"CREATE TABLE audit_events({','.join(AUDIT_COLUMNS)})")
            db.execute(f"CREATE TABLE delivery_queue_entries({','.join(PINNED['queue'])})")
            db.execute('CREATE TABLE agent_databases(agent_id,path)')
            db.execute('INSERT INTO agent_databases VALUES(?,?)', ('main', str(self.agent.relative_to(tmp.name))))
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store = machine_main.Store(Path(tmp.name) / 'signals.sqlite')
        self.app.config = self.store.config = {'accounts': [account], 'openclaw_state': str(self.native),
                                              'telegram_owner': '123', 'telegram_account': 'personal-bot'}
        self.journal = FakeJournal()

    def cached(self, mid, minute, sender=123, chat=123, bot=False, reply=None, bot_account='personal-bot',
               words='Could you summarize the workshop notes?', scope='0123456789abcdef01234567'):
        stamp = int((T + dt.timedelta(minutes=minute)).timestamp())
        key = ':'.join(filter(None, (scope, bot_account, str(chat), str(mid))))
        message = {'message_id': mid, 'chat': {'id': chat, 'type': 'private'}, 'date': stamp,
                   'from': {'id': sender, 'is_bot': bot}, 'text': words}
        if reply is not None:
            message['reply_to_message'] = {'message_id': reply}
        with opened(self.native) as db:
            db.execute('INSERT INTO plugin_state_entries VALUES(?,?,?,?,?,NULL)',
                       ('telegram', 'telegram.message-cache', key, json.dumps({'version': 1, 'sourceMessage': message,
                                                                             'historyEligible': True}), stamp * 1000))

    def audited(self, mid, run=RUN_ID, sender='123', target='telegram:123', bot_account='personal-bot', *, outbound=True):
        def ref(kind, value, conversation=None, account_id=bot_account):
            wire = json.dumps(['openclaw.audit.identity.v1', kind, 'telegram', account_id, conversation, value], separators=(',', ':'))
            return 'hmac-sha256:v1:' + '1'*32 + ':' + hmac.new(bytes(32), wire.encode(), hashlib.sha256).hexdigest()
        route = dict(run_id=run, kind='message', channel='telegram', conversation_kind='direct',
                     account_ref=ref('account', bot_account, account_id=None))
        self.insert('audit_events', {**route, 'action': 'message.inbound.processed', 'direction': 'inbound',
                    'actor_type': 'channel_sender', 'actor_id': ref('actor', sender), 'conversation_ref': ref('conversation', target),
                    'message_ref': ref('message', str(mid), target), 'result_count': int(outbound),
                    'status': 'succeeded', 'message_outcome': 'completed'})
        self.insert('audit_events', dict(run_id=run, action='agent.run.finished', kind='agent_run', status='failed',
                                         agent_id='main', session_id='fixture'))
        if outbound:
            self.insert('audit_events', {**route, 'action': 'message.outbound.finished', 'direction': 'outbound',
                        'target_ref': ref('target', target), 'message_outcome': 'failed', 'status': 'failed',
                        'result_count': 0, 'error_code': 'message_delivery_failed'})

    def insert(self, table, row):
        with opened(self.native) as db:
            db.execute(f"INSERT INTO {table}({','.join(row)}) VALUES({','.join('?' for _ in row)})",
                       [json.dumps(v) if isinstance(v, dict) else v for v in row.values()])

    def collect(self, *entries):
        self.journal.entries.extend((T + dt.timedelta(minutes=minute), line) for minute, line in entries)
        with patch_everywhere(timeutil, 'now', return_value=(T + dt.timedelta(minutes=15)).isoformat()):
            machine_sources_gateway.sync_gateway(self.store, self.app.config, account, self.journal)

    def proposal(self, event_id, message_id, at=T.isoformat()):
        at = dt.datetime.fromisoformat(at)
        time = at.strftime('%I:%M %p UTC').lstrip('0')
        date = f'{at:%B} {at.day}'
        return {'title': f'Follow up on your Telegram message from {date} at {time}',
                'body': f'Your Telegram message on {date} at {time} did not get a reply. '
                        'Open your chat with The Machine in Telegram and reply to that message.',
                'event_ids': [event_id], 'gateway_message_id': message_id}

    def suggest(self, event_id, message_id):
        return self.app.action('suggest', self.proposal(event_id, message_id))

    def refused(self, alert, mid):
        with self.assertRaisesRegex(ValueError, 'does not verify'):
            self.suggest(alert['id'], mid)

    def cards(self):
        with self.store.connect() as db:
            return [r['title'] for r in db.execute('SELECT title FROM suggestions')]

    def model_prompt(self, claim):
        prompt = batch_review.batch_prompt([account['id']], claim['events'], {}, claim)
        # Intercept the configured model call itself, so this test makes no real model request.
        with patch('machine.app.batch_review.model_service.run', return_value='{}') as model:
            self.app.batch_ask(prompt, (None, None))
        return model.call_args.args[1]

    def test_scheduled_failure_does_not_put_an_unrelated_private_message_in_review(self):
        self.cached(30, -1, words=PRIVATE_TEXT)  # a real DM within the old matching window
        self.cached(40, 1, sender=456, bot=True, words='An automated post before the outage.')
        self.cached(41, 2, sender=555, chat=555)  # a different private chat
        self.cached(42, 3, bot_account='other-bot')
        self.collect((0, RUN), (1, HANDOFF + PRIVATE_TEXT))  # ordinary-looking UUID with no trusted inbound audit record
        claim = self.store.begin_analysis([account['id']])
        self.assertEqual(len(claim['events']), 2)  # the evidence is still kept
        for alert in claim['events']:
            self.assertFalse(set(alert) & {'unanswered_telegram_message', 'unanswered_telegram_messages'})
            self.refused(alert, 30)
        self.assertNotIn(PRIVATE_TEXT, self.model_prompt(claim))
        with self.store.connect() as db:
            self.assertTrue(any(PRIVATE_TEXT in body for body, in db.execute('SELECT body FROM events')))
            self.assertEqual(embeddings.pending(db, {}, 20), [])
        self.store.finish_analysis(claim['analysis_id'], 'No owner request in this window.')
        self.assertEqual(self.cards(), [])

    def test_failed_reply_names_the_unanswered_owner_message(self):
        self.cached(50, -2, words=PRIVATE_TEXT)
        self.cached(51, -1)  # closer to the failure, but is not the audited request
        self.audited(50)
        self.collect((0, RUN), (1, RUN))
        claim = self.store.begin_analysis([account['id']])
        alert, = claim['events']
        message, = alert['unanswered_telegram_messages']
        self.assertEqual(message, {'message_id': 50, 'at': (T - dt.timedelta(minutes=2)).isoformat()})
        self.assertNotIn(PRIVATE_TEXT, json.dumps(alert))
        self.assertNotIn(PRIVATE_TEXT, self.model_prompt(claim))
        self.refused(alert, 51)
        batch = {alert['id']}
        answer = {'todos': [self.proposal(alert['id'], 50, message['at'])]}
        self.assertEqual(self.app.batch_apply(answer, batch, 'fixture', 'agent:main:assistant-review-signals-fixture'), ([], [], set(), batch))
        self.assertTrue(self.suggest(alert['id'], 50)['duplicate'])
        self.assertEqual(self.cards(), [answer['todos'][0]['title']])

    def test_a_later_delivered_reply_suppresses_the_alert(self):
        self.cached(60, 1)
        self.audited(60)
        self.collect((2, RUN))
        claim = self.store.begin_analysis([account['id']])
        alert, = claim['events']
        self.assertEqual(alert['unanswered_telegram_messages'][0]['message_id'], 60)
        self.cached(61, 3, sender=456, bot=True, reply=60, words='Here is the summary.')
        page = self.store.analysis_page(claim['analysis_id'], 0)
        self.assertNotIn('unanswered_telegram_messages', page['events'][0])
        self.refused(alert, 60)  # even a review already in flight
        self.assertEqual(self.cards(), [])

    def test_terminal_run_without_a_send_can_make_a_to_do(self):
        self.cached(60, 0, words=PRIVATE_TEXT)
        self.audited(60, outbound=False)
        self.collect((1, RUN))
        alert, = self.store.begin_analysis([account['id']])['events']
        self.assertEqual(alert.get('unanswered_telegram_messages'), [{'message_id': 60, 'at': T.isoformat()}])
        request = self.proposal(alert['id'], 60)
        self.app.action('suggest', request)
        self.assertEqual(self.cards(), [request['title']])

    def test_terminal_run_without_a_receipt_stays_quiet_while_a_reply_is_queued(self):
        self.cached(60, 0)
        self.audited(60, outbound=False)
        self.insert('delivery_queue_entries', {**PINNED['queue'], 'account_id': 'personal-bot'})
        self.collect((1, RUN))
        alert, = self.store.begin_analysis([account['id']])['events']
        self.assertNotIn('unanswered_telegram_messages', alert)
        self.refused(alert, 60)

    def test_sync_closes_only_the_confirmed_to_do_and_cancels_its_delivery(self):
        self.cached(60, 0)
        self.cached(61, 1)
        self.audited(60)
        self.audited(61, SECOND_RUN_ID)
        self.collect((2, RUN), (3, RUN.replace(RUN_ID, SECOND_RUN_ID)))
        alert, = self.store.begin_analysis([account['id']])['events']
        delivered = self.suggest(alert['id'], 60)['id']
        other = self.suggest(alert['id'], 61)['id']
        self.cached(62, 4, sender=456, bot=True, words='A newer post with no reply reference.')
        self.cached(63, 5, sender=456, bot=True, bot_account='other-bot', reply=60)
        self.collect()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (delivered,)).fetchone()[0], 'pending')
            self.assertEqual(db.execute('SELECT status FROM deliveries WHERE suggestion_id=?', (delivered,)).fetchone()[0], 'queued')
        self.cached(64, 6, sender=456, bot=True, reply=60)
        self.collect()  # no new journal line
        self.collect()
        with self.store.connect() as db:
            self.assertEqual(dict(db.execute('SELECT id,status FROM suggestions')), {delivered: 'completed', other: 'pending'})
            self.assertEqual(dict(db.execute('SELECT suggestion_id,status FROM deliveries')), {delivered: 'cancelled', other: 'queued'})
            self.assertEqual(db.execute("SELECT count(*) FROM decisions WHERE suggestion_id=? AND choice='complete'",
                                        (delivered,)).fetchone()[0], 1)

    def test_run_receipt_rules_out_a_delivered_or_uncertain_send_with_no_cached_reply(self):
        self.cached(60, 1)
        self.audited(60)
        self.collect((2, RUN))
        claim = self.store.begin_analysis([account['id']])
        alert, = claim['events']
        self.assertIn('unanswered_telegram_messages', alert)
        with opened(self.native) as db:
            receipt = dict(zip(AUDIT_COLUMNS, db.execute("SELECT * FROM audit_events WHERE direction='outbound'").fetchone()))
        for outcome, status, count in [('sent', 'succeeded', 1), ('unknown', 'unknown', 0)]:
            self.insert('audit_events', {**receipt, 'message_outcome': outcome, 'status': status, 'result_count': count, 'error_code': None})
            with self.subTest(outcome=outcome):
                self.refused(alert, 60)
            with opened(self.native) as db:
                db.execute('DELETE FROM audit_events WHERE message_outcome=?', (outcome,))

    def test_reply_to_older_request_does_not_hide_newer_request_but_unlinked_send_is_ambiguous(self):
        self.cached(60, -1)
        self.cached(61, 0)
        self.audited(60)
        self.audited(61, SECOND_RUN_ID)
        self.collect((1, RUN), (2, RUN.replace(RUN_ID, SECOND_RUN_ID)))
        self.cached(62, 3, sender=456, bot=True, reply=60, words='Here is the older summary.')
        alert, = self.store.begin_analysis([account['id']])['events']
        self.assertEqual([m['message_id'] for m in alert['unanswered_telegram_messages']], [61])
        self.refused(alert, 60)
        self.cached(63, 4, sender=456, bot=True, words='Another message with no delivery reference.')
        self.refused(alert, 61)

    def test_old_cache_key_or_audit_for_another_bot_cannot_verify_a_request(self):
        self.cached(50, -2, scope=None)
        self.cached(51, -1)
        self.audited(50)
        self.audited(51, SECOND_RUN_ID, bot_account='other-bot')
        self.collect((0, RUN), (1, RUN.replace(RUN_ID, SECOND_RUN_ID)))
        alert, = self.store.begin_analysis([account['id']])['events']
        self.assertNotIn('unanswered_telegram_messages', alert)
        self.refused(alert, 50)
        self.refused(alert, 51)

    def test_unverified_alert_requires_correction_in_either_evidence_order(self):
        self.cached(50, -2)
        self.audited(50)
        self.collect((0, RUN))
        alert, = self.store.begin_analysis([account['id']])['events']
        self.store.commit_page('other', {}, [{'account_id': 'other', 'source_id': 'fixture', 'kind': 'slack.message',
                                              'title': 'Workshop follow-up', 'body': 'Please summarize the workshop.',
                                              'occurred_at': T.isoformat(), 'metadata': {}, 'deleted': False}])
        with self.store.connect() as db:
            other = db.execute("SELECT id FROM events WHERE account_id='other'").fetchone()[0]
        self.app.config['openclaw_state'] += '.missing'
        for ids in ([alert['id'], other], [other, alert['id']]):
            todo = {**self.proposal(alert['id'], 50), 'event_ids': ids}
            told, _, refused, saved = self.app.batch_apply({'todos': [todo]}, set(ids), 'fixture',
                                                            'agent:main:assistant-review-signals-fixture')
            self.assertIn('does not verify', told[0])
            self.assertEqual(refused, set(ids))
            self.assertEqual(saved, set())
            self.assertEqual(self.cards(), [])
        self.app.action('suggest', {'title': 'Summarize the workshop notes', 'body': 'I can draft a summary.',
                                    'event_ids': [other]})
        self.assertEqual(self.cards(), ['Summarize the workshop notes'])
        with self.store.connect() as db:
            self.assertEqual(json.loads(db.execute('SELECT event_ids FROM suggestions').fetchone()[0]), [other])

    def test_both_review_modes_get_the_same_gateway_rule(self):
        notes = review.source_notes(['gateway'])
        single = review.review_prompt('fixture', [account['id']], sources=notes)
        batched = batch_review.batch_prompt([account['id']], [], {}, {}, sources=notes)
        for prompt in (single, batched):
            self.assertIn('request text stays private', prompt)
            self.assertIn('date and time of the unanswered Telegram message', prompt)
            self.assertIn('Open your chat with The Machine in Telegram and reply to that message', prompt)
            self.assertIn('set `gateway_message_id` to its `message_id`', prompt)

    def load_pinned_delivery(self):
        # These records came from OpenClaw 2026.11.10 against local fake Telegram and model endpoints.
        # Telegram rejected the first final send; the second turn delivered an ordinary, unquoted reply.
        self.app.config['telegram_account'] = 'default'
        self.assertEqual(PINNED['audit'][0]['status'], 'succeeded')
        self.assertIsNone(PINNED['sent']['run_id'])
        self.assertNotIn('reply_to_message', PINNED['bot']['value_json']['sourceMessage'])
        for rec in PINNED['audit'] + [PINNED['sent']]:
            self.insert('audit_events', rec)
        self.insert('delivery_queue_entries', PINNED['queue'])
        for rec in PINNED['cached'] + [PINNED['bot']]:
            self.insert('plugin_state_entries', rec)
        with opened(self.agent) as db:
            for rec in PINNED['transcript']:
                db.execute('INSERT INTO transcript_event_identities VALUES(?,?,?)',
                           (rec['session_id'], rec['seq'], rec['event_id']))
                db.execute('INSERT INTO transcript_events VALUES(?,?,?,?)',
                           (rec['session_id'], rec['seq'], rec['message_role'], json.dumps(rec['event_json'])))
        return dt.datetime.fromtimestamp(PINNED['queue']['last_attempt_at'] / 1000, dt.timezone.utc)

    def finish_pinned_delivery(self, at, retries, outcome):
        queue_id = PINNED['queue']['id']
        stamp = int(at.timestamp() * 1000)
        status, error, count = {'sent': ('succeeded', None, 1), 'failed': ('failed', 'message_delivery_failed', 0),
                                'unknown': ('unknown', None, 0)}[outcome]
        state = 'completed' if outcome == 'sent' else 'failed'
        time_key = 'acknowledgedAt' if outcome == 'sent' else 'failedAt'
        tombstone = dict(id=queue_id, enqueuedAt=stamp, retryCount=retries, completionRetention='permanent',
                         recoveryState='completed_permanent', **{time_key: stamp})
        with opened(self.native) as db:
            db.execute("""UPDATE delivery_queue_entries SET status=?, channel=NULL, target=NULL, account_id=NULL,
                          last_attempt_at=NULL, last_error=NULL, recovery_state='completed_permanent', enqueued_at=?,
                          failed_at=?, retry_count=?, entry_json=? WHERE id=?""",
                       (state, stamp, stamp if state == 'failed' else None, retries, json.dumps(tombstone), queue_id))
        self.insert('audit_events', {**PINNED['sent'], 'source_id': f'message:outbound:queue:{queue_id}:payload:0',
                    'status': status, 'message_outcome': outcome, 'error_code': error, 'result_count': count,
                    'message_ref': PINNED['sent']['message_ref'] if outcome == 'sent' else None, 'occurred_at': stamp})

    def remember_pinned_link(self, at):
        # Shape written by the pinned reply hook, before the collector ever polls.
        turn = PINNED['queue']['entry_json']['deliveryCompletion']
        stamp = int(at.timestamp() * 1000)
        link = [turn['agentId'], turn['sessionId'], PINNED['transcript'][0]['event_id']]
        with opened(self.native) as db:
            db.execute('INSERT INTO plugin_state_entries VALUES(?,?,?,?,?,?)',
                       ('personal-assistant-bridge', 'gateway.telegram-reply', PINNED['queue']['id'],
                        json.dumps(link), stamp, stamp + 86_400_000))

    def sync_at(self, at):
        with patch_everywhere(timeutil, 'now', return_value=at.isoformat()):
            return machine_sources_gateway.sync_gateway(self.store, self.app.config, account, self.journal)['events']

    def test_pinned_telegram_retry_recovers_without_a_to_do(self):
        at = self.load_pinned_delivery()
        self.assertEqual(self.sync_at(at), 0)
        self.finish_pinned_delivery(at + dt.timedelta(seconds=2), 1, 'sent')
        self.assertEqual(self.sync_at(at + dt.timedelta(seconds=3)), 0)
        self.assertFalse(self.store.checkpoint(account['id'])['telegram_reply_refs'])
        self.assertEqual(self.cards(), [])

    def test_pinned_terminal_tombstone_with_uncertain_delivery_stays_quiet(self):
        at = self.load_pinned_delivery()
        self.assertEqual(self.sync_at(at), 0)
        self.finish_pinned_delivery(at + dt.timedelta(seconds=2), 5, 'unknown')
        self.assertEqual(self.sync_at(at + dt.timedelta(seconds=3)), 0)
        self.assertEqual(self.cards(), [])

    def test_pinned_permanent_rejection_does_not_need_multiple_attempts(self):
        at = self.load_pinned_delivery()
        self.assertEqual(self.sync_at(at), 0)
        self.finish_pinned_delivery(at + dt.timedelta(seconds=2), 1, 'failed')
        self.assertEqual(self.sync_at(at + dt.timedelta(seconds=3)), 1)

    def test_first_poll_after_pinned_terminal_failure_can_make_a_to_do(self):
        at = self.load_pinned_delivery()
        self.remember_pinned_link(at)
        self.finish_pinned_delivery(at + dt.timedelta(seconds=2), 1, 'failed')
        self.journal.entries.append((at, FINAL_SEND))
        self.sync_at(at + dt.timedelta(seconds=3))  # no poll while the queue row contained the reply reference
        claim = self.store.begin_analysis([account['id']])
        matches = [(alert['id'], message) for alert in claim['events']
                   for message in alert.get('unanswered_telegram_messages', ())]
        self.assertEqual([message['message_id'] for _, message in matches], [50])
        event_id, message = matches[0]
        request = self.proposal(event_id, message['message_id'], message['at'])
        self.app.action('suggest', request)
        self.assertEqual(self.cards(), [request['title']])
        self.assertEqual(self.sync_at(at + dt.timedelta(seconds=4)), 0)

    def test_pinned_telegram_failure_after_retries_can_make_a_to_do_from_model_evidence(self):
        at = self.load_pinned_delivery()
        self.assertEqual(self.sync_at(at), 0)
        at += dt.timedelta(seconds=2)
        self.finish_pinned_delivery(at, 5, 'failed')
        with patch_everywhere(timeutil, 'now', return_value=at.isoformat()):
            self.assertEqual(machine_sources_gateway.sync_gateway(self.store, self.app.config, account, self.journal)['events'], 1)
            self.assertEqual(machine_sources_gateway.sync_gateway(self.store, self.app.config, account, self.journal)['events'], 0)
            claim = self.store.begin_analysis([account['id']])
            alert, = claim['events']
            message, = alert['unanswered_telegram_messages']
            prompt = self.model_prompt(claim)
            self.assertIn(json.dumps(message['at']), prompt)
            self.assertIn('"message_id":50', prompt)
            self.assertNotIn(PINNED['cached'][0]['value_json']['sourceMessage']['text'], prompt)
            self.assertNotIn(PINNED['transcript'][0]['event_json']['message']['content'][0]['text'], prompt)
            self.assertNotIn(PINNED['queue']['id'], prompt)
            todo = self.proposal(alert['id'], message['message_id'], message['at'])
            batch = {alert['id']}
            self.assertEqual(self.app.batch_apply({'todos': [todo]}, batch, 'fixture', 'agent:main:assistant-review-signals-fixture'),
                             ([], [], set(), batch))
            self.assertEqual(self.cards(), [todo['title']])
            with self.store.connect() as db:
                db.execute("UPDATE deliveries SET status='sent',message_id='701',needs_edit=0")
            # A real cache projection has no Telegram reply_to_message. Point it at the first transcript
            # to represent that turn's recovered send while the original failed queue proof is still present.
            recovered = PINNED['bot']['value_json']['promptContextProjection']['transcriptMessageId']
            first = PINNED['transcript'][0]['event_id']
            with opened(self.native) as db:
                db.execute("UPDATE plugin_state_entries SET value_json=json_set(value_json, '$.promptContextProjection.transcriptMessageId', ?) "
                           "WHERE json_extract(value_json,'$.promptContextProjection.transcriptMessageId')=?", (first, recovered))
            self.assertNotIn('unanswered_telegram_messages', self.store.analysis_page(claim['analysis_id'], 0)['events'][0])
            self.refused(alert, message['message_id'])
            self.sync_at(at)  # the transcript-backed late reply closes a to-do already made
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT status FROM suggestions').fetchone()[0], 'completed')
                self.assertEqual(tuple(db.execute('SELECT status,needs_edit FROM deliveries').fetchone()), ('sent', 1))


if __name__=='__main__':unittest.main()
