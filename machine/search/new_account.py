"""A bill that names another bank account than the ones its sender gave before: the to-do says so, and so does its payment
step. "Our account has changed" is how most invoice fraud goes. Only a line: nothing is held back and nothing is blocked.

Plain code, by the account number itself (an IBAN that checks out), so in every language. Only between bills: the messages
of to-dos the review marked as a bill the owner still has to pay themselves (suggestions.bill). A debit notice ("we collect
it from your account") is no such bill, and the account it names is the owner's own: it is neither said nor compared with.
A few to-dos, read by their own index, never a look through the mailbox. The same sender: the same address, or the same
organization's domain, never a shared mail provider's. No earlier bill of theirs with an account means nothing to compare
with, so nothing is said; a sender that names many accounts (a bank, an invoicing service) passes on others'.

An account that also stands in what the owner wrote themselves, or that another sender gave too, is not this sender's own.
The number itself goes nowhere: not in the line, not in a log."""
import datetime as dt
import json

import i18n
from machine import message_seal
from machine.fleet import family_done
from machine.mail_senders import addresses, owner_sent
from machine.people import lookalike
from machine.search.changed_accounts import ONE_PARTY
from machine.sources import enrichment
from machine.text import unquoted, without_forward

DAYS, READ, SEEN = 730, 200, 50  # how far back; at most this many of the sender's bills, and messages that name one account
# +kind: by their ids, never along the index of all mail for its order
ITS_MAIL = ("SELECT occurred_at,title,body,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) AND deleted=0 AND +kind='gmail.message' "
            'ORDER BY occurred_at DESC')
# The mail of the to-dos that are a bill, one dismissed (it may have been the fraud) left out
BILLS = ("SELECT e.title,e.body,e.metadata FROM (SELECT DISTINCT j.value AS one FROM suggestions s, json_each(s.event_ids) j "
         "WHERE s.bill IS NOT NULL AND s.status!='rejected') CROSS JOIN events e ON e.id=one WHERE e.deleted=0 AND e.kind='gmail.message' "
         "AND e.occurred_at>=? AND e.occurred_at<? AND instr(lower(json_extract(e.metadata,'$.from')),?)>0 ORDER BY e.occurred_at DESC LIMIT ?")
NAMES_IT = ("SELECT e.title,e.body,e.metadata FROM (SELECT rowid AS one FROM event_search WHERE event_search MATCH ? ORDER BY rowid DESC LIMIT ?) "
            "CROSS JOIN events e ON e.id=one WHERE e.deleted=0 AND e.kind='gmail.message' AND e.occurred_at<?")


def accounts_in(title, body):
    """The bank accounts a message itself names (never what it quotes)."""
    text = f'{title or ""}\n{unquoted(body, title or "")}'.replace('\u00a0', ' ').replace('\u202f', ' ')
    return {found for m in family_done.IBAN.finditer(text) if (found := family_done._iban(m.group(1)))}


def _sender(meta):
    """(name, address, organization's domain or '') of who sent a mail."""
    name, address = next(iter(addresses(meta.get('from'))), ('', ''))
    domain = address.rpartition('@')[2]
    return name or address, address, '' if enrichment.FREEMAIL.match(domain) else lookalike.registrable(domain)


def _named_by(db, account, sender, before, own):
    """(whether the owner wrote this account themselves, whether another sender gave it too), in mail before then."""
    match = message_seal.match(db, [account, ' '.join(account[i:i + 4] for i in range(0, len(account), 4))], ' OR ')
    owner = others = False
    for row in db.execute(NAMES_IT, (match, SEEN, before)):
        meta = json.loads(row['metadata'] or '{}')
        if owner_sent(meta, own):
            owner = owner or account in accounts_in('', without_forward(row['body'] or ''))
        elif account in accounts_in(row['title'], row['body']):
            _, address, domain = _sender(meta)
            others = others or (domain or address) != sender
    return owner, others


def line(db, suggestion_id, own=()):
    """The line for this to-do, or ''. own: the owner's addresses."""
    todo = db.execute('SELECT event_ids,bill FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not todo or not todo['bill']:
        return ''
    rows = db.execute(ITS_MAIL, (todo['event_ids'] or '[]',)).fetchall()
    for row in rows:
        meta = json.loads(row['metadata'] or '{}')
        named = set() if owner_sent(meta, own) else accounts_in(row['title'], row['body'])
        name, address, domain = _sender(meta)
        sender, at = domain or address, row['occurred_at']
        if not named or not sender:
            continue
        since = (dt.datetime.fromisoformat(at) - dt.timedelta(days=DAYS)).isoformat()
        given = set()
        for old in db.execute(BILLS, (since, at, sender, READ)):
            m = json.loads(old['metadata'] or '{}')
            _, who, of = _sender(m)
            if not owner_sent(m, own) and (of or who) == sender:
                given |= accounts_in(old['title'], old['body'])
        if not given or len(given) > ONE_PARTY or named & given:
            continue
        if (any(not any(_named_by(db, account, sender, at, own)) for account in given)
                and any(not _named_by(db, account, sender, at, own)[0] for account in named)):
            return i18n.t('The bank account on this bill is not the one {} gave before. Before you pay, check it with them in a way you already know.', name)
    return ''


def on_top(text, said, most):
    """text with the line first, once; as it was when it wouldn't fit."""
    text = str(text or '')
    return text if not said or said in text or len(text) + len(said) + 2 > most else f'{said}\n\n{text}'


def on_steps(steps, said):
    """The steps to approve, a final click (a payment) with the line first in what it shows."""
    if not said or not isinstance(steps, (dict, list)):
        return steps
    if isinstance(steps, list):
        return [on_steps(s, said) if isinstance(s, dict) else s for s in steps]
    return {**steps, 'preview': on_top(steps['preview'], said, 2000)} if steps.get('kind') == 'finish' and isinstance(steps.get('preview'), str) else steps
