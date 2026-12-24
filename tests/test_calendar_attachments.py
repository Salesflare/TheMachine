"""The files on a calendar invite, kept as links only (machine/sources/calendar.py event_attachments): a title, an
http(s) link and a type, at most ten, on the event's metadata; never the file. They show in the event's details and
go with the event: a canceled meeting, and Delete permanently of the person it was with. Made-up data, no live calls."""
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.sources import calendar
from machine.sources import ms_graph
import test_graph as tg

ACCOUNT = {'id': 'work', 'email': 'sam@acme.com', 'service': 'calendar', 'boundary': 'work:Acme'}


def raw_event(source_id='e1', attachments=None, status='confirmed', guests=('lee@globex.com',)):
    return {'id': source_id, 'summary': 'Pilot review', 'status': status, 'description': 'Agenda',
            'start': {'dateTime': '2026-10-14T10:00:00+02:00'}, 'end': {'dateTime': '2026-10-14T11:00:00+02:00'},
            'htmlLink': 'https://calendar.google.com/calendar/event?eid=' + source_id,
            'attendees': [{'email': 'sam@acme.com', 'self': True, 'responseStatus': 'accepted'},
                          *({'email': g, 'responseStatus': 'accepted'} for g in guests)],
            **({'attachments': attachments} if attachments is not None else {})}


def drive(n, **extra):
    return {'fileUrl': f'https://drive.google.com/open?id=f{n}', 'title': f'Doc {n}', 'mimeType': 'application/pdf',
            'iconLink': 'https://drive-thirdparty.googleusercontent.com/16/type/application/pdf', 'fileId': f'f{n}', **extra}


class Connector(unittest.TestCase):
    def test_links_titles_and_types_only_from_googles_attachments(self):
        event = calendar.calendar_event(ACCOUNT, raw_event(attachments=[drive(1), drive(2, title='  Pricing\n sheet  ')]), 'Europe/Brussels')
        self.assertEqual(event['metadata']['attachments'], [
            {'title': 'Doc 1', 'url': 'https://drive.google.com/open?id=f1', 'type': 'application/pdf'},
            {'title': 'Pricing sheet', 'url': 'https://drive.google.com/open?id=f2', 'type': 'application/pdf'}])
        self.assertNotIn('Doc 1', event['body'])  # in the metadata, not mixed into the description

    def test_only_http_links_bounded_and_once(self):
        bad = [{'fileUrl': u, 'title': 'Bad'} for u in ('javascript:alert(1)', 'JavaScript:alert(1)', 'data:text/html,<b>x</b>', 'ftp://files.example/a',
                                                         'https://', 'https://drive.example/a b', 'https://drive.example/\nx', '//drive.example/x', '')]
        many = [drive(n) for n in range(15)]
        kept = calendar.event_attachments({'attachments': [*bad, drive(0), {'fileUrl': 'http://files.example/a.pdf', 'title': 'x' * 500},
                                                           {'fileUrl': 'https://files.example/untitled'}, 'not a dict', None, *many]})
        self.assertEqual(len(kept), calendar.ATTACHMENTS)
        self.assertTrue(all(a['url'].startswith(('https://', 'http://')) and a['title'] != 'Bad' for a in kept))
        self.assertEqual(len(kept[1]['title']), 120)  # titles cut short
        self.assertEqual(kept[2]['title'], 'files.example')  # no title: where it is
        self.assertEqual([a['url'] for a in kept].count('https://drive.google.com/open?id=f0'), 1)  # the same link once
        self.assertEqual(calendar.event_attachments({'attachments': 'nope'}), [])
        self.assertNotIn('attachments', calendar.calendar_event(ACCOUNT, raw_event(attachments=[]), 'UTC')['metadata'])

    def test_outlook_events_bring_no_attachments(self):
        """Outlook's files on an event need a call per event (/events/{id}/attachments), so none are read."""
        item = ms_graph.calendar_item({'id': 'o1', 'subject': 'Pilot', 'hasAttachments': True, 'isAllDay': False,
                                       'start': {'dateTime': '2026-10-14T08:00:00', 'timeZone': 'UTC'},
                                       'end': {'dateTime': '2026-10-14T09:00:00', 'timeZone': 'UTC'},
                                       'attachments': [{'name': 'Plan', 'sourceUrl': 'https://contoso.example/plan'}]}, 'sam@acme.com')
        self.assertNotIn('attachments', calendar.calendar_event(ACCOUNT, item, 'UTC')['metadata'])

    def test_the_details_check_each_link_again(self):
        """A row written another way (an older version, a restore) still shows only http(s) links, escaped by the page."""
        self.assertEqual(calendar.event_files({'attachments': [{'title': 'Ok', 'url': 'https://docs.example/a'}, {'title': 'Bad', 'url': 'javascript:alert(1)'},
                                                               {'title': 'Bad', 'url': 'data:text/html,x'}, 'junk']}),
                         [{'title': 'Ok', 'url': 'https://docs.example/a'}])
        self.assertEqual(calendar.event_files({'attachments': {'url': 'https://docs.example/a'}}), [])
        self.assertEqual(calendar.event_files({}), [])


class Deletion(unittest.TestCase):
    add, build = tg.Graph.add, tg.Graph.build

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.config = tg.CONFIG

    def everything(self):
        """Every table's rows as text: what the database still holds anywhere."""
        with sqlite3.connect(self.store.path) as db:
            tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
            return ' '.join(json.dumps([list(map(str, r)) for r in db.execute(f'SELECT * FROM "{t}"')]) for t in tables)

    def test_a_canceled_meeting_shows_no_files(self):
        self.add(calendar.calendar_event(ACCOUNT, raw_event(attachments=[drive(1)]), 'UTC'))
        week = ('2026-10-12T00:00:00+00:00', '2026-10-19T00:00:00+00:00')
        self.assertEqual(self.store.calendar(['work'], *week)[0]['files'][0]['url'], 'https://drive.google.com/open?id=f1')
        gone = self.store.tombstone('work', 'e1')  # as sync_calendar takes a cancellation
        gone['metadata']['status'] = 'cancelled'
        self.add(gone)
        self.assertEqual(self.store.calendar(['work'], *week), [])

    def stored(self, store):
        """Every reading of e1 as stored (the row and its earlier versions), opened: what the database keeps of it."""
        with store.connect() as db:
            rows = [r[0] for r in db.execute("SELECT metadata FROM events WHERE source_id='e1' UNION ALL "
                                             "SELECT v.metadata FROM event_versions v JOIN events e ON e.id=v.event_id WHERE e.source_id='e1'")]
        return [store.sealer.open_json(m) if store.protected else m for m in rows]

    def test_a_canceled_or_deleted_meeting_keeps_no_links_in_its_row_or_earlier_readings(self):
        for how in ('cancelled', 'deleted'):
            with self.subTest(how), tempfile.TemporaryDirectory() as temp:
                store = machine_main.Store(Path(temp) / 'e.sqlite', protect=True)
                first = calendar.calendar_event(ACCOUNT, raw_event(attachments=[drive(1)]), 'UTC')
                store.commit_page('work', {}, [first])
                moved = calendar.calendar_event(ACCOUNT, {**raw_event(attachments=[drive(1), drive(2)]), 'summary': 'Pilot review, moved'}, 'UTC')
                store.commit_page('work', {}, [moved])  # an earlier reading now kept (event_versions)
                self.assertEqual(sum('drive.google.com' in m for m in self.stored(store)), 2)
                gone = store.tombstone('work', 'e1')  # as sync_calendar takes a cancellation, or a meeting gone from a full read
                if how == 'cancelled':
                    gone['metadata']['status'] = 'cancelled'
                store.commit_page('work', {}, [gone])
                kept = self.stored(store)
                self.assertEqual(len(kept), 3)
                for m in kept:
                    self.assertNotIn('drive.google.com', m)
                    self.assertNotIn('Doc 1', m)
                    self.assertNotIn('attachments', json.loads(m or '{}'))
                if how == 'cancelled':  # a canceled meeting keeps its frame: its guests stay
                    self.assertIn('lee@globex.com', kept[0])

    def test_delete_permanently_takes_the_meeting_and_its_links(self):
        meeting = calendar.calendar_event(ACCOUNT, raw_event(attachments=[drive(7, title='Globex plan')]), 'UTC')
        meeting['occurred_at'] = tg.at(2)
        self.add(tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com', title='Quote'),
                 tg.mail(2, 'Sam <sam@acme.com>', 'Lee Parker <lee@globex.com>', ('SENT',), title='Re: quote'), meeting)
        self.build()
        self.assertIn('drive.google.com/open?id=f7', self.everything())
        self.app.delete_person('email:lee@globex.com', workspace=Path(self.temp.name) / 'workspace')
        text = self.everything()
        self.assertNotIn('drive.google.com/open?id=f7', text)
        self.assertNotIn('Globex plan', text)


if __name__ == '__main__':
    unittest.main()
