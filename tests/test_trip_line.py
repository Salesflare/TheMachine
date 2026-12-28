"""The line above the to-dos for a trip ahead (trip_notes.ahead, NotesApp.trip_line_view, config trip_line): when it comes and
goes, the nights without a stay, a ride's changed time for two days, closed for one trip only, a refund's to-do on the
trip's page, and nothing at all with the flag off. Made-up bookings only."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
import timeutil
from machine.app import workers
from machine.knowledge import note_pages, trip_notes
from machine.owner_error import OwnerError

MAIL = {'id': 'home', 'service': 'gmail', 'email': 'owner@example.com', 'area': 'personal'}


def at(day, clock='10:00'):
    return dt.datetime.fromisoformat(f'2027-03-{day:02d}T{clock}:00+00:00')


def flight(number, dep, arr, start, end, **more):
    return {'type': 'flight', 'code': 'K7PQ2M', 'status': 'confirmed', 'start': start, 'end': end, 'from': dep, 'to': arr, 'number': number, **more}


def hotel(start, end, **more):
    return {'type': 'hotel', 'code': 'AG-55190', 'status': 'confirmed', 'start': start, 'end': end, 'name': 'Hotel Example', 'where': 'Lisbon', **more}


OUT = flight('EX 2084', 'Brussels', 'Lisbon', '2027-03-18T07:10', '2027-03-18T08:55', seat='12A')
BACK = flight('EX 2087', 'Lisbon', 'Brussels', '2027-03-21T18:45', '2027-03-21T22:20')


class TripLine(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.addCleanup(timeutil.pin, None)
        self.addCleanup(timeutil.set_timezone, timeutil.zone_name(timeutil.LOCAL_TZ))
        timeutil.set_timezone('UTC')
        path = Path(folder.name) / 'signals.db'
        self.store = machine_main.Store(path)
        self.app = machine_main.App.__new__(machine_main.App)
        self.app.config, self.app.store = {'accounts': [MAIL], 'database': str(path), 'trip_line': True}, self.store
        self.mails = 0

    def mail(self, sent, *rows):
        """One booking mail kept, and the trips brought up to date from all of them, as the ten-minute step does."""
        self.mails += 1
        with self.store.connect() as db:
            trip_notes.keep(db, self.mails, 'home', sent.isoformat(), list(rows))
            found, keep = trip_notes.drafts(db, [MAIL], today=sent.date().isoformat(), canceled_too=True)
            note_pages.sync(db, 'trip', found, sent.isoformat(), keep)

    def line(self, when):
        timeutil.pin(when)
        return self.app.trip_line_view()

    def test_it_comes_a_week_ahead_and_stays_until_the_trip_ends(self):
        self.mail(at(1), OUT, BACK, hotel('2027-03-18', '2027-03-21'))
        self.assertEqual(self.line(at(10)), [])
        found, = self.line(at(11))
        self.assertEqual((found['name'], found['area'], found['starts'], found['ends'], found['nights']), ('Lisbon', 'personal', '2027-03-18', '2027-03-21', 0))
        self.assertEqual([(r['type'], r['at'], r['to'], r.get('seat')) for r in found['rides']],
                         [('flight', '2027-03-18T07:10', 'Lisbon', '12A'), ('flight', '2027-03-21T18:45', 'Brussels', None)])
        self.assertEqual([r['at'] for r in self.line(at(19))[0]['rides']], ['2027-03-21T18:45'])  # the way out is behind
        self.assertTrue(self.line(at(21, '23:00')))
        self.assertEqual(self.line(at(22)), [])

    def test_two_weeks_ahead_when_some_nights_have_a_stay_and_others_dont(self):
        self.mail(at(1), OUT, BACK, hotel('2027-03-18', '2027-03-20'))
        self.assertEqual(self.line(at(3)), [])
        self.assertEqual(self.line(at(4))[0]['nights'], 1)
        self.assertEqual(self.line(at(20))[0]['nights'], 1)
        self.assertEqual(self.line(at(21))[0]['nights'], 0)  # that night is behind
        band, = self.app.calendar_notes('2027-03-15T00:00:00Z', '2027-03-22T00:00:00Z')
        self.assertEqual(band.get('nights'), None)
        timeutil.pin(at(4))
        self.assertEqual(self.app.calendar_notes('2027-03-15T00:00:00Z', '2027-03-22T00:00:00Z')[0]['nights'], 1)

    def test_without_any_stay_only_the_page_says_so(self):
        self.mail(at(1), OUT, BACK)
        self.assertEqual(self.line(at(5)), [])
        found, = self.line(at(12))
        self.assertEqual(found['nights'], 0)
        self.assertTrue(self.app.note_page(found['id'])['no_stay'])
        timeutil.pin(at(25))
        self.assertFalse(self.app.note_page(found['id'])['no_stay'])

    def test_a_changed_time_is_said_for_two_days(self):
        self.mail(at(1), OUT, BACK, hotel('2027-03-18', '2027-03-21'))
        self.mail(at(12), {**OUT, 'start': '2027-03-18T09:40', 'end': '2027-03-18T11:25'})
        self.assertEqual([(r['at'], r.get('was')) for r in self.line(at(13))[0]['rides']], [('2027-03-18T09:40', '2027-03-18T07:10'), ('2027-03-21T18:45', None)])
        self.mail(at(13), {**OUT, 'start': '2027-03-18T09:40', 'end': '2027-03-18T11:25'})  # a reminder: the news stays as old as it is
        self.assertEqual(self.line(at(14, '09:00'))[0]['rides'][0].get('was'), '2027-03-18T07:10')
        self.assertNotIn('was', self.line(at(14, '11:00'))[0]['rides'][0])
        self.mail(at(15), {**OUT, 'start': '2027-03-19T07:10', 'end': '2027-03-19T08:55'})  # another day
        self.assertEqual(self.line(at(15, '12:00'))[0]['rides'][0]['was'], '2027-03-18T09:40')

    def test_two_legs_under_one_code_are_no_change(self):
        legs = [flight('', 'Brussels', 'Madrid', '2027-03-18T07:10', '2027-03-18T09:30'), flight('', 'Madrid', 'Lisbon', '2027-03-18T11:00', '2027-03-18T12:20')]
        self.mail(at(11), *legs)
        self.mail(at(12), *legs)
        self.assertFalse([r for x in self.line(at(12)) for r in x['rides'] if r.get('was')])

    def test_closed_for_that_trip_only_and_by_the_owner_only(self):
        self.mail(at(1), OUT, BACK, hotel('2027-03-18', '2027-03-21'))
        self.mail(at(2), flight('EX 11', 'Brussels', 'Oslo', '2027-03-26T07:10', '2027-03-26T09:00', code='ZZ11AA'))
        first, second = self.line(at(20))
        with self.assertRaises(OwnerError):
            self.app.trip_line_hide_action('trip_line_hide', {'id': first['id']})
        left = self.app.trip_line_hide_action('trip_line_hide', {'id': first['id']}, owner_dashboard=True)['trips']
        self.assertEqual([x['id'] for x in left], [second['id']])
        self.assertEqual([x['id'] for x in self.line(at(21))], [second['id']])

    def test_off_it_says_nothing_anywhere(self):
        self.mail(at(1), OUT, BACK, hotel('2027-03-18', '2027-03-20'))
        node = self.line(at(12))[0]['id']
        self.app.config['trip_line'] = False
        self.assertEqual(self.line(at(12)), [])
        self.assertNotIn('nights', self.app.calendar_notes('2027-03-15T00:00:00Z', '2027-03-22T00:00:00Z')[0])
        self.assertNotIn('no_stay', self.app.note_page(node))
        self.assertIn('trip_line', workers.LIVE_ENGINE)

    def refund(self, status, event=1, ref='K7PQ2M', card=None):
        """A refund of €42 promised in that mail; card: the state of its to-do."""
        with self.store.connect() as db:
            if card:
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at,status) VALUES('5e1f0a2b3c4d5e6f','refund:1','Chase it','','[]','[]',?,?)",
                           (at(10).isoformat(), card))
            return db.execute("INSERT INTO promises(account_id,direction,who,what,event_id,status,suggestion_id,refund,due,check_at,created_at,updated_at) "
                              "VALUES('home','theirs','Example Air','the refund',?,?,?,?,'2027-03-16',?,?,?)",
                              (event, status, card and '5e1f0a2b3c4d5e6f', json.dumps({'amount': '42.00', 'currency': 'EUR', 'ref': ref, 'contact': ''}), *[at(10).isoformat()] * 3)).lastrowid

    def shown(self, node):
        return [(x['text'], x.get('refund'), x.get('todo')) for x in self.app.note_page(node)['lines'] if x.get('refund') or (x.get('data') or {}).get('canceled')]

    def canceled_stay(self):
        """A trip whose stay was canceled in mail 2, and its page."""
        self.mail(at(1), OUT, BACK, hotel('2027-03-18', '2027-03-21'))
        self.mail(at(2), {'type': 'hotel', 'code': 'AG-55190', 'status': 'canceled'})
        return self.line(at(12))[0]['id']

    def test_a_late_refund_opens_from_its_booking(self):
        self.mail(at(1), OUT, BACK, hotel('2027-03-18', '2027-03-21'))
        node = self.line(at(12))[0]['id']
        self.refund('carded', ref='k7pq-2m', card='pending')
        self.assertEqual([x[1:] for x in self.shown(node)], [('€42 refund is late', '5e1f0a2b3c4d5e6f')])

    def test_a_canceled_booking_stays_on_the_trip_with_its_refund(self):
        node = self.canceled_stay()
        self.assertEqual(self.shown(node), [('Canceled: Hotel Example, 3 nights, booking AG-55190', None, None)])
        self.assertNotIn('Check out of Hotel Example', [x['text'] for x in self.app.note_page(node)['lines']])
        self.refund('open', event=2, ref='')  # no number: it came in the mail that canceled it
        (text, refund, todo), = self.shown(node)
        self.assertEqual((refund, todo), ('€42 refund expected by Tue, Mar 16', None))

    def test_a_refund_is_in_only_when_a_message_showed_the_money(self):
        node = self.canceled_stay()
        pid = self.refund('kept', event=2, ref='AG55190')
        self.assertEqual(self.shown(node)[0][1], None)  # marked done by the owner: no word on the money
        with self.store.connect() as db:
            db.execute("INSERT INTO promise_log(promise_id,kind,detail,at) VALUES(?,'kept','refund:7',?)", (pid, at(11).isoformat()))
        self.assertEqual(self.shown(node)[0][1:], ('The €42 refund came in', None))

    def test_a_chase_closed_by_its_owner_says_nothing_of_the_money(self):
        node = self.canceled_stay()
        self.refund('carded', event=2, ref='AG-55190', card='completed')
        self.assertEqual(self.shown(node)[0][1:], (None, None))
        with self.store.connect() as db:
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,created_at,source) VALUES('paid:1','5e1f0a2b3c4d5e6f','complete','',?,'machine')", (at(11).isoformat(),))
        self.assertEqual(self.shown(node)[0][1], 'The €42 refund came in')

    def test_booked_again_the_canceled_line_goes(self):
        node = self.canceled_stay()
        self.mail(at(3), hotel('2027-03-18', '2027-03-21'))
        self.assertEqual(self.shown(node), [])
        self.assertEqual(sum('Hotel Example, 3 nights' in x['text'] for x in self.app.note_page(node)['lines']), 1)

    def test_the_to_do_names_its_trip_also_one_canceled_whole(self):
        self.canceled_stay()
        def trip(**p):
            with self.store.connect() as db:
                return trip_notes.refund_trip(db, {'event_id': 99, 'refund': json.dumps({'amount': '42.00', 'currency': 'EUR', **p.pop('refund', {})}), **p})
        self.assertEqual(trip(event_id=2), 'Lisbon, Mar 18–21')
        self.assertEqual(trip(refund={'ref': 'ag55190'}), 'Lisbon, Mar 18–21')
        self.assertEqual(trip(refund={'ref': 'A-1042'}), '')
        self.mail(at(4), {'type': 'flight', 'code': 'K7PQ2M', 'status': 'canceled'})
        self.assertEqual(self.line(at(12)), [])  # nothing booked: no trip
        self.assertEqual(trip(refund={'ref': 'K7PQ2M'}), 'Lisbon, Mar 18–21')

    def test_off_a_canceled_booking_goes_as_before(self):
        self.mail(at(1), OUT, BACK, hotel('2027-03-18', '2027-03-21'))
        with self.store.connect() as db:
            trip_notes.keep(db, 2, 'home', at(2).isoformat(), [{'type': 'hotel', 'code': 'AG-55190', 'status': 'canceled'}])
            found, _ = trip_notes.drafts(db, [MAIL], today='2027-03-02')
        self.assertFalse([x for x in found[0]['lines'] if 'Canceled' in x['text']])

    def test_the_read_uses_its_index(self):
        with self.store.connect() as db:
            plan = ' '.join(r[3] for r in db.execute("EXPLAIN QUERY PLAN SELECT id FROM note_pages WHERE kind='trip' AND ends>=? AND starts<=? "
                                                     'AND removed_at IS NULL AND merged_into IS NULL ORDER BY starts,id', ('2027-03-01', '2027-03-15')))
        self.assertIn('note_pages_ends', plan)


class OtherScripts(unittest.TestCase):
    def test_places_in_other_scripts_are_told_apart(self):
        for a, b in (('東京(羽田)', '東京国際空港'), ('Аэропорт Сочи', 'Сочи'), ('大阪伊丹空港', '大阪'), ('김포공항', '김포'), ('北京站', '北京')):
            self.assertTrue(trip_notes.same_place(a, b), (a, b))
        for a, b in (('京都', '東京都'), ('Москва', 'Сочи'), ('서울', '제주'), ('空港', '東京'), ('上海', '北京')):
            self.assertFalse(trip_notes.same_place(a, b), (a, b))

    def test_there_and_back_in_japanese_is_one_trip(self):
        rides = [flight('EX 1', '東京(羽田)', '大阪(伊丹)', '2027-03-14T07:10', '2027-03-14T08:20'),
                 flight('EX 2', '大阪(伊丹)', '東京(羽田)', '2027-03-24T18:00', '2027-03-24T19:10')]
        group, = trip_notes.journeys([{**r, 'event_id': n, 'account_id': 'home', 'seen': ''} for n, r in enumerate(rides)])
        self.assertEqual((len(group), trip_notes._title(group)), (2, '大阪'))


if __name__ == '__main__':
    unittest.main()
