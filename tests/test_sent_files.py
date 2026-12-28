"""What a file says that the owner sends along in Slack or Telegram (machine/app/sent_files.py), and looking in the whole of a long
one (machine/file_look.py): a number under the wrong column or a sum over half the rows is worse than no answer. The files are
evals/sent-files' made-up ones."""
from pathlib import Path
import json
import unittest
from unittest import mock

from machine import file_look, file_text, owner_tools
from machine.app import sent_files

FILES = Path(__file__).parent.parent / 'evals/sent-files/files'


def words(name, data=None, text=''):
    return sent_files.words(None, name, (FILES / name).read_bytes() if data is None else data, text)


def orders(rows=3000):
    return 'Order;City;Amount\r\n' + '\r\n'.join(f'OR-{n};{"Ghent" if n % 10 else "Ghentville"};{n % 7},50' for n in range(rows))


class Reads(unittest.TestCase):
    def test_a_workbook_keeps_its_sheets_columns_and_dates(self):
        said = words('costs.xlsx').split('\n')
        self.assertEqual([line for line in said if 'Sheet: ' in line], ['costs.xlsx: Sheet: Q3 2026', 'Sheet: Q4 2026'])
        self.assertIn('Support | 3105 |  | 11237 |  | 14342 | 38000 | 2027-01-17', said)  # August is empty, and the day no number

    def test_an_empty_cell_in_a_pdf_table_stays_a_gap(self):
        head, support = (next(line for line in words('costs.pdf').split('\n') if line.startswith(w)) for w in ('Department', 'Support'))
        where = lambda line, w: line.index(w) + len(w) / 2
        self.assertLess(abs(where(support, '11237') - where(head, 'September')), 6)
        self.assertGreater(where(support, '11237') - where(head, 'August'), 8)
        self.assertNotIn('  ', file_text.excerpt((FILES / 'costs.pdf').read_bytes(), 'application/pdf'))  # as it was, for a new to-do

    def test_a_scan_is_read_as_pictures(self):
        with mock.patch.object(sent_files, 'photo', return_value='Total due: EUR 2,449.16') as read:
            self.assertEqual(words('invoice-scan.pdf', text='how much?'), 'invoice-scan.pdf: Total due: EUR 2,449.16')
            self.assertEqual((read.call_count, read.call_args.args[1][:3], read.call_args.args[3]), (1, b'\xff\xd8\xff', 'how much?'))
            page = b'/DCTDecode>>stream\n\xff\xd8\xff' + b'x' * sent_files.PAGE_BYTES + b'\nendstream '
            self.assertIn('Only the first 4 pages', words('long.pdf', b'%PDF-1.4 ' + page * 6))
            self.assertEqual(read.call_count, 5)
        self.assertIn('could not be read', words('logo.pdf', b'%PDF-1.4 /DCTDecode>>stream\n\xff\xd8\xffx\nendstream'))

    def test_a_csv_as_excel_saves_it(self):
        for code in ('utf-8-sig', 'cp1252', 'utf-16'):
            self.assertEqual(words('a.csv', 'Naam;Bedrag\r\n"Café; Één";1.234,50\r\n'.encode(code)), 'a.csv: Naam | Bedrag\nCafé; Één | 1.234,50')


class Looks(unittest.TestCase):
    def test_rows_that_have_the_whole_words_added_up(self):
        said = file_look.look(file_look.table(orders()), ['Ghent'])
        self.assertIn('2700 of 3000 rows:', said)  # Ghentville is no Ghent
        self.assertIn(f'Amount: sum {sum(n % 7 + .5 for n in range(3000) if n % 10):.2f}', said)
        self.assertIn('more rows not shown', said)
        self.assertLess(len(said), file_look.CHARS + 500)
        self.assertIn('1 of 3000 rows:\nOrder | City | Amount\nOR-2874 | Ghent | 4,50', file_look.look(file_look.table(orders()), ['OR-2874']))

    def test_numbers_only_where_it_is_sure_how_they_are_written(self):
        read = lambda *cells: [str(v) for v in (file_look.numbers(dict(enumerate(cells))) or {}).values()]
        self.assertEqual(read('1.234,50', '7'), ['1234.50', '7'])
        self.assertEqual(read('€ 1,234.50', '-3.5'), ['1234.50', '-3.5'])
        self.assertEqual(read('1,234', '12'), ['1234', '12'])
        self.assertEqual(read('12,50 EUR', '3 €'), ['12.50', '3'])
        for unsure in (('1.234', '2.500'), ('1,5', '2.5'), ('12', 'none'), ('2026-01-02',), ()):
            self.assertEqual(read(*unsure), [], unsure)

    def test_a_text_gives_the_lines_around_a_word(self):
        said = file_look.look('\n'.join(['Terms', 'Rent is due monthly.', 'Pets are fine.', 'It may be terminated in writing.', 'Signed.', 'Page 2', 'x']), ['terminat', 'cancel'])
        self.assertEqual(said, 'Pets are fine.\nIt may be terminated in writing.\nSigned.')


class Asks(unittest.TestCase):
    def ask(self, replies, **more):
        prompts, app = [], mock.Mock(config={'language': 'en'})

        def turn(text):
            prompts.append(text)
            return replies[len(prompts) - 1]
        with mock.patch.object(owner_tools, 'listed', return_value=[owner_tools.ASK]):
            return owner_tools.ask(app, 'slack', 'What did Ghent order for?', turn, **more), prompts

    def test_the_model_gets_the_beginning_and_looks_in_all_of_it(self):
        text = 'orders.csv: ' + file_look.table(orders())
        call = json.dumps({'calls': [{'tool': 'look_in_file', 'args': {'file': 'orders.csv', 'words': ['OR-2874']}}]})
        found, prompts = self.ask([call, '{"answer": "4.50"}'], given=[text], files=[text])
        self.assertEqual(found['answer'], '4.50')
        self.assertIn('Only its first', prompts[0])
        self.assertNotIn('OR-2874 |', prompts[0])
        self.assertIn('OR-2874 | Ghent | 4,50', prompts[1])
        self.assertNotIn('look_in_file', self.ask(['{"answer": "x"}'])[1][0])


if __name__ == '__main__':
    unittest.main()
