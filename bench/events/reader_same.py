"""Whether the fast readers give exactly what _Lines gives, and what each costs: reader_same.py [mails] [random texts]"""
from pathlib import Path
import random
import statistics
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(Path(__file__).parent)]
import fast_lines  # noqa: E402
import mails  # noqa: E402
from machine import mail_quotes as mq, text  # noqa: E402
try:
    import mail_reader_rs
except ImportError:
    mail_reader_rs = None

MAILS, RANDOM = (int(sys.argv[1]) if len(sys.argv) > 1 else 2000), (int(sys.argv[2]) if len(sys.argv) > 2 else 200_000)
PIECES = ('<p>', '</p>', '<div>', '</div>', '<br>', '<br/>', '<BR />', '<p style="margin:0">', "<p style='margin-top:0;margin-bottom:12px'>", '<blockquote type="cite">',
          '<blockquote>', '</blockquote>', '<div class="gmail_quote">', '<div class="x_gmail_quote gmail_quote_container">', '<div id="divRplyFwdMsg">', '<div id=appendonsend>',
          '<div class=yahoo_quoted>', '<table>', '<tr>', '<td>', '</td>', '</tr>', '</table>', '<img src="a.png">', '<hr>', '<style>p{a:b}</style>', '<script>if (a<b) x()</script>',
          '<!-- c -->', '<!--[if mso]><p>x</p><![endif]-->', '<!DOCTYPE html>', '<li>', '</li>', '<a href="https://x.com/?a=1&amp;b=2">', '</a>', 'On Mon, Ann wrote:', 'Hello', ' ', '\n',
          '\r\n', '\t', '&nbsp;', '&amp;', '&eacute;', '&#8217;', '&#x1F600;', 'caf\u00e9', '\u2028', '\x1c', '\u00a0', '\U0001f600', 'x > y', '> old',
          '<', '>', '&', '&am', '<p', '</p', '<!--', '-->', '--', '<![if !mso]>', '<?xml version="1.0"?>', '<o:p>', '</o:p>', '</>', '< p>', '<p a="1>', '<p a=b/>', '<div class=\'a" id="b\'>',
          '</script>', '<style>', '<script/>', '<p style="MARGIN: 0 0 1em 0 !important">', '<br clear="all"><div>', '<\u00e9>', '<div\x0cid=x>', '<div ID="X_x_AppendOnSend">', '<p class>', '<p =>', '\x00')


def reference(value, mail=True):
    reader = mq._Lines(mail=mail)
    return reader.read(value), reader.kinds, reader.starts


def rust(value, mail=True):
    found = mail_reader_rs.read(value, mail)
    if found is None:
        return *reference(value, mail), False
    lines, kinds, starts = found
    return [{'text': t, 'in': i, 'at': a, 'soft': s, 'space': g} for t, i, a, s, g in lines], kinds, starts, True


def main():
    parts = [h for n in range(MAILS) for _, found in text.body_parts(mails.mail(n, 5)['payload']) for h in found]
    size = sum(map(len, parts))
    print(f'Python {sys.version.split()[0]}; {len(parts)} HTML parts of {MAILS} made-up mails, {size / len(parts) / 1000:.1f} KB each')
    readers = {'fast Python': fast_lines.read, **({'Rust': rust} if mail_reader_rs else {})}
    draw = random.Random(3)
    texts = [''.join(draw.choice(PIECES[:50] if k % 2 else PIECES) for _ in range(draw.randint(1, 25))) for k in range(RANDOM)]
    for name, read in readers.items():
        wrong = fast = 0
        for k, value in enumerate([*parts, *texts]):
            mail = k % 5 != 0
            *found, quick = read(value, mail)
            fast += quick
            if tuple(found) != reference(value, mail):
                wrong += 1
                if wrong < 4:
                    print('  DIFFERS', repr(value[:300]))
        odd = sum(not read(value)[-1] for value in parts)
        print(f'{name}: {wrong} of {len(parts) + len(texts)} differ; {odd} of the {len(parts)} mail parts and {len(parts) + len(texts) - fast - odd} of the {len(texts)} random texts went to today\'s reader')
    for name, read in {'today': reference, **readers}.items():
        runs = []
        for _ in range(7):
            began = time.thread_time()
            for value in parts:
                read(value)
            runs.append((time.thread_time() - began) / len(parts) * 1000)
        print(f'{name}: {statistics.median(runs):.3f} ms CPU per part ({min(runs):.3f} to {max(runs):.3f})')


main()
