"""A statement about a table whose name is only known from the database itself: what is removed with an account goes from
every table that has its column, also one added later, and an export reads another program's database. SQL takes no
table or column name as a value, so this is the one place that puts one in a statement: only the exact name of a table
that database has, and of columns that table has, quoted. Anything else is refused.

A table the code can name itself needs none of this: write its query out."""
import json
import re

LAYER = 0

HAS_TABLE = {'main': "SELECT 1 FROM main.sqlite_master WHERE type='table' AND name=?",
             'here': "SELECT 1 FROM here.sqlite_master WHERE type='table' AND name=?"}  # the install an import goes into (machine/export/home.py)
HAS_COLUMN = 'SELECT 1 FROM pragma_table_info(?,?) WHERE name=?'
PLACE = re.compile(r'\{(table|columns|marks|new|value)\}')
# Every account that has messages, one step in the index for each. With it in front, a few days of all accounts are read from
# the index on account and time; without it SQLite reads the whole table on a database that has no statistics
ACCOUNTS = ('(WITH RECURSIVE a(id) AS (SELECT min(account_id) FROM events UNION ALL SELECT (SELECT min(account_id) FROM events '
            'WHERE account_id>a.id) FROM a WHERE a.id IS NOT NULL) SELECT id FROM a WHERE id IS NOT NULL)')



def accounts(db):
    """The same accounts as a JSON list, for `account_id IN (SELECT value FROM json_each(?))` in a statement that is fixed text."""
    return json.dumps([r[0] for r in db.execute(ACCOUNTS[1:-1])])


def _quoted(name):
    return '"' + name.replace('"', '""') + '"'


def sql(db, text, table, columns=(), marks=0, new='', schema='main'):
    """`text`, written out where it is called, with the names in their places: {table}; {columns}, one name or several
    with commas; {marks}, that many ?; {new}, the name of what the statement makes; {value}, the table's name as a text
    (a trigger's body takes no bound value). `schema`: the attached database the table has to be in."""
    if not isinstance(table, str) or not db.execute(HAS_TABLE[schema], (table,)).fetchone():
        raise ValueError(repr(table))  # not a table of this database
    columns = (columns,) if isinstance(columns, str) else tuple(columns)
    for column in columns:
        if not isinstance(column, str) or not db.execute(HAS_COLUMN, (table, schema, column)).fetchone():
            raise ValueError(repr(column))  # not a column of this table
    places = {'table': _quoted(table), 'columns': ','.join(map(_quoted, columns)), 'marks': ','.join('?' * marks),
              'new': _quoted(new), 'value': "'" + table.replace("'", "''") + "'"}
    return PLACE.sub(lambda m: places[m[1]], text)  # in one go: a name holding {marks} stays a name
