"""Messages asked for by their ids are read by their ids. With a kind or an account beside them, SQLite can take that
index instead and walk every message of that kind (six lookups did, one of them for each of 300 to-dos every other minute): a + on the
other column keeps it to the ids."""
import ast
import re
import sqlite3
import tempfile
import unittest
from pathlib import Path

import sealed_sql_scan
from machine.main import Store
from test_message_seal import ROOT, source_modules


def by_id(text):
    """A SELECT over events that names ids, made whole: each slot a plausible value. None for any other string."""
    if not re.match(r'\s*SELECT\b.*\bFROM events\b', text, re.S) or not re.search(r'\bid IN\s*\(', text):
        return None
    if re.search(r'\boccurred_at>=1 OR id IN\s*\(', re.sub(r'\?\d*', '1', text)):  # ids beside a span of time add to it: that is read by its own index, not by the ids
        return None
    text = text.replace(f'({sealed_sql_scan.SLOT})', '(1,2,3)').replace(sealed_sql_scan.SLOT, '')
    return re.sub(r'\?\d*', '1', text)


class IdLookups(unittest.TestCase):
    def test_messages_asked_for_by_id_are_read_by_id(self):
        checked, wrong = 0, []
        with tempfile.TemporaryDirectory() as temp, Store(Path(temp) / 'events.sqlite').connect() as db:
            for path in source_modules():
                source = path.read_text(encoding='utf-8')
                if 'FROM events' not in source:
                    continue
                for line, text, _ in sealed_sql_scan.strings(ast.parse(source)):
                    sql = by_id(text)
                    if not sql:
                        continue
                    try:
                        plan = [r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql)]
                    except sqlite3.Error:
                        continue  # put together from more than one string: not whole here
                    checked += 1
                    if re.match(r'SCAN events|SEARCH events USING (?:COVERING )?INDEX', plan[0]):
                        wrong.append((path.relative_to(ROOT).as_posix(), line, plan[0]))
        self.assertGreater(checked, 10)
        self.assertEqual(wrong, [], 'put a + before the kind, account or time column (file, line, plan)')


if __name__ == '__main__':
    unittest.main()
