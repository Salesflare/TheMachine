"""What the passes after the joins ask about single messages, answered from the messages a full build read
(machine/graph/gather.py answers the same from the lists)."""
import collections

from machine.graph.core import thread_key
from machine.people import lookalike


class Messages:
    """signals: every signal read, also with nobody on it; per_event: the messages with someone on them, history too."""

    def __init__(self, signals, per_event, past, event_people, direct_people, node_events, history_events, owner_events):
        self.signals, self.per_event, self.past, self.owner_events = signals, per_event, past, owner_events
        self.event_people, self.direct_people, self.node_events, self.history_events = event_people, direct_people, node_events, history_events

    def people(self, event_id):
        """The people on a message."""
        return self.event_people.get(event_id, ())

    def direct(self, event_id):
        """Those of them in contact with the owner on it, not merely on it."""
        return self.direct_people.get(event_id, ())

    def times(self, events):
        """{signal: when} for these."""
        return {event_id: at for event_id, _, _, at, _ in self.signals if event_id in events}

    def accounts(self, events):
        """{message: the account it came from}, those with someone on them."""
        return {e: self.per_event[e][2] for e in events if e in self.per_event}

    def talks(self, labelled):
        """The conversations with a labelled signal: [[(at, signal, whether the conversation is exact)]]."""
        threads = collections.defaultdict(list)
        for event_id, account_id, kind, at, m in self.signals:
            key, exact = thread_key(kind, m)
            if key:
                threads[(account_id, key)].append((at, event_id, exact))
        return [members for members in threads.values() if any(e in labelled for _, e, _ in members)]

    def with_any(self, people, until):
        """The signals until then with any of these people on them, meetings aside."""
        return [e for e, (kind, at, *_) in self.per_event.items() if e not in self.past and at <= until and kind != 'calendar.event'
                and not people.isdisjoint(self.event_people[e])]

    def signals_only(self, events):
        """Of these messages, the signals with someone on them."""
        return [e for e in events if e in self.per_event and e not in self.past]

    def recent(self, kinds, since, until):
        """[(signal, its exact conversation or None, a meeting, when, the owner wrote or met)] of these kinds."""
        out = []
        for event_id, (kind, at, account_id, m, _) in self.per_event.items():
            if event_id not in self.past and kind in kinds and since <= at <= until:
                key, exact = thread_key(kind, m)
                out.append((event_id, (account_id, key) if key and exact else None, kind == 'calendar.event', at, event_id in self.owner_events))
        return out

    def in_talks(self, sides):
        """(person, conversation) for who was in contact in these conversations ({thread key, or ev:<id>: ...})."""
        for event_id, (kind, _, _, m, _) in self.per_event.items():
            thread = thread_key(kind, m)[0] or f'ev:{event_id}'  # shared_graph.thread_of
            if thread in sides:
                for node in self.direct_people.get(event_id, ()):
                    yield node, thread

    def event_rows(self, kept):
        """(person, signal, when, probable, direct) of everyone kept: graph_events' rows. Read once: a person's own list goes as its rows are made."""
        for node in list(self.node_events):
            items = self.node_events.pop(node)
            if node in kept:
                for at, e in sorted(items):
                    yield node, e, at.isoformat(), 0, int(node in self.direct_people.get(e, ()))

    def history_rows(self, kept):
        """(person, history row, when, direct) of everyone kept: graph_history_events' rows, read once too."""
        for node in list(self.history_events):
            items = self.history_events.pop(node)
            if node in kept:
                for at, e in items:
                    yield node, e, at.isoformat(), int(node in self.direct_people.get(e, ()))

    def first_seen(self, nodes):
        """{person: when they first showed up}."""
        return lookalike.first_seen(nodes, self.node_events, self.history_events)

    def together(self, node):
        """Everyone on a signal with this person."""
        return {p for _, e in self.node_events[node] for p in self.event_people.get(e, ())} - {node}
