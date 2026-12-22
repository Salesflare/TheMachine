"""The fast header path against Python's own parser (mail_senders.addresses) on made-up lines, ordinary and broken:
python3 bench/graph/headers_same.py [COUNT]. With the Rust module built, its path too."""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402

stores.ready('/tmp')
import mail_senders  # noqa: E402
import onepass  # noqa: E402

rnd = random.Random(5)
PIECES = ['Ann', 'Lee', 'J.', "O'Neil", 'Zoë', 'Доктор', 'さくら', ' ', ' ', '  ', ', ', ',', '<', '>', '@', 'a@b.example', 'X.Y@B.Example', '<ann.lee@co1.example>', ' <bo@x.example>',
          '"', '\\', '(', ')', '(work)', ':', ';', '[', ']', '.', '..', '-', '=?utf-8?q?Ann?=', '\t', '\r\n ', '\u00a0', 'undisclosed-recipients:;', '"Lee, Ann" <a@b.example>', 'İ@x.example',
          'a.@b.example', '.a@b.example', 'a@b', 'a@b..c', "d'e@f.example", 'a+tag=x@b.example', '|', '/', '&', '😀']


def line():
    if rnd.random() < 0.4:  # ordinary
        return ', '.join(rnd.choice(('{0} <{1}>', '{1}')).format(' '.join(rnd.choices(PIECES[:7], k=rnd.randint(1, 3))), f'{rnd.choice("abc")}.x{rnd.randrange(99)}@Co{rnd.randrange(9)}.example')
                         for _ in range(rnd.randint(1, 4)))
    return ''.join(rnd.choices(PIECES, k=rnd.randint(1, 9)))


try:
    import rust_kernel
    kernel = rust_kernel.make(None, type('Owner', (), {'mail_primaries': ()})())[0]
except ImportError:
    kernel = None
count, fast, bad = int(sys.argv[1]) if len(sys.argv) > 1 else 300_000, onepass.fast_addresses(), 0
quick = 0
for _ in range(count):
    text = line()
    want = mail_senders.addresses(text)
    quick += all(onepass.entry(one) for one in text.split(', '))
    if fast(text) != want or kernel and kernel.addresses(text) != want:
        bad += 1
        if bad < 10:
            print(repr(text), fast(text), want)
print(f'{count} lines, {quick} by the fast path, {bad} differ')
raise SystemExit(bool(bad))
