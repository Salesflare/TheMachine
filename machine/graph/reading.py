"""How a Graph build (core._build_in) reads messages' metadata: each row opened once, and kept small until the passes
that need it are done. A build over years of mail held every field of every message, a copy of each field's name with
it, and opened a history row three times."""

import json

from machine import message_seal
from machine.sources import verified_sender
from machine.graph.identities import LATER

# All a build reads of a mail's metadata: the passes in machine/graph/, machine/mail_senders.py and machine/own_addresses.py.
# A mail keeps only these, so a pass that needs another field adds it here (tests/test_graph_reading.py
# runs a build and fails on a field that is read and not listed). Every other kind keeps all it has.
MAIL = ('from', 'to', 'cc', 'labels', 'message-id', 'list_unsubscribe', 'list_id', 'precedence', 'auto_submitted', 'in-reply-to',
        'reply-to', verified_sender.KEY, 'crm_account', *LATER)
UNIQUE = frozenset(('message-id', 'in-reply-to', 'message_ts', 'created', 'updated'))  # as good as never twice the same: not worth remembering


class Packed:
    """A history row's fields until the main loop reads them: names and values apart, as rows of a kind share their names."""
    __slots__ = ('names', 'values')

    def __init__(self, names, values):
        self.names, self.values = names, values

    def take(self):
        """The fields as a dict, once: its reader is the last one, so they go from here."""
        found = dict(zip(self.names, self.values))
        self.names = self.values = ()
        return found


class Reader:
    """For one build: opens metadata, and gives equal values (a From line, a field's name) as one object."""

    def __init__(self, db):
        self.sealer = getattr(db, 'sealer', None)
        self.same = {}.setdefault

    def opened(self, text):
        """The metadata as stored, sealed or not, as a dict: {} when it is no object, None when it is no JSON."""
        if self.sealer:
            text = self.sealer.open(text)
        try:
            m = json.loads(text)
        except ValueError:
            return None
        if not isinstance(m, dict):
            return {}
        return message_seal.open_member(m, self.sealer)

    def text(self, *values):
        """A message's own words (its title, its body), opened."""
        return [(self.sealer.open(v) if self.sealer else v) or '' for v in values]

    def small(self, kind, m):
        """The fields a build reads, without the empty ones: every reader takes None as a missing one."""
        same, names = self.same, MAIL if kind == 'gmail.message' else m
        found = {same(k, k): same(v, v) if type(v) is str and k not in UNIQUE else v for k in names if (v := m.get(k)) is not None}
        if type(labels := found.get('labels')) is list and all(type(x) is str for x in labels):
            found['labels'] = same(labels := tuple(labels), labels)
        return found

    def packed(self, kind, m):
        small = self.small(kind, m)
        names = tuple(small)
        return Packed(self.same(names, names), tuple(small.values()))
