"""An HD photo or video in WhatsApp is one message (machine/sources/whatsapp_hd.py): the second, sharper one folds into the
first by the link wacli gives, or, for photos from before it, by what the page found comparing the two pictures. Made-up
rows and bytes; wacli and the model are faked, nothing reaches WhatsApp."""
import json
import unittest
from pathlib import Path

import machine.sources.whatsapp as whatsapp
from machine import reactions
from machine.sources import whatsapp_hd as hd
from machine.sources import whatsapp_images as w
from pinned import pinned
import test_whatsapp_images as photos
from test_whatsapp_images import READ, WORK, answered, raw

NORMAL = b'\xff\xd8\xff\xe0' + b'normal' * 40
SHARP = b'\xff\xd8\xff\xe0' + b'sharp!' * 400
NOW = '2026-11-04T10:00:00+00:00'


def at(second):
    return f'2026-11-04T09:00:{second:02d}Z'


def sharper(mid='SHARP', parent='PHOTO-1', kind='HD_IMAGE_DUAL_UPLOAD', **more):
    return raw(mid, ParentMsgID=parent, AssociationType=kind, **{'Timestamp': at(1), **more})


def text(mid, said, second=5, **more):
    return raw(mid, MediaType='', MediaCaption='', DisplayText='', Text=said, Timestamp=at(second), **more)


class Source:
    """wacli's media download, faked: the bytes of each message, None for one that doesn't come."""
    def __init__(self, **files):
        self.files, self.calls = files, []

    def download(self, chat, mid, target):
        self.calls.append(mid)
        data = self.files.get(mid.replace('-', '_'))
        if data is None:
            raise whatsapp.SourceError('whatsapp_media_unavailable')
        Path(target).write_bytes(data)
        return {'path': str(target), 'bytes': len(data), 'mime_type': 'image/jpeg'}


class Case(unittest.TestCase):
    app, sync, photos, turn_on = (getattr(photos.PhotoTests, name) for name in ('app', 'sync', 'photos', 'turn_on'))

    def setUp(self):
        photos.PhotoTests.setUp(self)
        self.source = Source(PHOTO_1=NORMAL, SHARP=SHARP)

    def collect(self, *rows):
        """One read of the real collector, with wacli's answer as given: its lists come newest first."""
        class Wacli:
            def profile(self): return {}

            def read(self, args): return {'messages': list(rows)} if args[:2] == ['messages', 'list'] else {}
        with pinned(NOW):
            whatsapp.sync_whatsapp(self.store, self.config, WORK, Wacli())

    def rows(self, everything=False):
        with self.store.connect() as db:
            return {r['metadata_id']: dict(r) for r in ({**dict(r), 'metadata_id': json.loads(r['metadata'])['message_id'], 'meta': json.loads(r['metadata'])}
                                                        for r in db.execute('SELECT * FROM events ORDER BY id')) if everything or not r['deleted']}

    def data(self):
        with self.store.connect() as db:
            return w.data_of(db, self.config, self.photos()[0]['id'])[0]


class Linked(Case):
    def test_the_second_is_no_message_anywhere_and_the_first_keeps_its_place(self):
        self.sync(WORK, raw(), sharper())
        self.assertEqual(list(self.rows()), ['PHOTO-1'])
        first, second = self.rows(True)['PHOTO-1'], self.rows(True)['SHARP']
        self.assertEqual((second['deleted'], second['title'], second['body'], second['meta'][hd.COPY]), (1, '', '', 'PHOTO-1'))
        self.assertNotIn(hd.LINK, first)
        self.assertEqual([e['id'] for e in self.store.events([WORK['id']])], [first['id']])
        around = self.store.message_context(None, event=first['id'])
        self.assertEqual((around['before'], around['after']), ([], []))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM source_deletions').fetchone()[0], 0)  # nothing was deleted at WhatsApp

    def test_it_comes_a_moment_later_and_every_kind_of_better_file_folds(self):
        self.sync(WORK, raw())
        self.sync(WORK, sharper())
        self.assertEqual(list(self.rows()), ['PHOTO-1'])
        for n, kind in enumerate(sorted(hd.SHARPER)):
            self.sync(WORK, raw(f'V{n}', MediaType='video'), sharper(f'V{n}-SHARP', f'V{n}', kind, MediaType='video'))
        self.assertEqual(list(self.rows()), ['PHOTO-1', 'V0', 'V1', 'V2', 'V3'])

    def test_photos_of_an_album_stay(self):
        self.sync(WORK, *(sharper(f'A{n}', 'ALBUM', 'MEDIA_ALBUM') for n in range(3)), raw('ALBUM'))
        self.assertEqual(len(self.rows()), 4)
        self.sync(WORK, sharper('A1-SHARP', 'A1'))  # one of them in HD
        self.assertEqual(len(self.rows()), 4)

    def test_without_its_first_it_stays_a_message_until_that_comes(self):
        self.sync(WORK, sharper())
        self.assertEqual(list(self.rows()), ['SHARP'])
        self.sync(WORK, raw(), sharper())
        self.assertEqual(list(self.rows()), ['PHOTO-1'])

    def test_an_older_wacli_without_the_link_is_as_before_and_never_brings_one_back(self):
        self.sync(WORK, raw(), raw('SHARP', Timestamp=at(1)))
        self.assertEqual(list(self.rows()), ['PHOTO-1', 'SHARP'])
        self.sync(WORK, raw(), sharper())
        version = self.rows(True)['SHARP']['version']
        self.sync(WORK, raw(), raw('SHARP', Timestamp=at(1)))
        self.sync(WORK, raw(), sharper())
        self.assertEqual(list(self.rows()), ['PHOTO-1'])
        self.assertEqual((self.rows(True)['SHARP']['version'], self.rows()['PHOTO-1']['version']), (version, 1))  # a reread changes nothing

    def test_reactions_and_replies_to_the_second_are_the_firsts(self):
        react = {'DisplayText': 'Reacted 👍 to image', 'Text': '', 'MediaType': '', 'MediaCaption': '', 'ReactionToID': 'SHARP', 'ReactionEmoji': '👍'}
        self.sync(WORK, raw(), raw('SHARP', Timestamp=at(1)), raw('R1', Timestamp=at(3), **react), text('T1', 'Nice one', quoted_msg_id='SHARP'))
        self.assertEqual(self.rows()['R1']['meta'][reactions.KEY]['to'], 'SHARP')
        self.sync(WORK, raw(), sharper(), raw('R1', Timestamp=at(3), **react), raw('R2', Timestamp=at(7), **react), text('T2', 'Where is it?', 8, quoted_msg_id='SHARP'))
        rows = self.rows()
        self.assertEqual([rows[r]['meta'][reactions.KEY]['to'] for r in ('R1', 'R2')], ['PHOTO-1', 'PHOTO-1'])
        shown = {v['event_id']: v for v in self.store.event_views([r['id'] for r in rows.values()])}
        self.assertEqual({shown[rows[t]['id']]['quote']['event_id'] for t in ('T1', 'T2')}, {rows['PHOTO-1']['id']})

    def test_a_page_newest_first_folds_as_well(self):
        # as wacli lists them: the sharp one's row, and so its id, comes before the normal one's; here also in one second
        for n, second in enumerate((1, 0)):
            first, later = raw(f'N{n}'), sharper(f'N{n}-SHARP', f'N{n}', Timestamp=at(second))
            with self.subTest(second=second):
                self.collect(text(f'T{n}', 'Nice', 9, quoted_msg_id=f'N{n}-SHARP'), later, first)
                rows = self.rows(True)
                self.assertLess(rows[f'N{n}-SHARP']['id'], rows[f'N{n}']['id'])
                self.assertEqual((rows[f'N{n}']['deleted'], rows[f'N{n}-SHARP']['deleted'], rows[f'N{n}-SHARP']['meta'][hd.COPY]), (0, 1, f'N{n}'))
                self.assertEqual(self.store.event_views([rows[f'T{n}']['id']])[0]['quote']['event_id'], rows[f'N{n}']['id'])

    def test_a_to_do_on_the_second_moves_to_the_first(self):
        self.sync(WORK, raw(), raw('SHARP', Timestamp=at(1)))
        rows = self.rows()
        card = self.store.suggest('wa-hd', 'Pay the bill', 'Rowan sent it.', [rows['SHARP']['id']])['id']
        both = self.store.suggest('wa-hd-2', 'File the receipt', 'Rowan sent it.', [rows['PHOTO-1']['id'], rows['SHARP']['id']])['id']
        self.sync(WORK, raw(), sharper())
        with self.store.connect() as db:
            of = {r['id']: json.loads(r['event_ids']) for r in db.execute('SELECT id,event_ids FROM suggestions')}
        self.assertEqual((of[card], of[both]), ([rows['PHOTO-1']['id']], [rows['PHOTO-1']['id']]))
        self.assertEqual(self.app().whatsapp_opened('', [rows['SHARP']['id']]), {rows['SHARP']['id']: rows['PHOTO-1']['id']})

    def test_from_the_first_read_with_the_link_only_the_link_counts(self):
        class Wacli:
            page = [raw()]

            def profile(self): return {}

            def read(self, args): return {'messages': self.page} if args[:2] == ['messages', 'list'] else {}
        source = Wacli()
        with pinned(NOW) as pin:
            whatsapp.sync_whatsapp(self.store, self.config, WORK, source)
            self.assertNotIn(hd.SINCE, self.store.checkpoint(WORK['id']))
            source.page = [raw(AssociationType='')]
            pin.move(hours=1)
            whatsapp.sync_whatsapp(self.store, self.config, WORK, source)
            since = self.store.checkpoint(WORK['id'])[hd.SINCE]
            pin.move(hours=1)
            whatsapp.sync_whatsapp(self.store, self.config, WORK, source)
        self.assertEqual((since[:13], self.store.checkpoint(WORK['id'])[hd.SINCE]), ('2026-11-04T11', since))


class TheSharpFile(Case):
    def test_it_is_the_photo_and_is_read_once(self):
        self.turn_on(WORK)
        self.sync(WORK, raw(), sharper())
        self.assertEqual(self.app().whatsapp_photo_step(answered(READ)), 1)
        self.assertEqual((self.source.calls, self.data(), len(self.photos())), (['SHARP'], SHARP, 1))

    def test_the_normal_one_shows_when_the_sharp_one_does_not_come(self):
        self.turn_on(WORK)
        self.source.files.pop('SHARP')
        with pinned(NOW) as pin:
            self.sync(WORK, raw(), sharper())
            self.app().whatsapp_photo_step(answered(READ))
            self.assertEqual((self.source.calls, self.data()), (['SHARP', 'PHOTO-1'], NORMAL))
            for _ in range(6):
                pin.move(seconds=hd.RETRY + 1)
                self.app().whatsapp_photo_step(answered(READ))
        self.assertEqual(self.source.calls.count('SHARP'), hd.TRIES)

    def test_one_that_comes_after_the_photo_was_read_only_changes_the_file(self):
        self.turn_on(WORK)
        self.sync(WORK, raw())
        self.app().whatsapp_photo_step(answered(READ))
        before = self.rows()['PHOTO-1']
        self.assertEqual(self.store.event_views([before['id']])[0]['photo'].get('sharp'), None)
        self.sync(WORK, sharper())

        def never(command, **kw):
            raise AssertionError('read twice')
        self.app().whatsapp_photo_step(never)
        self.assertEqual((self.data(), self.photos()[0]['status']), (SHARP, 'read'))
        self.assertTrue(self.store.event_views([before['id']])[0]['photo']['sharp'])  # another address, so no kept picture shows
        self.sync(WORK, raw(), sharper())
        self.assertEqual(self.rows()['PHOTO-1']['version'], before['version'])


class ByThePictures(Case):
    """From before the link: the page compares, the Machine checks the rules and keeps the answer."""
    def old(self, first=None, second=None, *more):
        self.turn_on(WORK)
        self.sync(WORK, raw(**(first or {})), raw('SHARP', **{'Timestamp': at(1), **(second or {})}), *more)
        for _ in range(2):
            self.app().whatsapp_photo_step(answered(READ))
        self.source.calls.clear()
        return [self.rows()[m]['id'] for m in ('PHOTO-1', 'SHARP')]

    def told(self, first, second, same=True):
        return self.app().action('whatsapp_same_photo', {'first': first, 'second': second, 'same': same}, owner_dashboard=True)['same']

    def test_nothing_folds_by_time_and_size_alone(self):
        ids = self.old()
        self.app().whatsapp_opened('', ids)
        self.assertEqual(list(self.rows()), ['PHOTO-1', 'SHARP'])
        photos = [v['photo']['compare'] for v in self.store.event_views(ids)]
        self.assertEqual(photos, [{'size': len(NORMAL)}, {'size': len(SHARP)}])

    def test_the_same_picture_folds_at_the_next_opening_from_the_files_here(self):
        a, b = self.old()
        self.assertTrue(self.told(a, b))
        self.sync(WORK, raw(), raw('SHARP', Timestamp=at(1)))
        self.assertEqual(list(self.rows()), ['PHOTO-1', 'SHARP'])  # still open: nothing moves
        self.assertEqual(self.app().whatsapp_opened('', [b]), {b: a})
        self.assertEqual((list(self.rows()), self.data(), self.source.calls), (['PHOTO-1'], SHARP, []))
        self.sync(WORK, raw(), raw('SHARP', Timestamp=at(1)))
        self.assertEqual(list(self.rows()), ['PHOTO-1'])

    def collected(self, *rows):
        """Read by the collector and their photos kept."""
        self.turn_on(WORK)
        self.collect(*rows)
        for _ in rows:
            self.app().whatsapp_photo_step(answered(READ))
        return {m: r['id'] for m, r in self.rows().items()}

    def test_in_one_second_the_smaller_file_is_the_first_whatever_the_order(self):
        for asked in (('PHOTO-1', 'SHARP'), ('SHARP', 'PHOTO-1')):
            with self.subTest(asked=asked):
                Case.setUp(self)
                ids = self.collected(raw('SHARP'), raw())  # newest first, one second
                self.assertLess(ids['SHARP'], ids['PHOTO-1'])
                self.assertTrue(self.told(*(ids[m] for m in asked)))
                self.assertEqual(self.app().whatsapp_opened('', [ids['SHARP']]), {ids['SHARP']: ids['PHOTO-1']})
                self.assertEqual((list(self.rows()), self.data()), (['PHOTO-1'], SHARP))

    def test_an_album_in_one_second_stays_as_it_is(self):
        # small and large files mixed: which two would belong together isn't certain, so not even a yes folds them
        self.source.files.update(A1=NORMAL, A2=SHARP, A3=NORMAL + b'x', A4=SHARP + b'x')
        ids = self.collected(*(raw(f'A{n}') for n in (3, 2, 4, 1)))
        self.assertEqual({self.told(a, b) for a in ids.values() for b in ids.values() if a != b}, {None})
        self.app().whatsapp_opened('', list(ids.values()))
        self.assertEqual(len(self.rows()), 4)

    def test_something_else_said_in_the_same_second_keeps_them_two(self):
        for second in (0, 1):  # beside the first, beside the second
            with self.subTest(second=second):
                Case.setUp(self)
                ids = self.collected(raw('SHARP', Timestamp=at(1)), text('T', 'and', second), raw())
                self.assertIsNone(self.told(ids['PHOTO-1'], ids['SHARP']))

    def test_two_shots_stay_two_and_are_compared_once(self):
        a, b = self.old()
        self.assertFalse(self.told(a, b, False))
        self.assertFalse(self.told(a, b, True))  # the first answer stands
        self.app().whatsapp_opened('', [a, b])
        self.assertEqual(list(self.rows()), ['PHOTO-1', 'SHARP'])
        self.assertTrue(self.store.event_views([a, b])[1]['photo']['compare']['told'])

    def test_a_yes_the_rules_do_not_allow_is_not_kept(self):
        cases = {'too far apart': ({}, {'Timestamp': at(4)}), 'another sender': ({}, {'SenderJID': '32470000009@s.whatsapp.net'}),
                 'mine and theirs': ({}, {'FromMe': True})}
        for name, (first, second) in cases.items():
            with self.subTest(name):
                Case.setUp(self)
                self.assertIsNone(self.told(*self.old(first, second)))
        with self.subTest('barely bigger'):
            Case.setUp(self)
            self.source.files['SHARP'] = NORMAL + b'x' * 20
            self.assertIsNone(self.told(*self.old()))
        with self.subTest('something said in between'):
            Case.setUp(self)
            self.turn_on(WORK)
            self.sync(WORK, raw())
            self.sync(WORK, text('T', 'and', 1))
            self.assertIsNone(self.told(*self.old({}, {'Timestamp': at(2)})))
        with self.subTest('the second says something else'):
            Case.setUp(self)
            self.assertFalse(self.told(*self.old({}, {'MediaCaption': 'And the back of it'})))
        with self.subTest('not the dashboard'):
            with self.assertRaises(ValueError):
                self.app().action('whatsapp_same_photo', {'first': 1, 'second': 2, 'same': True}, owner_dashboard=False)

    def test_from_the_link_on_nothing_is_compared(self):
        a, b = self.old()
        with self.store.connect() as db:
            db.execute('INSERT OR REPLACE INTO checkpoints(account_id,state,last_success) VALUES(?,?,?)', (WORK['id'], json.dumps({hd.SINCE: '2026-11-04T08:00:00+00:00'}), NOW))
        self.assertIsNone(self.told(a, b))
        self.assertNotIn('compare', self.store.event_views([a, b])[1]['photo'])


class Plans(Case):
    def test_reads_go_by_an_index(self):
        with self.store.connect() as db:
            for sql, args in (("SELECT message_id FROM whatsapp_pairs WHERE account_id=? AND parent_id=? AND same=1 AND chat_id=? AND done=1 AND tries<?", ('a', 'b', 'c', 3)),
                              ('SELECT chat_id FROM whatsapp_pairs WHERE account_id=? AND same=1 AND done=1 AND message_id IN (SELECT value FROM json_each(?))', ('a', '["b"]')),
                              ('SELECT 1 FROM whatsapp_pairs WHERE same=1 AND done=0 LIMIT 1', ())):
                plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, args))
                self.assertRegex(plan, r'whatsapp_pairs USING')


if __name__ == '__main__':
    unittest.main()
