"""The documents a message carries: links to files (Google, OneDrive and SharePoint, Notion, Dropbox, Figma) and attached
documents, read from what is stored of the message. No network, no model, no new access.

- found(): what one message carries, as doc_mentions rows. A file is one id, however it is linked. Folders are no
  document, and neither is anything in a mailing, in mail from an automatic sender (their invoices are nobody's
  document) or in mail to more than CROWD people.
- A title comes only from where one is certain: Google's and Microsoft's own mails about a file (the name is quoted in the
  subject), the address itself (Notion, Figma, Dropbox and SharePoint put it there), a file chip or a link preview
  (metadata DOCUMENTS, kept as the message comes in), a calendar invite's file, or an attachment's name. The words
  around a link are never taken for a title ("here it is"): such a document goes by its message's subject instead
  (doc_links.shared).
- who: for Google's and Microsoft's mails, the person who shared or commented, by the address they answer to, else by a
  full name exactly one person in the Graph has. Anyone else's message is its sender's, as the Graph links it."""
import hashlib
import html
import json
import re
import urllib.parse

from machine import folding, google_links, kinds, mail_senders

DOCUMENTS = 'documents'  # metadata: [{'title', 'url'}] a connector saw named on a message (a chip, a preview, a file)
LISTED = 10              # of them kept per message
CROWD = 20               # people a mail may go to and still carry somebody's document
FEW = 5                  # people the owner may send one to for it to be each one's
FILES = {'pdf', 'doc', 'docx', 'docm', 'xls', 'xlsx', 'xlsm', 'ppt', 'pptx', 'pptm', 'csv', 'odt', 'ods', 'odp', 'pages', 'numbers', 'key', 'rtf', 'txt', 'md'}
# What a program calls a file when nobody named it
UNNAMED = {'image', 'img', 'scan', 'scanned', 'document', 'doc', 'file', 'untitled', 'attachment', 'invoice', 'factuur', 'rechnung', 'facture', 'fattura',
           'factura', 'receipt', 'screenshot', 'photo', 'whatsapp', 'copy', 'new', 'at', 'pdf', 'smime', 'winmail', 'noname', 'unnamed'}
GOOGLE_MAIL = re.compile(r'(?i)^(?:drive-shares[\w-]*|comments|docs|sheets|slides|drive)-?noreply@(?:docs\.)?google\.com$|^drive-shares[\w-]*@google\.com$')
MICROSOFT_MAIL = re.compile(r'(?i)@(?:[\w-]+\.)*sharepointonline\.com$')
VIA = re.compile(r'(?<!\s)\s*\([^()]*\)\s*$')  # "Ann Example (via Google Docs)"
QUOTED = re.compile(r'["“”„«](.{1,200})["“”»]')
URL = re.compile(r'https://[^\s<>"\'`|\\]{8,2000}')
NOTION = re.compile(r'(?:^|-)([0-9a-f]{32})$')
OFFICE = {'w': 'word_page', 'x': 'sheet_file', 'p': 'slides_file', 'b': 'pdf_file'}  # a SharePoint link's letter
GOOGLE = {google_links.DOC: ('google_doc_page', 'document'), google_links.SHEETS: ('sheet_file', 'spreadsheets'), google_links.SLIDES: ('slides_file', 'presentation')}


def named(name):
    """Whether a file's name says something: more than a program's own word for it and numbers."""
    stem = re.sub(r'\.\w{1,5}$', '', str(name or ''))
    return any(len(w) > 1 and w not in UNNAMED for w in re.findall(r'[^\W\d_]+', folding.fold(stem)))


def extension(name):
    found = re.search(r'\.(\w{1,5})$', str(name or '').strip())
    return found[1].lower() if found else ''


def mark_of(name):
    """The icon a file's name gives it (todos-logos.js)."""
    ext = extension(name)
    return ('word_page' if ext in ('doc', 'docx', 'docm', 'odt', 'rtf') else 'sheet_file' if ext in ('xls', 'xlsx', 'xlsm', 'csv', 'ods')
            else 'slides_file' if ext in ('ppt', 'pptx', 'pptm', 'odp') else 'pdf_file')


def _words(slug):
    """A title out of an address: "Launch-plan" and "Launch%20plan" are Launch plan."""
    text = urllib.parse.unquote(slug).replace('+', ' ')
    return ' '.join((text if ' ' in text else text.replace('-', ' ')).split())[:200]


def _id(*parts):
    return hashlib.sha256('\n'.join(parts).encode()).hexdigest()[:32]


def linked(url):
    """(file id, title or None, icon) of one address that is a file's, else None. Google's go by google_links."""
    try:
        at = urllib.parse.urlsplit(url)
        host, path = (at.hostname or '').lower().removeprefix('www.'), at.path
    except ValueError:
        return None
    parts = [p for p in path.split('/') if p]
    asked = dict(urllib.parse.parse_qsl(at.query))
    if host.endswith('.sharepoint.com'):
        if re.fullmatch(r':[a-z]:', parts[0] if parts else ''):
            return ('ms:' + _id(host, parts[-1]), None, OFFICE[parts[0][1]]) if parts[0][1] in OFFICE and len(parts) > 2 else None
        name = asked.get('file') or (_words(parts[-1]) if parts and extension(parts[-1]) in FILES else '')
        return ('ms:' + _id(host, (asked.get('sourcedoc') or path).lower()), name[:200], mark_of(name)) if extension(name) in FILES else None
    if host == '1drv.ms':
        return ('ms:' + _id(host, parts[-1]), None, OFFICE[parts[0]]) if len(parts) > 1 and parts[0] in OFFICE else None
    if host in ('notion.so', 'app.notion.com') or host.endswith('.notion.site'):
        found = NOTION.search(parts[-1]) if parts else None
        return (found[1], _words(parts[-1][:found.start()]) or None, 'notion') if found else None
    if host == 'figma.com':
        return ('figma:' + parts[1], _words(parts[2]) if len(parts) > 2 else None, 'figma') if len(parts) > 1 and parts[0] in ('file', 'design', 'proto', 'board', 'slides', 'deck') else None
    if host == 'dropbox.com':
        name = _words(parts[-1]) if parts else ''
        key = parts[2] if parts[:2] == ['scl', 'fi'] and len(parts) > 3 else parts[1] if parts[:1] == ['s'] and len(parts) > 2 else ''
        return ('dropbox:' + key, name, 'dropbox') if key and extension(name) in FILES else None
    return None


def links(text):
    """{file id: (title or None, address, icon)} of the files a text links, in order."""
    out = {}
    for kind, file_id, _ in google_links.find(text):
        icon, path = GOOGLE.get(kind, ('googledrive', ''))
        if file_id not in out or kind != google_links.ANY:
            out[file_id] = (None, f'https://docs.google.com/{path}/d/{file_id}/edit' if path else f'https://drive.google.com/file/d/{file_id}/view', icon)
    for url in URL.findall(str(text or '')):
        url = url.rstrip('.,;:!?)*_]}')
        found = linked(url)
        if found and (found[0] not in out or found[1] and not out[found[0]][0]):
            out[found[0]] = (found[1], url, found[2])
    return out


def notice(meta):
    """(the sharer's address or '', their name) of Google's or Microsoft's own mail about a file, else None."""
    sender = mail_senders.addresses(meta.get('from'))[:1]
    if not sender or not (GOOGLE_MAIL.search(sender[0][1]) or MICROSOFT_MAIL.search(sender[0][1])):
        return None
    answers = [a for _, a in mail_senders.addresses(meta.get('reply-to')) if not mail_senders.relay(a) and not a.endswith('google.com')]
    return answers[0] if answers else '', VIA.sub('', sender[0][0]).strip()


def by_name(db, name):
    """The address of the one Graph person with exactly this full name, else ''."""
    if len(name.split()) < 2:
        return ''
    rows = db.execute("SELECT id FROM graph_nodes WHERE kind='person' AND name=? COLLATE NOCASE LIMIT 2", (name,)).fetchall()
    return rows[0][0] if len(rows) == 1 else ''


CRM_LINE = re.compile(r'(?m)^(?:To|Cc|Bcc): .*$')  # a CRM's copy of a mail starts with who it went to, a line each


def crowded(kind, meta, body=''):
    """Mail that is nobody's own: a mailing, an automatic sender's, or one to more than CROWD people."""
    if kind not in kinds.of(timeline='email'):
        return False
    sender = next((a for _, a in mail_senders.addresses(meta.get('from'))), '')
    went = max(sum(len(mail_senders.addresses(meta.get(k))) for k in ('to', 'cc', 'bcc')), len(CRM_LINE.findall(str(body or '').partition('\n\n')[0])))
    return bool(meta.get('list_unsubscribe') or meta.get('list_id') or mail_senders.automated(meta) or mail_senders.relay(sender) or set(meta.get('labels') or ()) & {'SPAM', 'TRASH', 'DRAFT', 'CATEGORY_PROMOTIONS'}
                or mail_senders.bulk(sender) or went > CROWD)


def attached(kind, body, meta):
    """The names of the documents attached to a message."""
    kept = meta.get('attachments') if isinstance(meta.get('attachments'), list) else []
    names = [a.get('name') for a in kept if isinstance(a, dict) and not a.get('url') and a.get('kind') in (None, 'file')]
    names += [d.get('title') for d in meta.get(DOCUMENTS) or () if isinstance(d, dict) and not d.get('url')]
    if kind in kinds.of(family=kinds.CHAT):  # Slack's and Teams's line for a file
        names += re.findall(r'(?m)^\[file\] (.{1,200})$', str(body or ''))
    return list(dict.fromkeys(' '.join(str(n).split())[:200] for n in names if n and extension(n) in FILES))


def found(db, kind, title, body, meta):
    """[(file id, title, address, icon, who)] of the documents a message carries (doc_mentions)."""
    meta = meta if isinstance(meta, dict) else {}
    told = notice(meta) if kind == 'gmail.message' else None
    if not told and crowded(kind, meta, body):
        return []
    out = links(f'{title or ""}\n{body or ""}')
    seen = [d for d in meta.get(DOCUMENTS) or () if isinstance(d, dict) and d.get('url')]
    seen += [a for a in meta.get('attachments') or () if isinstance(a, dict) and a.get('url')] if kind == 'calendar.event' else []
    for d in seen:  # a chip, a preview or an invite's file: the address with its real name
        for file_id, (own, url, icon) in links(str(d['url'])).items():
            out[file_id] = (' '.join(str(d.get('title') or '').split())[:200] or own, url, icon)
    if told:
        address, name = told
        who = 'email:' + address if address else by_name(db, name)
        quoted = QUOTED.search(str(title or ''))
        first = next(iter(out), None)  # the file it is about comes first; the rest is the mail's own footer
        return [(first, quoted[1].strip() if quoted else out[first][0], out[first][1], out[first][2], who or None)] if first else []
    rows = [(f, t, url, icon, None) for f, (t, url, icon) in out.items()]
    return rows + [(f'file:{n}', name, None, mark_of(name), None) for n, name in enumerate(attached(kind, body, meta)) if name not in {t for t, *_ in out.values()}]


CHIP = re.compile(r'<a\b([^<>]{1,4000})>(.{0,3000}?)</a', re.I | re.S)
CHIP_MARK = re.compile(r'(?i)\bOWA\w*Link|\bgmail_chip|data-smartmail|<img\b')


def chips(value):
    """[{'title', 'url'}] of the files an HTML message shows as a chip (an icon with the file's name) or by a file name:
    kept as the message comes in, since its text no longer says which words were the name."""
    out = {}
    for m in CHIP.finditer(str(value or '')[:1_000_000]):
        href = google_links.HREF.search(m[1])
        url = html.unescape(next((g for g in href.groups() if g), '')) if href else ''
        file_id = next(iter(links(url)), None) if url.startswith('https://') else None
        if not file_id or file_id in out:
            continue
        label = ' '.join(html.unescape(re.sub(r'<[^>]*>', ' ', m[2])).split())
        if label and not label.startswith('http') and (extension(label) in FILES or CHIP_MARK.search(m[0])):
            out[file_id] = {'title': label[:200], 'url': links(url)[file_id][1]}
        if len(out) >= LISTED:
            break
    return list(out.values())


def slack_named(message):
    """The same for a Slack message: its previews of links and its files, by name."""
    out = []
    for a in message.get('attachments') or () if isinstance(message.get('attachments'), list) else ():
        url, title = (a.get('from_url') or a.get('title_link') or a.get('original_url'), a.get('title')) if isinstance(a, dict) else (None, None)
        if isinstance(url, str) and isinstance(title, str) and links(url):
            out.append({'title': title[:200], 'url': url[:2000]})
    for f in message.get('files') or () if isinstance(message.get('files'), list) else ():
        if not isinstance(f, dict):
            continue
        name, url = f.get('title') if f.get('is_external') else f.get('name') or f.get('title'), f.get('external_url') or f.get('url_private')
        if isinstance(name, str) and isinstance(url, str) and links(url):
            out.append({'title': name[:200], 'url': url[:2000]})
        elif isinstance(name, str) and extension(name) in FILES:
            out.append({'title': name[:200]})
    return out[:LISTED]


def loads(value):
    return json.loads(value or '{}') if isinstance(value, str) else value or {}
