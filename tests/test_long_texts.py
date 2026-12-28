"""Long texts are read fast: a pattern's time grows with the text, not with its square.

Every regular expression in the app is tried on long runs of its own characters. The ones in slow_patterns.txt are known
to be slow there and see short values only. A new one belongs there only if that's true for it too; else write it so a
match can start in one place only (a lookbehind before a word), or give a repeat an upper size."""
import ast
import collections
import os
from pathlib import Path
import re
import sys
import time
import unittest
import warnings

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from machine.routines import mail_cleanup  # noqa: E402
from machine import mail_senders  # noqa: E402
from machine.meetings import bookings  # noqa: E402
from machine.text import without_tags  # noqa: E402

KNOWN = ROOT / 'tests' / 'slow_patterns.txt'
SKIP = {'tests', 'bench', 'node_modules', 'scripts', 'engine', 'evals'}
FLAGS_AT = {'compile': 1, 'search': 2, 'match': 2, 'fullmatch': 2, 'findall': 2, 'finditer': 2, 'split': 3, 'sub': 4, 'subn': 4}
RUNS = ('a', ' ', '\n', '@', 'a@', 'a.', '<', '[', '"', '1', '-', '> ', ' \n')


def written(node, names):
    """A pattern as the code spells it: a string, strings put together, or a module's own name for one. None: not known."""
    if isinstance(node, ast.Constant):
        return node.value if isinstance(node.value, str) else None
    if isinstance(node, ast.Name):
        return names.get(node.id)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        parts = [written(node.left, names), written(node.right, names)]
    elif isinstance(node, ast.JoinedStr):
        parts = [written(v.value if isinstance(v, ast.FormattedValue) else v, names) for v in node.values]
    else:
        return None
    return None if None in parts else ''.join(parts)


def flags(node):
    if isinstance(node, ast.BinOp):
        return flags(node.left) | flags(node.right)
    return int(getattr(re, node.attr, 0)) if isinstance(node, ast.Attribute) else 0


def patterns():
    """{(pattern, flags, whole): 'file:line'}; whole: match and fullmatch start at the text's start only."""
    found = {}
    for folder, folders, files in os.walk(ROOT):
        folders[:] = [f for f in folders if f not in SKIP and not f.startswith('.')]
        for path in (Path(folder, f) for f in files if f.endswith('.py')):
            tree, names = ast.parse(path.read_text(encoding='utf-8')), {}
            for n in tree.body:
                if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and (text := written(n.value, names)) is not None:
                    names[n.targets[0].id] = text
            for n in ast.walk(tree):
                if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name)
                        and n.func.value.id == 're' and n.func.attr in FLAGS_AT and n.args and (text := written(n.args[0], names)) is not None):
                    at = FLAGS_AT[n.func.attr]
                    flag = next((k.value for k in n.keywords if k.arg == 'flags'), n.args[at] if len(n.args) > at else None)
                    found.setdefault((text, flags(flag), n.func.attr in ('match', 'fullmatch')), f'{path.relative_to(ROOT)}:{n.lineno}')
    return found


def pieces(tree):
    """(words, single characters) a pattern is made of, and whether it repeats anything without end."""
    words, chars, run, endless = [], [], '', False
    for op, av in tree:
        name = str(op)
        if name == 'LITERAL':
            run += chr(av)
            continue
        words, run = [*words, run], ''
        inner = ()
        if name == 'IN':
            kept = [chr(v if str(o) == 'LITERAL' else v[0]) for o, v in av if str(o) in ('LITERAL', 'RANGE')]
            chars += [c for c in 'a1 .' if c not in kept][:2] if str(av[0][0]) == 'NEGATE' else kept[:3]
        elif name in ('MAX_REPEAT', 'MIN_REPEAT', 'POSSESSIVE_REPEAT'):
            endless, inner = endless or av[1] > 1000, (av[2],)
        elif name == 'SUBPATTERN':
            inner = (av[3],)
        elif name == 'BRANCH':
            inner = av[1]
        elif name in ('ASSERT', 'ASSERT_NOT'):
            inner = (av[1],)
        elif name == 'ATOMIC_GROUP':
            inner = (av,)
        for part in inner:
            w, c, e = pieces(part)
            words, chars, endless = words + w, chars + c, endless or e
    return [w for w in dict.fromkeys([*words, run]) if w], list(dict.fromkeys(chars)), endless


def took(read, text):
    began = time.thread_time()
    read(text)
    return time.thread_time() - began


def grows(read, make, least=.012):
    """Whether four times the text takes much more than four times as long. least: the seconds that count as slow."""
    if took(read, make(1000)) > .05 and min(took(read, make(1000)) for _ in range(3)) > .05:
        return True
    if took(read, make(4000)) < least:
        return False
    for _ in range(3):  # a slow pattern is slow each time, a computer busy with other tests only now and then
        long = min(took(read, make(4000)) for _ in range(3))
        if long <= least or long <= 8 * max(min(took(read, make(1000)) for _ in range(3)), 1e-5):
            return False
    return True


def slow(text, flag, whole, least=.012):
    """The run a pattern is slow on, or None."""
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        pattern = re.compile(text, flag)
        words, chars, endless = pieces(re._parser.parse(text, flag))
    if not endless:
        return None
    read = pattern.match if whole else lambda s: collections.deque(pattern.finditer(s), 0)
    words, chars = words[:4], list(dict.fromkeys([*chars, *(w[0] for w in words)]))[:5]
    runs = dict.fromkeys([*RUNS, *words, *chars, *(a + b for a in chars for b in chars if a != b), *(w + c for w in words[:2] for c in chars[:3])])
    for unit in runs:
        for start in ('', *words[:2]):
            make = lambda n: start + unit * (n // len(unit)) + '\x01'
            if grows(read, make, least):
                return start, unit
    return None


class LongTexts(unittest.TestCase):
    def test_no_new_pattern_is_slow_on_long_texts(self):
        known = set(KNOWN.read_text(encoding='utf-8').splitlines())
        bad = [f'{where} {key[0]!r} on {found}' for key, where in patterns().items() if repr(key[0]) not in known and (found := slow(*key))]
        self.assertEqual(bad, [], 'slow on long texts; see the top of this file')

    def test_the_guard_sees_a_slow_pattern(self):
        self.assertTrue(slow(r'\w+@\w+', 0, False))
        self.assertFalse(slow(r'(?<!\w)\w+@\w+', 0, False))

    def test_tags_links_and_senders_in_long_texts(self):
        for name, read, unit in (('tags', without_tags, '<'), ('open links', lambda t: list(mail_cleanup._links(t)), '<a '),
                                 ('links without an end', lambda t: list(mail_cleanup._links(t)), '<a href="x">'),
                                 ('scripts', bookings._json_ld, '<script '),
                                 ('quoted name', mail_senders.header_address, '\\"')):
            with self.subTest(name):
                self.assertFalse(grows(read, lambda n: unit * (n // len(unit))))

    def test_tags_and_links_read_the_same(self):
        self.assertEqual(without_tags('<p>Hi <b class="x">Ann</b> 1 < 2'), ' Hi  Ann  1 < 2')
        self.assertEqual(without_tags('a<br>b', ''), 'ab')
        self.assertEqual(without_tags(None), '')
        page = '<a name="top"><A class="b" HREF = "https://x.com/1" id="c">One <b>more</b></A> <a href=\'https://x.com/2\'>Two</a> <a href="https://x.com/3">open'
        self.assertEqual(list(mail_cleanup._links(page)), [('https://x.com/1', 'One <b>more</b>'), ('https://x.com/2', 'Two')])

    def test_booking_blocks_read_the_same(self):
        page = '<script>var a = 1</script><SCRIPT id=x type="application/ld+json">{"a": 1}</script ><script type=application/ld+json>{"b": 2}</script><script type="application/ld+json">open'
        self.assertEqual(bookings._json_ld(page), ['{"a": 1}', '{"b": 2}'])

    def test_the_sender_beside_a_name_that_never_closes(self):
        self.assertEqual(mail_senders.header_address('"b@x.com via Docs <ann@y.com>'), 'ann@y.com')


if __name__ == '__main__':
    if sys.argv[1:] == ['--list']:  # writes the known list again, with those near the limit too
        KNOWN.write_text('\n'.join(sorted({repr(k[0]) for k in patterns() if slow(*k, least=.003)})) + '\n', encoding='utf-8')
    else:
        unittest.main()
