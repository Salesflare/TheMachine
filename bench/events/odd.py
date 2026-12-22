"""CPU time of reading odd mails as they grow, with the app's own code: a step whose time grows with the square of the size
shows a ratio near 4 per doubling. python3 bench/events/odd.py"""
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(Path(__file__).parent)]
import mails  # noqa: E402
from machine.sources import gmail  # noqa: E402

ACCOUNT = {'id': 'work', 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Example'}
SHAPES = {
    'one long word': lambda n: ('text/plain', 'a' * n),
    'long word after a label': lambda n: ('text/plain', 'On 12 May 2026 at 10:00\nFrom: ' + 'a' * n + '\nSent: 12 May 2026 10:00\nTo: x\nSubject: y\n\nhi'),
    'quote marks only': lambda n: ('text/plain', '>\n' * (n // 2)),
    'quote, text, quote': lambda n: ('text/plain', '> a\nb\n' * (n // 6)),
    'dashes': lambda n: ('text/plain', '-' * n),
    'spaces': lambda n: ('text/plain', 'a' + ' ' * n + 'b'),
    'blank lines': lambda n: ('text/plain', 'a' + '\n' * n + '> b'),
    'colons': lambda n: ('text/plain', 'a: b\n' * (n // 5)),
    'open divs': lambda n: ('text/html', '<div>' * (n // 5) + 'x'),
    'open divs, stray ends': lambda n: ('text/html', '<div>' * (n // 10) + '</p>' * (n // 10) + 'x'),
    'nested quotes': lambda n: ('text/html', '<blockquote type="cite">x' * (n // 25)),
    'open angle brackets': lambda n: ('text/html', '<' * n),
    'unfinished tag': lambda n: ('text/html', '<p>x</p><a href="' + 'a' * n),
    'unfinished comment': lambda n: ('text/html', '<!-- ' * (n // 5)),
    'ampersands': lambda n: ('text/html', '&' * n),
    'addresses': lambda n: ('text/plain', 'a@b.co ' * (n // 7) + 'wrote:\n> hi\n> there'),
}


def took(shape, size):
    kind, text = SHAPES[shape](size)
    raw = mails.mail(1)
    raw['payload'] = {**mails.part(kind, text), 'headers': [{'name': 'Subject', 'value': 'Re: numbers'}, {'name': 'From', 'value': 'a@example.org'},
                                                           {'name': 'To', 'value': 'owner@example.com'}]}
    began = time.process_time()
    gmail.message_event(ACCOUNT, raw)
    return time.process_time() - began


for shape in SHAPES:
    times, size = [], 10_000
    while size <= 640_000 and (not times or times[-1] < 4):
        times.append(took(shape, size))
        size *= 2
    print(f'{shape:26}', ' '.join(f'{t * 1000:9.1f}' for t in times), f'  last ratio {times[-1] / max(times[-2], 1e-4):.1f}' if len(times) > 1 else '', flush=True)
