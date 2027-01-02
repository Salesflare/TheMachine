"""What a file says of a matter in the look back, where its message says nothing ("here you go"): how its text begins, when The Machine has read it
already, and which messages a file's name or text ties to a matter. What files there are is machine/store/came_with.py's to say. Plain code, reads only
what is kept: no file is opened and no model asked."""
from __future__ import annotations

import json

from machine.search import attachment_passages

INSIDE = 'file_begins'   # in a row's metadata, only in memory
BEGINS = 160             # characters of a file's text
FOUND = 12               # parts of files looked through for one matter
SCAN = 1500              # of the newest messages, whose files' names are read
NAMES_IN = ('gmail.message', 'imessage.message', 'linkedin.message')  # where a file's name is kept beside the message and not in its text, so no search has it
FIRST = ('SELECT p.event_id,p.text FROM doc_passages p WHERE p.seq=(SELECT min(seq) FROM doc_passages WHERE event_id=p.event_id) AND p.event_id IN (SELECT value FROM json_each(?))')
NEWEST = ('SELECT id,kind,metadata FROM events WHERE account_id=? AND occurred_at>? AND occurred_at<=? AND deleted=0 AND (side IS NULL OR side=?) ORDER BY occurred_at DESC LIMIT ?')


def opened(db, rows, refused=None):
    """The rows (dicts), mails with how the text of their file begins. refused(row): why words may not be shown, asked about the file's text as if it were the mail's."""
    mails = [r['id'] for r in rows if r['kind'] in attachment_passages.KINDS]
    begins = {r['event_id']: ' '.join(str(r['text'] or '').split())[:BEGINS] for r in db.execute(FIRST, (json.dumps(mails),))} if mails else {}
    return [r if not begins.get(r['id']) or refused and refused({**r, 'body': begins[r['id']]}) else
            {**r, 'metadata': json.dumps({**json.loads(r['metadata'] or '{}'), INSIDE: begins[r['id']]}, ensure_ascii=False)} for r in rows]


def tied(db, accounts, area, since, until, words, shared, scan=True):
    """{message id: the words of the matter that one of its files has in its name or its text}. shared(words, text): which of the words a text has.
    scan: looks at the newest messages' names too, for files that were never read."""
    words, out = [w for w in words if len(w) > 4 and not w.isdigit()], {}
    if not words or not accounts:
        return out
    for p in attachment_passages.search(db, sorted(accounts), ' '.join(words), FOUND):
        out.setdefault(p['event_id'], set()).update(shared(words, f"{p['head']}\n{p['text']}"))
    for account in sorted(accounts) if scan else ():
        for r in db.execute(NEWEST, (account, since, until, area, SCAN)):
            if r['kind'] not in NAMES_IN:
                break  # another kind of connection: its messages have the names in their text, or none
            names = ' '.join(str(a.get('name') or '') for a in json.loads(r['metadata'] or '{}').get('attachments') or () if isinstance(a, dict))
            if names and (there := shared(words, names.replace('_', ' '))):
                out.setdefault(r['id'], set()).update(there)
    return {i: there for i, there in out.items() if there}
