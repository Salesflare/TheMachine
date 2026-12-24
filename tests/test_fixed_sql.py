"""A query is fixed text: what differs is a value beside it, and a list is one JSON value (json_each). So nobody has to
work out, at the query, whether something a person, a message or a model wrote can end up in it; a security scan can't
either, and held a release for it.

One trap: json_each gives a number as a number, and SQLite never matches that to a TEXT column (WHERE source_id IN
(SELECT value FROM json_each('[7]')) misses '7', where IN (?) with 7 found it). So a list for a TEXT column holds text:
json.dumps([str(i) for i in ids]) wherever an id could be a number. FOLDERS are the ones checked so far; a folder joins once its queries are fixed text."""
import ast
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SQL = re.compile(r'\s*\(?\s*(?:SELECT|INSERT|UPDATE|DELETE|REPLACE|WITH)\s', re.I)
HINT = 'write the query as fixed text: IN (SELECT value FROM json_each(?)) with json.dumps(list) for a list'

FOLDERS = (
    'machine/chat_stores',
    'machine/people',
    'machine/routines',
    'machine/sending',
)
# The few that stay put together, each with why: {(file, function): reason}
STAYS = {
    ('machine/people/crm.py', 'page_rows'): "a Graph list's own condition and order, with one fixed line per filter that is asked: a fixed query "
                                            'with every filter in it would read each list without its index',
}


def pieces(node):
    """What a string is put together from: an f-string's, a sum's or a .format()'s parts; else the node itself."""
    if isinstance(node, ast.JoinedStr):
        for v in node.values:
            yield from pieces(v.value if isinstance(v, ast.FormattedValue) else v)
    elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        yield from pieces(node.left)
        yield from pieces(node.right)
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
    """[(line, function, part)] for the queries in this source with a part that isn't the code's own text."""
    out = []

    def look(node, function, names):
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                look(child, child.name, {**names, **set_names(child)})
                continue
            if isinstance(child, (ast.JoinedStr, ast.BinOp, ast.Call)):
                parts = list(pieces(child))
                if parts != [child] and isinstance(parts[0], ast.Constant) and isinstance(parts[0].value, str) and SQL.match(parts[0].value):
                    out.extend((child.lineno, function, ast.unparse(p)) for p in parts if not fixed(p, names))
                    continue
            look(child, function, names)
    tree = ast.parse(source)
    look(tree, '', {})
    return out


class FixedSql(unittest.TestCase):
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

    def test_the_check_sees_each_way(self):
        def seen(body):
            return [part for _, _, part in put_together('def f(db, ids, table):\n    ' + body)]
        for body in ('db.execute(f"SELECT 1 FROM t WHERE id IN ({\',\'.join(\'?\' * len(ids))})", ids)',
                     "db.execute('SELECT 1 FROM t WHERE id IN (' + ','.join('?' for _ in ids) + ')', ids)",
                     "db.execute('SELECT 1 FROM {}'.format(table))",
                     "marks = ','.join('?' * len(ids)); db.execute(f'DELETE FROM t WHERE id IN ({marks})', ids)",
                     "db.executemany(f'UPDATE {table} SET a=?', ids)",
                     "sql = 'SELECT 1 FROM t WHERE ' + table; db.execute(sql)",
                     "where = 'a=1'; where += table; db.execute(f'SELECT 1 FROM t WHERE {where}')"):
            self.assertEqual(len(seen(body)), 1, body)
        for body in ("db.execute('SELECT 1 FROM t WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))",
                     "db.execute(f'SELECT 1 FROM t WHERE {OPEN} AND {states.sql(states.CLOSED)}')",
                     "db.execute('SELECT a' + (',b' if table else '') + ' FROM t')",
                     "for name in ('a', 'b'): db.execute(f'DELETE FROM {name}')",
                     "where = 'a=1' if ids else 'a=2'; db.execute(f'SELECT 1 FROM t WHERE {where}')"):
            self.assertEqual(seen(body), [], body)


if __name__ == '__main__':
    unittest.main()
