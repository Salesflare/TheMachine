"""The owner's own identities: which addresses, numbers and handles are theirs, so they are never a person in the Graph
(graph.Owner) nor a member of a chat group (machine/sources/chat_groups.py)."""
from __future__ import annotations

import re

from machine import own_addresses
from machine.mail_senders import addresses
from machine.people_names import FREEMAIL, plain_name, ROLE

LAYER = 0  # the config and own_addresses read as one (a leaf)


def has_table(db, name):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (name,)).fetchone())


class Owner:
    """The owner's own identities, from the configured accounts and, with a database, the addresses found as theirs
    (machine/own_addresses.py: aliases, their calendar, their profiles; never a shared one): never a person in the graph."""
    def __init__(self, config, db=None):
        accounts = config.get('accounts', [])
        self.mail_primaries = own_addresses.mail_primaries(accounts)
        self.emails = {str(a.get('email', '')).lower() for a in accounts if '@' in str(a.get('email', ''))}
        for a in accounts:
            self.emails |= {str(e).lower() for e in a.get('owner_emails') or () if '@' in str(e)}
        self.emails |= {str(e).lower() for e in config.get('owner_emails') or ()}
        self.excluded = own_addresses.excluded(db, config) if db is not None else own_addresses.configured(config)[1]
        # The team's (Settings, Your addresses): never the owner, and never a person either; its mail still counts
        self.team = own_addresses.team(db, config) if db is not None else set()
        self.aliases = own_addresses.yours(db, config) if db is not None else set()
        self.emails |= self.aliases
        self.domains = {own_addresses.email_domain(e) for e in self.emails} - {''} - FREEMAIL  # an X handle (@acme) is no domain
        if db is not None:  # and the ones the owner added as their company's too (acme.co next to acme.com)
            self.domains |= own_addresses.domains(db) - FREEMAIL
        self.slack = {a['user_id'] for a in accounts if a.get('service') == 'slack' and a.get('user_id')}
        self.handles = {str(a.get('handle') or a.get('login') or '').lower() for a in accounts if a.get('service') in ('x', 'github')} - {''}
        # The owner's own numbers: config owner_phones (top level or per account) and the ones kept for About you
        numbers = [*(config.get('owner_phones') or ()), *(p for a in accounts for p in a.get('owner_phones') or ())]
        if db is not None and has_table(db, 'owner_numbers'):
            numbers += [r[0] for r in db.execute('SELECT number FROM owner_numbers')]
        self.phones = {digits for digits in (re.sub(r'\D', '', str(n)) for n in numbers) if len(digits) >= 8}
        self.names = set()

    def has(self, identifier):
        """Whether a graph identifier is the owner's own: one of their addresses (aliases too), their number, their
        Slack user or their GitHub login. Those always resolve to About you, never to a person."""
        space, _, value = str(identifier or '').partition(':')
        if space == 'email':
            return value.strip().lower() in self.emails
        if space == 'wa':
            return value in self.phones
        if space == 'slack':
            return value in self.slack
        if space == 'gh':
            return value.lower() in self.handles
        return False

    def learn(self, signals):
        """Addresses the owner sends from (aliases, an older personal address) and the name on them."""
        for _, _, kind, _, m in signals:
            if kind == 'gmail.message' and 'SENT' in (m.get('labels') or ()):
                for name, addr in addresses(m.get('from'))[:1]:
                    if addr in self.excluded:
                        continue  # the owner said it isn't theirs
                    self.emails.add(addr)
                    if plain_name(name):
                        self.names.add(plain_name(name))

    def mine(self, address):
        """The owner's own address, one they marked as the team's, or a shared role address (info@, support@) at the
        owner's domains."""
        return (address in self.emails or address in self.team
                or (address.rsplit('@', 1)[-1] in self.domains and bool(ROLE.match(address))))
