"""One change is one to-do, however often and by whomever it is told (machine/routines/same_change.py), on a sealed database. Both models are stand-ins,
everything is made up, nothing is sent."""
import json
import re
from zoneinfo import ZoneInfo

import test_consequence_step as base
import timeutil
from machine.routines import consequences, same_change
from machine.store import matters
from pinned import pinned

SAID = {'kind': 'date', 'was': '', 'day': '', 'promise': 0}


class SameChange(base.Setup):
    def setUp(self):
        super().setUp()
        self.found, self.names, self.known, self.looks = {}, (), False, []
        self.app.finding_model, self.app.finding_ask = self.small, self.writes
        self.choir = self.told('2027-03-10T09:00:00+00:00', 'Yara Stone <yara@stone.example>', 'Music', 'We sing at the party on May 8 from 20:00.')
        self.cook = self.told('2027-03-11T09:00:00+00:00', 'Omar Reed <omar@reed.example>', 'Food', 'Dinner for 40 is ready on May 8 at 18:00.')

    def told(self, at, sender, title, body, account='home', **more):
        return self.mail(at, title, body, account, **{'from': sender, 'to': 'sam@home.example', 'labels': ['INBOX'], **more})

    def small(self, config, text):
        if 'which others may have counted on' in text:
            return json.dumps({'changes': [{'message': i, **SAID, **c} for i, c in self.found.items() if f'M{i}' in text]})
        if 'no longer work as they stand' in text:
            rows = [x for x in text.split('\n') if re.match(r'R\d+ ', x)]
            known = next((n for n, x in enumerate(rows, 1) if '| todo' in x or 'to-do' in x), 0) if self.known else 0
            return json.dumps({'holds': True, 'known': known, 'rows': [{'row': n, 'wrong': 'the wrong day'} for n, x in enumerate(rows, 1) if any(w in x for w in self.names)]})
        return json.dumps({'open': True, 'value': 3, 'sure': True, 'right': True, 'title': 't', 'why': 'w', 'step': 's', 'line': 'l'})

    def writes(self, area, text, schema):
        """A line for each row, and each open line once more."""
        rows = re.findall(r'^R(\d+) \|.*?<<<([^>]*?)(?: <[^>]*>)?>>> \| <<<(\w+ \w+)', text, re.M)
        had = re.findall(r'^(\w{16}) \| open.*?<<<(\w+)', text, re.M)
        self.looks.append([who for _, _, who in rows])
        ids = {first: i for i, first in had}
        lines = [{'row': int(n), 'line': ids.get(who.split()[0], ''), 'event': 0, 'quote': '', 'sure': False, 'step': '', 'says': f'{who} counts on the other day. Do you want to tell them?'} for n, _, who in rows]
        return {'ok': True, 'reason': None, 'answer': {'title': '', 'lead': '', 'aside': [], 'by_owner': False, 'again': False, 'more': 0, 'lines': lines}}

    def turns(self, at):
        """All that comes of it, read and looked into until nothing is left."""
        out = []
        with pinned(at):
            for _ in range(12):
                change = self.app.consequences_next()
                unread = self.app._consequences_unread
                if change:
                    out.append(self.app._consequences(change))
                elif not unread or not self.app.consequences_read(unread):
                    return out
        self.fail(f'it goes on and on: {out}')

    def todos(self):
        with self.store.connect() as db:
            return [(r['title'], r['status'], [(x['text'].split()[0], x['state']) for x in matters.lines(db, r['id'])], json.loads(r['event_ids'])) for r in
                    db.execute('SELECT DISTINCT s.* FROM suggestions s JOIN findings f ON f.suggestion_id=s.id ORDER BY s.created_at')]

    def first(self, *names):
        """The hall says it, and there is a to-do of it."""
        self.hall = self.told('2027-04-07T09:00:00+00:00', 'Bart Kuyper <bart@hall.example>', 'Hall', 'Your party moves to May 15, as the roof leaks.')
        self.found[self.hall] = {'quote': 'Your party moves to May 15', 'topic': 'party', 'now': 'May 15', 'day': '2027-05-15'}
        self.names = names or ('Yara',)
        self.assertEqual(self.turns('2027-04-07T09:10:00+00:00'), ['shown'])

    def again(self, body='By the way, I heard the spring celebration is on May 15 now, the party of yours.', at='2027-04-08T09:00:00+00:00', account='home', sender='Nora Lind <nora@lind.example>', **found):
        i = self.told(at, sender, 'Hello', body, account)
        self.found[i] = {'quote': body.split(',')[0], 'topic': 'party', 'now': 'May 15', 'day': '2027-05-15', **found}
        return i

    def test_somebody_else_who_says_it_in_other_words_makes_no_second_one(self):
        self.first()
        was, asked = self.todos(), len(self.looks)
        self.again(quote='the spring celebration is on May 15 now', topic='spring celebration')
        self.assertEqual(self.turns('2027-04-08T09:10:00+00:00'), ['told'])
        self.assertEqual((self.todos(), len(self.looks)), (was, asked))  # nobody was asked to write anything
        self.assertEqual(self.turns('2027-04-08T10:10:00+00:00'), [])

    def test_counts_say_what_came_of_it_and_no_words(self):
        self.first()
        self.again(quote='the spring celebration is on May 15 now', topic='spring celebration')
        self.turns('2027-04-08T09:10:00+00:00')
        with pinned('2027-04-08T10:00:00+00:00'), self.store.connect() as db:
            found = consequences.report(db, base.CONFIG, timeutil.clock(), ZoneInfo('Europe/Brussels'))
        became = found['became']
        self.assertEqual((became['looked'], became['todos'], became['again'], became['refused'], became['lines']), (2, 1, 1, {}, {'open': 1}))
        text = '\n'.join(consequences.lines(found))
        self.assertIn('2 looked into, 1 to-dos made, 1 told again', text)
        self.assertNotRegex(text, '(?i)yara|hall|party|celebration')

    def test_told_twice_at_once_is_one(self):
        self.again(at='2027-04-07T09:01:00+00:00', quote='the spring celebration is on May 15 now', topic='spring celebration')
        self.hall = self.told('2027-04-07T09:00:00+00:00', 'Bart Kuyper <bart@hall.example>', 'Hall', 'Your party moves to May 15, as the roof leaks.')
        self.found[self.hall] = {'quote': 'Your party moves to May 15', 'topic': 'party', 'now': 'May 15', 'day': '2027-05-15'}
        self.names = ('Yara',)
        self.assertEqual(self.turns('2027-04-07T09:10:00+00:00'), ['shown', 'told'])
        self.assertEqual(len(self.todos()), 1)

    def test_what_a_second_message_adds_goes_into_the_to_do_that_is_there(self):
        self.first()
        with self.store.connect() as db:
            line = matters.lines(db, db.execute('SELECT suggestion_id FROM findings').fetchone()[0])[0]['id']
        self.names = ('Yara', 'Omar')
        more = self.again('Your party is on May 15, does Omar know that?')
        self.assertEqual(self.turns('2027-04-08T09:10:00+00:00'), ['added'])
        (todo,) = self.todos()
        self.assertEqual(todo[2], [('Yara', 'open'), ('Omar', 'open')])
        self.assertIn(more, todo[3])
        self.assertEqual(self.looks[-1], ['Omar Reed'])  # only what is new is written
        with self.store.connect() as db:
            self.assertEqual(matters.lines(db, db.execute('SELECT suggestion_id FROM findings').fetchone()[0])[0]['id'], line)

    def test_the_same_one_who_says_it_again_adds_too(self):
        self.first()
        self.names = ('Yara', 'Omar')
        i = self.told('2027-04-08T09:00:00+00:00', 'Bart Kuyper <bart@hall.example>', 'Hall', 'So the party is on May 15. Omar can use the kitchen from noon.')
        self.found[i] = {'quote': 'the party is on May 15', 'topic': 'party', 'now': 'May 15', 'day': '2027-05-15'}
        self.assertEqual(self.turns('2027-04-08T09:10:00+00:00'), ['added'])
        self.assertEqual([t[2] for t in self.todos()], [[('Yara', 'open'), ('Omar', 'open')]])

    def test_what_the_owner_put_aside_or_finished_stays_so(self):
        self.first()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            sid, part = db.execute('SELECT f.suggestion_id,p.id FROM findings f JOIN finding_parts p ON p.finding_id=f.id').fetchone()
            db.execute("UPDATE finding_parts SET state='skipped' WHERE id=?", (part,))
        self.again()
        self.assertEqual(self.turns('2027-04-08T09:10:00+00:00'), ['told'])
        self.assertEqual([t[2] for t in self.todos()], [[('Yara', 'skipped')]])
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (sid,))
        self.names = ('Yara', 'Omar')
        self.again('Your party is on May 15, does Omar know that?', '2027-04-09T09:00:00+00:00')
        self.assertEqual(self.turns('2027-04-09T09:10:00+00:00'), ['told'])
        self.assertEqual(len(self.todos()), 1)

    def test_it_changes_once_more_in_the_words_of_somebody_else(self):
        self.first()
        self.again('Nora here, the party is moved to May 22 after all.', quote='the party is moved to May 22 after all', now='May 22', day='2027-05-22', was='')
        self.assertEqual(self.turns('2027-04-08T09:10:00+00:00'), ['again'])
        (todo,) = self.todos()
        self.assertIn('May 22', todo[0])
        self.assertEqual(todo[2], [('Yara', 'open')])
        self.assertEqual(self.turns('2027-04-08T10:10:00+00:00'), [])  # the day before that is over and doesn't come back

    def test_nobody_named_the_second_time_takes_no_line_away(self):
        self.first()
        self.names = ()
        self.again('Nora here, the party is moved to May 22 after all.', quote='the party is moved to May 22 after all', now='May 22', day='2027-05-22')
        self.turns('2027-04-08T09:10:00+00:00')
        self.assertEqual([(t[1] in ('pending', 'accepted', 'prepared'), t[2]) for t in self.todos()], [(True, [('Yara', 'open')])])

    def test_the_same_thing_that_changes_again_keeps_who_has_a_line(self):
        """Also where the model names somebody else this time."""
        self.first('Yara', 'Omar')
        self.names = ('Nora',)
        self.told('2027-04-08T08:00:00+00:00', 'Nora Lind <nora@lind.example>', 'Hello', 'I booked a room for May 15, to be there.')
        i = self.told('2027-04-08T09:00:00+00:00', 'Bart Kuyper <bart@hall.example>', 'Hall', 'Your party can only be on May 22.')
        self.found[i] = {'quote': 'Your party can only be on May 22', 'topic': 'party', 'now': 'May 22', 'day': '2027-05-22'}
        self.assertEqual(self.turns('2027-04-08T09:10:00+00:00'), ['again'])
        self.assertEqual([{x for x, _ in t[2]} for t in self.todos()], [{'Yara', 'Omar', 'Nora'}])

    def test_a_proposal_and_the_yes_to_it_are_one(self):
        ask = self.told('2027-04-07T09:00:00+00:00', 'Bart Kuyper <bart@hall.example>', 'Hall', 'Can your party be on May 15 instead of May 8?')
        self.found[ask] = {'kind': 'asked', 'quote': 'Can your party be on May 15 instead of May 8?', 'topic': 'party', 'now': 'May 15', 'day': '2027-05-15', 'was': 'May 8', 'was_day': '2027-05-08'}
        self.names = ('Yara',)
        first = self.turns('2027-04-07T09:10:00+00:00')
        n = len(self.todos())
        self.again('The party is on May 15 then, all agreed.', quote='The party is on May 15 then')
        self.turns('2027-04-08T09:10:00+00:00')
        self.assertEqual((first, n, len(self.todos())), (['shown'], 1, 1))

    def test_another_matter_on_that_day_is_another_to_do(self):
        self.first()
        self.told('2027-03-12T09:00:00+00:00', 'Ivo Berg <ivo@berg.example>', 'Boat', 'I bring the boat trailer on May 9.')
        self.names = ('Ivo',)
        i = self.told('2027-04-08T09:00:00+00:00', 'Yard <yard@lund.example>', 'Trailer', 'The boat trailer is only back on May 15.')
        self.found[i] = {'quote': 'The boat trailer is only back on May 15', 'topic': 'boat trailer', 'now': 'May 15', 'day': '2027-05-15'}
        self.assertEqual(self.turns('2027-04-08T09:10:00+00:00'), ['shown'])
        self.assertEqual(len(self.todos()), 2)

    def test_the_model_can_say_that_it_is_the_same(self):
        about = {'kind': 'said_date', 'area': 'personal', 'apart': False, 'was': '', 'now': '2027-05-15', 'value': '', 'at': '2027-04-07T09:00:00+00:00', 'told': [self.choir], 'rows': []}
        self.first()
        with self.store.connect() as db:
            sid, fid = db.execute('SELECT suggestion_id,id FROM findings').fetchone()
            seen = {'a': {'finding': fid, 'about': about}}
            change = {'key': 'b', 'kind': 'said_date', 'area': 'personal', 'event_id': 1, 'topic': 'feest', 'new': '15 mei', 'was': {'start': ''}, 'now': {'start': '2027-05-15'}, 'at': '2027-04-08T09:00:00+00:00', 'rows': []}
            self.assertEqual(same_change.of(db, change, seen), (None, None))
            self.assertEqual(same_change.of(db, change, seen, sid), ('a', 'told'))
            self.assertEqual(same_change.of(db, {**change, 'now': {'start': '2027-05-16'}}, seen, sid), ('a', 'moved'))
            self.assertEqual(same_change.of(db, {**change, 'area': 'work:Acme'}, seen, sid), (None, None))  # never over Work and Personal

    def test_two_bookings_are_never_one(self):
        self.first()
        with self.store.connect() as db:
            fid = db.execute('SELECT id FROM findings').fetchone()[0]
            row = dict(db.execute('SELECT ref,event_id AS id FROM finding_parts').fetchone())
            about = {'kind': 'booking_moved', 'area': 'personal', 'apart': False, 'was': '2027-05-08', 'now': '2027-05-15', 'value': '', 'at': '2027-04-07T09:00:00+00:00', 'told': [self.hall], 'rows': []}
            change = {'key': 'b', 'kind': 'booking_moved', 'area': 'personal', 'event_id': 1, 'booking': {'name': 'party'}, 'was': {'start': '2027-05-08'}, 'now': {'start': '2027-05-15'}, 'at': '2027-04-08T09:00:00+00:00', 'rows': [{**row, 'what': 'told'}]}
            self.assertEqual(same_change.of(db, change, {'a': {'finding': fid, 'about': about}}), (None, None))
            self.assertEqual(same_change.of(db, {**change, 'kind': 'said_date', 'topic': 'party'}, {'a': {'finding': fid, 'about': about}}), ('a', 'told'))
