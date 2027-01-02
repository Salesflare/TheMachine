"""Capture in Chat (machine/app/chat_capture.py, capture_words.py): what starts hidden, and what can't be in a picture. Made-up people."""
import json
import re
import unittest
from pathlib import Path

import test_main_chat as base
from machine import main as machine_main
from machine.app import answer_parts, capture_words as cw, chat_capture
from machine.learning import memory_use, private_apart
from machine.owner_error import OwnerError
from machine.store import main_chat as lines

EXCHANGES = json.loads((Path(__file__).parent / 'capture_exchanges.json').read_text('utf-8'))
HAN = re.compile('[\u4e00-\u9fff]')


def drawn(got):
    """What the picture has in words, ▇ for a bar."""
    part = got.get('part') or {'title': [], 'rows': []}
    return '\n'.join([cw.shown([q[:2] for q in u['p']]) for x in got['lines'] for u in x['units']] + [cw.shown(part['title'])]
                     + [cw.shown(p) for r in part['rows'] for p in (r['name'], r.get('line', []), *r['cells'])])


class Words(unittest.TestCase):
    def test_no_name_or_number_shows_at_the_start(self):
        """The first 40 were written before the code, the later ones to check it with names it wasn't made with."""
        self.assertEqual(sum(not x.get('later') for x in EXCHANGES), 40)
        self.assertGreaterEqual(len({x['lang'] for x in EXCHANGES}), 6)
        for x in EXCHANGES:
            seen = set()
            for _ in range(2):
                said = [cw.pieces(x['owner'], own=True, seen=seen), cw.pieces(x['machine'], seen=seen)]
                said += [cw.pieces(r['name'], label=True, seen=seen) for r in (x.get('part') or {}).get('rows', ())]
                seen = set().union(*map(cw.hidden_words, said))
            text = '\n'.join(map(cw.shown, said))
            with self.subTest(x['owner']):
                self.assertEqual([s for s in x['secrets'] if cw.low(s) in cw.low(text)], [])
                self.assertEqual(re.findall(r'\d', text), [])
                # nor one sign of a name beside its bar
                self.assertEqual([c for s in x['secrets'] for c in HAN.findall(s) if '▇' + c in text or c + '▇' in text], [])

    def test_ordinary_words_show(self):
        for own, text in ((True, 'How long did I spend on that logo?'), (False, 'Six weeks. It’s a circle.'), (False, 'Nobody answered on Tuesday. You have two open to-dos.')):
            self.assertEqual(cw.shown(cw.pieces(text, own=own)), text)

    def test_a_name_has_one_bar_however_many_words(self):
        for name in ('Jo Li', 'Maximiliaan van den Broucke', 'J. K. Rowntree'):
            self.assertEqual(cw.shown(cw.pieces(f'I called {name} about the boat.', own=True)), 'I called ▇ about the boat.')

    def test_a_name_the_graph_knows_is_hidden_in_small_letters_and_with_an_ending(self):
        names = cw.Names(['Rosa Lind'], ['Blauwhuis'])
        text = cw.shown(cw.pieces("did rosa see it? rosa's boat is at blauwhuis", names, own=True))
        self.assertNotIn('rosa', text)
        self.assertNotIn('blauwhuis', text)

    def test_what_someone_else_wrote_is_hidden_whole(self):
        self.assertEqual([s for t, s in cw.pieces('He wrote: “it was always slightly wet”.') if 'wet' in t], [cw.OTHERS])
        self.assertEqual(chat_capture.spans('> see you there\nFine.', cw.Names(), False, ())[0], ['see you there', cw.OTHERS])
        self.assertEqual(cw.pieces('a pasted mail ' * 80, own=True)[0][1], cw.OTHERS)


class Capture(unittest.TestCase):
    act, ready, ago, model, view = base.MainChat.act, base.MainChat.ready, staticmethod(base.MainChat.ago), base.MainChat.model, base.MainChat.view

    def setUp(self):
        base.MainChat.setUp(self)
        self.app.config.update(capture=True, answer_parts=True)

    def add(self, who, text, minutes, **more):
        self.number += 1
        with self.app.store.connect() as db:
            return lines.add(db, more.pop('ident', f'line-{self.number}'), who, text, at=self.ago(minutes=minutes), **more)

    def logo(self, **more):
        return self.add('owner', 'How long did I spend on that logo?', 5), self.add('machine', 'Six weeks. It’s a circle.', 4, **more)

    def look(self, number):
        return self.act('main_chat_capture', id=number)

    def no(self, number, why):
        with self.assertRaisesRegex(OwnerError, why):
            self.look(number)

    def test_the_line_and_the_one_before_it(self):
        self.add('machine', 'Something earlier.', 9)
        asked, answer = self.logo()
        got = self.look(answer)
        self.assertEqual([x['who'] for x in got['lines']], ['owner', 'machine'])
        self.assertEqual(got['ids'], [asked, answer])
        self.assertEqual(drawn(got).strip(), 'How long did I spend on that logo?\nSix weeks. It’s a circle.')
        self.assertTrue(self.view()['capture'])

    def test_off_nothing_changes(self):
        _, answer = self.logo()
        self.app.config['capture'] = False
        self.assertNotIn('capture', self.view())
        self.no(answer, 'off')

    def test_nothing_is_kept_of_it(self):
        _, answer = self.logo()
        with self.app.store.connect() as db:
            before = '\n'.join(db.iterdump())
        self.look(answer)
        with self.app.store.connect() as db:
            self.assertEqual('\n'.join(db.iterdump()), before)

    def test_a_deleted_line(self):
        asked, answer = self.logo()
        self.act('main_chat_remove', id=asked)
        self.assertNotIn(asked, self.look(answer)['ids'])
        self.act('main_chat_remove', id=answer)
        self.no(answer, 'gone')

    def test_a_draft(self):
        _, answer = self.logo(suggestion_id=self.sid)
        self.look(answer)
        self.ready()
        self.no(answer, 'draft')
        after = self.add('owner', 'And the color?', 3)
        self.assertEqual(self.look(after)['ids'], [after])  # the line before it stays out

    def test_something_private(self):
        asked, answer = self.logo()
        memory_use.record(self.app.store, 'ask', [['private', '1', 'about', None, 20, 0]], at=self.ago(minutes=4, seconds=30))
        self.no(answer, 'private')
        self.no(asked, 'private')
        after = self.add('owner', 'And the color?', 2)
        self.assertEqual(self.look(after)['ids'], [after])

    def test_a_talk_and_a_todo_that_got_something_private(self):
        answer = self.add('machine', 'It is on Tuesday.', 3, ident='talk-abc-2')
        other = self.add('machine', 'It is on Monday.', 2, suggestion_id=self.sid)
        self.look(answer)
        with self.app.store.connect() as db:
            private_apart.given(db, 'talk:abc')
            private_apart.given(db, f'todo:{self.sid}')
        self.no(answer, 'private')
        self.no(other, 'private')

    def test_rows_and_their_number(self):
        for count in (100, 400):
            part = {'id': 'p', 'kind': 'table', 'name': 'Suppliers', 'cols': ['Who', 'Paid'], 'rows': [{'n': n, 'name': f'Vendor {n}', 'line': '', 'cells': [f'${n}.50']} for n in range(1, count + 1)]}
            got = chat_capture.of_part(part, cw.Names(), set())
            self.assertEqual((len(got['rows']), got['more']), (chat_capture.ROWS, True))
            self.assertNotRegex(drawn({'lines': [], 'part': got}), r'\d')
            self.assertNotIn(str(count), json.dumps(got))

    def test_a_chart_starts_without_amounts(self):
        part = {'kind': 'chart', 'name': 'Coffee', 'rows': [{'name': 'July 2026', 'short': 'Jul', 'value': 41, 'cells': ['$41']}, {'name': 'Aug 4', 'short': 'Aug 4', 'value': -82, 'cells': ['-$82']}]}
        got = chat_capture.of_part(part, cw.Names(), set())
        self.assertEqual([cw.shown(r['name']) for r in got['rows']], ['Jul', 'Aug ▇'])
        self.assertEqual([r['cells'][0][0][1] for r in got['rows']], [cw.HIDDEN] * 2)
        self.assertEqual([(r['from'], r['high']) for r in got['rows']], [(.6667, .3333), (0, .6667)])

    def test_messages_in_an_answer_are_someone_elses(self):
        for kind in chat_capture.OF_OTHERS:
            got = chat_capture.of_part({'kind': kind, 'name': 'About the boat', 'rows': [{'name': 'The boat', 'line': 'on Tuesday', 'quote': ['it is wet']}]}, cw.Names(), set())
            self.assertEqual([s for r in got['rows'] for p in (r['name'], r['line']) for _, s in p], [cw.OTHERS] * 2)
        self.assertTrue(set(chat_capture.OF_OTHERS) | {'table', 'chart'} <= set(answer_parts.KINDS))

    def test_a_very_long_answer(self):
        text = 'This is a sentence about nothing at all. ' * 200
        answer = self.add('machine', text, 1)
        got = self.look(answer)
        self.assertTrue(got['cut'])
        self.assertGreater(len(got['lines'][0]['units']), 20)

    def test_a_quote_comes_with_the_names_in_it_still_hidden(self):
        answer = self.add('machine', 'Robin wrote: “Ask Ottoline on Tuesday, she pays 40 euros”.', 1)
        quote = next(p for u in self.look(answer)['lines'][0]['units'] for p in u['p'] if p[1] == cw.OTHERS)
        self.assertRegex(cw.shown(quote[2]), '^Ask ▇ on Tuesday, she pays ▇( euros)?$')

    def test_a_sealed_database(self):
        self.app.store = machine_main.Store(self.root / 'sealed' / 'events.sqlite', protect=True)
        asked, answer = self.logo()
        self.assertEqual(self.look(answer)['ids'], [asked, answer])


if __name__ == '__main__':
    unittest.main()
