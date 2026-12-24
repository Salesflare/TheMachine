"""Every test watches the lists its queries get. `x IN (SELECT value FROM json_each(?))` compares by type where `x IN (?)`
did not: a number in the list never matches a TEXT column, and a text never matches `+x` of a number column. SQLite says
nothing, the rows are just not found. Loaded by sitecustomize.py; scripts/test.py fails a file whose output has MISSED."""
import functools
import json
import re
import sqlite3
import sys

MISSED = 'a list that can never match its column'
TEXTS = re.compile(r"'(?:[^']|'')*'")
NUMBERED = re.compile(r'\?(\d*)')
LIST = re.compile(r'(?<![\w.)"+])(\+?)(?:"?(\w+)"?\.)?"?(\w+)"?\s+(?:NOT\s+)?IN\s*\(\s*SELECT\s+value\s+FROM\s+json_each\(\s*(\?\d*|:\w+)\s*\)\s*\)', re.I)
TABLE = re.compile(r'\b(?:FROM|JOIN|INTO|UPDATE(?:\s+OR\s+\w+)?|,)\s+(?:(?:main|temp|here)\.)?"?(\w+)"?(?:\s+(?:AS\s+)?(?!(?:SET|WHERE|ON|JOIN|LEFT|INNER|CROSS|ORDER|GROUP|INDEXED|NOT|UNION|LIMIT|VALUES|SELECT|USING)\b)(\w+))?', re.I)
_types, _said = {}, set()


@functools.lru_cache(4096)
def lists(sql):
    """[(has a + before it, column, the tables it can be of, nearest first, which value holds the list)]"""
    if 'json_each' not in sql:
        return ()
    text = TEXTS.sub(lambda m: "'" + ' ' * (len(m[0]) - 2) + "'", sql)
    marks, top = {}, 0
    for m in NUMBERED.finditer(text):
        top = int(m[1]) if m[1] else top + 1
        marks[m.start()] = top - 1
    tables = [(m.start(), m[1], m[2] or m[1]) for m in TABLE.finditer(text)]
    out = []
    for m in LIST.finditer(text):
        near = sorted(tables, key=lambda t: (t[0] > m.start(), abs(t[0] - m.start())))
        of = tuple(name for _, name, alias in near if m[2] is None or alias.lower() == m[2].lower())
        out.append((bool(m[1]), m[3], of, marks[m.start(4)] if m[4][0] == '?' else m[4][1:]))
    return tuple(out)


def declared(db, tables, column):
    """The column's type as its table declares it, or None."""
    if column.lower() == 'rowid':
        return 'INTEGER'
    for table in tables:
        if (table, column) not in _types:
            cursor = sqlite3.Cursor(db)  # not a watched one
            cursor.row_factory = None
            found = cursor.execute('SELECT type FROM pragma_table_info(?) WHERE name=? COLLATE NOCASE', (table, column)).fetchone()
            if not found:
                continue
            _types[table, column] = found[0].upper()
        return _types[table, column]
    return None


def missed(db, sql, parameters):
    """What is wrong with the lists this statement gets: [text]."""
    out = []
    for plus, column, tables, which in lists(sql):
        try:
            values = json.loads(parameters[which])
        except (KeyError, IndexError, TypeError, ValueError):
            continue  # not a list: the statement itself says so
        values = list(values.values()) if isinstance(values, dict) else values if isinstance(values, list) else [values]
        number, text = any(isinstance(v, (int, float)) for v in values), any(isinstance(v, str) for v in values)
        if not number and not (text and plus):
            continue
        kind = declared(db, tables, column) or ''
        if number and any(k in kind for k in ('CHAR', 'CLOB', 'TEXT')) or text and plus and any(k in kind for k in ('INT', 'REAL', 'NUM')):
            out.append(f"{column} is {kind}, the list has {'numbers' if number else 'text'}: {' '.join(sql.split())[:300]}")
    return out


class Cursor(sqlite3.Cursor):
    def _look(self, sql, parameters):
        for text in missed(self.connection, sql, parameters):
            if text not in _said:
                _said.add(text)
                print(f'{MISSED}: {text}', file=sys.__stderr__, flush=True)

    def execute(self, sql, parameters=(), /):
        if lists(sql):
            self._look(sql, parameters)
        return super().execute(sql, parameters)

    def executemany(self, sql, parameters, /):
        if lists(sql):
            parameters = list(parameters)
            for one in parameters:
                self._look(sql, one)
        return super().executemany(sql, parameters)


class Watched(sqlite3.Connection):
    def cursor(self, factory=Cursor):  # the connection's own execute makes its cursor here too
        return super().cursor(factory)


def watch():
    """Every connection made from here on, of a class made from sqlite3.Connection too."""
    connect, sqlite3.Connection = sqlite3.connect, Watched

    @functools.wraps(connect)
    def watched(*args, **options):
        if len(args) < 6:
            options.setdefault('factory', Watched)
        return connect(*args, **options)
    sqlite3.connect = watched
