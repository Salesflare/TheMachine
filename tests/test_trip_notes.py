"""Trip notes from booking mail (machine/meetings/bookings.py, machine/knowledge/trip_notes.py, NotesApp.trip_notes_step): a confirmation's structured data
read at sync, bookings grouped into one trip per journey, updates and cancellations, and the owner's edits that stay.
Made-up mail only; nothing is sent, no Gateway, no model."""
import base64
import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock
import machine.main as machine_main
import machine.sources.gmail as machine_sources_gmail
from machine.sources import reading as sources

from machine.meetings import bookings  # noqa: E402
from machine.knowledge import note_pages  # noqa: E402
from machine.app import note_pages as note_pages_app  # noqa: E402
from machine.knowledge import trip_notes  # noqa: E402

MAIL = {'id': 'home', 'service': 'gmail', 'email': 'owner@example.com', 'area': 'personal'}
AT = '2026-11-14T10:00:00+00:00'


def flight(number, code, dep, arr, when, until, status='Confirmed', seat=None):
    return {'@context': 'http://schema.org', '@type': 'FlightReservation', 'reservationNumber': code,
            'reservationStatus': 'http://schema.org/Reservation' + status, **({'airplaneSeat': seat} if seat else {}),
            'reservationFor': {'@type': 'Flight', 'flightNumber': number, 'airline': {'@type': 'Airline', 'name': 'Example Air', 'iataCode': 'EX'},
                               'departureAirport': {'@type': 'Airport', 'name': dep + ' Airport', 'iataCode': dep[:3].upper(), 'address': {'addressLocality': dep}},
                               'arrivalAirport': {'@type': 'Airport', 'name': arr + ' Airport', 'iataCode': arr[:3].upper(), 'address': {'addressLocality': arr}},
                               'departureTime': when, 'arrivalTime': until}}


def hotel(name, town, checkin, checkout, code='H-2231'):
    return {'@context': 'http://schema.org', '@type': 'LodgingReservation', 'reservationNumber': code,
            'reservationStatus': 'http://schema.org/ReservationConfirmed', 'checkinTime': checkin, 'checkoutTime': checkout,
            'reservationFor': {'@type': 'LodgingBusiness', 'name': name, 'address': {'@type': 'PostalAddress', 'addressLocality': town}}}


def train(number, dep, arr, when, until, code='TR8812'):
    return {'@context': 'http://schema.org', '@type': 'TrainReservation', 'reservationNumber': code,
            'reservedTicket': {'@type': 'Ticket', 'ticketNumber': '0042', 'ticketedSeat': {'@type': 'Seat', 'seatSection': '5', 'seatNumber': '61'}},
            'reservationFor': {'@type': 'TrainTrip', 'trainNumber': number, 'provider': {'@type': 'Organization', 'name': 'Example Rail'},
                               'departureStation': {'@type': 'TrainStation', 'name': dep}, 'arrivalStation': {'@type': 'TrainStation', 'name': arr},
                               'departureTime': when, 'arrivalTime': until}}


def page(*things):
    return '<html><body><p>Your booking</p><script type="application/ld+json">' + json.dumps(list(things)) + '</script></body></html>'


def message(source, *things, sent=None):
    html = base64.urlsafe_b64encode(page(*things).encode()).decode()
    heads = [{'name': 'From', 'value': 'Bookings <bookings@travel.example>'}, {'name': 'To', 'value': 'owner@example.com'},
             {'name': 'Subject', 'value': 'Your booking is confirmed'}]
    stamp = int((sent or dt.datetime(2026, 11, 1, 9, 0, tzinfo=dt.timezone.utc)).timestamp() * 1000)
    return {'id': source, 'threadId': source, 'labelIds': ['INBOX'], 'internalDate': str(stamp), 'snippet': 'Your booking',
            'payload': {'headers': heads, 'mimeType': 'multipart/alternative', 'parts': [
                {'mimeType': 'text/plain', 'filename': '', 'body': {'data': base64.urlsafe_b64encode(b'Your booking is confirmed.').decode()}},
                {'mimeType': 'text/html', 'filename': '', 'body': {'data': html}}]}}


OUT = flight('2084', 'K7PQ2M', 'Brussels', 'Lisbon', '2026-12-02T07:10:00+01:00', '2026-12-02T08:55:00+00:00', seat='14A')
BACK = flight('2087', 'K7PQ2M', 'Lisbon', 'Brussels', '2026-12-05T18:45:00+00:00', '2026-12-05T22:20:00+01:00')
STAY = hotel('Hotel Alfama Garden', 'Lisbon', '2026-12-02T15:00:00+00:00', '2026-12-05T11:00:00+00:00')


class Bookings(unittest.TestCase):
    def test_a_confirmation_gives_short_flat_rows_without_links(self):
        rows = bookings.read([page(OUT, STAY, {'@type': 'Restaurant', 'name': 'Not a booking'})])
        self.assertEqual(rows[0], {'type': 'flight', 'code': 'K7PQ2M', 'status': 'confirmed', 'start': '2026-12-02T07:10', 'end': '2026-12-02T08:55',
                                   'from': 'Brussels', 'to': 'Lisbon', 'number': 'EX 2084', 'by': 'Example Air', 'seat': '14A'})
        self.assertEqual(rows[1]['type'], 'hotel')
        self.assertEqual((rows[1]['name'], rows[1]['where'], rows[1]['start'], rows[1]['end']), ('Hotel Alfama Garden', 'Lisbon', '2026-12-02T15:00', '2026-12-05T11:00'))
        self.assertEqual(len(rows), 2)

    def test_nothing_is_guessed(self):
        self.assertEqual(bookings.read(['<p>Your flight EX 2084 leaves at 07:10</p>']), [])
        self.assertEqual(bookings.read(['<script type="application/ld+json">{not json</script>']), [])
        no_time = {**OUT, 'reservationFor': {**OUT['reservationFor'], 'departureTime': ''}}
        self.assertEqual(bookings.read([page(no_time)]), [])
        self.assertEqual(bookings.read([page({**OUT, 'reservationStatus': 'http://schema.org/ReservationCancelled'})])[0]['status'], 'canceled')

    def test_microdata_reads_like_json_ld(self):
        """Many airlines and hotels mark up their confirmations as microdata on the mail's own HTML, not as a JSON-LD
        block: loose HTML, values in content and datetime attributes or as text, a link for the status."""
        micro = ('<html><body><table><tr><td>'
                 '<div itemscope itemtype="http://schema.org/FlightReservation">'
                 '<meta itemprop="reservationNumber" content="K7PQ2M">'
                 '<link itemprop="reservationStatus" href="http://schema.org/ReservationConfirmed"/>'
                 '<div itemprop="reservationFor" itemscope itemtype="http://schema.org/Flight">'
                 '<span itemprop="flightNumber">2084</span>'
                 '<div itemprop="airline" itemscope itemtype="http://schema.org/Airline"><meta itemprop="name" content="Example Air"><meta itemprop="iataCode" content="EX"></div>'
                 '<div itemprop="departureAirport" itemscope itemtype="http://schema.org/Airport"><span itemprop="name">Brussels <b>Airport</b></span><meta itemprop="iataCode" content="BRU">'
                 '<div itemprop="address" itemscope itemtype="http://schema.org/PostalAddress"><meta itemprop="addressLocality" content="Brussels"></div></div>'
                 '<div itemprop="arrivalAirport" itemscope itemtype="http://schema.org/Airport"><meta itemprop="name" content="Lisbon Airport"><meta itemprop="iataCode" content="LIS"></div>'
                 '<time itemprop="departureTime" datetime="2026-12-02T07:10:00+01:00">2 Dec</time>'
                 '<meta itemprop="arrivalTime" content="2026-12-02T08:55:00+00:00">'
                 '</div><meta itemprop="airplaneSeat" content="14A"></div>'
                 '<p>Unclosed paragraph<td></table>'
                 '<div itemscope itemtype="https://schema.org/LodgingReservation"><meta itemprop="reservationNumber" content="H-2231">'
                 '<meta itemprop="checkinDate" content="2026-12-02"><meta itemprop="checkoutDate" content="2026-12-05">'
                 '<div itemprop="reservationFor" itemscope itemtype="http://schema.org/LodgingBusiness"><meta itemprop="name" content="Hotel Alfama Garden">'
                 '<div itemprop="address" itemscope itemtype="http://schema.org/PostalAddress"><meta itemprop="addressLocality" content="Lisbon"></div></div></div>'
                 '</body></html>')
        rows = bookings.read([micro])
        self.assertEqual(rows[0], {'type': 'flight', 'code': 'K7PQ2M', 'status': 'confirmed', 'start': '2026-12-02T07:10', 'end': '2026-12-02T08:55',
                                   'from': 'Brussels', 'to': 'Lisbon Airport', 'number': 'EX 2084', 'by': 'Example Air', 'seat': '14A'})
        self.assertEqual((rows[1]['type'], rows[1]['name'], rows[1]['where'], rows[1]['start'], rows[1]['end']),
                         ('hotel', 'Hotel Alfama Garden', 'Lisbon', '2026-12-02', '2026-12-05'))
        self.assertEqual(len(rows), 2)
        # the same reservation as JSON-LD and as microdata in one mail is one row
        self.assertEqual(len(bookings.read([micro.replace('</body>', '<script type="application/ld+json">' + json.dumps(STAY) + '</script></body>')])), 3)
        self.assertEqual(bookings.read([micro + micro]), rows)
        # nothing is guessed: a boarding pass whose time is only text, or no reservation type at all
        self.assertEqual(bookings.read([micro.replace('datetime="2026-12-02T07:10:00+01:00"', '')]), rows[1:])
        self.assertEqual(bookings.read(['<div itemscope itemtype="http://schema.org/Restaurant"><meta itemprop="name" content="x"></div>']), [])
        self.assertEqual(bookings.read(['<div itemscope itemtype="http://schema.org/FlightReservation"><div><span itemprop="x">']), [])

    def test_the_mail_source_keeps_them_in_the_sealed_metadata(self):
        event = machine_sources_gmail.message_event(MAIL, message('m1', OUT))
        self.assertEqual(event['metadata']['bookings'][0]['code'], 'K7PQ2M')
        self.assertNotIn('bookings', machine_sources_gmail.message_event(MAIL, {**message('m2', OUT), 'payload': {**message('m2', OUT)['payload'], 'parts': message('m2', OUT)['payload']['parts'][:1]}})['metadata'])


class TripNotes(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=True)
        self.n = 0
        today = mock.patch.object(trip_notes, '_today', return_value=AT[:10])  # the trips are ahead: their gaps show
        today.start()
        self.addCleanup(today.stop)

    def mail(self, *things, day=1):
        self.n += 1
        self.store.commit_page('home', None, [machine_sources_gmail.message_event(MAIL, message(f'm{self.n}', *things, sent=dt.datetime(2026, 11, day, 9, 0, tzinfo=dt.timezone.utc)))], record_sync=False)

    def sync(self):
        with self.store.connect() as db:
            trip_notes.collect(db)
            found, keep = trip_notes.drafts(db, [MAIL])
            note_pages.sync(db, 'trip', found, AT, keep)
            return [note_pages.page(db, x['id']) for x in note_pages.dated(db, '0001-01-01', '9999-12-31') if x['kind'] == 'trip']

    def test_flights_and_a_hotel_of_one_journey_are_one_trip_in_time_order(self):
        self.mail(OUT, BACK)
        self.mail(STAY, day=3)
        self.mail(train('9114', 'Brussels-Midi', 'London St Pancras', '2027-01-20T08:16:00+01:00', '2027-01-20T09:22:00+00:00'), day=4)
        trips = self.sync()
        self.assertEqual([(x['name'], x['starts'], x['ends']) for x in trips],
                         [('Lisbon', '2026-12-02', '2026-12-05'), ('London St Pancras', '2027-01-20', '2027-01-20')])
        lisbon = trips[0]
        self.assertEqual([x['text'] for x in lisbon['lines']], [
            'Flight EX 2084 Brussels to Lisbon, arrives 08:55, booking K7PQ2M, seat 14A',
            'Nothing booked from Lisbon airport to Hotel Alfama Garden',
            'Hotel Alfama Garden, 3 nights, booking H-2231',
            'Check out of Hotel Alfama Garden',
            'Nothing booked from Hotel Alfama Garden to Lisbon airport',
            'Flight EX 2087 Lisbon to Brussels, arrives 22:20, booking K7PQ2M'])
        self.assertTrue(all(x['event_id'] for x in lisbon['lines'] if 'Nothing booked' not in x['text']))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT f.title FROM note_pages p JOIN note_pages f ON f.id=p.parent_id WHERE p.id=?',
                                        (note_pages.parse_id(lisbon['id']),)).fetchone()['title'], 'Trips')
        self.assertEqual(trips[1]['lines'][0]['text'], 'Train 9114 Brussels-Midi to London St Pancras, arrives 09:22, booking TR8812, seat 5 61, ticket 0042')

    def test_a_trip_is_a_band_in_the_calendar_windows_it_touches(self):
        self.mail(OUT, BACK)
        self.sync()
        app = type('App', (note_pages_app.NotesApp,), {})()
        app.store = self.store
        week = app.calendar_notes('2026-11-30T00:00:00+01:00', '2026-12-07T00:00:00+01:00')
        self.assertEqual(week, [{'id': week[0]['id'], 'kind': 'trip', 'name': 'Lisbon', 'starts': '2026-12-02', 'ends': '2026-12-05'}])
        self.assertTrue(week[0]['id'].startswith('note:'))
        self.assertEqual(app.calendar_notes('2026-12-14T00:00:00+01:00', '2026-12-21T00:00:00+01:00'), [])
        self.assertEqual(app.calendar_notes('', ''), [])

    def test_a_return_home_days_later_joins_the_way_out(self):
        self.mail(flight('11', 'AB1', 'Brussels', 'Porto', '2026-12-10T07:00:00', '2026-12-10T08:30:00'))
        self.mail(flight('12', 'CD2', 'Porto', 'Brussels', '2026-12-17T19:00:00', '2026-12-17T22:30:00'), day=2)
        self.assertEqual([(x['name'], x['starts'], x['ends'], len(x['lines'])) for x in self.sync()], [('Porto', '2026-12-10', '2026-12-17', 2)])

    def test_a_change_replaces_the_booking_and_a_cancellation_takes_it_out(self):
        self.mail(OUT, BACK)
        self.mail({**OUT, 'airplaneSeat': '3C'}, day=2)
        trip = self.sync()[0]
        self.assertIn('seat 3C', trip['lines'][0]['text'])
        self.assertEqual(len(trip['lines']), 2)
        self.mail({**BACK, 'reservationStatus': 'http://schema.org/ReservationCancelled'}, day=3)
        self.assertEqual(len(self.sync()[0]['lines']), 1)
        self.mail({**OUT, 'reservationStatus': 'http://schema.org/ReservationCancelled'}, day=4)
        self.assertEqual(self.sync(), [])

    def test_the_owners_earlier_edits_stay_over_later_mail(self):
        self.mail(OUT, BACK)
        trip = self.sync()[0]
        with self.store.connect() as db:  # renamed and a line in their words, while Notes could still edit a trip
            db.execute("UPDATE note_pages SET owner_title='Lisbon with the team' WHERE id=?", (note_pages.parse_id(trip['id']),))
            db.execute("UPDATE note_page_lines SET owner_text='Flight out, aisle seat asked' WHERE id=?", (trip['lines'][0]['id'],))
        self.mail(STAY, day=2)
        trip = self.sync()[0]
        self.assertEqual(trip['name'], 'Lisbon with the team')
        self.assertEqual(trip['lines'][0]['text'], 'Flight out, aisle seat asked')
        self.assertEqual(len(trip['lines']), 6)  # two flights, the stay and its check-out, nothing booked to and from the airport

    def test_an_older_confirmation_read_later_joins_the_trip_already_made(self):
        """Mail is read in the order it reached the Machine: an earlier confirmation of the same booking, with one leg
        more, can come in after the trip's note was made. It stays one trip, with that leg added."""
        via = flight('2090', 'K7PQ2M', 'Lisbon', 'Porto', '2026-12-02T10:00:00+00:00', '2026-12-02T11:00:00+00:00')
        self.mail(OUT, BACK, day=5)
        first = self.sync()
        self.mail(OUT, via, BACK, day=1)
        trips = self.sync()
        self.assertEqual([(x['id'], x['name'], len(x['lines'])) for x in trips], [(first[0]['id'], 'Porto', 3)])  # it waits longest in Porto

    def test_a_trip_split_before_heals_into_its_first_note(self):
        via = flight('2090', 'K7PQ2M', 'Lisbon', 'Porto', '2026-12-02T10:00:00+00:00', '2026-12-02T11:00:00+00:00')
        self.mail(OUT, BACK, day=5)
        first = self.sync()[0]
        self.mail(OUT, via, BACK, day=1)
        with mock.patch.object(trip_notes, '_kept', return_value=({}, {})):  # as it went before: a second note for it
            self.assertEqual(len(self.sync()), 2)
        trips = self.sync()
        self.assertEqual([(x['id'], len(x['lines'])) for x in trips], [(first['id'], 3)])
        # a second trip the owner renamed before stays as it is
        with mock.patch.object(trip_notes, '_kept', return_value=({}, {})):
            second = next(x for x in self.sync() if x['id'] != first['id'])
        with self.store.connect() as db:
            db.execute("UPDATE note_pages SET owner_title='The second week' WHERE id=?", (note_pages.parse_id(second['id']),))
        self.assertEqual(len(self.sync()), 2)

    def test_bookings_are_sealed_at_rest_and_read_once(self):
        self.mail(OUT)
        self.sync()
        with self.store.connect() as db:
            self.assertEqual(trip_notes.collect(db), 0)  # the cursor moved on
        raw = sqlite3.connect(self.store.path)
        stored = raw.execute('SELECT rows FROM trip_bookings').fetchone()[0]
        raw.close()
        self.assertNotIn(b'K7PQ2M', stored if isinstance(stored, bytes) else stored.encode())


    def test_the_mail_is_judged_before_the_write_lock_and_a_change_meanwhile_counts(self):
        self.mail(OUT)
        self.mail(STAY)
        self.mail()
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, {'accounts': [MAIL], 'database': str(self.store.path)}
        real, judged = trip_notes.look, []

        def look(db):
            found = real(db)
            judged.append(found)
            other = sqlite3.connect(self.store.path, timeout=0)  # a press right now: it writes at once
            other.execute('BEGIN IMMEDIATE')
            other.execute('DELETE FROM trip_bookings')
            other.commit()
            other.close()
            with self.store.connect() as writer:  # and the hotel's mail goes before the round takes the lock
                writer.execute("DELETE FROM events WHERE source_id='m2'")
            return found
        with mock.patch.object(trip_notes, 'look', look):
            self.assertEqual(len(app.trip_notes_step()), 1)
        self.assertEqual([len(found) for _, found, _ in judged], [2])
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT e.source_id FROM trip_bookings b LEFT JOIN events e ON e.id=b.event_id')], ['m1'])
            self.assertEqual(trip_notes.look(db)[1:], ([], None))  # the cursor is past all three
            # looked at from before another round moved the cursor: looked at again, nothing taken twice
            db.execute('DELETE FROM trip_bookings')
            self.assertEqual(trip_notes.collect(db, judged[0]), 0)


class HeldMail(unittest.TestCase):
    """Mail held from before The Machine read bookings: after the mailbox's own history walk, the history worker reads
    the held mail once more (HistoryApp.history_bookings), one page a step under history's holds, and the trips follow."""

    class Reader:
        pages, messages, reads = {}, {}, []

        def __init__(self, config, account):
            pass

        def profile(self):
            return {'emailAddress': 'owner@example.com', 'historyId': '1'}

        def get(self, resource, params=None):
            HeldMail.Reader.reads.append(resource)
            if resource == 'messages':
                return HeldMail.Reader.pages[(params or {}).get('pageToken')]
            found = HeldMail.Reader.messages.get(resource.split('/')[1])
            if found is None:
                raise sources.SourceError('not_found', status=404)
            return found

    def setUp(self):
        from machine.app import history as app_history
        from machine.store import history
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=True)
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, {'accounts': [MAIL], 'database': str(self.store.path)}
        self.app.collector_resting = {MAIL['id']}
        today = mock.patch.object(trip_notes, '_today', return_value=AT[:10])
        today.start()
        self.addCleanup(today.stop)
        self.app.HISTORY_SOURCES = {'mail': (HeldMail.Reader, machine_sources_gmail.message_event)}
        for x in (mock.patch.object(app_history, 'free_disk', return_value=True), mock.patch.object(app_history, 'free_memory', return_value=True)):
            x.start()
            self.addCleanup(x.stop)
        held = [message('m1', OUT, BACK), message('m2', STAY, sent=dt.datetime(2026, 11, 2, 9, 0, tzinfo=dt.timezone.utc)), message('m3')]
        events = []
        for raw in held:  # kept as they were before bookings were read: no bookings in their metadata
            found = machine_sources_gmail.message_event(MAIL, raw)
            found['metadata'].pop('bookings', None)
            events.append(found)
        self.store.commit_page(MAIL['id'], None, events, record_sync=False, history=True)
        HeldMail.Reader.messages = {r['id']: r for r in held + [message('m9', OUT)]}  # m9: not held, never read
        HeldMail.Reader.pages = {None: {'messages': [{'id': 'm1'}, {'id': 'm9'}], 'nextPageToken': 'p2'},
                                 'p2': {'messages': [{'id': 'm2'}, {'id': 'm3'}, {'id': 'gone'}]}}
        HeldMail.Reader.reads = []
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_dig_done',?),('first_import:home',?)", (AT, AT))
            history.save(db, MAIL['id'], {'target': '2025-11-14T10:00:00+00:00'}, AT, done=True, depth_days=365)
            trip_notes.collect(db)  # the cursor is past them: they had nothing then

    def trips(self):
        with self.store.connect() as db:
            return [(x['name'], len(note_pages.page(db, x['id'])['lines'])) for x in note_pages.dated(db, '0001-01-01', '9999-12-31') if x['kind'] == 'trip']

    def test_a_page_read_while_it_was_disconnected_keeps_nothing_and_is_read_again(self):
        # The bookings walk wrote its rows straight to the database, past history_keep: a page read across a Disconnect
        # still kept bookings for the removed mailbox, and its walk moved on
        from machine.store import history
        get = HeldMail.Reader.get

        def disconnecting(reader, resource, params=None):
            if resource == 'messages/m1' and not self.app.__dict__.get('retired_accounts'):
                self.assertTrue(self.app.retire_account(MAIL['id']))
            return get(reader, resource, params)
        with self.store.connect() as db:
            pending = db.execute('SELECT count(*) FROM trip_pending').fetchone()[0]
        with mock.patch.object(HeldMail.Reader, 'get', disconnecting):
            self.assertTrue(self.app.history_step())
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM trip_bookings').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM trip_pending').fetchone()[0], pending)
            self.assertNotIn('bookings', history.get(db, MAIL['id'])['state'])  # its walk stays on that page
        self.app.config['accounts'].append(dict(MAIL))  # connected again
        HeldMail.Reader.reads = []
        self.assertTrue(self.app.history_step())
        self.assertEqual(HeldMail.Reader.reads, ['messages', 'messages/m1'])
        self.app.trip_notes_step()
        self.assertEqual(self.trips(), [('Lisbon', 2)])

    def test_held_mail_is_read_again_once_and_the_trips_follow(self):
        self.app.trip_notes_step()
        self.assertEqual(self.trips(), [])
        self.assertTrue(self.app.history_step())
        self.assertEqual(HeldMail.Reader.reads, ['messages', 'messages/m1'])  # m9 isn't held: not read
        self.assertEqual(len(self.app.trip_notes_step()), 1)
        self.assertEqual(self.trips(), [('Lisbon', 2)])
        self.assertTrue(self.app.history_step())  # the last page: m3 has no bookings, and what isn't held isn't read
        self.assertEqual(HeldMail.Reader.reads[2:], ['messages', 'messages/m2', 'messages/m3'])
        self.app.trip_notes_step()
        self.assertEqual(self.trips(), [('Lisbon', 6)])  # and the stay: its check-out, nothing booked to and from the airport
        HeldMail.Reader.reads = []
        self.assertFalse(self.app.history_step())  # done for this version: nothing read again
        self.assertEqual(HeldMail.Reader.reads, [])
        with mock.patch.object(trip_notes, 'WALK_VERSION', trip_notes.WALK_VERSION + 1):  # machine/meetings/bookings.py reads more: again,
            self.assertTrue(self.app.history_step())
        self.assertEqual(HeldMail.Reader.reads, ['messages'])  # but mail whose bookings are in isn't read twice

    def test_personal_mailboxes_are_read_again_before_work_ones(self):
        from machine.store import history
        work = {'id': 'job', 'service': 'gmail', 'email': 'owner@work.example', 'boundary': 'work:Example'}
        home = {**MAIL, 'boundary': 'personal'}
        with self.store.connect() as db:
            history.save(db, 'job', {'target': '2025-11-14T10:00:00+00:00'}, AT, done=True, depth_days=365)
        self.app.collector_resting = {'job', MAIL['id']}
        self.app.config['accounts'] = [work, home]  # both connected: a walk saves only for a connected account (account_fence)
        read = []

        def page(account, walk):
            read.append(account['id'])
            walk['done'] = True
            return 0
        with mock.patch.object(self.app, 'history_accounts', return_value=[work, home]), \
                mock.patch.object(self.app, 'history_bookings_page', side_effect=page):
            self.assertTrue(self.app.history_bookings(AT))
            self.assertTrue(self.app.history_bookings(AT))
            self.assertFalse(self.app.history_bookings(AT))
        self.assertEqual(read, ['home', 'job'])

    def test_it_waits_for_the_mailboxs_own_walk_and_rests_on_a_rate_limit(self):
        from machine.store import history
        with self.store.connect() as db:
            history.save(db, MAIL['id'], {'target': '2025-11-14T10:00:00+00:00'}, AT, depth_days=365)  # not done yet
        with mock.patch.object(self.app, 'history_mail', return_value=(0, None, False)):
            self.app.history_step()
        self.assertEqual(HeldMail.Reader.reads, [])
        with self.store.connect() as db:
            history.save(db, MAIL['id'], {'target': '2025-11-14T10:00:00+00:00'}, AT, done=True, depth_days=365)
        limited = sources.SourceError('HTTP_429', status=429)
        with mock.patch.object(HeldMail.Reader, 'get', side_effect=limited):
            self.assertFalse(self.app.history_step())
        self.assertEqual(self.app.history_wait(), 'rate_limit')


if __name__ == '__main__':
    unittest.main()
