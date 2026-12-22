"""Made-up mail in the Gmail API's shape, seeded: ordinary replies, newsletters, Outlook and Gmail HTML with quotes, forwards,
and on purpose broken and odd ones. Nobody real, no real text. `mail(n)` is the same for the same n and seed, everywhere."""
import base64
import datetime as dt
import random

START = dt.datetime(2026, 12, 1, 9, tzinfo=dt.timezone.utc)
SYL = ('ba be bi bo bu da de di do du fa fe fi ga ge go ha he hi ka ke ki ko la le li lo ma me mi mo na ne no pa pe pi po ra re ri ro '
       'sa se si so ta te ti to va ve vi vo wa we za ze').split()
_words = random.Random(7)
WORDS = sorted({''.join(_words.choice(SYL) for _ in range(_words.choice((1, 2, 2, 3, 3, 4)))) for _ in range(9000)})
_words.shuffle(WORDS)
FIRST = 'Ana Bo Cleo Dirk Eva Finn Gus Hana Ivo Juna Kai Lena Milo Nora Otis Pia Quin Rosa Sven Tess'.split()
LAST = 'Ab Berg Cole Dahl Egger Frost Gray Holm Ibsen Jansson Klein Lind Moss Nagel Olsen'.split()
OTHER = ('Привет, вот цифры за квартал. ', 'こんにちは、資料を送ります。', 'مرحبا، هذه الأرقام. ', 'Größe, façade, naïve, smørrebrød. ', '👍🏽 🎉 ', 'e\u0301 a\u030a ')


def words(r, n):
    top = len(WORDS)
    return ' '.join(WORDS[min(top - 1, int(top * r.random() ** 3))] for _ in range(n))


def prose(r, n):
    out = []
    while n > 0:
        k = min(n, r.randint(5, 18))
        out.append(words(r, k).capitalize() + '. ')
        n -= k
    if r.random() < .15:
        out.insert(r.randrange(len(out) + 1), r.choice(OTHER))
    return ''.join(out).strip()


def lines(text, width=76):
    out, line = [], ''
    for w in text.split(' '):
        if len(line) + len(w) >= width:
            out.append(line)
            line = ''
        line = (line + ' ' + w).strip()
    return '\n'.join([*out, line])


def person(r):
    f, l = r.choice(FIRST), r.choice(LAST)
    return f'{f} {l}', f'{f}.{l}{r.randrange(9)}@example.org'.lower()


def b64(data):
    return base64.urlsafe_b64encode(data if isinstance(data, bytes) else data.encode('utf-8', 'surrogatepass')).decode().rstrip('=')


def part(kind, data, **more):
    return {'mimeType': kind, 'headers': more.pop('headers', []), 'body': {'data': b64(data)}, **more}


def said(at, name, address):
    return f'On {at:%a, %d %b %Y at %H:%M}, {name} <{address}> wrote:'


def thread_text(r, at, depth):
    text = lines(prose(r, r.randint(15, 160)))
    if depth:
        name, address = person(r)
        under = thread_text(r, at - dt.timedelta(hours=r.randint(1, 60)), depth - 1)
        text += '\n\n' + said(at, name, address) + '\n' + '\n'.join('> ' + x for x in under.split('\n'))
    return text


def thread_html(r, at, depth, outlook=False):
    text = ''.join(f'<p class="MsoNormal" style="margin:0">{prose(r, r.randint(8, 60))}</p><div><br></div>' for _ in range(r.randint(1, 4)))
    if depth:
        name, address = person(r)
        under = thread_html(r, at - dt.timedelta(hours=r.randint(1, 60)), depth - 1, outlook)
        if outlook:
            text += (f'<div id="divRplyFwdMsg"><b>From:</b> {name} &lt;{address}&gt;<br><b>Sent:</b> {at:%d %B %Y %H:%M}<br>'
                     f'<b>To:</b> owner@example.com<br><b>Subject:</b> Re: x</div>{under}')
        else:
            text += (f'<div class="gmail_quote"><div class="gmail_attr">{said(at, name, address).replace("<", "&lt;").replace(">", "&gt;")}</div>'
                     f'<blockquote class="gmail_quote" style="margin:0 0 0 .8ex">{under}</blockquote></div>')
    return text


def newsletter(r):
    rows = []
    for _ in range(r.randint(20, 90)):
        rows.append('<tr><td style="padding:0 24px;font-family:Arial,sans-serif;font-size:14px;color:#333333" align="left">'
                    f'<a href="https://click.example.net/{r.getrandbits(400):x}"><img src="https://img.example.net/{r.getrandbits(100):x}.png" width="600"></a>'
                    f'<p style="margin:0 0 12px">{prose(r, r.randint(5, 45))}&nbsp;&zwnj;\u200c\u034f</p></td></tr>')
    css = '\n'.join(f'.c{i}{{padding:{i}px;color:#{i:06x}}}' for i in range(r.randint(50, 400)))
    return f'<html><head><style>{css}</style></head><body><table width="100%">{"".join(rows)}</table></body></html>'


def broken(r, at):
    """One odd mail's payload parts: (mimeType, parts or body, subject)."""
    kind = r.randrange(14)
    text = thread_text(r, at, 1)
    if kind == 0:
        return part('text/plain', text.encode('utf-16')), 'utf-16 bytes'
    if kind == 1:
        return part('text/html', '<div>' * 3000 + text + '</b></i>' * 500), 'deep and unclosed'
    if kind == 2:
        return part('text/plain', 'x\x00y\x00' + text + '\x1f\x85\u2028end'), 'control characters'
    if kind == 3:
        return part('text/plain', bytes(r.getrandbits(8) for _ in range(4000))), 'random bytes'
    if kind == 4:
        return {'mimeType': 'multipart/mixed', 'parts': []}, 'no parts'
    if kind == 5:
        return part('text/plain', ''), ''
    if kind == 6:
        node = part('text/plain', text)
        for _ in range(1500):
            node = {'mimeType': 'multipart/mixed', 'parts': [node]}
        return node, 'nested 1500 deep'
    if kind == 7:
        return part('text/plain', '\n'.join('>' * (n % 60) + ' ' + words(r, 6) for n in range(2500))), 'Re: many quotes'
    if kind == 8:
        return part('text/plain', 'a' * 30000 + ' ' + text), 'one word of 30,000 letters'
    if kind == 9:
        return part('text/html', '<html><body><p>unfinished <a href="x' + text), 'cut in a tag'
    if kind == 10:
        return part('text/plain', '\r\n\r\n'.join(f'From: {person(r)[1]}\r\nSent: 12 May 2026 10:0{n % 10}\r\nTo: x\r\nSubject: y' for n in range(200))), 'Re: headers only'
    if kind == 11:
        return {'mimeType': 'multipart/encrypted', 'parts': [part('application/pgp-encrypted', 'Version: 1')]}, 'sealed by its sender'
    if kind == 12:
        return part('text/html', '&#0;&#xD800;&#99999999;&amp;&bogus; ' + thread_html(r, at, 2)), 'bad entities'
    return part('text/plain', ''.join(chr(c) for c in (r.randrange(0x20, 0x2FFF) for _ in range(6000)) if not 0xD800 <= c < 0xE000)), 'odd letters'


def mail(n, seed=1, odd=.02):
    r = random.Random(seed * 1_000_003 + n)
    at = START - dt.timedelta(minutes=17 * n + r.randrange(17))
    name, address = person(r)
    subject = words(r, r.randint(2, 9)).capitalize()
    roll, depth = r.random(), r.choice((0, 0, 1, 1, 2, 3, 6))
    labels, prefix = ['INBOX'], 'Re: ' if depth else ''
    if roll < odd:
        payload, subject = broken(r, at)
        prefix = ''
    elif roll < .35:
        html = newsletter(r)
        address, labels = f'news{r.randrange(200)}@list.example.net', ['CATEGORY_PROMOTIONS', 'INBOX']
        payload = {'mimeType': 'multipart/alternative', 'parts': [part('text/plain', lines(prose(r, 200))), part('text/html', html)]}
        prefix = ''
    elif roll < .55:
        payload = part('text/plain', thread_text(r, at, depth))
    elif roll < .85:
        payload = {'mimeType': 'multipart/alternative',
                   'parts': [part('text/plain', thread_text(r, at, depth)), part('text/html', thread_html(r, at, depth))]}
    else:
        payload = {'mimeType': 'multipart/mixed', 'parts': [
            part('text/html', thread_html(r, at, depth, outlook=True)),
            {'mimeType': 'application/pdf', 'filename': 'report.pdf', 'headers': [], 'body': {'attachmentId': 'a1', 'size': 90000}}]}
    if r.random() < .2:
        name, address, labels = 'The Owner', 'owner@example.com', ['SENT']
    payload = {**payload, 'headers': [*payload.get('headers', []), *({'name': k, 'value': v} for k, v in (
        ('From', f'{name} <{address}>'), ('To', 'The Owner <owner@example.com>' if labels != ['SENT'] else 'Ana Berg <ana.berg1@example.org>'),
        ('Subject', prefix + subject), ('Date', f'{at:%a, %d %b %Y %H:%M:%S +0000}'), ('Message-ID', f'<{n}.{seed}@example.org>'),
        ('In-Reply-To', f'<{n + 3}.{seed}@example.org>'), ('Received', 'from a by b; ' + 'x' * 180), ('DKIM-Signature', 'v=1; b=' + 'k' * 300)))]}
    return {'id': f'm{seed}-{n}', 'threadId': f't{seed}-{n // 3}', 'internalDate': str(int(at.timestamp() * 1000)), 'labelIds': labels,
            'snippet': words(r, 20), 'payload': payload}
