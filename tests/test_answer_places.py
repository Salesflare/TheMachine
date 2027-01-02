"""Places under an answer in Chat and their map (machine/app/answer_places.py, machine/people/map_store.py, map_file.py, address_file.py), with a made-up
town in files as scripts/map_addresses.py and scripts/map_build.py make them, and storage that is a server here."""
import contextlib
import datetime
import gzip
import http.server
import importlib.util
import io
import json
import logging
import os
import re
import tempfile
import threading
import tracemalloc
import unittest
from pathlib import Path
from unittest import mock

from machine import locale_prefs
from machine.app import answer_parts as ap, answer_places as places
from machine.people import address_file, map_file, map_store
import test_answer_parts

ROOT = Path(__file__).resolve().parents[1]
SECRET = 'sig=k3y'


def script(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts' / f'{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


map_addresses, map_build = script('map_addresses'), script('map_build')


def dumped(kind, lat, lon, number='', street='', city='Lisboa', code='', country='pt', names=None, **more):
    """A place as Photon's dump has it."""
    return {'type': 'Place', 'content': [{'object_type': 'N', 'osm_key': 'place' if kind == 'city' else 'building', 'address_type': kind, 'importance': .5, 'housenumber': number, 'postcode': code,
                                          'name': names or {}, 'address': {k: v for k, v in (('street', street), ('city', city if kind != 'city' else '')) if v}, 'country_code': country, 'centroid': [lon, lat], **more}]}


TOWN = [{'type': 'NominatimDumpFile', 'content': {}},
        dumped('city', 38.7078, -9.1366, names={'name': 'Lisboa', 'name:en': 'Lisbon', 'name:de': 'Lissabon'}),
        dumped('city', 40.0, -8.0, city='', names={'name': 'Lisboa'}, importance=.01, address={'county': 'Outra'}),
        dumped('street', 38.7100, -9.1375, names={'name': 'Rua Augusta'}, code='1100-053'),
        *[dumped('house', 38.7090 + n / 1e5, -9.1375, str(n), 'Rua Augusta', code='1100-053') for n in range(80, 120, 2)],
        dumped('house', 38.7104, -9.1420, '4', 'Largo do Chiado', code='1200-108'),
        dumped('house', 38.7078, -9.1369, '43;45A', 'Rua da Prata', code='1100-414')]


def write_addresses(path, rows=TOWN):
    with mock.patch('sys.argv', ['x', str(path)]), mock.patch('sys.stdin', mock.Mock(buffer=io.BytesIO(b''.join(json.dumps(r, ensure_ascii=False).encode() + b',\n' for r in rows)))), contextlib.redirect_stdout(io.StringIO()):
        map_addresses.main()


def write_tiles(path, size=2000):
    """Every tile of a 4 by 4 block at zoom 14 but one, and the one above them all."""
    tiles = {map_file.tile_id(0, 0, 0): gzip.compress(b'world', mtime=0)}
    tiles.update({map_file.tile_id(14, 7776 + x, 6268 + y): gzip.compress(f'{x},{y}'.encode() + os.urandom(size), mtime=0) for x in range(4) for y in range(4) if (x, y) != (3, 3)})
    map_build.write(str(path), sorted(tiles.items()), {}, 0, 14, (-10, 38, -9, 39))


class Files(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.made = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.made.cleanup)
        cls.at = Path(cls.made.name)
        write_addresses(cls.at / 'a.addresses')
        write_tiles(cls.at / 'w.pmtiles')

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name) / 'map'
        self.local = map_store.Map({'tiles': self.at / 'w.pmtiles', 'addresses': self.at / 'a.addresses'}, self.folder)

    def serve(self, status=206, cut=0):
        """The files as our storage gives them, over a link with a key in it. Returns the links and the ranges asked for."""
        asked, at = [], self.at

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                first, last = map(int, re.fullmatch(r'bytes=(\d+)-(\d+)', self.headers['Range']).groups())
                asked.append((self.path, first, last, dict(self.headers)))
                data = (at / self.path.partition('?')[0][1:]).read_bytes()[first:last + 1]
                self.send_response(status)
                self.send_header('Content-Length', str(len(data)))
                self.end_headers()
                self.wfile.write(data[:len(data) - cut])

            def log_message(self, *a):
                pass
        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        real = map_store.urllib.request.urlopen

        def plain(request, **more):
            request.full_url = request.full_url.replace('https://maps.example', f'http://127.0.0.1:{server.server_port}')
            return real(request, **more)
        patch = mock.patch.object(map_store.urllib.request, 'urlopen', plain)
        patch.start()
        self.addCleanup(patch.stop)
        return {'tiles': f'https://maps.example/w.pmtiles?{SECRET}', 'addresses': f'https://maps.example/a.addresses?{SECRET}'}, asked

    def test_an_address_and_what_is_near_it(self):
        find = lambda text, near=(): self.local.place(text, near)  # noqa: E731
        house = {'at': [38.71, -9.1375]}
        self.assertEqual(find('Rua Augusta 100, 1100-053 Lisboa, Portugal'), house)
        self.assertEqual(find('Casa Amarela\nRua Augusta 100\n1100-053 Lisboa'), house)
        self.assertEqual(find('R. Augusta 100, Lissabon', ('PT',)), house)  # shortened, in another language, without a country
        self.assertEqual(find('RUA AUGUSTA 100, LISBON, PORTUGAL'), house)
        self.assertEqual(find('Rua da Prata 45A, 1100-414 Lisboa'), {'at': [38.7078, -9.1369]})
        self.assertEqual(find('Rua Augusta 101, 1100-053 Lisboa')['near'], 'door')
        self.assertEqual(find('Rua Augusta 900, 1100-053 Lisboa')['near'], 'street')
        self.assertEqual(find('Rua Nova 3, 1100-053 Lisboa')['near'], 'town')
        self.assertEqual(find('Lisboa, Portugal'), {'at': [38.7078, -9.1366], 'near': 'town'})  # the larger of the two
        for nowhere in ('Rua Augusta 100, 9999-999 Atlantis, Portugal', 'Rua Augusta 100, Lisboa', '', 'later', '\0', '1' * 5000, 'Rua Augusta 100, Berlin, Germany'):
            self.assertIsNone(find(nowhere), nowhere[:30])

    def test_a_street_whose_town_has_another_name_on_the_map(self):
        """The map's towns are often parts of the one people write ("Dublin 4"), and streets have sides and a postal code of their own."""
        irish = lambda *a, city, **more: dumped(*a, city=city, country='ie', **more)
        write_addresses(self.folder.parent / 'ie.addresses', [
            irish('city', 53.3494, -6.2606, city='Dublin', names={'name': 'Dublin'}),
            irish('city', 52.0, -8.0, city='Hill', names={'name': 'Hill upon Lee'}),
            irish('street', 53.3394, -6.2493, city='Dublin 2', names={'name': 'Merrion Square South'}),
            irish('house', 53.3390, -6.2490, '45', 'Merrion Square South', city='Dublin 2', code='D02 AX07'),
            irish('house', 53.3200, -6.2200, '45', 'Merrion Road', city='Dublin 4', code='D04 AX07'),
            irish('house', 53.3200, -6.2200, '7', 'Hill Road', city='Dublin 4', code='D04 AX07'),
            *[irish('house', 53.3494 + n, -6.2606, '8', 'Church Road', city='Dublin', code=f'D0{i} AX09') for i, n in enumerate((-.03, .03), 5)],
            irish('city', 51.0, -9.0, city='Dublin', names={'name': 'Dublin'}, importance=.01, address={'county': 'Cork'}),
            irish('street', 51.0, -9.0, city='Dublin', names={'name': 'Sea Road'}, address={'city': 'Dublin', 'county': 'Cork'}),
            irish('house', 53.3600, -6.3000, '3', 'Long Lane - Lana Fhada', city='Dublin 7', code='D07 AX07'),
            irish('house', 53.3500, -6.2601, '1', 'Quay Street', city='Dublin 1', code='D01 AX07')])
        book = map_store.Map({'addresses': self.folder.parent / 'ie.addresses'}, self.folder)
        for text, at, near in (('45 Merrion Square, Dublin 2, Co. Dublin, Republic of Ireland', [53.3390, -6.2490], None), ('45 Merrion Rd, Dublin, Ireland', [53.3200, -6.2200], None),
                               ('9 Hill Square, Dublin, Ireland', [53.3494, -6.2606], 'town'), ('7 Hill Road, D04 XY12, Ireland', [53.3200, -6.2200], None),
                               ('7, Hill Road D04 AX07 Dublin, Ireland', [53.3200, -6.2200], None), ('Hill, Ireland', [52.0, -8.0], 'town'), ('8 Church Road, Dublin, Ireland', [53.3494, -6.2606], 'town'), ('8 Church Road, Dublin, D05 AX09, Ireland', [53.3194, -6.2606], None), ('Sea Road, Dublin, Ireland', [53.3494, -6.2606], 'town'),
                               ('3 Lana Fhada, Dublin, Ireland', [53.3600, -6.3000], None), ('7 Hill Road Dublin, Ireland', [53.3200, -6.2200], None),
                               ('3 Long Lane, D01 AX07 Dublin, Ireland', [53.3500, -6.2601], 'town'), ('5 Dublin Street, Hill, Ireland', [52.0, -8.0], 'town'), ('Dublin, 7 Hill Road, Dublin, Ireland', [53.3200, -6.2200], None)):
            with self.subTest(text):
                found = book.place(text)
                self.assertEqual((found['at'], found.get('near')), (at, near))

    def test_a_piece_of_the_map(self):
        self.assertEqual(gzip.decompress(self.local.tile(0, 0, 0)), b'world')
        self.assertTrue(gzip.decompress(self.local.tile(14, 7777, 6270)).startswith(b'1,2'))
        for empty in ((14, 7779, 6271), (14, 1, 1), (15, 0, 0)):
            self.assertIsNone(self.local.tile(*empty))
        with self.assertRaises(map_store.Away):
            self.local.tile(3, 99, 0)
        self.assertFalse(self.folder.exists())  # a file on this Machine isn't copied

    def test_one_range_for_a_block_and_then_from_disk(self):
        links, asked = self.serve()
        book = map_store.Map(links, self.folder)
        threads = [threading.Thread(target=book.tile, args=(14, 7776 + x, 6268 + y)) for x in range(4) for y in range(4)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        before = len(asked)
        self.assertLessEqual(before, 4)  # the head, its directories and one block
        self.assertEqual(gzip.decompress(map_store.Map(links, self.folder).tile(14, 7776, 6268))[:3], b'0,0')
        self.assertEqual(len(asked), before)
        self.assertTrue(all(h['User-Agent'] == map_store.AGENT and 'Referer' not in h for *_, h in asked))
        self.assertFalse([p for p in self.folder.iterdir() if SECRET in p.name or 'sig' in p.name])
        self.assertEqual(self.folder.stat().st_mode & 0o777, 0o700)

    def test_another_link_to_the_same_file_keeps_what_is_there(self):
        links, asked = self.serve()
        map_store.Map(links, self.folder).tile(14, 7776, 6268)
        before = len(asked)
        map_store.Map({k: v.replace(SECRET, 'sig=next') for k, v in links.items()}, self.folder).tile(14, 7776, 6268)
        self.assertEqual(len(asked), before)

    def test_the_disk_has_a_hard_limit_and_the_oldest_goes_first(self):
        links, _ = self.serve()
        limit = 40_000
        kept = map_store.Kept(links['tiles'], self.folder, limit)
        for n in range(12):
            kept.read(n * 100, 9_000)
            self.assertLessEqual(sum(p.stat().st_size for p in self.folder.glob('*-*-*')), limit)
            os.utime(next(self.folder.glob(f'*-{n * 100:x}-2328')), ns=(n * 10**9, n * 10**9))
        self.assertEqual(sorted(int(p.name.split('-')[-2], 16) for p in self.folder.glob('w*')), [800, 900, 1000, 1100])
        self.assertEqual(map_store.KEPT, 200_000_000)

    def test_a_day_has_a_hard_limit_too(self):
        links, asked = self.serve()
        kept = map_store.Kept(links['tiles'], self.folder)
        with mock.patch.multiple(map_store, A_DAY=20_000, ROOM=5_000):
            kept.read(0, 9_000)
            self.assertTrue(map_store.Map(links, self.folder).name)
            kept.read(100, 9_000)
            self.assertEqual(map_store.Map(links, self.folder).name, '')  # no new map starts
            with self.assertRaisesRegex(map_store.Away, map_store.ENOUGH):
                kept.read(200, 9_000)
            count = len(asked)
            self.assertEqual(len(kept.read(0, 9_000)), 9_000)  # what is on disk is there still
            self.assertEqual(len(asked), count)
            with mock.patch.object(map_store.time, 'strftime', return_value='2030-01-02'):
                self.assertEqual(len(kept.read(200, 9_000)), 9_000)
        self.assertTrue(map_store.Map({'tiles': self.at / 'w.pmtiles'}, self.folder).name)  # its own file costs nothing

    def test_an_address_and_a_link_are_in_no_log_and_no_error(self):
        said = io.StringIO()
        handler = logging.StreamHandler(said)
        logging.getLogger().addHandler(handler)
        self.addCleanup(logging.getLogger().removeHandler, handler)
        level = logging.getLogger().level
        logging.getLogger().setLevel(logging.DEBUG)
        self.addCleanup(logging.getLogger().setLevel, level)
        address, errors = 'Rua Augusta 100, 1100-053 Lisboa, Portugal', []
        app = mock.Mock(config={'answer_map': True, 'database': str(self.folder / 'x.db')})
        ways = [{'status': 403}, {'status': 200}, {'cut': 5}]
        for way in [*ways, None]:
            links = self.serve(**way)[0] if way else {'tiles': f'https://127.0.0.1:1/w?{SECRET}', 'addresses': f'https://127.0.0.1:1/a?{SECRET}'}
            app.config['answer_map_files'], app.__dict__['_answer_map'] = links, None
            self.assertEqual(places.look(app, [address]), [None])
            for ask in (lambda b: b.place(address), lambda b: b.tile(14, 7776, 6268)):
                with self.assertRaises(map_store.Away) as raised:
                    ask(map_store.Map(links, self.folder))
                errors.append(f'{raised.exception!r} {raised.exception.__cause__!r}')
        with mock.patch.object(map_store.Map, 'place', side_effect=ValueError(address)):
            self.assertEqual(places.look(app, [address]), [None])
        text = said.getvalue() + ' '.join(errors)
        self.assertIn('answer map: no place error=Away', text)
        for private in ('Augusta', 'Lisboa', '1100', 'sig=', 'k3y', 'maps.example', '/w?', '127.0.0.1'):
            self.assertNotIn(private, text)

    def test_what_is_not_our_file(self):
        (self.folder.parent / 'x').write_bytes(b'<html>' * 99)
        for what in ('tiles', 'addresses'):
            with self.assertRaises(map_store.Away):
                map_store.Map({what: self.folder.parent / 'x'}, self.folder).open(what)

    def test_memory_while_a_map_loads(self):
        big = self.folder.parent / 'big.pmtiles'
        write_tiles(big, 300_000)  # 4.5 MB in the block: three times the heaviest measured (the middle of Paris)
        with mock.patch.object(type(self), 'at', self.folder.parent):
            links, _ = self.serve()
            book = map_store.Map({'tiles': links['tiles'].replace('w.pmtiles', 'big.pmtiles')}, self.folder)
            tracemalloc.start()
            self.addCleanup(tracemalloc.stop)
            with mock.patch.object(map_store.urllib.request, 'urlopen', lambda request, **more: Answer(big, request)):
                self.assertTrue(book.tile(14, 7776, 6268))
            self.assertLess(tracemalloc.get_traced_memory()[1], 2_000_000)


class Answer(io.BytesIO):
    """The storage's answer without a server in this process, whose memory would count too."""
    status = 206

    def __init__(self, path, request):
        first, last = map(int, request.headers['Range'][6:].split('-'))
        super().__init__()
        self.file, self.left = open(path, 'rb'), last - first + 1
        self.file.seek(first)

    def read(self, size=-1):
        data = self.file.read(min(size, self.left))
        self.left -= len(data)
        return data

    def close(self):
        self.file.close()
        super().close()


class Far(unittest.TestCase):
    def test_how_far_is_said(self):
        was = dict(locale_prefs._current)
        self.addCleanup(locale_prefs._current.update, was)
        locale_prefs._current.update(locale='en-BE', language='en')
        self.assertEqual([places.far(m, 'BE') for m in (3, 120, 949, 950, 1240, 9949, 9960, 15400, 1_234_000)], ['50 m', '100 m', '950 m', '0.9 km', '1.2 km', '9.9 km', '10 km', '15 km', '1234 km'])
        self.assertEqual([places.far(m, 'US') for m in (20, 120, 500, 6000, 30_000)], ['50 ft', '400 ft', '0.3 mi', '3.7 mi', '19 mi'])
        locale_prefs._current.update(language='de')
        self.assertIn('1,2', places.far(1240, 'DE'))

    def test_a_straight_line(self):
        self.assertAlmostEqual(places.meters([38.7, -9.1], [38.7, -9.1]), 0)
        self.assertAlmostEqual(places.meters([51.0543, 3.7174], [50.8503, 4.3517]) / 1000, 50, delta=1)  # Ghent to Brussels


HOTEL = 'Rua da Prata 43, 1100-414 Lisboa, Portugal'
ROWS = [('Casa Amarela', 'Rua Augusta 100, 1100-053 Lisboa, Portugal', 'open late'), ('Padaria', 'Largo do Chiado 4, 1200-108 Lisboa, Portugal', ''), ('Sol', 'Rua Inventada 7, Vila Nenhures, Portugal', '')]


def load_tests(loader, _tests, _pattern):
    """Only what is new here: the class the last one builds on runs in its own file."""
    return unittest.TestSuite([*(loader.loadTestsFromTestCase(c) for c in (Files, Far, Library)), *(InChat(n) for n in InChat.__dict__ if n.startswith('test_'))])


class InChat(test_answer_parts.Parts):
    def setUp(self):
        super().setUp()
        locale_prefs._current.update(locale='en-BE')
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        write_addresses(Path(folder.name) / 'a.addresses')
        write_tiles(Path(folder.name) / 'w.pmtiles')
        self.app.config.update(answer_map=True, answer_map_files={'tiles': folder.name + '/w.pmtiles', 'addresses': folder.name + '/a.addresses'})
        text = ' '.join(f'{n}, {a}' for n, a, _ in ROWS) + ' Your hotel: ' + HOTEL
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': '2026-12-29T09:00:00+00:00', 'title': 'Lisbon', 'body': text, 'deleted': False,
                                             'metadata': {'from': 'Robin Vale <robin@vale.example>', 'to': 'pat@acme.example'}}])
        self.event = self.rows('SELECT id FROM events WHERE source_id=?', 'm1')[0][0]
        self.found = [('search_messages', {'messages': [{'id': self.event, 'text': text}]})]

    def given(self, **more):
        return {'kind': 'places', 'title': 'Breakfast', 'near': {'name': 'your hotel', 'address': HOTEL}, 'pick': True,
                'rows': [{'from': str(self.event), 'name': n, 'address': a, 'line': line} for n, a, line in ROWS], **more}

    def put(self, **more):
        made, wrong = ap.check(self.app, self.given(**more), self.found)
        self.assertIsNone(wrong)
        from machine.store import main_chat
        with self.store.connect() as db:
            return main_chat.add(db, 'said-places', 'machine', 'Here.', data={'part': made})

    def test_a_list_with_distances_and_points(self):
        number = self.put()
        part = self.part()
        self.assertEqual([r['line'] for r in part['rows']], ['250 m from your hotel, open late', '550 m from your hotel', ROWS[2][1]])
        self.assertEqual([bool(r.get('at')) for r in part['rows']], [True, True, False])
        self.assertEqual((part['about'], part['hub']['name'], bool(part['map'])), ('Distances in a straight line', 'your hotel', True))
        self.act('main_chat_part', id=number, do='remove', rows=[1])
        self.assertEqual(self.nrs(), [2, 3])
        self.act('main_chat_part', id=number, do='pick', rows=[2])
        made = self.rows("SELECT title FROM suggestions")
        self.assertTrue(any('Padaria' in r[0] for r in made), [r[0] for r in made])

    def test_it_only_has_addresses_the_results_have(self):
        for rows, why in (([{**r, 'address': 'Rua Augusta 102, 1100-053 Lisboa, Portugal'} for r in self.given()['rows']], 'exactly as the results'), ([{**r, 'from': '999'} for r in self.given()['rows']], '"from"')):
            self.assertIn(why, ap.check(self.app, self.given(rows=rows), self.found)[1])
        self.put(near={'name': 'your hotel', 'address': 'Nowhere Road 1, Lisboa'})
        self.assertNotIn('hub', self.part())
        self.assertNotIn('about', self.part())

    def test_without_a_map_it_is_a_list(self):
        del self.app.config['answer_map_files']
        self.put()
        part = self.part()
        self.assertNotIn('map', part)
        self.assertEqual([r['line'] for r in part['rows']], ['open late', ROWS[1][1], ROWS[2][1]])
        self.assertIsNone(places.tile(self.app, 14, 7776, 6268))

    def test_links_from_the_account_side(self):
        """Only some accounts get them: each holds a day, is asked again before it ends, and never leads anywhere but to our storage."""
        del self.app.config['answer_map_files']
        link = lambda name: f'https://made-up.blob.core.windows.net/map/{name}?sig=x'
        until = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=24)).isoformat()
        said = mock.Mock(return_value={'tiles': link('w.pmtiles'), 'addresses': link('a.addresses'), 'until': until})
        self.app.__dict__['fleet'] = mock.Mock(relay=mock.Mock(call=said))
        self.app.__dict__.pop('_answer_map_links', None)
        self.assertEqual(places.given(self.app), {'tiles': link('w.pmtiles'), 'addresses': link('a.addresses')})
        self.assertEqual(places.world(self.app, wait=False).name, 'w.pmtiles')
        self.assertEqual(said.call_count, 1)
        had = self.app.__dict__['_answer_map_links']
        for bad in ({'tiles': 'https://elsewhere.example/w', 'addresses': link('a'), 'until': until}, {'tiles': link('w').replace('https', 'http'), 'addresses': link('a'), 'until': until}, {}, ValueError('no map here')):
            had['until'] = 0
            said.side_effect = bad if isinstance(bad, Exception) else None
            said.return_value = bad
            self.assertIsNone(places.given(self.app))
            count = said.call_count
            self.assertIsNone(places.world(self.app))
            self.assertEqual(said.call_count, count)  # not asked at every look

    def test_off_says_and_does_nothing(self):
        self.app.config['answer_map'] = False
        self.assertIn('kind is one of', ap.check(self.app, self.given(), self.found)[1])
        self.assertEqual(ap.Turn(self.app, [], 'app').words, ap.WORDS)
        self.assertIsNone(places.tile(self.app, 0, 0, 0))

    def test_a_piece_through_the_app(self):
        self.assertEqual(gzip.decompress(places.tile(self.app, 0, 0, 0)), b'world')
        self.assertEqual(places.tile(self.app, 14, 1, 1), b'')


class Library(unittest.TestCase):
    def test_the_copy_is_the_version_that_is_watched(self):
        """dashboard/map/package-lock.json is what the security feeds read: it names the versions of the files beside it."""
        folder = ROOT / 'dashboard' / 'map'
        lock = json.loads((folder / 'package-lock.json').read_text())['packages']
        self.assertIn(f"Leaflet {lock['node_modules/leaflet']['version']},", (folder / 'leaflet.js').read_text()[:300])
        self.assertIn(f"protomaps-leaflet) {lock['node_modules/protomaps-leaflet']['version']}" in (ROOT / 'THIRD_PARTY_NOTICES.md').read_text(), [True])


if __name__ == '__main__':
    unittest.main()
