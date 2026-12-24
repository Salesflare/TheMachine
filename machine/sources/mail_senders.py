"""Which services mail the owner: the senders' own domains in the mail on this Machine. For the setup hints
(machine/delivery/push.py setup_hints) and Connections, + Add, Suggested for you (suggest.py)."""
from __future__ import annotations

import email.utils
import json

from machine import table_names

# The sources a setup hint may suggest when their mail keeps coming in: (service, label, sender domains)
HINT_SOURCES = (('github', 'GitHub', ('github.com',)), ('slack', 'Slack', ('slack.com',)),
                ('stripe', 'Stripe', ('stripe.com',)), ('intercom', 'Intercom', ('intercom.io', 'intercom-mail.com', 'intercom.com')),
                ('zoom', 'Zoom', ('zoom.us',)))
HINT_MAILS = 3  # this many mails in 30 days from a service before it is worth suggesting


def sender_domain_in(sender, domains):
    """Whether a From ("Name <a@mail.slack.com>" or the bare address) is at one of these domains or a subdomain of one:
    the address's own domain, so notslack.com, slack.com.example and a name that mentions slack.com never count."""
    address = email.utils.parseaddr(str(sender or ''))[1].lower()
    host = address.rpartition('@')[2].rstrip('.') if '@' in address else ''
    return bool(host) and any(host == d or host.endswith('.' + d) for d in domains)


def only_in(accounts):
    """The SQL and its values that keep a query on events to these account ids (None: every account)."""
    if accounts is None:
        return '', ()
    return f" AND account_id IN ({','.join('?' * len(accounts))})", tuple(sorted(accounts))


# By account and time (table_names.ACCOUNTS): without the account SQLite read every message on the Machine for each service
MAILS_FROM = """SELECT *,json_extract(metadata,'$.from') AS sender FROM events
 WHERE account_id IN (SELECT value FROM json_each(:accounts)) AND history=0 AND occurred_at>=:since AND +kind IN ('gmail.message','ms_graph.message')
 AND EXISTS (SELECT 1 FROM json_each(:like) WHERE lower(json_extract(metadata,'$.from')) LIKE value)
 ORDER BY occurred_at DESC LIMIT :most"""


def mails_from(db, domains, since, enough, accounts=None, *, visible=None):
    """How many mails since `since` came from one of these domains (sender_domain_in), counting up to `enough`; only in
    these accounts' mail when given."""
    ids = [r[0] for r in db.execute(table_names.ACCOUNTS[1:-1])] if accounts is None else sorted(accounts)
    rows = db.execute(MAILS_FROM, {'accounts': json.dumps(ids), 'since': since, 'like': json.dumps([f'%@%{d}%' for d in domains]),
                                   'most': -1 if visible is None else 400})
    found = 0
    for row in rows:  # the LIKE only narrows: the sender's own domain must be the service's (not x.com in fedex.com)
        found += sender_domain_in(row['sender'], domains) and (visible is None or visible(row))
        if found >= enough:
            break
    return found
