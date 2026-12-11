from pathlib import Path
import datetime as dt,json,sqlite3,tempfile,unittest
from unittest.mock import patch
from seams import patch_everywhere  # noqa: E402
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
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store = machine_main.Store(Path(tmp.name) / 'signals.sqlite')
        self.app.config = self.store.config = {'accounts': [account], 'openclaw_state': str(self.native),
                                              'telegram_owner': '123', 'telegram_account': 'personal-bot'}
        self.journal = FakeJournal()

    def cached(self, mid, minute, sender=123, chat=123, bot=False, reply=None, bot_account='personal-bot',
               words='Could you summarize the workshop notes?'):
        stamp = int((T + dt.timedelta(minutes=minute)).timestamp())
        key = f'0123456789abcdef01234567:{bot_account}:{chat}:{mid}'
        message = {'message_id': mid, 'chat': {'id': chat, 'type': 'private'}, 'date': stamp,
                   'from': {'id': sender, 'is_bot': bot}, 'text': words}
        if reply is not None:
            message['reply_to_message'] = {'message_id': reply}
        with sqlite3.connect(self.native) as db:
            db.execute('INSERT INTO plugin_state_entries VALUES(?,?,?,?,?,NULL)',
                       ('telegram', 'telegram.message-cache', key, json.dumps({'version': 1, 'sourceMessage': message,
                                                                             'historyEligible': True}), stamp * 1000))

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

    def test_scheduled_failures_and_failed_posts_without_an_owner_request_stay_quiet(self):
        self.cached(30, -20)  # a real owner message, but outside the failure window
        self.cached(40, 1, sender=456, bot=True, words='An automated post before the outage.')
        self.cached(41, 2, sender=555, chat=555)  # a different private chat
        self.cached(42, 3, bot_account='other-bot')
        self.collect(*[(n, RUN.replace('runId=', 'runId=cron:')) for n in range(8)], (8, SEND), (9, SEND))
        claim = self.store.begin_analysis([account['id']])
        self.assertEqual(len(claim['events']), 2)  # the evidence is still kept
        for alert in claim['events']:
            self.assertNotIn('unanswered_telegram_message', alert)
            self.assertIn('skipped', self.suggest(alert['id'], 42))
        self.store.finish_analysis(claim['analysis_id'], 'No owner request in this window.')
        self.assertEqual(self.cards(), [])

    def test_failed_reply_names_the_unanswered_owner_message(self):
        self.cached(50, -2)
        self.collect((0, SEND), (1, SEND))
        alert, = self.store.begin_analysis([account['id']])['events']
        message = alert['unanswered_telegram_message']
        self.assertEqual((message['message_id'], message['text']), (50, 'Could you summarize the workshop notes?'))
        self.assertIn('skipped', self.suggest(alert['id'], 51))
        batch = {alert['id']}
        answer = {'todos': [self.proposal(alert['id'], 50)]}
        self.assertEqual(self.app.batch_apply(answer, batch, 'fixture', 'agent:main:assistant-review-signals-fixture'), ([], [], set(), batch))
        self.assertTrue(self.suggest(alert['id'], 50)['duplicate'])
        self.assertEqual(self.cards(), ['Summarize the workshop notes'])

    def assert_recovery(self, reply, words):
        self.cached(60, 1)
        self.collect((2, SEND))
        claim = self.store.begin_analysis([account['id']])
        alert, = claim['events']
        self.assertEqual(alert['unanswered_telegram_message']['message_id'], 60)
        self.cached(61, 3, sender=456, bot=True, reply=reply, words=words)
        page = self.store.analysis_page(claim['analysis_id'], 0)
        self.assertNotIn('unanswered_telegram_message', page['events'][0])
        self.assertIn('skipped', self.suggest(alert['id'], 60))  # even a review already in flight
        self.assertEqual(self.cards(), [])

    def test_a_later_delivered_reply_suppresses_the_alert(self):
        self.assert_recovery(reply=60, words='Here is the summary.')

    def test_successful_send_after_a_short_burst_suppresses_the_alert(self):
        self.assert_recovery(reply=None, words='The scheduled report is ready.')

    def test_both_review_modes_get_the_same_gateway_rule(self):
        notes = review.source_notes(['gateway'])
        single = review.review_prompt('fixture', [account['id']], sources=notes)
        batched = batch_review.batch_prompt([account['id']], [], {}, {}, sources=notes)
        for prompt in (single, batched):
            self.assertIn('are never the owner\'s request', prompt)
            self.assertIn('Name what the owner asked for and offer to finish it', prompt)
            self.assertIn('set `gateway_message_id` to that message\'s `message_id`', prompt)


if __name__=='__main__':unittest.main()
