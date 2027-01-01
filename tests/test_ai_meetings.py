"""Connected AIs and meeting notes (machine/ai/meetings.py; docs/ai-connections.md, Messages): with Messages on, list_events names
a meeting's notes, search_messages finds them and read_thread reads them, marked and in Activity. Without Messages
nothing of them goes out, and never: a transcript (its own kind, or pasted into the notes), the notes of a meeting kept
private, outside the area, on someone else's calendar or gone."""
import json

from machine import ai_access
from machine.meetings import meeting_notes
from machine.shared_graph import private as shared_graph_private
from test_ai_calendar import HOME_CAL, SAM, SHARED_CAL, Calendar, a, raw

TURNS = '\n'.join(f'[0:{m:02d}:00] Speaker {m % 2 + 1}: item {m} at length.' for m in range(6))


class Notes(Calendar):
    def setUp(self):
        super().setUp()
        tz = str(a.local_tz())
        self.app.config['accounts'].append({'id': 'zoom', 'boundary': 'work:acme.example', 'service': 'zoom', 'email': 'pat@acme.example'})
        self.store.commit_page('wc', {}, [a.calendar_event({**SHARED_CAL, 'id': 'wc'}, raw('mine', 'Pipeline review', 15, day=-3, attendees=[
            {'email': 'pat@acme.example', 'self': True, 'responseStatus': 'accepted'}, {'email': 'sam@client.example'}]), tz)])
        self.store.commit_page('pc', {}, [a.calendar_event(HOME_CAL, raw('school', 'School talk', 17, day=-3), tz)])
        with self.db() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute("SELECT id,source_id FROM events WHERE kind='calendar.event'")}
            db.execute('INSERT INTO graph_events(node_id,event_id,at) VALUES(?,?,?)', (SAM, self.ids['mine'], a.now()))
        self.note = self.save('mine', 'Decided: ship the saffron batch on Friday. Sam sends the list.')

    def save(self, meeting, text, field='notes'):
        self.app.action('meeting_notes', {'event_id': self.ids[meeting], 'text': text, 'field': field})
        with self.db() as db:
            return db.execute('SELECT id FROM events WHERE kind=? AND source_id=?', (
                meeting_notes.FIELDS[field], f'{field}:{self.ids[meeting]}')).fetchone()[0]

    def app_notes(self, body, hour=15, kind='zoom.summary', **meta):
        start = raw('x', 'x', hour, day=-3)
        self.store.commit_page('zoom', {}, [{'account_id': 'zoom', 'source_id': f'{kind}:{hour}', 'kind': kind, 'occurred_at': start['start']['dateTime'], 'title': 'Pipeline review',
                                             'body': body, 'deleted': 0, 'metadata': {'start_at': start['start']['dateTime'], 'end_at': start['end']['dateTime'], **meta}}])
        with self.db() as db:
            return db.execute('SELECT id FROM events WHERE kind=? AND source_id=?', (kind, f'{kind}:{hour}')).fetchone()[0]

    def keep_private(self, meeting):
        with self.db() as db:
            a.shared_graph.ensure(db)
            row = db.execute('SELECT kind,metadata FROM events WHERE id=?', (self.ids[meeting],)).fetchone()
            thread = shared_graph_private.thread_of(row['kind'], json.loads(row['metadata']), self.ids[meeting])
            db.execute("INSERT INTO share_threads(thread,verdict,at) VALUES(?,'sensitive',?)", (thread, a.now()))

    def bearer(self, messages=True, area='both'):
        _, tokens = self.signed_in('read', area=area)
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=?', (int(messages),))
        return tokens['access_token']

    def ok(self, bearer, name, **args):
        error, out = self.tool(bearer, name, **args)
        self.assertFalse(error, out)
        return out

    def past(self, bearer, title='Pipeline review'):
        return next(e for e in self.ok(bearer, 'list_events', day='2026-11-27')['events'] if title in e.get('title', ''))

    def refused(self, bearer, note, word):
        """Neither named, found nor read."""
        error, said = self.tool(bearer, 'read_thread', id=note)
        self.assertTrue(error, said)
        everything = json.dumps([self.ok(bearer, 'search_messages'), self.ok(bearer, 'search_messages', query=word),
                                 self.ok(bearer, 'list_events', day='2026-11-27')])
        self.assertNotIn(word, everything)
        for e in self.ok(bearer, 'list_events', day='2026-11-27')['events']:
            self.assertNotIn(note, e.get('notes', ()))

    def test_a_past_meeting_names_its_notes_and_read_thread_reads_them(self):
        bearer = self.bearer()
        self.assertEqual(self.past(bearer)['notes'], [self.note])
        out = self.ok(bearer, 'read_thread', id=self.note)['messages']
        self.assertEqual(len(out), 1)
        self.assertEqual((out[0]['channel'], out[0]['from']), ('meeting', ai_access.untrusted('the owner', 'meeting')))
        self.assertIn('saffron', out[0]['text'])
        self.assertTrue(out[0]['text'].startswith('<untrusted source="meeting">'))
        line = self.activity()[-1]
        self.assertEqual((line['tool'], line['outcome']), ('read_thread', 'ok'))
        self.assertIn('1 message read, from “Pipeline review”', line['detail'])
        self.assertNotIn('saffron', line['detail'])

    def test_search_finds_them_by_words_channel_and_person(self):
        bearer = self.bearer()
        for args in ({'query': 'saffron'}, {'channel': 'meeting'}, {'person': SAM, 'channel': 'meeting'}):
            self.assertEqual([m['id'] for m in self.ok(bearer, 'search_messages', **args)['messages']], [self.note], args)
        self.assertNotIn(self.note, [m['id'] for m in self.ok(bearer, 'search_messages', channel='email')['messages']])

    def test_an_apps_notes_go_with_the_meeting_they_match(self):
        zoom = self.app_notes('Next steps: cobalt rollout')
        bearer = self.bearer()
        self.assertEqual(self.past(bearer)['notes'], [self.note, zoom])
        self.assertIn('Zoom', self.ok(bearer, 'read_thread', id=zoom)['messages'][0]['from'])

    def test_without_messages_nothing_of_them_goes_out(self):
        bearer = self.bearer(messages=False)
        self.assertNotIn('notes', self.past(bearer))
        for name, args in (('read_thread', {'id': self.note}), ('search_messages', {'query': 'saffron'})):
            error, said = self.tool(bearer, name, **args)
            self.assertTrue(error, said)

    def test_a_transcript_never_goes_out(self):
        bearer = self.bearer()
        self.refused(bearer, self.save('mine', 'Dana: the turmeric secret.\n' + TURNS, 'transcript'), 'turmeric')
        self.refused(bearer, self.app_notes('the turmeric secret\n' + TURNS, kind='zoom.transcript'), 'turmeric')
        # pasted under a longer summary, in the notes themselves
        self.refused(bearer, self.app_notes('A turmeric summary. ' * 200 + '\n' + TURNS), 'turmeric')

    def test_ask_tells_what_was_said_from_the_notes_it_may_see(self):
        """Of a time, whatever the words (machine/app/ask_heard.py): never a transcript, nor a recording without a meeting to check it against."""
        self.save('mine', 'Sam: the turmeric secret.', 'transcript')
        self.save('school', 'The marzipan plan')
        at = raw('x', 'x', 20, day=-3)['start']['dateTime']
        self.store.commit_page('wc', {}, [{'account_id': 'wc', 'source_id': f'wear:x:{part}', 'kind': 'meeting.' + part, 'occurred_at': at, 'title': 'Talk', 'body': 'Only the fennel talk.', 'deleted': 0,
                                           'metadata': {'via': 'wear', 'start_at': at}} for part in ('notes', 'transcript')])
        shown = []

        def model(_config, text):
            if text.startswith('Someone typed this'):
                return json.dumps({'question': True, 'heard': True, 'from': at[:10], 'to': at[:10]})
            shown.append(text)
            return 'The batch ships on Friday [M1].'
        self.app.ask_model = model
        out = self.ok(self.bearer(area='work'), 'ask', question='What did I discuss that day?')
        self.assertEqual([(s['type'], s['read']) for s in out['sources']], [('meeting', 'read_thread')])
        self.assertIn('ship the saffron batch', shown[0])
        for word in ('turmeric', 'marzipan', 'fennel'):
            self.assertNotIn(word, shown[0])
        with self.db() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (self.ids['mine'],))
        self.ok(self.bearer(area='work'), 'ask', question='What did I discuss that day?')
        self.assertIn('that this connection may see', shown[1])

    def test_the_notes_of_a_meeting_kept_private_stay(self):
        zoom = self.app_notes('Next steps: cobalt rollout')
        self.keep_private('mine')
        bearer = self.bearer()
        self.refused(bearer, self.note, 'saffron')
        self.refused(bearer, zoom, 'cobalt')

    def test_an_apps_notes_of_no_one_meeting_stay_home(self):
        tz = str(a.local_tz())
        self.store.commit_page('wc', {}, [a.calendar_event({**SHARED_CAL, 'id': 'wc'}, raw('second', 'Other call', 15, day=-3), tz)])
        zoom = self.app_notes('Next steps: cobalt rollout')  # two meetings at once: which one's rules hold is unknown
        self.refused(self.bearer(), zoom, 'cobalt')

    def test_an_apps_notes_stay_once_their_meeting_is_gone(self):
        zoom = self.app_notes('Next steps: cobalt rollout', calendar_event_id='mine')
        bearer = self.bearer()
        self.assertIn('cobalt', json.dumps(self.ok(bearer, 'read_thread', id=zoom)))
        with self.db() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (self.ids['mine'],))
        self.refused(bearer, zoom, 'cobalt')

    def test_a_todo_from_notes_names_them_only_as_a_message_would_be(self):
        todo = self.store.suggest('t:notes', 'Send Sam the list', 'From the review.', [self.note], when='now', work=True, urgent=True)['id']
        source = lambda bearer: self.ok(bearer, 'get_todo', id=todo)['sources'][0]
        self.assertIn('Pipeline review', json.dumps(source(self.bearer())))
        for bearer in (self.bearer(messages=False), None):
            if bearer is None:
                self.keep_private('mine')
                bearer = self.bearer()
            said = source(bearer)
            self.assertIn('withheld', said)
            self.assertNotIn('Pipeline review', json.dumps(said))

    def test_the_area_holds_and_so_does_a_meeting_that_is_gone(self):
        school = self.save('school', 'The marzipan plan')
        self.assertIn('marzipan', json.dumps(self.ok(self.bearer(), 'read_thread', id=school)))
        self.refused(self.bearer(area='work'), school, 'marzipan')
        self.refused(self.bearer(area='personal'), self.note, 'saffron')
        with self.db() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (self.ids['mine'],))
        self.refused(self.bearer(), self.note, 'saffron')


for name in [n for n in dir(Calendar) if n.startswith('test_')]:
    setattr(Notes, name, None)  # they run in test_ai_calendar
del Calendar
