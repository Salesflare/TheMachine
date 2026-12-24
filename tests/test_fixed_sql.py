"""A query is fixed text: what differs is a value beside it, and a list is one JSON value (json_each). So nobody has to
work out, at the query, whether something a person, a message or a model wrote can end up in it; a security scan can't
either, and held a release for it.

One trap: json_each gives a number as a number, and SQLite never matches that to a TEXT column (WHERE source_id IN
(SELECT value FROM json_each('[7]')) misses '7', where IN (?) with 7 found it). So a list for a TEXT column holds text:
json.dumps([str(i) for i in ids]) wherever an id could be a number. Every test watches for it (list_types.py).

FOLDERS have none left. LEFT (fixed_sql_left.json) counts the ones other files still have, per function: none of them lets
outside text in, and a new one doesn't come in. Rewrote some? python3 tests/test_fixed_sql.py --lower takes them out."""
import ast
import collections
import functools
import json
import re
import sqlite3
import sys
import unittest
from pathlib import Path

import list_types

ROOT = Path(__file__).resolve().parent.parent
SQL = re.compile(r'\s*\(?\s*(?:SELECT|INSERT|UPDATE|DELETE|REPLACE|WITH|CREATE|ALTER|DROP)\s', re.I)
PART = re.compile(r'\s(?:AND|OR|WHERE|ORDER BY|SET)\s')  # more of a query, for the end of one
RUNS = {'execute', 'executemany', 'executescript', 'query', '_rows', '_chunks'}  # what takes a query, whatever the text starts with
HINT = 'write the query as fixed text: IN (SELECT value FROM json_each(?)) with json.dumps(list) for a list'

LEFT = Path(__file__).with_name('fixed_sql_left.json')
NOT_PRODUCT = ('tests/', 'evals/')

FOLDERS = (
    'machine/chat_stores',
    'machine/people',
    'machine/routines',
    'machine/sending',
    'machine/voice',
)
# One that has to stay put together, with why: {(file, function): reason}
STAYS = {}


def pieces(node):
    """What a string is put together from: an f-string's, a sum's or a .format()'s parts; else the node itself."""
    if isinstance(node, ast.JoinedStr):
        for v in node.values:
            yield from pieces(v.value if isinstance(v, ast.FormattedValue) else v)
    elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        yield from pieces(node.left)
        yield from pieces(node.right)
    elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
        yield from pieces(node.left)
        for part in node.right.elts if isinstance(node.right, ast.Tuple) else (node.right,):
            yield from pieces(part)
    elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'format':
        for part in (node.func.value, *node.args, *(k.value for k in node.keywords)):
            yield from pieces(part)
    else:
        yield node


def fixed(node, names):
    """Whether this part is the code's own text: a constant (UPPER_CASE too), a choice between two, a call given only
    constants, or a name that only ever holds such text (names: what each is set to in its function)."""
    if isinstance(node, ast.Constant):
        return True
    if isinstance(node, (ast.Name, ast.Attribute)):
        name = node.id if isinstance(node, ast.Name) else node.attr
        if name.isupper():
            return True
        values = names.get(name) if isinstance(node, ast.Name) else None
        return bool(values) and all(v is not None and fixed(v, {k: x for k, x in names.items() if k != name}) for v in values)
    if isinstance(node, ast.IfExp):
        return fixed(node.body, names) and fixed(node.orelse, names)
    if isinstance(node, (ast.JoinedStr, ast.BinOp)):
        parts = list(pieces(node))
        return parts != [node] and all(fixed(p, names) for p in parts)
    if isinstance(node, ast.Call):
        given = [*node.args, *(k.value for k in node.keywords)]
        return bool(given) and all(fixed(a, names) for a in given)
    return False


def set_names(function):
    """{name: [what it is set to]} in a function; None among them for a parameter or anything else."""
    names = {a.arg: [None] for a in ast.walk(function) if isinstance(a, ast.arg)}
    plain = set()
    for node in ast.walk(function):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    names.setdefault(target.id, []).append(node.value)
                    plain.add(id(target))
        elif isinstance(node, (ast.For, ast.comprehension)) and isinstance(node.target, ast.Name) and isinstance(node.iter, ast.Tuple):
            names.setdefault(node.target.id, []).extend(node.iter.elts)  # each of a few names written in place
            plain.add(id(node.target))
    for node in ast.walk(function):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store) and id(node) not in plain:
            names.setdefault(node.id, []).append(None)
    return names


def put_together(source):
    """[(line, function, part)] for the queries in this source with a part that isn't the code's own text. A query made
    outside a function is made when the module loads, from the code alone."""
    out, runs = [], set()

    def look(node, function, names):  # names: called only when there is a query, as working them out is most of the time
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                look(child, child.name, functools.cache(lambda f=child, outer=names: {**outer(), **set_names(f)}))
                continue
            if isinstance(child, ast.Call) and getattr(child.func, 'attr', getattr(child.func, 'id', None)) in RUNS:
                runs.update(id(a) for a in child.args[:2])
            if function and isinstance(child, (ast.JoinedStr, ast.BinOp, ast.Call)):
                parts = list(pieces(child))
                text = parts[0].value if isinstance(parts[0], ast.Constant) and isinstance(parts[0].value, str) else ''
                if parts != [child] and (SQL.match(text) or any(isinstance(p, ast.Constant) and PART.match(str(p.value)) for p in parts) or (id(child) in runs and any(SQL.search(ast.unparse(p)) or not isinstance(p, ast.Constant) for p in parts))):
                    out.extend((child.lineno, function, ast.unparse(p)) for p in parts if not fixed(p, names()))
                    continue
            look(child, function, names)
    tree = ast.parse(source)
    look(tree, '', dict)
    return out


def left():
    """{file: {function: how many}} of the queries put together in the product's files outside FOLDERS."""
    out = {}
    for path in sorted(ROOT.rglob('*.py')):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith((*NOT_PRODUCT, *(f + '/' for f in FOLDERS))) or any(p.startswith('.') or p in ('node_modules', 'build') for p in path.relative_to(ROOT).parts):
            continue
        found = collections.Counter(function for _, function, _ in put_together(path.read_text(encoding='utf-8')))
        if found:
            out[rel] = dict(sorted(found.items()))
    return out


class FixedSql(unittest.TestCase):
    def test_no_new_query_is_put_together(self):
        listed, new, fewer = json.loads(LEFT.read_text(encoding='utf-8')), [], []
        for rel, found in (now := left()).items():
            for function, n in found.items():
                if n > (had := listed.get(rel, {}).get(function, 0)):
                    new += [f'{rel}:{line} {function}: {part}' for line, name, part in put_together((ROOT / rel).read_text(encoding='utf-8')) if name == function][had - n:]
        for rel, had in listed.items():
            fewer += [f'{rel} {function}' for function, n in had.items() if n > now.get(rel, {}).get(function, 0)]
        self.assertEqual(new, [], HINT)
        self.assertEqual(fewer, [], 'fixed text now, moved or gone: python3 tests/test_fixed_sql.py --lower')

    def test_queries_are_fixed_text(self):
        wrong, stays, files = [], set(), 0
        for folder in FOLDERS:
            for path in sorted((ROOT / folder).rglob('*.py')):
                files += 1
                rel = path.relative_to(ROOT).as_posix()
                for line, function, part in put_together(path.read_text(encoding='utf-8')):
                    if (rel, function) in STAYS:
                        stays.add((rel, function))
                    else:
                        wrong.append(f'{rel}:{line} {function}: {part}')
        self.assertGreater(files, 20)
        self.assertEqual(wrong, [], HINT)
        self.assertEqual(set(STAYS) - stays, set(), 'fixed text now, or gone: take it out of STAYS')

    def test_a_statement_with_a_tables_name_in_it_is_written_out_where_it_is_asked(self):
        """machine/table_names.py: what a caller gives as text is in the code as it runs: put together there, the names' check would mean nothing."""
        calls = 0
        for path in [*ROOT.glob('*.py'), *(ROOT / 'machine').rglob('*.py'), *(ROOT / 'sandbox').rglob('*.py')]:
            source = path.read_text(encoding='utf-8')
            if 'table_names.sql(' not in source:
                continue
            for node in ast.walk(ast.parse(source)):
                if isinstance(node, ast.Call) and ast.unparse(node.func) == 'table_names.sql':
                    calls += 1
                    counted = path.name == 'stamps.py' and ast.unparse(node.args[1]) == 'text'  # one of stamps.COUNTED, made when it loads
                    self.assertTrue(counted or isinstance(node.args[1], ast.Constant), f'{path.name}:{node.lineno}')
        self.assertGreater(calls, 10)

    def test_a_list_of_the_other_type_than_its_column_is_seen(self):
        """tests/list_types.py, in every test: each query it reports finds no row, though the value is there."""
        db = sqlite3.connect(':memory:')
        self.addCleanup(db.close)
        self.assertIsInstance(db, list_types.Watched)  # sitecustomize.py put it there
        db.execute('CREATE TABLE t(n INTEGER,x TEXT)')
        db.execute('CREATE TABLE u(x INTEGER)')
        db.execute("INSERT INTO t VALUES(7,'7')")
        one = 'IN (SELECT value FROM json_each(?))'
        for sql, values, wrong in ((f'SELECT 1 FROM t WHERE x {one}', ('[7]',), True), (f'SELECT 1 FROM t WHERE x {one}', ('["7"]',), False),
                                   (f'SELECT 1 FROM t WHERE n {one}', ('[7]',), False), (f'SELECT 1 FROM t WHERE +n {one}', ('["7"]',), True),
                                   (f"SELECT 1 FROM t a WHERE a.n=? AND x<>'?' AND a.x {one}", (7, '[7]'), True),
                                   (f'SELECT 1 FROM t WHERE n=?2 AND x {one[:-2]}1))', ('[7]', 7), True),
                                   (f'SELECT 1 FROM t WHERE x {one[:-3]}:ids))', {'ids': '[7]'}, True),
                                   (f'SELECT 1 FROM t WHERE NOT EXISTS(SELECT 1 FROM u WHERE x {one})', ('[7]',), False)):
            with self.subTest(sql=sql, values=values):
                self.assertEqual(bool(list_types.missed(db, sql, values)), wrong)
                self.assertEqual(sqlite3.Cursor(db).execute(sql, values).fetchone() is None, wrong)

    def test_the_check_sees_each_way(self):
        def seen(body):
            return [part for _, _, part in put_together('def f(db, ids, table):\n    ' + body)]
        for body in ('db.execute(f"SELECT 1 FROM t WHERE id IN ({\',\'.join(\'?\' * len(ids))})", ids)',
                     "db.execute('SELECT 1 FROM t WHERE id IN (' + ','.join('?' for _ in ids) + ')', ids)",
                     "db.execute('SELECT 1 FROM {}'.format(table))",
                     "marks = ','.join('?' * len(ids)); db.execute(f'DELETE FROM t WHERE id IN ({marks})', ids)",
                     "db.executemany(f'UPDATE {table} SET a=?', ids)",
                     "db.execute('SELECT 1 FROM t WHERE id IN (%s)' % ','.join('?' * len(ids)), ids)",
                     "db.execute(ROWS.format(table=table))",
                     "sql = ROWS; db.execute(sql + f' AND id IN ({ids})')",
                     "return f'CREATE TRIGGER t AFTER INSERT ON {table} BEGIN SELECT 1; END'",
                     "sql, args = OPEN, []; sql = sql + f' AND id IN ({ids})'",
                     "sql = 'SELECT 1 FROM t WHERE ' + table; db.execute(sql)",
                     "where = 'a=1'; where += table; db.execute(f'SELECT 1 FROM t WHERE {where}')"):
            self.assertTrue(seen(body), body)
        for body in ("db.execute('SELECT 1 FROM t WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))",
                     "db.execute(f'SELECT 1 FROM t WHERE {OPEN} AND {states.sql(states.CLOSED)}')",
                     "db.execute('SELECT a' + (',b' if table else '') + ' FROM t')",
                     "for name in ('a', 'b'): db.execute(f'DELETE FROM {name}')",
                     "where = 'a=1' if ids else 'a=2'; db.execute(f'SELECT 1 FROM t WHERE {where}')"):
            self.assertEqual(seen(body), [], body)


if __name__ == '__main__':
    if sys.argv[1:] == ['--lower']:  # never up: a new one stays a failure
        before, now = json.loads(LEFT.read_text(encoding='utf-8')), left()
        kept = {rel: {f: min(n, now[rel][f]) for f, n in had.items() if f in now.get(rel, {})} for rel, had in before.items()}
        LEFT.write_text(json.dumps({rel: had for rel, had in kept.items() if had}, indent=1) + '\n', encoding='utf-8')
    else:
        unittest.main()
