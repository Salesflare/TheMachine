"""Examples of routines that run when something happens (docs/help/routines.md, "Templates"): one for a service whose
messages can start a routine, shown as a row under Templates to someone who has that service connected, so they learn
that it works. At most one per service. Not a template of its own: Add takes its words as if the owner typed them
(routine_try), so it starts with a test against history, and nothing is kept until they add it there. Each
only tells the owner something or ends in a draft that waits for their Send.

A row's words are in the owner's language, and are only shown when they read as this very trigger (triggers.read): a
language "whenever" isn't read in yet has no row, never one that wouldn't work."""
from machine import i18n
from machine import abilities, kinds
from machine.owner_error import OwnerError
from machine.routines import triggers
from machine.shared_accounts import received

# service -> the kind of message that starts it, its name and its words, in the owner's language at view time (scripts/i18n_extract.py SERVER_TEXT)
EXAMPLES = {
    'github': {'kind': 'github.check', 'name': 'Failed checks on GitHub',
               'words': 'Whenever a check fails on main in GitHub, tell me what broke and why'},
    'stripe': {'kind': 'stripe.event', 'name': 'Failed payments in Stripe',
               'words': 'Whenever a Stripe payment fails, draft a friendly email to the customer'},
}


def works(service, words):
    """Do these words become a routine that this service's messages start (its `kind` among them), and no others?"""
    try:
        got = triggers.read(words)
    except OwnerError:
        return False
    return bool(got) and EXAMPLES[service]['kind'] in got['trigger']['kinds'] and set(got['trigger']['kinds']) <= set(kinds.of(service=service)) and got['trigger']['from'] == 'others'


def view(db, accounts):
    """[{key, name, words}]: for each service connected here (not one a teammate shares: what comes in there is theirs
    to act on), unless a routine already runs on its messages or is being tried."""
    mine = {a.get('service') for a in accounts or () if a.get('id') and not received(a) and abilities.signals_on(a)}
    watched = {kind for row in db.execute("SELECT * FROM routines WHERE state IN ('on','paused','trying') AND trigger IS NOT NULL")
               for kind in (triggers.of(row) or {}).get('kinds', ())}
    out = []
    for service, example in EXAMPLES.items():
        # one on mail and chats alone names no service: it doesn't count here
        if service in mine and not watched & set(kinds.of(service=service)):
            words = i18n.t(example['words'])
            if works(service, words):
                out.append({'key': service, 'name': i18n.t(example['name']), 'words': words})
    return out
