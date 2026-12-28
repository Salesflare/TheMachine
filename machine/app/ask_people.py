"""Which of someone's messages Ask reads for a question about them (machine/app/search_ask.py).

People seldom use the words of the question: what a brother wants for his birthday is a line in the family group, in another
language, days before anyone says the word; where a sister is on holiday is the text under a video. So their own messages
count wherever they wrote them, a group too (the Graph has those as seen, not direct), and which of them go in is
picked in turn from what matches the subject (by words, and by meaning against the vectors kept of these messages only),
what they wrote in the days before others named the subject in one of their chats, and their newest. With the best of those
in a chat go the few messages right around them, marked as beside: a question that a photo answers, or whom a "yes" was for.

Every read stops at a number, however many messages there are: the newest WEIGHED of theirs are looked at by id, and at most
about OPENED are opened. No model turn, and no request for a vector but the question's own (question_vector), which is asked for while the
first turn runs. Only from the connections and threads Ask may read (the caller's `keep`)."""
import datetime as dt
import json
import logging
import sqlite3
import threading
import time

from machine import kinds, reactions, timing
from machine.graph import core as graph
from machine.search import embeddings

LOG = logging.getLogger('personal-assistant')
WEIGHED = 3000   # of one person's messages, the newest whose words and meaning are weighed
SUBJECT = 14     # places of what matches the subject
OCCASION = 6     # and of what they wrote just before others named it
NEWEST = 10      # and of their newest, which also fill what the others leave
OPENED = 24      # of each of those looked at to fill its places
HITS = 40        # messages that name the subject, by anyone, looked at for when it was
DAYS_BEFORE, DAYS_AFTER = 10, 1
TIMES = 4        # of those times
WINDOW = 400     # of their messages around each, the newest, whose length is compared
AROUND = 8       # messages beside theirs, at most
ANCHORS = 5      # of theirs that get them
BEFORE, AFTER = 2, 3  # of each one
NEAR = dt.timedelta(hours=6)
VECTOR_SECONDS = 6    # for the question's vector, most of it while the first turn runs
CHATS = tuple(k for k in graph.MESSAGE_KINDS if kinds.conversation_key(k) in ('chat_id', 'channel_id'))  # in a group of these the Graph ties a message to who wrote it only

THEIRS = ('SELECT e.id,e.occurred_at,g.direct FROM graph_events g CROSS JOIN events e ON e.id=g.event_id WHERE g.node_id=:node AND g.probable=0 '
          'AND (g.direct=1 OR e.kind IN (SELECT value FROM json_each(:chats))) AND e.deleted=0 AND e.account_id IN (SELECT value FROM json_each(:accounts)) '
          "AND e.kind IN (SELECT value FROM json_each(:kinds)) AND e.occurred_at>=:since AND (:until='' OR e.occurred_at<:until) ORDER BY e.occurred_at DESC LIMIT :limit")
BESIDE = {  # the messages of a chat right before and right after a moment
    'chat_id': ("SELECT id FROM events INDEXED BY events_chat WHERE json_extract(metadata,'$.chat_id')=:chat AND occurred_at<:at AND occurred_at>=:end "
                'AND deleted=0 AND account_id=:account ORDER BY occurred_at DESC LIMIT :limit',
                "SELECT id FROM events INDEXED BY events_chat WHERE json_extract(metadata,'$.chat_id')=:chat AND occurred_at>:at AND occurred_at<=:end "
                'AND deleted=0 AND account_id=:account ORDER BY occurred_at LIMIT :limit'),
    'channel_id': ("SELECT id FROM events INDEXED BY events_channel WHERE json_extract(metadata,'$.channel_id')=:chat AND occurred_at<:at AND occurred_at>=:end "
                   'AND deleted=0 AND account_id=:account ORDER BY occurred_at DESC LIMIT :limit',
                   "SELECT id FROM events INDEXED BY events_channel WHERE json_extract(metadata,'$.channel_id')=:chat AND occurred_at>:at AND occurred_at<=:end "
                   'AND deleted=0 AND account_id=:account ORDER BY occurred_at LIMIT :limit')}


def ids(db, node, days, accounts, limit=WEIGHED):
    """[(event id, when, whether the Graph has it directly on them)] of their messages, newest first, in the days: from or with them, and in a
    group what they wrote there."""
    since, until = days or ('', '')
    asked = {'node': node, 'accounts': json.dumps(list(accounts)), 'kinds': json.dumps(list(graph.MESSAGE_KINDS)), 'chats': json.dumps(list(CHATS)),
             'since': since or '', 'until': until or ''}
    return embeddings.seen_first(db, lambda most: [tuple(r) for r in db.execute(THEIRS, {**asked, 'limit': most})], limit, lambda found: found[0])


def known_sender(meta, theirs):
    """Whether a chat message's sender is one of these identifiers of a person."""
    sender = str(meta.get('sender_id') or meta.get('user_id') or '').lower()
    return bool(sender) and any(prefix + part in theirs for part in {sender, sender.split('@')[0]} for prefix in ('', 'wa:', 'tg:', 'sig:', 'slack:', 'email:'))


def says_nothing(row):
    """A reaction, or a photo or file without a text under it: only worth reading beside what it answers."""
    meta = row['metadata']
    kind = str(meta.get('media_type') or '')
    return bool(meta.get(reactions.KEY)) or bool(kind) and ' '.join(str(row['body'] or '').split()) in ('Sent ' + kind.replace('_', ' '), 'Sent a ' + kind)


def chat_of(row):
    key = kinds.conversation_key(row['kind'])
    return (row['account_id'], key, str(row['metadata'].get(key) or '')) if key in BESIDE else None


class QuestionVector:
    """The question's own vector, asked for as soon as it is typed: the first turn takes seconds, so it is there when the
    messages are looked for. Nobody waits past VECTOR_SECONDS after that, and without it words find what they can."""

    def __init__(self, store, settings, question):
        self.answer, self.failed, self.done, self.until = None, False, threading.Event(), time.monotonic() + VECTOR_SECONDS
        text = embeddings.QUERY_PREFIX + question
        vectors = store.asked_vectors  # made here: two threads at the first question would make two, and ask twice

        def run():
            try:
                self.answer = vectors.get(settings, text, VECTOR_SECONDS)
            except (embeddings.EmbeddingError, OSError) as error:
                self.failed = True
                LOG.info('ask meaning error=%s', error if isinstance(error, embeddings.EmbeddingError) else type(error).__name__)
            finally:
                self.done.set()
        threading.Thread(target=run, name='ask-vector', daemon=True).start()

    def left(self):
        """Seconds it may still take: a second at least, for a question that skipped its first turn too."""
        return max(1.0, self.until - time.monotonic())

    def get(self):
        self.done.wait(self.left())
        return self.answer


def by_meaning(db, settings, vector, found, limit):
    """Of these event ids, the closest in meaning to the question, best first: against the vectors kept of these messages
    alone, never the whole index (which another search may be building)."""
    if not vector or not found:
        return []
    model, dims = settings.get('model', ''), int(settings.get('dims', 256))
    floor, scored = float(settings.get('query_floor', embeddings.QUERY_FLOOR)), []
    for event, blob in db.execute('SELECT v.event_id,v.vector FROM event_vectors v WHERE v.event_id IN (SELECT value FROM json_each(?)) AND v.model=? AND v.dims=?',
                                  (json.dumps(found), model, dims)):
        score = embeddings.closeness(vector, blob)
        if score >= floor:
            scored.append((score, event))
    return [event for _, event in sorted(scored, reverse=True)[:limit]]


def in_turn(*lists):
    """Each list's first, then each one's second, and so on, every id once: (places it takes at a time, ids) per list."""
    out, left = [], [(n, iter(ids)) for n, ids in lists]
    while left:
        for one in list(left):
            for _ in range(one[0]):
                at = next((i for i in one[1] if i not in out), None)
                if at is None:
                    left.remove(one)
                    break
                out.append(at)
    return out


def _shift(at, **by):
    return (dt.datetime.fromisoformat(str(at).replace('Z', '+00:00')) + dt.timedelta(**by)).isoformat()


def _before(db, opened, accounts, found, about, chats, windows=()):
    """(ids of what they wrote in the days before the subject was named in one of their chats, the messages that named it): the
    ones said right after it
    in that chat first, then the longest, as a short line seldom says much. found: ids()'s rows. windows: the weeks the question is about (ask_time.around), when it says."""
    named = embeddings.fts_ids(db, sorted({account for account, _, _ in chats}), about, HITS, kinds=list(CHATS)) if about and chats else []  # what others name elsewhere says nothing of when
    times, by = [], []
    for row in opened(named):
        if chat_of(row) in chats and not says_nothing(row) and all(abs((_day(row['occurred_at']) - _day(t)).days) > 1 for t in times):
            times.append(row['occurred_at'])
            by.append(row)
            if len(times) == TIMES:
                break
    out = []
    after = [(at, _shift(at, seconds=NEAR.total_seconds())) for at in times]
    for since, until in [*after, *windows, *((_shift(at, days=-DAYS_BEFORE), _shift(at, days=DAYS_AFTER)) for at in times)]:
        near = [i for i, when, _ in found if since <= when <= until][:WINDOW]
        out += [r[0] for r in db.execute('SELECT id FROM events WHERE id IN (SELECT value FROM json_each(?)) ORDER BY length(body) DESC LIMIT ?', (json.dumps(near), OPENED))]
    rows = [r for r in opened(list(dict.fromkeys(out))[:4 * OPENED]) if not says_nothing(r)]
    answers = lambda r: any(chat_of(r) == chat_of(n) and dt.timedelta(0) <= apart(r, n) <= NEAR for n in by)  # said right after it in that chat
    return [r['id'] for r in sorted(rows, key=lambda r: (not answers(r), -len(r['body'] or '')))[:2 * OCCASION]], by


def apart(row, other):
    moment = lambda r: dt.datetime.fromisoformat(str(r['occurred_at']).replace('Z', '+00:00'))
    return moment(row) - moment(other)


def _day(at):
    return dt.date.fromisoformat(str(at)[:10])


def beside(db, opened, anchors, have):
    """The messages right before and after these in the same chat, whoever wrote them: at most AROUND, the anchors' in turn."""
    lists = []
    for row in anchors[:ANCHORS]:
        account, key, chat = chat_of(row)
        near = []
        for sql, most, end in ((BESIDE[key][0], BEFORE, -NEAR), (BESIDE[key][1], AFTER, NEAR)):
            try:
                asked = {'chat': chat, 'at': row['occurred_at'], 'end': _shift(row['occurred_at'], seconds=end.total_seconds()), 'account': account}
                near += embeddings.seen_first(db, lambda n: [r[0] for r in db.execute(sql, {**asked, 'limit': n})], most)  # noqa: B023 - called at once
            except sqlite3.OperationalError:  # the index is still being made after an update: without them
                return []
        lists.append((1, [i for i in near if i not in have]))
    return opened(in_turn(*lists)[:AROUND])


def pick(store, people, about, accounts, keep, wrote, room, settings=None, vector=None, days=None, windows=(), named_ids=(), subject_only=False):
    """(rows, beside: their ids) for a question about someone and a subject, best first. people: for each one meant ids()'s rows and the
    rows the Graph has not yet. keep(rows): the ones Ask may read; wrote(row, who): whether a message counts for what was
    asked of them. room: places in all, shared between the people. days: asked about, so their messages are spread over those, not the newest.
    windows, named_ids: the weeks it is about and the messages that name its day (ask_time.py). subject_only: just what matches the subject."""
    each, chats, rows, named = max(4, room // len(people)), set(), {}, []

    def opened(wanted):
        more = [i for i in wanted if i not in rows]
        if more:
            rows.update((r['id'], r) for r in store.events(accounts, event_ids=more, kinds=list(graph.MESSAGE_KINDS)))
        return keep([rows[i] for i in wanted if i in rows])
    picked = []
    with store.connect() as db:
        for who, (found, recent) in enumerate(people):
            rows.update((r['id'], r) for r in recent)
            known = {i for i, _, _ in found}
            found = sorted([*found, *((r['id'], r['occurred_at'], 1) for r in recent if r['id'] not in known)], key=lambda f: f[1], reverse=True)
            if not found:
                picked.append([])
                continue
            every = [i for i, _, _ in found]
            share = lambda most: max(2, min(most, each * most // (SUBJECT + OCCASION + NEWEST) + 1))
            fits = lambda ids, most: [r['id'] for r in opened(ids) if wrote(r, who) and not says_nothing(r)][:most]
            with timing.phase('ask_subject'):
                words = embeddings.fts_ids(db, accounts, about, OPENED, only_ids=every) if about else []
            with timing.phase('ask_meaning'):
                meant = by_meaning(db, settings, vector, every, OPENED) if about and settings else []
            looked = [every[int(n * len(every) / (2 * OPENED))] for n in range(2 * OPENED)] if days and len(every) > 2 * OPENED else every[:2 * OPENED]
            newest = [] if subject_only else fits(looked, each)  # they fill the places the others leave
            subject = fits(in_turn((1, words), (1, meant)), share(SUBJECT))
            theirs = [rows[i] for i in dict.fromkeys([*subject, *newest])]
            chats = {chat_of(r) for r in theirs} - {None}
            with timing.phase('ask_before'):
                before, by = _before(db, opened, accounts, found, about, chats, windows) if (about and chats or windows) and not subject_only else ([], [])
            before = [i for i in before if wrote(rows[i], who)][:OCCASION]
            named += [r for r in by if r['id'] not in named]
            on_day = [i for i in fits(list(named_ids), OPENED) if i in known] if named_ids else []
            picked.append(in_turn((2, subject), (1, on_day), (1, newest), (1, before))[:each])
        order = in_turn(*((1, ids) for ids in picked))[:room]
        have = set(order)
        anchors = [rows[i] for i in order if chat_of(rows[i])]
        around = beside(db, opened, anchors, have) if anchors and not subject_only else []
        around = list({r['id']: r for r in [*[r for r in named[:2]], *around] if r['id'] not in have}.values())[:AROUND]
    first, last = order[:room * 2 // 3], order[room * 2 // 3:]
    ids_ = [*first, *(r['id'] for r in around), *last][:room]
    aside = {r['id'] for r in around}
    return [rows[i] for i in ids_], [i for i in ids_ if i in aside]
