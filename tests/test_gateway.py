from pathlib import Path
import datetime as dt,json,sqlite3,tempfile,unittest
import hashlib
import hmac
from unittest.mock import patch
from seams import patch_everywhere  # noqa: E402
import embeddings
import machine.main as machine_main
from machine.prompts import batch_review, review
import machine.sources.gateway as machine_sources_gateway
import machine.text as machine_text
import sources
import timeutil
account={'id':'openclaw-gateway','service':'gateway'}
T=dt.datetime(2026,10,10,15,14,tzinfo=dt.timezone.utc)
RUN='2026-10-10T17:14:40.572+02:00 [telegram] embedded run agent end: runId=0b1e2c3d-1111-2222-3333-444455556666 isError=true model=gpt-6.1-sol provider=example-openai error=LLM request failed: DNS lookup failed'
HANDOFF='2026-10-10T17:14:40.572+02:00 [tools] openclaw failed: Gateway client authority closed before dispatching openclaw.chat. raw_params={"message":"how are the embeddings?"}'
SEND="2026-10-10T17:14:40.572+02:00 [telegram] sendRichMessage failed: Network request for 'sendRichMessage' failed!"
RUN_ID='0b1e2c3d-1111-2222-3333-444455556666'
SECOND_RUN_ID='0b1e2c3d-1111-2222-3333-444455556667'
PRIVATE_TEXT='Fixture: confidential lunch plans'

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
        self.native = Path(tmp.name) / 'openclaw.sqlite'
        with sqlite3.connect(self.native) as db:
            db.execute('''CREATE TABLE plugin_state_entries(plugin_id TEXT NOT NULL, namespace TEXT NOT NULL,
                       entry_key TEXT NOT NULL, value_json TEXT NOT NULL, created_at INTEGER NOT NULL, expires_at INTEGER,
                       PRIMARY KEY(plugin_id, namespace, entry_key)) STRICT''')
            db.execute('CREATE TABLE audit_identity_keys(id INTEGER PRIMARY KEY, key_id TEXT, key BLOB)')
            db.execute('INSERT INTO audit_identity_keys VALUES(1,?,?)', ('1'*32, bytes(32)))
            db.execute('''CREATE TABLE audit_events(run_id, action, kind, direction, channel, conversation_kind, actor_type,
                                                  actor_id, conversation_ref, message_ref)''')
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
        with sqlite3.connect(self.native) as db:
            db.execute('INSERT INTO plugin_state_entries VALUES(?,?,?,?,?,NULL)',
                       ('telegram', 'telegram.message-cache', key, json.dumps({'version': 1, 'sourceMessage': message,
                                                                             'historyEligible': True}), stamp * 1000))

    def audited(self, mid, run=RUN_ID, sender='123', target='telegram:123', bot_account='personal-bot'):
        # Pinned ledger pseudonyms bind the actor, account, conversation, and message separately.
        def ref(kind, value, conversation=None):
            wire = f'["openclaw.audit.identity.v1","{kind}","telegram","{bot_account}",{json.dumps(conversation)},"{value}"]'
            return 'hmac-sha256:v1:' + '1'*32 + ':' + hmac.new(bytes(32), wire.encode(), hashlib.sha256).hexdigest()
        with sqlite3.connect(self.native) as db:
            db.execute('INSERT INTO audit_events VALUES(?,?,?,?,?,?,?,?,?,?)',
                       (run, 'message.inbound.processed', 'message', 'inbound', 'telegram', 'direct', 'channel_sender',
                        ref('actor', sender), ref('conversation', target), ref('message', str(mid), target)))

    def collect(self, *entries):
        self.journal.entries.extend((T + dt.timedelta(minutes=minute), line) for minute, line in entries)
        with patch_everywhere(timeutil, 'now', return_value=(T + dt.timedelta(minutes=15)).isoformat()):
            machine_sources_gateway.sync_gateway(self.store, self.app.config, account, self.journal)

    def proposal(self, event_id, message_id):
        return {'title': 'Summarize the workshop notes',
                'body': 'Your Telegram request for a workshop summary went unanswered. I can summarize the notes.',
                'event_ids': [event_id], 'gateway_message_id': message_id}

    def suggest(self, event_id, message_id):
        return self.app.action('suggest', self.proposal(event_id, message_id))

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
            self.assertIn('skipped', self.suggest(alert['id'], 30))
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
        self.assertIn('skipped', self.suggest(alert['id'], 51))
        batch = {alert['id']}
        answer = {'todos': [self.proposal(alert['id'], 50)]}
        self.assertEqual(self.app.batch_apply(answer, batch, 'fixture', 'agent:main:assistant-review-signals-fixture'), ([], [], set(), batch))
        self.assertTrue(self.suggest(alert['id'], 50)['duplicate'])
        self.assertEqual(self.cards(), ['Summarize the workshop notes'])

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
        self.assertIn('skipped', self.suggest(alert['id'], 60))  # even a review already in flight
        self.assertEqual(self.cards(), [])

    def test_reply_to_older_request_and_scheduled_post_do_not_hide_the_newer_request(self):
        self.cached(60, -1)
        self.cached(61, 0)
        self.audited(60)
        self.audited(61, SECOND_RUN_ID)
        self.collect((1, RUN), (2, RUN.replace(RUN_ID, SECOND_RUN_ID)))
        self.cached(62, 3, sender=456, bot=True, reply=60, words='Here is the older summary.')
        self.cached(63, 4, sender=456, bot=True, words='The scheduled report is ready.')
        alert, = self.store.begin_analysis([account['id']])['events']
        self.assertEqual([m['message_id'] for m in alert['unanswered_telegram_messages']], [61])
        self.assertIn('skipped', self.suggest(alert['id'], 60))
        self.assertTrue(self.suggest(alert['id'], 61).get('id'))

    def test_old_cache_key_or_audit_for_another_bot_cannot_verify_a_request(self):
        self.cached(50, -2, scope=None)
        self.cached(51, -1)
        self.audited(50)
        self.audited(51, SECOND_RUN_ID, bot_account='other-bot')
        self.collect((0, RUN), (1, RUN.replace(RUN_ID, SECOND_RUN_ID)))
        alert, = self.store.begin_analysis([account['id']])['events']
        self.assertNotIn('unanswered_telegram_messages', alert)
        self.assertIn('skipped', self.suggest(alert['id'], 50))
        self.assertIn('skipped', self.suggest(alert['id'], 51))

    def test_unavailable_cache_drops_gateway_evidence_in_either_order(self):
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
            saved = self.app.action('suggest', {**self.proposal(alert['id'], 50), 'event_ids': ids,
                                               'body': 'The workshop needs a summary. I can draft one.'})
            self.assertTrue(saved.get('id'))
        self.assertEqual(self.cards(), ['Summarize the workshop notes'])
        with self.store.connect() as db:
            self.assertEqual(json.loads(db.execute('SELECT event_ids FROM suggestions').fetchone()[0]), [other])

    def test_both_review_modes_get_the_same_gateway_rule(self):
        notes = review.source_notes(['gateway'])
        single = review.review_prompt('fixture', [account['id']], sources=notes)
        batched = batch_review.batch_prompt([account['id']], [], {}, {}, sources=notes)
        for prompt in (single, batched):
            self.assertIn('keep the request text private', prompt)
            self.assertIn('set `gateway_message_id` to its `message_id`', prompt)


if __name__=='__main__':unittest.main()
