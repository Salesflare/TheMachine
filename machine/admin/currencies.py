"""The currency of the country the owner lives in, and the amounts read before it counted, put right (flag `admin`).

A paper keeps the currency it was read with. One of another country than the owner's is held against its mail once more (checks.vouched), without a
model: a seller's own country no longer makes "$" a Canadian dollar, nor does "Fr." beside a date make Swiss francs. In small steps, once per VERSION."""
import json

from machine import phone_numbers
from machine.admin import papers
from machine.admin.checks import SHARED, Text, paid_in

VERSION = '1'
MARK = 'currencies'   # 'VERSION <the paper down to which it looked>', 'VERSION done'
LOOKS = 300           # mails held against their text in one step


def lives(config, zone=''):
    """The currency of the owner's country, by the country or time zone in the settings, or ''."""
    return paid_in(phone_numbers.region_of({**(config or {}), 'timezone': (config or {}).get('timezone') or zone})) or ''


def look(db, own):
    """What keep() writes, or None once every paper was looked at: (the owner's own currency, {a paper: its currency now}, how far it is). Holds no write lock."""
    version, _, at = papers.state(db, MARK).partition(' ')
    if version == VERSION and at == 'done':
        return None if papers.own_currency(db) == own else (own, {}, papers.state(db, MARK))
    found, looked = {}, 0
    for r in db.execute('SELECT id,event_id,said FROM admin_papers WHERE event_id>0 AND id<? ORDER BY id DESC', (int(at) if version == VERSION else 1 << 62,)).fetchall():
        p = json.loads(r['said'])
        code, amount = p.get('currency'), papers.worth(p)
        if not code or code == own or code in SHARED or not amount:
            continue
        if looked == LOOKS:
            return own, found, f"{VERSION} {r['id'] + 1}"
        looked += 1
        mail = db.execute('SELECT title,body FROM events WHERE id=? AND deleted=0', (r['event_id'],)).fetchone()
        if not mail:
            continue
        said = Text(mail['title'], mail['body'], papers._files(db, r['event_id']))
        now = said.vouched(amount, code, own)
        if not now and papers._land({}, said, p.get('role'), ()) == own:  # the account to pay to
            now = own
        if now != code:
            found[r['id']] = now
    return own, found, f'{VERSION} done'


def keep(db, own, found, at):
    """In a write transaction."""
    began = papers.state(db, MARK).startswith(f'{VERSION} ')
    papers.state(db, 'own-currency', own)
    for paper, code in found.items():
        papers.note(db, [paper], {'currency': code})
    if not began:
        papers.sort_again(db)  # what a sign stands for is worked out with the rows
    papers.state(db, MARK, at)
