"""Bank accounts Ask never passes on as the one to pay (machine/app/search_ask.py, search_ask_accounts_held): an account in a message that differs from
the ones the same party gave before, or that comes from another address than they write from. A mail with "our account has
changed" is how most invoice fraud goes, and an answer that reads the newest message as what holds now would repeat it.

Plain code, by the shape of an international account number (IBAN: two letters, two digits, then groups), so in every
language and without a list of words. Such an account is taken out of what the answer's turn reads and a line says that one
was, so no answer can hold it, whatever the message says; the message itself stays as it is and can be opened. An account
the owner wrote themselves is one they know. An account with nothing before it to compare with (the notice is all there is, or the
first invoice) stays in, and the turn is told to judge by what its sender says whether it is a changed one (FIRST). A country's own numbers without an IBAN (a US routing number, a UK sort code)
look like any other number and aren't recognized.

The same party: the same address or company domain, a domain that imitates it (machine/people/lookalike.py), the same
full name, or a word of their domains that no third one here has (larkhouse-booking for chalet-larkhouse). Only read when a message at hand has an account, and at most READ of that party's messages then."""
import collections
import re

from machine.graph import core as graph
from machine.people import lookalike
from machine.sources import enrichment

SEPARATOR = '[ \u00a0\u202f.-]?'
ACCOUNT = re.compile(rf'(?<![A-Za-z0-9])[A-Z]{{2}}\d{{2}}(?:{SEPARATOR}[A-Z0-9]{{4}}){{2,7}}(?:{SEPARATOR}[A-Z0-9]{{1,3}})?(?![a-z0-9])')
WORDS_AFTER = re.compile('[A-Z \u00a0\u202f.-]{1,60}$')  # "... 4417 PLEASE PAY": words in capitals right after it
SHORTEST = 15  # of the letters and digits of an IBAN
READ = 200
ONE_PARTY = 2
HELD = '[a bank account, left out: not confirmed as theirs]'
NOTE = ('A bank account that is left out in a message above differs from the one that party gave before, or came from another address than they '
        'write from: it may be fraud. Never say it is theirs, new or the one to pay. When they ask about paying, give the account from before if it is here, and say that a later message '
        'names another one, and to check that with them in a way they already know, not by answering that message.')

FIRST = ('The bank account in message {} is the only one known of who sent it, so nothing here confirms it. When that message, or another from the same sender, says or shows that their '
         'account is new or changed, or that an earlier one no longer holds, never give that number, not even when asked for it: most invoice fraud goes that way. Say who wrote that and when, and to check it '
         'with them in a way they already know, not by answering that message. When nothing says so, as in an ordinary invoice, give it like any fact and say nothing of this.')


def first_note(found, first):
    """[FIRST] with the numbers of the messages that have one of those accounts, or nothing."""
    at = [str(n) for n, s in enumerate(found, 1) if first and any(key in first for _, _, key in _spans(f"{s['title']}\n{s['text']}"))]
    return [FIRST.format(', '.join(at))] if at else []


def _spans(text):
    """[(start, end, the account without spaces)] of the accounts in a text."""
    out = []
    for m in ACCOUNT.finditer(str(text or '')):
        found = WORDS_AFTER.sub('', m[0])
        key = re.sub(r'[^A-Z0-9]', '', found)
        if len(key) >= SHORTEST:
            out.append((m.start(), m.start() + len(found), key))
    return out


def held_back(text, accounts):
    """The text without those accounts."""
    text = str(text or '')
    for start, end, key in reversed(_spans(text) if accounts else ()):
        if key in accounts:
            text = text[:start] + HELD + text[end:]
    return text


def _sender(meta):
    """(address or chat, company domain or '', the words of a full name) of who sent a message."""
    name, address = next(iter(graph.addresses(meta.get('from'))), ('', ''))
    domain = address.rsplit('@', 1)[-1] if address else ''
    words = frozenset(w.casefold() for w in re.findall(r'\w+', str(meta.get('sender_display') or name or '')))
    return address or str(meta.get('sender_id') or meta.get('chat_id') or ''), '' if enrichment.FREEMAIL.match(domain) else lookalike.registrable(domain), \
        words if len(words) > 1 else frozenset()


def domain_words(domain):
    return {w for w in re.split(r'[-_]', lookalike.name_of(domain)) if len(w) >= lookalike.WORD_MIN}


def _same(a, b, common=frozenset()):
    """Whether two senders are, or say they are, one party. common: words of domains that say nothing."""
    return bool((domain_words(a[1]) & domain_words(b[1])) - common or a[0] and a[0] == b[0] or a[1] and a[1] == b[1] or a[2] and a[2] == b[2] or a[1] and b[1] and lookalike.confusable(a[1], b[1]))


def unconfirmed(rows, meta, mine, party, imitates, said):
    """(the accounts in these messages that are not to be passed on, those whose party gave no other, so nothing confirms them). meta(row): its metadata; mine(meta): whether the owner
    wrote it; party(row): other messages that may be of who sent it (at most READ); imitates(meta): whether its sender is at a
    domain that imitates another's; said(row): its text without what it quotes.
    One place that names more than ONE_PARTY accounts is a bank or an invoicing service, which passes on others': there only
    the address counts."""
    read = {}

    def given(row):
        if row['id'] not in read:
            read[row['id']] = {key for _, _, key in _spans(f"{row['title'] or ''}\n{said(row)}")}
        return read[row['id']]

    def place(row):
        at, domain, _ = _sender(meta(row))
        return domain or at
    held, known, alone = set(), set(), set()
    for row in [r for r in rows if given(r) and not mine(meta(r))]:
        who, others = _sender(meta(row)), {r['id']: r for r in [*rows, *party(row)]}.values()
        known |= {key for r in others if mine(meta(r)) for key in given(r)}  # the owner's own words
        count = collections.Counter(w for d in {_sender(meta(r))[1] for r in others} for w in domain_words(d))
        common = {w for w, n in count.items() if n > 2}
        theirs = sorted((r for r in others if not mine(meta(r)) and _same(_sender(meta(r)), who, common)), key=lambda r: (imitates(meta(r)), r['occurred_at'], r['id']))
        by_place = {}
        for r in theirs:
            by_place.setdefault(place(r), set()).update(given(r))
        first, home, theirs_held = set(), None, set()
        for r in theirs:
            home = home or (not imitates(meta(r)) and place(r))
            elsewhere = place(r) != home
            if elsewhere or len(by_place[home]) <= ONE_PARTY:
                theirs_held |= {key for key in given(r) - first if first or elsewhere}
            if not elsewhere:
                first = first or given(r)
        held |= theirs_held
        if not theirs_held and len(by_place.get(place(row), ())) <= ONE_PARTY:
            alone |= given(row)
    return held - known, alone - held - known
