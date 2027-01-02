"""Ask from search in the service (machine/search/ask.py has the prompts and the answer): the messages a question finds in the
area the owner is looking at, and the turns that answer it. A mixin of assistant.App (APP_MIXINS).

A question about a person reads them through the Graph: the people whose name has the words asked (every one of
them, so "Andrea" finds each Andrea and never an Andreas), and of those the one with messages in the days asked
about, else the one the owner is most in touch with; the others are named to the answer so it says which one it
means. Their messages are the ones the Graph has them directly on (from or with them), never a message that only
mentions the name. A question about a time reads only the messages of those days, in the owner's time zone. A
question about the owner's own mailbox or chat account reads only its messages, and gets what the Machine knows of it
(ask_connections.py); with a subject nothing there matches, the rest of the area in view too (search_ask_beyond).

The Graph has what came in since its last build (up to half an hour) only later, so the newest messages are also looked
at for who sent them (search_ask_recent): the person's own, or of someone else with that name, who may be the one meant.
A question about minutes ago reads all that came in since, newest first, whatever words it has."""
import collections
import concurrent.futures
import datetime as dt
import itertools
import json
import logging
import re
import secrets
import sqlite3
import threading
import time

from machine import feature_flags, kinds as event_kinds, services, timing, turn_steps
from machine.search import changed_accounts, compare_orders, embeddings, languages, newest
from machine.graph import core as graph, labels as graph_labels, name_starts
from machine.help import search as help_search
import i18n
from machine import locale_prefs
import timeutil
from machine.app import ai_ask, ask_connections, ask_further, ask_heard, ask_joined, ask_memory, ask_open, ask_people, ask_time
from machine.app.recall import recall
from machine.text import shown_body
from machine.learning import memory_use, private_matters
from machine.people import crm_fixes, person_birthday
from timeutil import now
from models import background_model, has_model
from machine.search import ask as search_ask
from machine.shared_graph import core as shared_graph
from machine.store import review
from machine import owner_name
from machine.owner_error import OwnerError
from machine.app.mail import SEARCHABLE
from machine.app.graph_actions import related_noise
from machine.sources import browser_history, coding_chats

LOG = logging.getLogger('personal-assistant')
ASKED = ask_joined.Joined()  # this service's questions under way
UNSPACED = re.compile('[\u3040-\u30ff\u4e00-\u9fff]')  # Japanese and Chinese, with no spaces between words: three characters count as one
TALK = 'chat_stretches'  # the flag for reading what was said around a chat's message that a search finds (search_ask_talk)
AREAS = (None, 'work', 'personal')
FOUND = 16          # messages the search brings back before the best SOURCES go in
TYPED = 4           # messages beside those that only the question as they typed it finds (search_ask_typed)
FOUND_IN_DAYS = 400  # keyword matches looked at for a question about a time, before only those days are kept
PEOPLE = 8          # people with the name asked about that are weighed
CLEARLY = 5         # times as much in touch as with the next one: then someone is the closest with their label
SAME_LABEL = 3      # with one label ("my accountant") that are all read; more, and it asks which one
NEWEST = 120        # of the connections asked about, the newest looked at for what came in
RECENT = 200        # newest messages looked at for who sent them: the Graph has what came in since its last build only later
# What else the search finds: their tasks, project tools, CRM, comments on documents and calendar. Never the phone's notifications,
# The Machine's own notices, feeds or what a Fleet sent; meeting notes, documents and purchases have a place of their own (ask_memory.py)
def _record(kind, v):
    if v['family'] == event_kinds.MEETING:
        return kind.endswith(('.event', '.meeting'))
    group = (services.SERVICES.get(v['service']) or {}).get('group') if v['family'] == event_kinds.CARD else None
    return group in (services.WORK, services.CODE) and not kind.endswith(('.ci', '.check')) or v['service'] == 'salesforce' \
        or group == services.DOCS and kind.endswith(('.task', '.comment', '.mention', '.suggestion'))


RECORDS = frozenset(k for k, v in event_kinds.KINDS.items() if _record(k, v))
RECORDS_SHOWN, RECORDS_EACH = 3, 2  # of those beside the messages, and of one service
FIGURES = 2         # overviews of a service's own numbers (Rankshift, Trakkr)
LATELY = dt.timedelta(hours=3)  # someone else with the name asked about who wrote in this time may be the one meant
LATER = 6           # messages of those
LATEST = 8          # the newest, when nothing came in since the time asked about
THERE, BEYOND = 8, 4  # messages of the place asked about and from elsewhere, when nothing there matches the subject
PERSON_ROWS = 400   # of one person's messages in the days asked about, the newest looked at
EXAMPLE_PEOPLE = 6  # people from the open to-dos a suggested question may be about
WORD_LEADS = 3      # the best keyword matches that always reach the answer's messages
# Nothing kept here answers a question: the owner's own mailboxes are searched live (search_ask_mailbox), at most
MAILBOX_ACCOUNTS = 3  # mailboxes of the area in view
MAILBOX_FOUND = 5     # messages from each
MAILBOX_SECONDS = 15  # for all of it; slower, and it says those couldn't be searched
MAILBOX_WORDS = 4     # of the subject's words
MAYBE, NAMESAKES, MAYBE_REST = 5, 4, 6  # people someone asked about may be, those by last name alone, and other messages read with theirs
NAMING, BY_NAMING = 4, 4  # messages that name what someone nobody knows is, and those right beside them in a chat (search_ask_naming)
SIGN_ROWS, SIGNS_EACH, THEIRS_EACH = 40, 2, 3  # messages looked at for who that is; of each one, those that may show it and those about the subject
WAITING = 8           # first answers whose mailbox search still runs, kept for the page to ask on
BROWSING = search_ask.BROWSING  # pages and searches from Browser history a question reads at most, beside the messages
DAYS_BROWSING = 400  # of a question's days, the newest pages and searches looked at when too few match its words
SEARCH_BROWSING = 5  # pages and searches the owner's own search (palette, results page) lists beside the messages
# A question about their own web searches or pages (the first turn's "web") reads only Browser history, at most
WEB_SEARCHES = 12    # searches, its subject's first, then spread over its days
WEB_LOOKED = 6       # searches for the subject whose pages a question about pages gets too (all_data)
FOLLOW = 2           # pages opened after each of those, within
FOLLOW_MINUTES = 10  # of it, before their next search
WEB_PAGES = 20       # pages, for one about the pages they opened
WEB_WINDOW = 5000    # of its days, the newest searches or pages it spreads those over (ids only)


def _meta(r):
    return r['metadata'] if isinstance(r['metadata'], dict) else json.loads(r['metadata'] or '{}')


def browsers(config, accounts):
    """Of these account ids, Browser history's."""
    return [a['id'] for a in config.get('accounts', []) if a.get('service') == browser_history.SERVICE and a.get('id') in accounts]


def spread(rows, limit):
    """At most limit of these rows (newest first), spread over all of them rather than only the newest, so a busy
    week reads as a week and not as its last afternoon."""
    if len(rows) <= limit:
        return list(rows)
    step = len(rows) / limit
    return [rows[int(n * step)] for n in range(limit)]


def person_words(name, node):
    """Every word a person is found by, as name_starts.people keeps them: one way for all who ask it."""
    return set(graph.name_words(name, node)) | name_words(name)


def name_words(name):
    """The whole words of a name, without accents and case, in any alphabet."""
    words = {help_search.fold(w).casefold() for w in re.findall(r'\w+', str(name or ''))}
    return words if '@' not in str(name or '') and any(len(w) > 1 for w in words) else set()


def names(asked, row):
    """Whether a message's own words have each word of a name, with a short ending too (Milas). A chat's title is who it is with, no words of theirs."""
    words = {help_search.fold(w).casefold() for w in re.findall(r'\w+', f"{'' if ask_people.chat_of(row) else row['title'] or ''} {row['body'] or ''}")}
    return bool(asked) and all(a in words or len(a) > 2 and any(w.startswith(a) and len(w) <= len(a) + 2 for w in words) for a in asked)


def sender_name(meta):
    """The name on a message of who sent it."""
    return search_ask._who({k: meta.get(k) for k in ('sender_display', 'from')})


def sender_full(meta, other):
    """The same, with their address when it is the name of another too."""
    name, address = sender_name(meta), graph.addresses(meta.get('from'))[:1]
    return f'{name} ({address[0][1]})' if address and name_words(name) == name_words(other) else name


def search_ask_looks(read, listed, question):
    """Where it looks now, as its step: a person by the name the question has, or the one place it names."""
    picks = read.get('connections') or ()
    if read.get('web'):
        turn_steps.step(i18n.t('Searching your browser history'))
    elif len(picks) == 1 and isinstance(picks[0], int) and 0 < picks[0] <= len(listed):
        turn_steps.step(i18n.t('Searching {}', listed[picks[0] - 1]['name']))
    elif person := '' if read.get('relation') else turn_steps.named(read.get('person'), question):
        turn_steps.step(i18n.t('Looking up {} in your messages', person))
    else:
        turn_steps.step(i18n.t('Searching your messages'))


def ask_error(step, error):
    """{'error': True, 'reason', 'message'} for a question its model turn didn't answer, with what the owner can do: the
    hour's questions were all asked ('limit'), the model was slower than the turn may take ('late': a busy model or
    Gateway, so a minute later it often answers), the turn never started because another `openclaw` command held the
    Machine's slot ('busy'), or it couldn't be reached ('unreachable': its sign-in or service).
    Older apps show their own words for {'error': True} and leave the rest."""
    from machine.help import chat as help_chat
    if isinstance(error, search_ask.Unavailable):
        reason, message = 'limit', i18n.t('That’s a lot of questions for one hour. Try again a bit later.')
    elif isinstance(error, help_chat.Unavailable) and error.reason == 'late':
        reason, message = 'late', i18n.t('Your model is slow to answer right now. Try again in a minute.')
    elif isinstance(error, help_chat.Unavailable) and error.reason == 'plan_limit':
        reason, message = 'limit', str(error)  # the owner's ChatGPT plan: only they can lift it
    elif isinstance(error, help_chat.Unavailable) and error.reason == 'busy':
        reason, message = 'busy', i18n.t('Your Machine is busy. Try again in a moment.')
    else:
        reason, message = 'unreachable', i18n.t('Can’t reach your model right now. Check it in Settings, Model.')
    LOG.info('search ask not %s error=%s reason=%s', step, type(error).__name__, reason)
    return {'error': True, 'reason': reason, 'message': message}


def _with_label(label, role):
    """What someone is to the owner with one more to it, in the 60 characters a role has: "Friend, plumber". Never without what was there."""
    role = role[:60].strip()
    if not label or role.casefold() in label.casefold():
        return label or role
    return f'{label}, {role}' if len(label) + len(role) <= 58 else label


SHOWN = browser_history.SHOWN.format(e='events')
# What was searched or opened: the newest, those in some days, and the pages opened between two times, first to last
_BROWSED = f'SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND kind=? AND deleted=0 AND {SHOWN} ORDER BY occurred_at DESC LIMIT ?'
_BROWSED_IN = f'SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND kind=? AND deleted=0 AND {SHOWN} AND occurred_at>=? AND occurred_at<? ORDER BY occurred_at DESC LIMIT ?'
_OPENED_AFTER = f"SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND kind='browser.visit' AND deleted=0 AND {SHOWN} AND occurred_at>? AND occurred_at<? ORDER BY occurred_at LIMIT ?"


class Until(threading.Event):
    """An Event that is also set once its seconds are over: a search whose page closed ends by itself too."""

    def __init__(self, seconds):
        super().__init__()
        self.until = time.monotonic() + seconds

    def is_set(self):
        return super().is_set() or time.monotonic() >= self.until


class SearchAskApp:
    ACTIONS = {'search_ask': 'search_ask_action', 'search_ask_examples': 'search_ask_examples_action'}
    ask_chars = None  # the room for those: ask_memory.MEMORY_CHARS unless it has its own
    ask_blocks = ask_memory.BLOCKS  # what is read beside the messages; a connected AI's question has its own (machine/app/ask_seen.py)

    def search_ask_action(self, name, args, owner_dashboard):
        if not owner_dashboard:
            raise OwnerError('Ask from search is only in your own dashboard.')
        asks = self.__dict__.setdefault('waiting_owner_asks', set())
        request = object()
        asks.add(request)
        try:
            if args.get('more'):
                return self.search_ask_more(args['more'])
            area, staged = self.search_ask_area(args), args.get('staged') is True
            work = lambda over: self.search_ask(args.get('query'), area, args.get('plan'), args.get('before'), staged=staged, over=over, own=True)
            found, joined = ASKED.run(ASKED.key(args.get('query'), id(self), area, args.get('plan'), args.get('before')), args.get('turn'), work, self.search_ask_waited)
            if joined:
                LOG.info('search ask joined the same question under way')
            if joined and not staged and found.get('more'):  # the one under way came in two parts, and this page takes one
                rest = self.search_ask_more(found['more'])
                found = {k: v for k, v in found.items() if k != 'more'} if rest.get('same') and not found.get('looking') else {'none': True} if rest.get('same') else rest
            return found
        except ask_joined.Over:
            return {'none': True}
        finally:
            asks.discard(request)

    def search_ask_examples_action(self, name, args, owner_dashboard):
        if not owner_dashboard:
            raise OwnerError('Ask from search is only in your own dashboard.')
        if not getattr(self, 'ask_model', None) and has_model(self.config, wait=False):
            import model_service
            model_service.warm(self.config)  # the search is open: a question may follow, so load the model helper now
        area = self.search_ask_area(args)
        if area not in self.__dict__.setdefault('_ask_spoken', {}):  # after a restart: what the first turn waits for, read from the disk now
            threading.Thread(target=self.search_ask_spoken, args=(area,), name='ask-ready', daemon=True).start()
        return self.search_ask_examples(args.get('people'), area)

    @staticmethod
    def search_ask_area(args):
        area = args.get('area')
        area = None if area in (None, '', 'all') else area
        if area not in AREAS:
            raise OwnerError('Pick All, Work or Personal.')
        return area

    def search_ask_accounts(self, area):
        """The connections of the area the owner is looking at: every one for All."""
        return [a['id'] for a in self.config.get('accounts', []) if a.get('id') and (area is None or graph.account_side(a) == area)]

    def search_ask_within(self, area, only=None):
        """The area's connections, or of those the ones a question is about (only: ask_connections.resolve's ids)."""
        accounts = self.search_ask_accounts(area)
        if only is None:
            return accounts
        chats = self.search_ask_coding() if area is None and ask_connections.AI_CHATS.keys() & set(only) else ()
        return [a for a in (*accounts, *chats) if a in only]

    @staticmethod
    def search_ask_kinds(only):
        """The kinds to read by date: messages, and the chats with an AI when the question is about those."""
        return [*graph.MESSAGE_KINDS, *(coding_chats.SESSION_KINDS if ask_connections.AI_CHATS.keys() & set(only or ()) else ())]

    def search_ask_keep(self, rows, area):
        """Rows without the threads the review judged to be the other side's: about the owner's own life with Work, with a client or
        the team with Personal (machine/todo_areas.py, knowledge.held)."""
        others = {'work': ('personal',), 'personal': ('client', 'internal')}.get(area)
        if not others or not rows:
            return rows
        try:
            with self.store.connect() as db:
                calls = {r[0]: r[1] for r in db.execute('SELECT thread,verdict FROM share_threads')}
        except sqlite3.OperationalError:
            calls = {}  # no Shared Graph here
        return [r for r in rows if calls.get(shared_graph.thread_of(r['kind'], _meta(r), r['id'])) not in others]

    def search_ask_rows(self, question, area, days=None, hits=None, only=None, waits=None, pages=True):
        """The messages the palette's search finds for the question (by meaning and keywords where local embeddings run,
        else by keywords), best first, in the area's connections only. days: (from, until) UTC bounds to keep only
        those days' messages. hits: {'ids', 'starts'} to fill with everything the search found, messages or not (the
        meeting notes and promises Ask reads from it, machine/app/ask_memory.py). only: the connections it is about. waits: a list for the
        seconds its vector took. pages: with those of Browser history."""
        accounts = self.search_ask_within(area, only)
        # Private, mixed-area coding notes are in the owner's All search. A mailbox or company lookup never includes them.
        coding = self.search_ask_coding() if area is None and only is None else []
        accounts += coding
        if not accounts:
            return []
        order, starts = [], {}

        def asked(settings):  # the question's own is there since it was typed: the server answers one at a time
            began = time.monotonic()
            try:
                return self.store.asked_vectors.get(settings, embeddings.query_text(question), 8)
            finally:
                took = time.monotonic() - began
                timing.spent('ask_rows_vector', took)
                if waits is not None:
                    waits.append(took)
        if embeddings.settings(self.config):
            found, semantic = self.related(accounts, (), question, FOUND if not days else 40, timeout=8, query_vector=asked)
            order, starts = [i for i, _ in found], embeddings.starts(found)
            if semantic and not days:  # the best matches by words go in too: a name or place asked is never left out
                with timing.phase('ask_leads'), self.store.connect() as db:
                    leads = embeddings.best_word_hits(db, accounts, question, WORD_LEADS)
                    order = embeddings.words_lead(order, leads, search_ask.SOURCES)
                    compare_orders.then(lambda ids: embeddings.words_lead(ids, leads, search_ask.SOURCES))
        if days or not order:
            with self.store.connect() as db:
                order += [i for i in embeddings.fts_ids(db, accounts, question, FOUND_IN_DAYS if days else FOUND) if i not in order]

        def browsing():
            with timing.phase('ask_pages'):
                return self.search_ask_browsing(question, accounts, days) if pages else []
        if not order:  # no message matches: the pages and searches still may
            return browsing()
        if hits is not None:
            hits.update(ids=order[:FOUND if not days else FOUND_IN_DAYS], starts=starts)
        with timing.phase('ask_rows_read'):
            rows = self.store.events(accounts, event_ids=order, kinds=[*graph.MESSAGE_KINDS, *coding_chats.SESSION_KINDS, *event_kinds.FIGURE_KINDS, *self.search_ask_records])
        for row in rows:  # a long one that matched further on: the answer reads that part, not its start
            if row['kind'] not in (*coding_chats.SESSION_KINDS, *event_kinds.FIGURE_KINDS) and row['id'] in starts and len(row['body']) > search_ask.SOURCE_CHARS:
                row['body'] = embeddings.passage_text(row['body'], starts[row['id']])
        if days:
            rows = [r for r in rows if self.search_ask_in(r, days)]
        place = {e: n for n, e in enumerate(order)}
        rows.sort(key=lambda r: place.get(r['id'], len(place)))
        beside = self.search_ask_beside_messages([r for r in rows if r['kind'] in self.search_ask_records])
        rows = [r for r in rows if r['kind'] not in self.search_ask_records]
        if not days and (numbers := [n for n, r in enumerate(rows) if r['kind'] in event_kinds.FIGURE_KINDS]):
            # not a row per day, which would push the messages out: the last weeks' overview, where the first one stood
            overviews = self.store.events(sorted({rows[n]['account_id'] for n in numbers}), kinds=list(event_kinds.FIGURE_OVERVIEWS), limit=FIGURES)
            rows[numbers[0]:] = [*overviews, *(r for r in rows[numbers[0]:] if r['kind'] not in event_kinds.FIGURE_KINDS)]
        rows = self.search_ask_keep([*rows, *beside], area)
        beside = [r for r in rows if r.get('record')]
        return [r for r in rows if not r.get('record')][:FOUND if not days else search_ask.SCOPED_SOURCES] + beside + browsing()

    search_ask_records = RECORDS  # none for a connected AI, which has tools of its own for what it may see (machine/app/ask_seen.py)

    @staticmethod
    def search_ask_beside_messages(rows):
        """The best few of RECORDS the search found (best first), in places of their own after the messages: no message gives way for one."""
        out, had, titles = [], collections.Counter(), set()
        for r in rows:
            service, title = event_kinds.KINDS[r['kind']]['service'], ' '.join(str(r['title'] or '').casefold().split())
            if had[service] < RECORDS_EACH and title not in titles:  # a weekly meeting is one
                had[service] += 1
                titles.add(title)
                out.append({**r, 'typed': True, 'record': True})
        return out[:RECORDS_SHOWN]

    def search_ask_about_them(self, rows, plan, scope, early):
        """A question about someone and a subject ("when is Noor's passport due?") reads their messages; a task, deal or comment that the search
        for the whole question found and that has a word of the subject (or the name of somebody nobody knows: a company) comes after them. That search ran already (early): nothing waits for it twice."""
        subject = {w for w in name_words(plan.get('about') or '') if len(w) > 3}
        named = name_words(scope.get('unknown') or '') or None
        if not ((subject or named) and self.search_ask_records) or any(r.get('record') for r in rows):
            return rows
        days = search_ask.bounds(scope['start'], scope['end'], scope['tz']) if scope.get('start') else None
        fits = lambda words: subject & words or named and named <= words
        more = [r for r in (early.result() or [()])[0] if r.get('record') and fits(name_words(f"{r['title']} {r['body']}")) and (not days or self.search_ask_in(r, days))]
        if more:
            scope['none'] = False
        return [*rows, *more]

    # What a connected AI's Ask has of its own (machine/app/ask_seen.py)
    search_ask_counted = False  # whether the question counts elsewhere, not toward the owner's hour

    def search_ask_coding(self):
        return coding_chats.account_ids(self.config, self.store)

    def search_ask_clean(self, text):
        """A document's text as it goes in the prompt."""
        return text

    def search_ask_used(self, memory):
        """Keeps what the answer's prompt held: ids only."""
        memory_use.record(self.store, 'ask', memory.rows())

    def search_ask_may(self):
        """Raises when the question may not go on: asked before each model turn."""

    def search_ask_beside(self, search, *args, **more):
        """A search of its own beside this thread: its Future. What it raises shows only to who asks for the result."""
        parts = {}

        def timed():
            with timing.beside(parts):
                return search(*args, **more)
        pool = concurrent.futures.ThreadPoolExecutor(1, thread_name_prefix='ask-search')
        running = pool.submit(timed)
        running.parts = parts
        pool.shutdown(wait=False)
        return running

    def search_ask_early(self, question, area, vector=None):
        """The search for the question as they typed it, made while the first turn still reads it: (rows, hits, the orders
        compared, compare_orders.question). Every question without a person or a time needs it (search_ask_found). None when
        its vector didn't come: a slow server isn't asked again for a question that may not need it."""
        if vector and not vector.get():
            return None
        hits = {}
        with compare_orders.question(embeddings.settings(self.config)) as orders:
            return self.search_ask_rows(question, area, hits=hits), hits, orders

    def search_ask_found(self, question, plan, area, hits, orders, early=None):
        """(rows, more) for a question about no one person or time: what the search finds for its subject, and what
        search_ask_typed adds from, side by side. early: search_ask_early's Future, when the first turn ran."""
        about = plan.get('about') or ''
        if not about:  # the question itself is what is searched
            if not (ahead := early and early.result()):
                return self.search_ask_rows(question, area, hits=hits), None
            rows, found, compared = ahead
            hits.update(found)
            orders.extend(compared)
            return rows, None
        words = ' '.join(dict.fromkeys([about, *(plan.get('words') or ())]))
        beside = self.search_ask_beside(self.search_ask_rows, words, area, pages=False) if words != about else None
        typed = None if early else self.search_ask_beside(self.search_ask_rows, question, area, pages=False)
        rows = self.search_ask_rows(about, area, hits=hits)
        with timing.phase('ask_typed'):  # what is left of their time
            ahead = (early.result() or [self.search_ask_rows(question, area, pages=False)])[0] if early else typed.result()
            more = beside.result() if beside else rows
        for name, side in (('typed', early or typed), ('words', beside)):  # what each of them was, for the line about a slow one
            timing.besides(name, side.parts if side else {})
        return rows, (ahead, more)

    def search_ask_typed(self, question, plan, area, rows, days=None, only=None, more=None):
        """The rows the search found for the question's subject and, in at most TYPED places of their own after them, what it finds only for the
        question as they typed it or with the words the first turn gave in other languages: a subject taken too narrowly, or a message
        in another language, is still found, and nothing the subject found gives way for it. more: those two lists, when they were searched already (search_ask_found)."""
        about = plan.get('about') or ''
        if not about:
            return rows  # the question itself was searched
        have = {r['id'] for r in rows}
        waits = []
        if more is None:
            with concurrent.futures.ThreadPoolExecutor(2) as pool:  # side by side: the answer waits for them
                more = list(pool.map(lambda q: self.search_ask_rows(q, area, days, None, only, waits, pages=False), (question, ' '.join(dict.fromkeys([about, *(plan.get('words') or ())])))))
            timing.spent('ask_typed_vector', max(waits, default=0))  # the rest of it is the search itself
        more = self.search_ask_fused(*more)
        return rows + [{**r, 'typed': True} for r in more if r['id'] not in have and r['kind'] in graph.MESSAGE_KINDS][:TYPED]

    def search_ask_browsing(self, question, accounts, days=None, limit=BROWSING, *, matches_only=False):
        """The owner's own Ask reads Browser history too, a little: at most `limit` pages and searches whose words
        match, after the messages (the Ask action is owner-only; connected AIs and Friends never get these accounts).
        A question about some days ("what did I look up last week?") also reads what they searched and opened in those
        days when too few match its words: their searches first, spread over the days, then pages the same way.
        Private preparations use matches_only: rank visible matches in the supplied date range and never fill from it."""
        browsing = browsers(self.config, accounts)
        if not browsing:
            return []
        kinds = list(browser_history.KINDS)
        with self.store.connect() as db:
            ids = embeddings.fts_ids(db, browsing, question, limit * 10 if days else limit * 3, few=True,
                                     **({'kinds': kinds, 'browsing_days': days} if matches_only else {}))
            days_rows = [(r[0], r[1]) for r in db.execute(  # newest first; kind and time are plain, nothing opened
                "SELECT id,kind FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND kind IN (SELECT value FROM json_each(?)) "
                f'AND deleted=0 AND {SHOWN} AND occurred_at>=? AND occurred_at<? ORDER BY occurred_at DESC LIMIT ?',
                (json.dumps(list(browsing)), json.dumps(list(kinds)), days[0], days[1] or now(), DAYS_BROWSING))] if days and not matches_only else []
        rows = self.store.events(browsing, event_ids=ids, kinds=kinds) if ids else []
        if matches_only and rows:
            with self.store.connect() as db:
                rows = [r for r in rows if browser_history.not_removed(db, r)]
        place = {e: n for n, e in enumerate(ids)}
        found = search_ask.collapse(sorted((r for r in rows if not days or self.search_ask_in(r, days)), key=lambda r: place.get(r['id'], len(place))))[:limit]
        if days_rows and len(found) < limit:
            have = {r['id'] for r in found}
            searches = spread([i for i, kind in days_rows if kind == 'browser.search' and i not in have], limit - len(found))
            room = limit - len(found) - len(searches)
            pages = spread([i for i, kind in days_rows if kind != 'browser.search' and i not in have], room) if room > 0 else []
            more = {r['id']: r for r in self.store.events(browsing, event_ids=searches + pages, kinds=kinds)} if searches or pages else {}
            found += [more[i] for i in searches + pages if i in more]
        return search_ask.collapse(found)

    def search_ask_web(self, what, about, browsers, days=None):
        """(rows, nomatch) for a question about the owner's own web searches or pages (what: 'searches' or 'pages',
        search_ask.WEB), from Browser history only (browsers: its accounts in view), in the days asked about. Those
        about its subject first (by their words), then the rest of the days, spread over them (without days, over the
        newest); a page or search that repeats is one (search_ask.collapse). With searches, each one's pages opened after
        it come too: at most FOLLOW, within FOLLOW_MINUTES and before the next one. nomatch: none is about the subject."""
        kind, cap = ('browser.search', WEB_SEARCHES) if what == 'searches' else ('browser.visit', WEB_PAGES)
        asked = json.dumps(list(browsers))
        with self.store.connect() as db:
            matched = embeddings.fts_ids(db, browsers, about, cap * 10) if about else []
            newest = [r[0] for r in (
                db.execute(_BROWSED_IN, (asked, kind, days[0], days[1] or now(), WEB_WINDOW)) if days else db.execute(_BROWSED, (asked, kind, WEB_WINDOW)))]
        place = {e: n for n, e in enumerate(matched)}
        rows = search_ask.collapse(sorted((r for r in self.store.events(browsers, event_ids=matched, kinds=[kind]) if not days or self.search_ask_in(r, days)),
                                          key=lambda r: place[r['id']]) if matched else [])[:cap]
        if what == 'pages' and matched and feature_flags.on(self.config, feature_flags.ALL_DATA):  # a page whose title doesn't say it: what they opened from a search for it
            looked = sorted((r for r in self.store.events(browsers, event_ids=matched, kinds=['browser.search']) if not days or self.search_ask_in(r, days)),
                            key=lambda r: place[r['id']])[:WEB_LOOKED]
            after, have = self.search_ask_opened(browsers, looked), {r['id'] for r in rows}
            rows += [p for r in looked for p in [r, *({**p, 'looked': r['title']} for p in after[r['id']])] if p['id'] not in have and after[r['id']]]
        nomatch = bool(about) and not rows
        if len(rows) < cap:
            have = {r['id'] for r in rows}
            rest = spread([i for i in newest if i not in have], 3 * (cap - len(rows)))  # ids only, nothing opened; room for repeats
            more = sorted(self.store.events(browsers, event_ids=rest, kinds=[kind]) if rest else [], key=lambda r: r['occurred_at'], reverse=True)
            rows += spread(search_ask.collapse(more), cap - len(rows))
        if what != 'searches' or not rows:
            return rows, nomatch
        after = self.search_ask_opened(browsers, rows)
        return rows + [p for r in rows for p in after[r['id']]], nomatch

    def search_ask_opened(self, browsers, searches):
        """{search id: the pages opened after it}, at most FOLLOW, within FOLLOW_MINUTES and before the next of these searches."""
        times, after = sorted({r['occurred_at'] for r in searches}), {}
        with self.store.connect() as db:
            for r in searches:
                start = dt.datetime.fromisoformat(str(r['occurred_at']).replace('Z', '+00:00'))
                until = min([(start + dt.timedelta(minutes=FOLLOW_MINUTES)).isoformat(), *(t for t in times if t > r['occurred_at'])])
                after[r['id']] = [x[0] for x in db.execute(_OPENED_AFTER, (json.dumps(list(browsers)), r['occurred_at'], until, FOLLOW * 3))]
        pages = {p['id']: p for p in self.store.events(browsers, event_ids=[i for ids in after.values() for i in ids], kinds=['browser.visit'])} \
            if any(after.values()) else {}
        return {i: search_ask.collapse([pages[x] for x in ids if x in pages])[:FOLLOW] for i, ids in after.items()}

    def search_browsing(self, query):
        """The pages and searches of Browser history that the owner's own search lists after the messages (api/events
        for every account, with words: the palette and the results page), at most SEARCH_BROWSING, by their words; a page
        that repeats is listed once (search_ask.collapse). Only the owner's dashboard asks: the events action that
        connected AIs, the agent and Fleets read leaves them out."""
        rows = self.search_ask_browsing(query, self.search_ask_accounts(None), limit=SEARCH_BROWSING)
        with self.store.connect() as db:
            far = embeddings.weak(db, query, rows) if rows else ()  # one word in common is no match
        return [r for r in rows if r['id'] not in far]

    @staticmethod
    def search_ask_in(row, days):
        try:
            at = dt.datetime.fromisoformat(str(row['occurred_at']).replace('Z', '+00:00'))
        except ValueError:
            return False
        at = at if at.tzinfo else at.replace(tzinfo=dt.timezone.utc)
        start, until = (dt.datetime.fromisoformat(d) if d else None for d in days)
        return (not start or at >= start) and (not until or at < until)

    def search_ask_days_rows(self, area, days, only=None):
        """The messages of those days in the area, spread over them: a question about a time with nothing more to look
        for. only: the connections it is about."""
        accounts = self.search_ask_within(area, only)
        if not accounts:
            return []
        with self.store.connect() as db:
            ids = embeddings.seen_first(db, lambda most: [r[0] for r in db.execute(
                'SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND kind IN (SELECT value FROM json_each(?)) AND deleted=0 AND occurred_at>=? AND occurred_at<? '
                'ORDER BY occurred_at DESC LIMIT ?', (json.dumps(list(accounts)), json.dumps(self.search_ask_kinds(only)), days[0], days[1], most))], PERSON_ROWS)
        rows = self.store.events(accounts, event_ids=ids, kinds=self.search_ask_kinds(only)) if ids else []
        return spread(self.search_ask_keep(rows, area), search_ask.SCOPED_SOURCES)

    def search_ask_recent(self, area, only, days=None, limit=RECENT):
        """The newest messages in the area (only: of the connections a question is about), newest first, in the days."""
        accounts = self.search_ask_within(area, only)
        if not accounts:
            return []
        with self.store.connect() as db:
            until = min(now(), days[1] or now()) if days else now()
            ids = embeddings.seen_first(db, lambda most: newest.first_ids(
                db, accounts, self.search_ask_kinds(only), most, after=days[0] if days else None, before=until + ' '), limit)  # that moment too
        rows = self.store.events(accounts, event_ids=ids, kinds=self.search_ask_kinds(only)) if ids else []
        rows.sort(key=lambda r: r['occurred_at'], reverse=True)
        return self.search_ask_keep(rows, area)

    def search_ask_spoken(self, area):
        """The languages the newest messages here are in ('Dutch'), so the first turn gives words for the subject in each. Told on
        the Machine from small words and kept in memory only: for a minute while there are few messages, else for ten minutes, and then
        told anew beside the question that finds it old. Somebody's mail comes in on the day they first ask, a mailbox at a time."""
        accounts, kept = sorted(self.search_ask_accounts(area)), self.__dict__.setdefault('_ask_spoken', {})

        def tell():
            rows = self.search_ask_recent(area, None, limit=languages.SAMPLE)
            found = languages.spoken(r['body'] for r in rows if not review.bulk_kind(r['kind'], _meta(r), r['title']))
            kept[area] = accounts, found, time.monotonic(), len(rows) >= languages.SAMPLE
        for_, found, at, many = kept.get(area, (None, [], 0, False))
        old = time.monotonic() - at
        if for_ != accounts or not many and old > 60:
            tell()
        elif old > 600:
            kept[area] = accounts, found, time.monotonic(), many  # one look at a time
            threading.Thread(target=tell, name='ask-languages', daemon=True).start()
        return kept[area][1]

    def search_ask_newest(self, area, only, mine, said_by, days=None):
        """The newest messages of the connections a question is about, when it asks for nothing more: what came in, or
        what the owner sent when it asks that."""
        return [r for r in self.search_ask_recent(area, only, days, NEWEST) if r['kind'] in coding_chats.SESSION_KINDS or mine(_meta(r)) == (said_by == 'owner')][:search_ask.SCOPED_SOURCES]

    def search_ask_beyond(self, scope, rows, look, area, only, search):
        """The messages of the place a question names (rows), where nothing matches its subject, and after them what
        search(connections) finds in the rest of the area in view: the subject may be meant elsewhere, or the place was
        only mentioned. scope['beyond'] says where each of those is from. look: false for a place that can't be read now
        (what it misses says nothing), or without a subject."""
        others = [a for a in self.search_ask_accounts(area) if a not in only] if look else []
        found = search(others)[:BEYOND] if others else []
        if not found:
            return rows
        accounts = {a['id']: a for a in self.config.get('accounts', []) if a.get('id')}
        scope['beyond'] = {r['id']: ask_connections.name(accounts[r['account_id']], accounts.values()) for r in found}
        return rows[:THERE] + found

    def search_ask_owner(self, db):
        """mine(meta): whether the owner wrote a message (their address, Slack user or own number; a sent mail)."""
        owner = graph.Owner(self.config, db)

        def mine(m):
            if m.get('from_me') in (True, 'true', 'True', 1) or 'SENT' in (m.get('labels') or ()):
                return True
            if m.get('user_id') and m.get('user_id') in owner.slack:
                return True
            return any(a in owner.emails for _, a in graph.addresses(m.get('from'))[:1])
        return mine

    def search_ask_people(self, db, name):
        """[(node row, words)] for the people the name or address asked about could be: every word asked is a word of
        their name (so "Andrea" is never "Andreas"), or it is one of their addresses."""
        words = name_words(name)
        found = []
        among = name_starts.people(db, words, [name.lower(), 'email:' + name.lower()], person_words)
        for r in graph.find(db, name, 200, kinds=('person',), among=among):
            info = json.loads(r['info'] or '{}')
            ids = {str(i).lower() for i in [r['id'], *(info.get('ids') or ())]}
            theirs = graph.name_words(r['name'], r['id'])
            if (words and words <= (set(theirs) | name_words(r['name']))) or name.lower() in ids or 'email:' + name.lower() in ids:
                found.append((r, theirs, ids))
        return found[:PEOPLE * 4]

    def search_ask_named(self, db, question, accounts):
        """The organizations and projects the question names (ask_memory.named)."""
        return ask_memory.named(db, question, accounts)

    def search_ask_org(self, db, row):
        """The organization a person is at, or None."""
        return graph.resolve(db, json.loads(row['info'] or '{}').get('org') or '')

    def search_ask_person_ids(self, db, node, days, accounts, limit=PERSON_ROWS):
        """Event ids of their messages (the Graph has them directly on it, or they wrote it in a group; not a guess), newest first, in the days."""
        return [i for i, _, _ in ask_people.ids(db, node, days, accounts, limit)]

    def search_ask_person_rows(self, node, words, ids, days, area, said_by, mine, limit=PERSON_ROWS, only=None, recent=()):
        """Their messages in the days (newest first): with said_by 'person' only the ones they wrote, with 'owner' only
        the owner's. only: the connections the question is about. recent: the newest messages there, of which the Graph
        may not have theirs yet (search_ask_with)."""
        accounts = self.search_ask_within(area, only)
        if not accounts:
            return []
        with self.store.connect() as db:
            found = ask_people.ids(db, node, days, accounts, limit)
        order, group = [i for i, _, _ in found], {i for i, _, direct in found if not direct}  # what they wrote in a group
        order += [r['id'] for r in recent if r['account_id'] in accounts and r['id'] not in order and self.search_ask_with(_meta(r), words, ids, mine)]
        if not order:
            return []
        rows = self.store.events(accounts, event_ids=order, kinds=list(graph.MESSAGE_KINDS))
        rows.sort(key=lambda r: r['occurred_at'], reverse=True)
        rows = self.search_ask_keep(rows, area)
        if said_by == 'person':
            rows = [r for r in rows if r['id'] in group or self.search_ask_theirs(_meta(r), words, ids, mine)]
        elif said_by == 'owner':
            rows = [r for r in rows if mine(_meta(r))]
        return rows

    @staticmethod
    def search_ask_with(m, words, ids, mine):
        """Whether a message the Graph may not have yet is surely from this person (one of their addresses or chat ids, or
        in a chat without an address their whole name), or from the owner to one of their addresses."""
        known = lambda field: any('email:' + a in ids or a in ids for _, a in graph.addresses(m.get(field)))
        if mine(m):
            return known('to') or known('cc')
        if known('from') or ask_people.known_sender(m, ids):
            return True
        return not graph.addresses(m.get('from')) and graph.name_match(graph.name_words(sender_name(m)), words) == 'same'

    @staticmethod
    def search_ask_theirs(m, words, ids, mine):
        """Whether they wrote this message: not the owner, and from one of their addresses, by their name, or in a chat
        with only the two of them."""
        if mine(m):
            return False
        sender = graph.addresses(m.get('from'))[:1]
        if sender and ('email:' + sender[0][1] in ids or sender[0][1] in ids) or ask_people.known_sender(m, ids):
            return True
        said = search_ask._who({k: m.get(k) for k in ('sender_display', 'from')})
        if said and words and graph.name_match(graph.name_words(said), words):
            return True
        one_to_one = m.get('conversation_type') in ('dm', 'im') or str(m.get('chat_id') or '').endswith('@s.whatsapp.net')
        return one_to_one and not said

    def search_ask_about(self, people, about, area, days, only, said_by, mine, recent, vector=None, also='', **time):
        """(rows, the ones beside theirs) for a question about a subject and these people ([(node, name words, ids)]): what they wrote that is
        about it, just before it was named, and lately (ask_people.pick), best first. also: more words for the subject. time: pick's own words for the time it is about."""
        accounts = self.search_ask_within(area, only)
        if not accounts or not people:
            return [], []
        with timing.phase('ask_people'), self.store.connect() as db:
            found = [ask_people.ids(db, node, days, accounts) for node, _, _ in people]
        groups = [{i for i, _, direct in one if not direct} for one in found]

        def wrote(row, who):
            m, (_, words, ids) = _meta(row), people[who]
            return mine(m) if said_by == 'owner' else said_by != 'person' or row['id'] in groups[who] or self.search_ask_theirs(m, words, ids, mine)
        fresh = [[r for r in recent if r['account_id'] in accounts and self.search_ask_with(_meta(r), words, ids, mine)] for _, words, ids in people]
        settings = embeddings.settings(self.config)
        with timing.phase('ask_vector'):  # what is left of its wait: it was asked for before the first turn
            asked = vector.get() if vector and about and settings else None
        return ask_people.pick(self.store, list(zip(found, fresh)), ' '.join([about, *also]) if about else '', accounts, lambda rows: self.search_ask_keep(rows, area), wrote,
                               search_ask.SCOPED_SOURCES, settings, asked, days, **time)

    @staticmethod
    def search_ask_role(db, row):
        """What this person is to the owner ("What they are to you" on their page), or ''."""
        role = db.execute("SELECT role FROM person_roles WHERE identifier IN (SELECT value FROM json_each(?)) AND role<>'' ORDER BY source='owner' DESC LIMIT 1",
                          (json.dumps([row['id'], *(json.loads(row['info'] or '{}').get('ids') or ())]),)).fetchone()
        return role[0] if role else ''

    def search_ask_scoped(self, question, area, plan, mine, hits=None, listed=(), lang='en', before=(), vector=None, early=None):
        """(rows, scope) for a question the first turn read: about a person, a time, their own mailbox or chat account,
        or several of these. (None, None) when it is about none: the search answers it as before. hits: as for
        search_ask_rows. listed: the connections the first turn could pick from. early: as for search_ask_found."""
        tz = timeutil.local_tz()
        today = self.search_ask_today()
        days = search_ask.bounds(plan['start'], plan['end'], tz) if plan.get('start') else None
        at = dt.datetime.fromisoformat(now())
        scope = {'tz': tz, 'today': today, 'now': at.astimezone(tz), 'start': plan.get('start'), 'end': plan.get('end'), 'said_by': plan['said_by']}
        if ago := plan.get('ago'):  # "8 minutes ago" is seldom exact: twice as far back, and what came in since
            since = at - dt.timedelta(minutes=2 * ago + 5)
            days = (since.isoformat(), '')
            scope.update(ago=ago, since=search_ask.local_at(since.isoformat(), tz))
        only = None
        with self.store.connect() as db:
            got = ask_connections.resolve(self, db, plan, listed, area, ' '.join([*before, question]))
            if got:
                told, readable = ask_connections.facts(self, db, got, area, lang, tz)
                scope['connections'] = {'names': got['names'], 'facts': told}
                only = got['ids']
        if got and not only:  # not connected, or not in view: nothing to read
            return [], scope
        if plan.get('open'):  # no message has the words of such a question
            rows = ask_open.last_words(self, area, plan['open'], mine, days)
            return rows, {**scope, 'open': plan['open'], 'newest': True, 'none': not rows}
        about = plan.get('about') or ''
        timed = ask_time.on(self.config)
        web_in = browsers(self.config, self.search_ask_accounts(area)) if plan.get('web') and not got else []
        someone = plan.get('person') or plan.get('node') or plan.get('nodes')
        if web_in and not someone:  # about their own web searches or pages: those only
            rows, nomatch = self.search_ask_web(plan['web'], about, web_in, days)
            scope.update(web=plan['web'], web_about=about, web_nomatch=nomatch, none=not rows)
            return rows, scope
        if not someone:
            around = ask_time.around(plan, tz, today) if timed and about and not got else []
            if around and not days:  # "for Christmas": what the search finds, and next to it what it finds in the weeks before
                weeks = self.search_ask_beside(self.search_ask_rows, about, area, around[0], pages=False)
                telling = self.search_ask_beside(self.search_ask_telling, area, around[0])
                rows = self.search_ask_fused(self.search_ask_rows(about, area, hits=hits), weeks.result(), telling.result())
                if ahead := early and early.result():  # and what they typed, as it stood: the subject may be taken too narrowly
                    rows = self.search_ask_typed(question, plan, area, rows[:search_ask.SCOPED_SOURCES - TYPED], more=(ahead[0], ()))
                return rows[:search_ask.SCOPED_SOURCES], {**scope, **({'around': plan['day']} if ask_time.when(plan['day'], today) == plan['day'] else {}), 'none': not rows}
            if not days and not got:
                return None, None
            if ago:  # all that came in since, whatever words it has
                rows = self.search_ask_newest(area, only, mine, plan['said_by'], days)
                scope.update(newest=True, late=not rows)
                rows = rows or self.search_ask_newest(area, only, mine, plan['said_by'])[:LATEST]
                scope['none'] = not rows
                return rows, scope
            nearby = timed and days and not got
            wider = ' '.join(dict.fromkeys([about, *(plan.get('words') or ())])) if about else ''  # the subject in the other languages here too
            best = self.search_ask_beside(lambda: self.search_ask_fused(*(self.search_ask_rows(q, area, pages=False) for q in dict.fromkeys((about, wider))))) if nearby and about else None
            rows = self.search_ask_rows(about, area, days, hits, only) if about else []
            also = self.search_ask_rows(wider, area, days, None, only, pages=False) if wider != about else []
            browsing = [r for r in rows if r['kind'] in browser_history.KINDS or r.get('record')]
            if len(browsing) == len(rows):  # no message matches (pages may): those days' messages, or the newest
                rows = self.search_ask_days_rows(area, days, only) if days else self.search_ask_newest(area, only, mine, plan['said_by'])
                if days and not any(r['kind'] in browser_history.KINDS for r in browsing):  # and what they searched and opened in those days
                    browsing += self.search_ask_browsing(about, self.search_ask_within(area, only), days)
                scope['newest'] = not days
                scope['none'] = not rows and not browsing
                if got:
                    scope['nomatch'] = about
                    rows = self.search_ask_beyond(scope, rows, about and readable, area, only, lambda others: self.search_ask_rows(about, area, days, None, others))
                have = {r['id'] for r in also}  # those first, and then what else came then
                rows = also + [r for r in rows if r['id'] not in have] + browsing
                scope['none'] = scope['none'] and not also
            elif also:  # a few places of their own, after what the subject found
                rows = self.search_ask_typed(question, plan, area, rows, more=(also, ()))
            if nearby:
                with self.store.connect() as db:
                    named = ask_time.naming(db, self.search_ask_within(area), plan['start'], plan['end'])
                rows, scope['outside'] = self.search_ask_outside(rows, self.search_ask_event_rows(named, area), ask_time.about_then(best.result(), plan['start'], plan['end']) if best else [])
                scope['none'] = not rows
            return rows, scope
        accounts = self.search_ask_within(area, only)
        if plan.get('called'):
            scope.update(called=plan['called'], labeled=plan.get('labeled') or '', closest=plan.get('closest') or 0)
        recent = self.search_ask_recent(area, only, days)
        if plan.get('nodes'):  # several with the label asked about, or an organization's people: each one's messages
            return self.search_ask_each(scope, plan, about, area, days, only, mine, recent, vector)
        with self.store.connect() as db:
            if plan.get('node'):
                row = graph.resolve(db, plan['node'])
                people = [(row, graph.name_words(row['name'], row['id']), {str(i).lower() for i in [row['id'], *(json.loads(row['info'] or '{}').get('ids') or ())]})] \
                    if row and row['kind'] == 'person' else []
            else:
                people = self.search_ask_people(db, plan['person'])
            # each one's messages in those days, then the ones with any first, the closest first
            weighed = [((len(self.search_ask_person_ids(db, r['id'], days, accounts, 50)) if accounts else 0)
                        or sum(self.search_ask_with(_meta(m), words, ids, mine) for m in recent), r['strength'] or 0, n)
                       for n, (r, words, ids) in enumerate(people[:PEOPLE])]
        if all(json.loads(r['info'] or '{}').get('lookalike') for r, _, _ in people):  # nobody, or only someone at an address that imitates another's
            return self.search_ask_unknown(scope, question, about, area, days, hits, only, got and readable, mine, plan, recent, {i for _, _, ids in people for i in ids})
        weighed.sort(key=lambda w: (w[0] > 0, w[1]), reverse=True)
        row, words, ids = people[weighed[0][2]]
        scope['name'] = row['name'] or graph.handle_shown(row['id'])
        scope['node'] = row['id']
        with self.store.connect() as db:
            org = self.search_ask_org(db, row)
            # not both: someone's own domain counts as an organization too ("your brother at Smit")
            scope['is'] = self.search_ask_role(db, row) or (f"their contact at {org['name']}" if org and org['name'] else '')
        # Another with the name counts when they have messages in those days too, or are about as close to the owner
        top = weighed[0][1]
        scope['others'] = [people[n][0]['name'] for count, strength, n in weighed[1:]
                           if people[n][0]['name'] and people[n][0]['name'] != scope['name'] and (count or (top and strength >= top / 3))][:3]
        theirs = lambda within: self.search_ask_person_rows(row['id'], words, ids, days, area, plan['said_by'], mine, only=within, recent=recent)

        def matching(rows, accounts):
            # what they said about something: the messages that match it first, then the rest by date
            with self.store.connect() as db:
                place = {e: n for n, e in enumerate(embeddings.fts_ids(db, accounts, about, FOUND_IN_DAYS))}
            return sorted(rows, key=lambda r: place.get(r['id'], len(place))), any(r['id'] in place for r in rows)
        rows, matched, none = [], False, False
        around = []
        if timed and plan.get('day') and not got:
            with self.store.connect() as db:
                around = ask_time.around(plan, tz, today, person_birthday.get(db, row['id'], crm_fixes.calling_code(self.config)))
        if got or not (about or around):
            rows = theirs(only)
        else:
            asked = lambda days, **time: self.search_ask_about([(row['id'], words, ids)], about, area, days, only, plan['said_by'], mine, recent, vector, plan.get('words') or (), **time)
            rows, scope['beside'] = asked(days, windows=around)
            if timed and days and plan.get('start'):
                with self.store.connect() as db:
                    named = ask_time.naming(db, accounts, plan['start'], plan['end'])
                rows, scope['outside'] = self.search_ask_outside(rows, [], asked(None, named_ids=named, subject_only=True)[0])
        if got and about and accounts:
            rows, matched = matching(rows, accounts)
            rows = rows[:search_ask.SCOPED_SOURCES]
        if got and about and not matched:
            scope['nomatch'], there = about, rows
            rows = self.search_ask_beyond(scope, there, readable, area, only, lambda others: matching(theirs(others), others)[0])
            none = bool(rows) and not there
        later = self.search_ask_later(plan, recent, rows, words, ids, mine)
        if later and not rows:  # nothing of theirs: only of who wrote in the last hours
            scope.update(name='', node='', others=[], unknown=plan['person'], named={r['id']: sender_name(_meta(r)) for r in later}, none=False)
            return later, scope
        if rows:
            rows = rows if about or around else self.search_ask_spread(rows, days, search_ask.SCOPED_SOURCES)
        elif days:
            scope['empty'] = True  # nothing in those days: their latest messages from another day
            rows = self.search_ask_person_rows(row['id'], words, ids, None, area, plan['said_by'], mine, 40, only, self.search_ask_recent(area, only))
            rows = [r for r in rows if str(r['occurred_at'])[:10] == str(rows[0]['occurred_at'])[:10]][:3] if rows else []
        scope['later'] = {r['id']: sender_full(_meta(r), scope['name']) for r in later}
        rows = rows[:search_ask.SCOPED_SOURCES - len(later)] + later
        scope['none'] = none or not rows
        return rows, scope

    @staticmethod
    def search_ask_spread(rows, days, limit):
        """At most limit of someone's messages (newest first) for a question with no subject: over the days asked about; without days, half of
        them the newest, as it may be about now."""
        rows = [r for r in rows if not ask_people.says_nothing(r)] or rows
        first = 0 if days else limit // 2
        return rows[:first] + spread(rows[first:], limit - first)

    def search_ask_telling(self, area, weeks):
        """What was said at most length in the chats of those weeks (ask_time.telling)."""
        chats = {a['id'] for a in self.config.get('accounts') or () if a.get('service') in services.of(group=services.CHAT)}
        with self.store.connect() as db:
            ids = ask_time.telling(db, [i for i in self.search_ask_within(area) if i in chats], *weeks)
        return self.search_ask_event_rows(ids, area)

    @staticmethod
    def search_ask_fused(*lists):
        """Lists of messages as one, each one's best in turn."""
        rows = {r['id']: r for one in lists for r in one}
        return [rows[i] for i in ask_people.in_turn(*((1, [r['id'] for r in one]) for one in lists))]

    @staticmethod
    def search_ask_outside(rows, naming, best):
        """(rows with a few from another time than the days asked about, those few's ids): the ones that name a day of those, then the best on the subject."""
        have = {r['id'] for r in rows}
        more = [r for r in naming if r['id'] not in have][:ask_time.OUTSIDE]
        more += [r for r in best if r['id'] not in have | {m['id'] for m in more} and r['kind'] in graph.MESSAGE_KINDS][:ask_time.OUTSIDE]
        return rows[:search_ask.SCOPED_SOURCES - len(more)] + more, [r['id'] for r in more]

    def search_ask_talk(self, rows, area, words='', days=None):
        """The rows with, for the best few of a chat, the messages right around each in it (ask_people.beside), marked `near`: a line that answers
        seldom says what it answers, and the one that asked is what the search finds. words: the subject in the languages here, as chats are seldom in
        the question's: what matches those goes in too, a place for each two, of the days asked about only (days: UTC bounds)."""
        with self.store.connect() as db:
            also = embeddings.fts_ids(db, self.search_ask_within(area), words, search_ask.SOURCES, kinds=list(graph.MESSAGE_KINDS), days=days) if words else []
        known = {r['id']: r for r in [*self.search_ask_event_rows([i for i in also if i not in {r['id'] for r in rows}], area), *rows]}
        rows = [known[i] for i in ask_people.in_turn((2, [r['id'] for r in rows]), (1, [i for i in also if i in known]))]
        have = {r['id'] for r in rows}
        anchors = [r for r in rows[:search_ask.SOURCES] if ask_people.chat_of(r)]
        if not anchors:
            return rows
        with self.store.connect() as db:
            near = [{**r, 'near': True} for r in ask_people.beside(db, lambda ids: self.search_ask_event_rows(ids, area), anchors, have) if not ask_people.says_nothing(r)]
        out = []
        for row in rows:  # each chat's own with the hit they stand around, in the order they were said
            chat = ask_people.chat_of(row)
            mine = [r for r in near if chat and ask_people.chat_of(r) == chat and abs(ask_people.apart(r, row)) <= ask_people.NEAR]
            near = [r for r in near if r not in mine]
            out += sorted([row, *mine], key=lambda r: r['occurred_at'])
        return out

    def search_ask_event_rows(self, ids, area):
        """Those messages, in that order, that Ask may read."""
        rows = {r['id']: r for r in self.search_ask_keep(self.store.events(self.search_ask_within(area), event_ids=ids, kinds=list(graph.MESSAGE_KINDS)), area)} if ids else {}
        return [rows[i] for i in ids if i in rows]

    def search_ask_accounts_held(self, rows, area, mine):
        """The bank accounts in these messages that no answer may pass on, and those nothing confirms (machine/search/changed_accounts.py). What the same party
        gave before is read from the Graph: their own messages, their organization's, and those of the domain theirs imitates."""
        accounts, seen = self.search_ask_within(area), {}

        def sender(db, m):
            """(their id in the Graph or None, what it has of them)"""
            address = next((a for _, a in graph.addresses(m.get('from'))), '')
            if address not in seen:
                node = graph.resolve(db, 'email:' + address) if address else None
                seen[address] = (node['id'], json.loads(node['info'] or '{}')) if node else (None, {})
            return seen[address]

        def imitates(m):
            with self.store.connect() as db:
                return bool(sender(db, m)[1].get('lookalike'))

        def party(row):
            with self.store.connect() as db:
                node, info = sender(db, _meta(row))
                like = info.get('lookalike') or {}
                nodes = ask_memory._on(db, [n for n in (node, info.get('org'), like.get('node'), like.get('domain') and 'org:' + like['domain']) if n])
                found = {i: at for n in nodes[:PEOPLE * 4] for i, at, _ in ask_people.ids(db, n, None, accounts, changed_accounts.READ)}
                named = sorted(changed_accounts.domain_words(next((a for _, a in graph.addresses(_meta(row).get('from'))), '').rsplit('@', 1)[-1]))
                others = embeddings.fts_ids(db, accounts, ' '.join(named), FOUND * 2, kinds=list(graph.MESSAGE_KINDS)) if named else []  # who else goes by that name
            theirs = sorted(found, key=found.get, reverse=True)[:changed_accounts.READ]
            return self.search_ask_event_rows([*theirs, *(i for i in others if i not in found)], area)
        return changed_accounts.unconfirmed(rows, _meta, mine, party, imitates, lambda r: shown_body(r['body'] or '')[0])

    def search_ask_labeled(self, plan, groups, question, area):
        """A plan whose person is said by what they are to the owner ("my accountant"), with who that is (machine/graph/labels.py):
        'node' for one person, 'nodes' for up to SAME_LABEL of them or for an organization (its people), each {'id', 'name',
        'people'}; 'which': names, when more have it. As it was when no label means it. Those without a message in
        the area in view count only when no one with it has one."""
        found = graph_labels.picked(groups, plan['labels'], question)
        if not found:
            return plan
        with self.store.connect() as db:
            if name_words(plan['person']).isdisjoint(name_words(' '.join(plan['labels']))) and self.search_ask_people(db, plan['person']):
                return {**plan, 'relation': False}  # someone's own name, which the first turn took for what they are ("Ann Lee": customer)
            if len(found) > 1:
                accounts = self.search_ask_accounts(area)
                found = [r for r in found if accounts and ask_memory._in_area(db, r['id'], accounts)] or found
            several, found = len(found), self.search_ask_closest(db, found) if plan.get('closest') else found
            for r in found[:SAME_LABEL]:
                r['people'] = [r['id']] if r['kind'] == 'person' else ask_memory._on(db, [r['id']])
        plan = {**plan, 'called': plan['person'], 'labeled': ', '.join(dict.fromkeys(r['label'] for r in found[:SAME_LABEL])), 'person': '', 'relation': False, 'closest': several if several > len(found) else 0}
        if len(found) > SAME_LABEL:
            return {**plan, 'which': [r['name'] for r in found]}
        return {**plan, 'node': found[0]['id']} if len(found) == 1 and found[0]['kind'] == 'person' else {**plan, 'nodes': found}

    def search_ask_closest(self, db, found):
        """Of the people with a label, only the one the owner is by far most in touch with (CLEARLY); all of them when no one is, or one is an organization."""
        if any(r['kind'] != 'person' for r in found):
            return found
        strength = dict(db.execute('SELECT id,strength FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([r['id'] for r in found]),)).fetchall())
        first, *rest = sorted(found, key=lambda r: -(strength.get(r['id']) or 0))
        most = strength.get(first['id']) or 0
        return [first] if rest and most > 0 and most >= CLEARLY * (strength.get(rest[0]['id']) or 0) else found

    def search_ask_each(self, scope, plan, about, area, days, only, mine, recent, vector=None):
        """(rows, scope) for a question about several people, or an organization's: the newest of each one's messages in the
        days, those with the subject's words first, with the room shared between them (plan['nodes'], search_ask_labeled)."""
        rows, room = {}, max(1, search_ask.SCOPED_SOURCES // len(plan['nodes']))
        accounts = self.search_ask_within(area, only)
        with self.store.connect() as db:
            people = [[r for p in one['people'] if (r := graph.resolve(db, p)) and r['kind'] in ('person', 'org')][:PEOPLE * 4] for one in plan['nodes']]
            alone = about and not only and all(len(one) == 1 and one[0]['kind'] == 'person' for one in people)
            place = {e: n for n, e in enumerate(embeddings.fts_ids(db, accounts, about, FOUND_IN_DAYS))} if about and accounts and not alone else {}
        if alone:  # which of them is meant shows in what each wrote about it, and lately
            got, scope['beside'] = self.search_ask_about(
                [(r['id'], graph.name_words(r['name'], r['id']), {str(i).lower() for i in [r['id'], *(json.loads(r['info'] or '{}').get('ids') or ())]}) for (r,) in people],
                about, area, days, only, plan['said_by'], mine, recent, vector, plan.get('words') or (),
                windows=ask_time.around(plan, timeutil.local_tz(), self.search_ask_today()) if ask_time.on(self.config) else ())
            rows = {m['id']: m for m in got}
        for one in () if alone else people:
            theirs = {}
            for r in one:
                ids = {str(i).lower() for i in [r['id'], *(json.loads(r['info'] or '{}').get('ids') or ())]}
                theirs.update((m['id'], m) for m in self.search_ask_person_rows(r['id'], graph.name_words(r['name'], r['id']) if r['kind'] == 'person' else [], ids,
                                                                              days, area, plan['said_by'], mine, 50, only, recent if r['kind'] == 'person' else ()))
            newest = sorted(theirs.values(), key=lambda m: m['occurred_at'], reverse=True)
            newest = sorted(newest, key=lambda m: place.get(m['id'], len(place))) if about else self.search_ask_spread(newest, days, room)
            rows.update((m['id'], m) for m in newest[:room])
        names = [n['name'] for n in plan['nodes']]
        scope.update(name=' and '.join(names), others=[], none=not rows, **({'node': plan['nodes'][0]['id']} if len(names) == 1 else {'each': names}))
        if not rows and days and not scope.get('connections'):
            scope['empty'], rows = True, {m['id']: m for m in self.search_ask_each({}, plan, '', area, None, only, mine, self.search_ask_recent(area, only))[0][:LATEST]}
            scope['none'] = not rows
        return list(rows.values()), scope

    def search_ask_later(self, plan, recent, rows, words, ids, mine):
        """The messages among recent of someone else with the name asked about, who wrote in the last hours (LATELY): they
        may be the one meant, whoever the owner is most in touch with."""
        asked = set() if plan.get('node') or plan['said_by'] == 'owner' else name_words(plan['person'])
        have, lately = {r['id'] for r in rows}, ((dt.datetime.fromisoformat(now()) - LATELY).isoformat(), '')
        return [r for r in recent if asked and r['id'] not in have and self.search_ask_in(r, lately) and not mine(_meta(r))
                and asked <= name_words(sender_name(_meta(r))) and not self.search_ask_with(_meta(r), words, ids, mine)][:LATER]

    def search_ask_unknown(self, scope, question, about, area, days, hits, only, readable, mine, plan, recent=(), imitating=frozenset()):
        """(rows, scope) for a question about someone who isn't in the Graph, or about a child, a company or a project the first
        turn took for a person: what the search finds for the whole question, the name in it too, first what is from someone with
        that name (scope['named']: their name on each of those). recent: the newest messages there in the days, looked at for
        that name too, as words in a message seldom say who sent it. scope['mentioned']: others' messages name them. only,
        readable: the connections it names; with a subject and nothing from them found there, the rest of the area in view too
        (search_ask_beyond). imitating: addresses that only look like theirs."""
        scope['unknown'], scope['relation'] = plan['person'] or '', bool(plan.get('relation'))
        scope['means'] = (plan.get('labels') or [''])[-1]
        asked = name_words(scope['unknown'])

        def theirs(rows):
            return [r for r in rows if not mine(_meta(r)) and not imitating & {a for _, a in graph.addresses(_meta(r).get('from'))[:1]} and (asked <= name_words(sender_name(_meta(r))) if asked else
                                                               scope['unknown'].casefold() in {a for _, a in graph.addresses(_meta(r).get('from'))[:1]})]
        rows = self.search_ask_typed(question, plan, area, self.search_ask_rows(about or question, area, days, hits, only), days, only)
        if scope['relation'] and (maybe := self.search_ask_maybe(plan, about, area, days, only, mine)):
            scope['maybe'], shown = maybe
            have = {r['id'] for r in shown}
            on = {r['id'] for r in rows if not about or any(names({w}, r) for w in name_words(about))}
            scope.update(named={}, none=False, weighed=(have | {r['id'] for r in rows}) - on)  # weighed: read only to see who it is
            return self.search_ask_naming(scope, plan, about, area, days, only, shown + [r for r in rows if r['id'] not in have][:MAYBE_REST], rows), scope
        if only and not theirs(rows):
            latest = theirs(recent)[:search_ask.SCOPED_SOURCES]
            scope['newest'] = bool(latest and not days)
            rows = latest or rows
            scope['none'] = not rows
            if about:
                scope['nomatch'] = about
                rows = self.search_ask_beyond(scope, rows, readable, area, only, lambda others: theirs(self.search_ask_rows(about, area, days, None, others)))
        else:  # what they sent lately, also where the words asked about are not in it
            have = {r['id'] for r in rows}
            rows = [r for r in theirs(recent)[:search_ask.SOURCES] if r['id'] not in have] + rows
        scope['named'] = {r['id']: sender_name(_meta(r)) for r in theirs(rows)}
        scope['mentioned'] = any(names(asked, r) for r in rows if r['id'] not in scope['named'])
        scope.setdefault('none', not rows)
        if scope['relation'] and not scope['named']:
            rows = self.search_ask_naming(scope, plan, about, area, days, only, rows, rows)
        return rows, scope

    def search_ask_naming(self, scope, plan, about, area, days, only, rows, searched=()):
        """The rows with the messages that have a word for what someone nobody knows is (plan['signs']: "roofer", in the question's language and in
        English), at most NAMING of them, and what was said right beside those in the same chat: the only ones the answer may pass
        something on from (scope['naming'], scope['by_naming']: their ids; machine/search/passed_on.py). Bulk mail is none. searched: what the
        search found for the question, which counts when none has such a word: it may say it in another language, for the turn to judge."""
        accounts, signs = self.search_ask_within(area, only), [w for s in (*(plan.get('signs') or ()), scope['means']) for w in [name_words(s)] if w]
        if not accounts or not signs:
            return rows
        words = ' '.join([about, *(plan.get('words') or ())]).strip()
        with self.store.connect() as db:
            found = embeddings.fts_ids(db, accounts, ' '.join(w for s in signs for w in s), SIGN_ROWS, kinds=list(graph.MESSAGE_KINDS))
            place = {e: n for n, e in enumerate(embeddings.fts_ids(db, accounts, words, FOUND_IN_DAYS))} if words else {}
        have = {r['id']: r for r in rows}
        naming = [r for r in {**{r['id']: r for r in self.search_ask_event_rows(found, area)}, **have}.values()
                  if r['kind'] in graph.MESSAGE_KINDS and any(names(s, r) for s in signs) and not related_noise(r) and (not days or self.search_ask_in(r, days))]
        naming.sort(key=lambda r: r['occurred_at'], reverse=True)
        naming.sort(key=lambda r: r['id'] not in place)  # about the subject first, then the newest
        chats = [r for r in naming[:NAMING] if ask_people.chat_of(r)]
        naming = (naming or [r for r in searched if r['kind'] in graph.MESSAGE_KINDS and not related_noise(r)])[:NAMING]
        with self.store.connect() as db:
            beside = [r for r in ask_people.beside(db, lambda ids: self.search_ask_event_rows(ids, area), chats, {r['id'] for r in naming})
                      if not ask_people.says_nothing(r)][:BY_NAMING]
        scope.update(naming=[r['id'] for r in naming], by_naming=[r['id'] for r in beside])
        more = {r['id'] for r in [*naming, *beside]} - set(have)
        if more:
            scope['none'] = False
        if 'weighed' in scope:
            scope['weighed'] |= {i for i in more if i not in place}
        return rows + [r for r in naming if r['id'] not in have] + [{**r, 'near': True} for r in beside if r['id'] not in have]

    def search_ask_maybe(self, plan, about, area, days, only, mine):
        """([{'id', 'name', 'ids', 'label', 'namesake'}], rows): who a relation nobody has a label for may be, for the answer's turn to weigh, and
        the messages that may show it; None when nobody is found. People with a message that has one of the words the first turn
        gave (plan['signs']: what they sign as or are called, their trade), those with the rarest ones between just the two
        first, and those with the owner's own last name. Only from messages the question may read (search_ask_keep: the area in
        view, never what is private to another), without bulk mail."""
        accounts = self.search_ask_within(area, only)
        if not accounts:
            return None
        signs = ' '.join(plan.get('signs') or ()) or f"{plan['person']} {(plan.get('labels') or [''])[-1]}"
        with self.store.connect() as db:
            found = embeddings.fts_ids(db, accounts, signs, SIGN_ROWS, kinds=list(graph.MESSAGE_KINDS))
            weigh = embeddings.words_weigh(db, signs, embeddings.WORDS_NEWEST)
        rows = {r['id']: r for r in self.search_ask_keep(self.store.events(accounts, event_ids=found, kinds=list(graph.MESSAGE_KINDS)), area) if not related_noise(r)} if found else {}
        with self.store.connect() as db:
            mine_name = owner_name.full_name(self.config).split()
            last = mine_name[-1] if len(mine_name) > 1 and len(mine_name[-1]) > 1 else ''
            points, people, signed = {}, {}, {}
            for at, node in db.execute("SELECT g.event_id,g.node_id FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id WHERE n.kind='person' "
                                                 'AND g.event_id IN (SELECT value FROM json_each(?))', (json.dumps(list(rows)),)):
                signed.setdefault(at, []).append(node)
            for at, nodes in signed.items():
                r = rows[at]
                words = embeddings.plain_words(f"{r['title'] or ''} {r['body'] or ''} {sender_name(_meta(r))}")
                worth = sum(v for w, v in weigh.items() if w in words) / len(nodes)  # in a group, any of them
                for node in nodes:
                    points[node] = points.get(node, 0) + worth
                    people.setdefault(node, []).append(at)
            same = {r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person' AND name LIKE ? ORDER BY strength DESC LIMIT ?", ('% ' + last, NAMESAKES))} if last else set()
            for node in same:
                points.setdefault(node, 0)
            out, shown = [], {}
            for node in sorted(points, key=lambda n: -points[n]):
                row = graph.resolve(db, node)
                if not row or row['kind'] != 'person' or len(out) >= MAYBE or any(p['id'] == row['id'] for p in out):
                    continue
                name = row['name'] or graph.handle_shown(row['id'])
                out.append({'id': row['id'], 'name': name, 'label': self.search_ask_role(db, row), 'namesake': row['id'] in same, 'ids': people.get(node, [])[:SIGNS_EACH],
                            'words': graph.name_words(row['name'], row['id']), 'known': {str(i).lower() for i in [row['id'], *(json.loads(row['info'] or '{}').get('ids') or ())]}})
            place = {e: n for n, e in enumerate(embeddings.fts_ids(db, accounts, about, FOUND_IN_DAYS))} if about else {}
        for p in out:  # what they said about the subject first, then the latest
            theirs = self.search_ask_person_rows(p['id'], p.pop('words'), p.pop('known'), days, area, 'both', mine, 50, only)
            theirs.sort(key=lambda r: place.get(r['id'], len(place)))
            shown |= {i: rows[i] for i in p['ids']} | {r['id']: r for r in theirs[:THEIRS_EACH]}
            p['ids'] = list(dict.fromkeys([*p['ids'], *(r['id'] for r in theirs[:THEIRS_EACH])]))
        out = [p for p in out if p['ids']]
        return (out, list(shown.values())) if out else None

    @staticmethod
    def search_ask_today():
        """The owner's date now, in their time zone."""
        return dt.datetime.fromisoformat(now()).astimezone(timeutil.local_tz()).date()

    def search_ask_labels(self, question):
        """The labels a question's first turn may pick from (graph_labels.grouped)."""
        with self.store.connect() as db:
            return graph_labels.grouped(db, question)

    def search_ask_heard(self, read):
        """The first turn's plan for a question about what was said or recorded. Nobody here by that name ("the people at the party") is no one
        to look for: those who were there are in no recording by name."""
        if read['person'] and not read['labels']:
            with self.store.connect() as db:
                known = not read['relation'] and self.search_ask_people(db, read['person'])
            if not known:
                read = {**read, 'person': '', 'relation': False, 'said_by': 'both', 'signs': [], 'words': list(dict.fromkeys([*read['words'], read['person']]))[:search_ask.WORDS]}
        return read

    def search_ask_model(self):
        """(model, thinking) for the turn: the lighter model background work uses, at a low thinking level where the
        sign-in's model list says which levels it has; None for OpenClaw's own."""
        import chat_model
        swap = background_model(self.config)
        model = '/'.join(swap) if swap else None
        return model, chat_model.nearest('low', self.turn_levels(model or chat_model.resolve(self.config, self.chat_models(read=False))['model']))

    def search_ask_waited(self, found, pages):
        """The rest of this answer is given as often as pages wait for it (ask_joined.py)."""
        waiting, token = self.__dict__.setdefault('_ask_rest', {}), found.get('more')
        if pages > 1 and token in waiting:
            waiting[token] = *waiting[token][:2], pages

    def search_ask_more(self, token):
        """The rest of an answer search_ask gave in two parts (staged): the answer with what the mailboxes had, or {'same': True}
        when that adds nothing to the one shown."""
        waiting = self.__dict__.setdefault('_ask_rest', {})
        rest = waiting.pop(str(token), None)
        if rest and rest[2] > 1:  # another page waits for the same
            waiting[str(token)] = *rest[:2], rest[2] - 1
        return rest[0]() if rest else {'same': True}

    def ask_tool(self, question, **more):
        """The `ask` tool's answer (machine/app/ai_ask.py)."""
        return ai_ask.answer(self, question, **more)

    def search_ask(self, question, area=None, plan=None, before=None, refers='', staged=False, over=lambda: None, tone='', own=False, tell=None):
        """{'answer', 'sources'} (and 'messages': the other messages it read, newest first, when it read one person's or
        one time's; 'memory': the promises, facts, summaries and meeting notes it cited, ask_memory.py); {'none': True} when the words aren't a question; when nothing was found the answer says so; {'off': True} without a
        model; {'error': True} when the turn failed. plan: the person and days of a suggested question it offered
        (search_ask.given_plan), which skips the first turn. before: the questions asked just before it, oldest first, which
        it may go on from (search_ask.earlier). staged: the page takes it in two parts: when what is kept here doesn't answer it all, what
        there is comes at once ('looking' when that is nothing) with 'more', to ask on with (search_ask_more). refers: what "this" in it stands for (search_ask.prompt). over: raises when nobody waits for it any more (ask_joined.py). tone: how the answer talks, in a chat (character.SORRY). Never sends, drafts
        or makes a to-do. own: asked on a surface only the owner reads, so what they said of their private matters may answer
        a question about them (machine/learning/private_matters.py). tell: gets the first words of the answer while the rest is made
        (turn_steps.telling); the answer then starts with them, and what a further look adds comes under them."""
        from machine.help import chat as help_chat
        import model_service
        stand_in = getattr(self, 'ask_model', None)  # a stand-in in the sandbox and tests: (config, prompt)
        if not stand_in and not has_model(self.config, wait=False):  # never 10 s or more of `models status` first
            return {'off': True}
        question = search_ask.clean_question(question)
        before = search_ask.earlier(before)
        if len(question.split()) + len(UNSPACED.findall(question)) // 3 < 2 and not (before and question):
            return {'none': True}
        if stand_in:
            plan_run = lambda text: stand_in(self.config, text)
            answer = lambda text, written: stand_in(self.config, text)
        else:
            model, thinking = self.search_ask_model()
            # one long-running helper, not a new OpenClaw process per turn (model_service.py)
            answer = lambda text, written: model_service.run(self.config, text, model, thinking, timeout=search_ask.TIMEOUT, purpose='search_answer', asked=True, **({'on_text': written} if written else {}))
            plan_run = lambda text: model_service.run(self.config, text, model, thinking, timeout=search_ask.PLAN_TIMEOUT, purpose='search_plan', asked=True)

        def first_turn(text):
            self.search_ask_may()
            return plan_run(text)

        so_far = []  # what was told of the answer while it was written
        said = []  # what the answer turns replied: NONE is the only reply that shows nothing

        def run(text, written=None):
            self.search_ask_may()
            with timing.phase('ask_answer_turn'):
                said.append(answer(text + ('\n\n' + tone if tone else ''), written))
                return said[-1]
        lang = locale_prefs.language_of(self.config)
        today = self.search_ask_today()
        read = search_ask.given_plan(plan, today)
        counted = False
        listed = ask_connections.listed(self, area, ' '.join([question, *before])) if read is None else []
        settings = embeddings.settings(self.config)
        vector = ask_people.QuestionVector(self.store, settings, question) if settings else None  # it comes while the first turn runs
        browsing = read is None and bool(browsers(self.config, self.search_ask_accounts(area)))
        early = self.search_ask_beside(self.search_ask_early, question, area, vector) if read is None else None
        asker = owner_name.full_name(self.config) or ''  # a connected AI writes of them by name (search/ask.py)
        asker = asker if len(name_words(asker)) > 1 and name_words(asker) <= name_words(question) else ''  # a first name alone may be another's
        try:
            if read is None:
                with timing.phase('ask_labels'):
                    groups, spoken = self.search_ask_labels(question), self.search_ask_spoken(area)
                turn_steps.step(i18n.t('Reading your question'))
                with timing.phase('ask_plan_turn'):
                    with self.store.connect() as db:
                        private = own and area != 'work' and private_matters.has(db)
                    read = search_ask.plan(question, first_turn, today, lang, listed, before, browsing, refers, [line for line, _ in groups], ask_time.on(self.config), spoken, self.admin_on(),
                                           counted=self.search_ask_counted, owner=asker, private=private,
                                           clock=at.strftime('%H:%M') if (at := dt.datetime.fromisoformat(now()).astimezone(timeutil.local_tz())).hour < 6 else '')
                counted = True
                if ask_further.on(self) and read:
                    read = ask_further.all_of_them(read, listed)
            if read is not None and not read['question']:
                return {'none': True}
            if read and read.get('heard'):
                read = self.search_ask_heard(read)
            if read and read.get('labels'):
                read = self.search_ask_labeled(read, groups, question, area)
            if read and read.get('which'):  # asking is better than naming the wrong one
                more = len(read['which']) - search_ask.WHICH
                names = ', '.join(read['which'][:search_ask.WHICH]) + (' …' if more > 0 else '')
                return {'answer': search_ask.say(read, 'More than one person fits “{}”: {}. Ask again with the name.', read['called'], names), 'sources': [], 'messages': [], 'which': True}
        except (search_ask.Unavailable, help_chat.Unavailable) as error:
            return ask_error('planned', error)
        over()
        # the mailboxes are read beside the search and the first answer, not after them; when that needs nothing more they are let go and nothing of them is kept
        older = bool(read and read.get('older', True)) and not (read.get('ago') or read.get('web') or read.get('open'))
        mailbox = self.search_ask_mailbox_start(question, read, area, None) if older and not read.get('connections') and not read.get('relation') else None  # "my sister" is a name only once she is found
        search_ask_looks(read or {}, listed, question)
        try:
            with self.store.connect() as db:
                mine = self.search_ask_owner(db)
            hits = {}
            with timing.phase('ask_messages'), compare_orders.question(embeddings.settings(self.config)) as orders:
                rows, scope = self.search_ask_scoped(question, area, read, mine, hits, listed, lang, before, vector, early) if read else (None, None)
                if scope and asker:
                    scope['asker'] = asker
                if scope and early and not scope.keys() & {'connections', 'web', 'ago'}:
                    rows = self.search_ask_about_them(rows, read, scope, early)
                more = None
                if scope is None:
                    rows, more = self.search_ask_found(question, read or {}, area, hits, orders, early)
                if feature_flags.on(self.config, TALK) and (scope is None or (read or {}).get('about') and not scope.keys() & {'beside', 'name', 'web', 'connections', 'unknown', 'ago'}):
                    asked = search_ask.bounds(scope['start'], scope['end'], scope['tz']) if scope and scope.get('start') else None
                    with timing.phase('ask_talk'):
                        rows = self.search_ask_talk(rows, area, ' '.join([(read or {}).get('about') or question, *((read or {}).get('words') or ())]), asked)
                    if late := [r['id'] for r in rows if asked and r.get('near') and not self.search_ask_in(r, asked)]:
                        scope['outside'] = [*(scope.get('outside') or ()), *late]
                if more:
                    rows = self.search_ask_typed(question, read, area, rows, more=more)
        except (sqlite3.Error, ValueError, embeddings.EmbeddingError) as error:
            LOG.warning('search ask not searched error=%s', type(error).__name__)
            if mailbox:
                mailbox['stop'].set()
            return {'error': True}
        # who or what it is about may be known better now: then those words are searched instead
        if older and not (scope and (scope.get('connections') or scope.get('ago') or scope.get('web'))):
            mailbox = self.search_ask_mailbox_start(question, read, area, scope, mailbox)
        elif mailbox:
            mailbox = mailbox['stop'].set()
        let_go = mailbox['stop'].set if mailbox else lambda: None
        try:
            memory = recall(self, 'ask', {'question': question}, search_ask.PROMPT_CHARS)
            kept, tags, about = '', {}, None
            days = search_ask.bounds(scope['start'], scope['end'], scope['tz']) if scope and scope.get('start') else None  # also when no message is of those days
            # what the Machine keeps that matches it: on the question's records, or on what the search found for it
            if not (scope and (scope.get('connections') or scope.get('web'))):  # one about their own mailbox or browsing is answered from it alone
                with timing.phase('ask_memory'):
                    about = ask_memory.context(self, question, area, scope, hits.get('ids') or [r['id'] for r in rows or ()], hits.get('starts'), days,
                                               [r['id'] for r in rows or ()], vector,
                                               ' '.join(dict.fromkeys([read['about'], *read['words']])).strip() if (read or {}).get('self') else None)
                    about['looked'] = ((read or {}).get('about') or '', *((read or {}).get('words') or ()))
                    about['whose'] = (read['person'], *read['signs']) if (read or {}).get('relation') and read.get('signs') else ()
                    about['private'] = (read or {}).get('private') if own else ()
                    if (scope or {}).get('open') and self.ask_blocks is ask_memory.BLOCKS:
                        about.update(open=scope['open'], blocks=list(ask_open.ROOM), more={**about['more'], **ask_open.ROOM})
                    if (read or {}).get('heard') and ((when := ask_heard.stretch(read, timeutil.local_tz(), dt.datetime.fromisoformat(now()))) or not (scope or {}).get('node')):
                        about.update(heard={'when': when, 'words': ' '.join(dict.fromkeys([read['about'], *read['words']])).strip()}, more={**about['more'], 'meetings': ask_heard.CHARS})
                    if (read or {}).get('bought'):  # only with `admin` on (machine/app/admin.py)
                        about.update(bought=read['bought'], bought_days=(read.get('start'), read.get('end')) if read.get('start') else None)
                if about.get('heard'):
                    memory.budget += ask_heard.CHARS
                with timing.phase('ask_recall'):
                    kept, tags = ask_memory.read(memory, about, memory.budget)
            heard = (about or {}).get('heard') or {}
            whole = bool(heard.get('when')) and not (read['about'] or read['person'])  # all that was said then
            if mailbox and whole:  # which older mail doesn't have
                mailbox = mailbox['stop'].set()
            if whole and heard.get('found'):  # of the messages of that time, mail and news are no conversation
                rows = [r for r in rows or () if event_kinds.KINDS[r['kind']]['family'] == event_kinds.CHAT]
            over()
            with timing.phase('ask_bank_accounts'):
                held, first_known = self.search_ask_accounts_held(rows or [], area, mine)
            further = ask_further.on(self) and ask_further.fits(scope) and not ask_further.came_up_empty(scope)
            found = memory.read('sources', question, rows, run, lang, body=lambda b: shown_body(b)[0], held=held, first=first_known, scope=scope, counted=counted, mine=mine,
                                memory=kept, kept=tags, before=before, refers=refers, **({'heard': min(ask_heard.CHARS, len(kept))} if heard else {}), **({'further': [w for w in dict.fromkeys([(read or {}).get('about') or '', *((read or {}).get('words') or ())]) if w] or ['']} if further else {}), **({'tell': lambda text: so_far.append(text) or tell(text)} if tell else {}))
            if not further and ask_further.on(self) and ask_further.nobody(self, scope, found, area):  # none of the people it might be: maybe a company, or a word for a group
                further = True
                found['short'], found['look'] = True, scope.get('unknown') or question
            sure = found.pop('sure', None) if found else None  # while more is looked for (ask_further.py): only what is sure of it
            hint = found.pop('look', '') if found else ''
            if further and found and found.get('short') and not hint:
                hint = ask_further.untried(scope)
            further = bool(further and (hint or not found))  # only for something that was not looked for yet, by its own word
            short = found.pop('short', False) or not (found['sources'] or found.get('memory')) if found else not (rows or kept)  # None after a turn: NONE, no question
        except BaseException as error:
            let_go()
            if isinstance(error, (search_ask.Unavailable, help_chat.Unavailable)):
                return ask_error('answered', error)
            raise
        if not short:
            let_go()

        def finish(first=None):
            """The whole answer. first: the one the page shows already, so only one that adds to it comes back."""
            nonlocal memory, kept, tags, found, rows, scope
            failed, looked = [], []

            def later(wait):
                """What the mailboxes had, once: when they are done, or waited for."""
                if looked or not mailbox or not wait and not all(r.done() for r in mailbox['running'].values()):
                    return ()
                if wait:
                    turn_steps.step(i18n.t('Searching your mailboxes for older mail'))
                with timing.phase('ask_mailbox'):
                    got, wrong = self.search_ask_mailbox(mailbox, area, scope, rows or [])
                looked.append(got)
                failed.extend(wrong)
                return got
            try:
                if short and further and not (said and search_ask.no_question(said[-1])):
                    more = ask_further.answer(self, question, area, run, rows or [], (first or {}).get('answer') or '', hint, before or (), later, mine, stands=bool(tell))
                    if more and more.get('answer'):
                        let_go()
                        looked = more.pop('looked')
                        memory_use.record(self.store, 'ask', [*memory.rows(), *more.pop('read')])
                        if first and more['answer'] == first['answer']:
                            return {'same': True}
                        if first:  # it takes the place of an answer that was read: said, never swapped in silence
                            more['answer'] = f"{looked}: {more['answer']}" if looked and not (read or {}).get('lang') else search_ask.say(read, 'I looked further: {}', more['answer'])
                        return more
                    if first and more and (looked or not mailbox):  # nothing to add: the rest of what it said, that something isn't there
                        return {'same': True} if not found or found['answer'] == first['answer'] else self.search_ask_listed(found, rows, scope, mine, (read or {}).get('about'))
                if short and mailbox and not looked:  # nothing kept here answers it, or not all of it
                    turn_steps.step(i18n.t('Searching your mailboxes for older mail'))
                    with timing.phase('ask_mailbox'):
                        more, failed = self.search_ask_mailbox(mailbox, area, scope, rows or [])
                    then = about and ask_memory.earlier(self, about)  # what held earlier, for one that names no days
                    if then:
                        memory = recall(self, 'ask', {'question': question}, search_ask.PROMPT_CHARS)
                        memory.budget += ask_heard.CHARS if heard else 0
                        kept, tags = ask_memory.read(memory, then, memory.budget)
                    if more or then:  # older mail its own mailbox search found, or what held earlier: answered again, that mail first
                        if more:
                            scope = scope and {**scope, 'none': False, 'empty': False, 'newest': False}
                        rows = more + list(rows or [])
                        held, first_known = self.search_ask_accounts_held(rows, area, mine)
                        found = memory.read('sources', question, rows, run, lang, body=lambda b: shown_body(b)[0], held=held, first=first_known, scope=scope, counted=True, mine=mine,
                                            memory=kept, kept=tags, before=before, refers=refers, **({'heard': min(ask_heard.CHARS, len(kept))} if heard else {}))
                        if found:
                            found.pop('short', None)
                self.search_ask_used(memory)
            except (search_ask.Unavailable, help_chat.Unavailable) as error:
                return {'same': True} if first else ask_error('answered', error)
            if first and not self.search_ask_adds(first, found):
                return {'same': True}
            if orders:
                self.search_ask_compared(orders, found, rows, area, bool(scope), today)
            if found:
                found = self.search_ask_listed(found, rows, scope, mine, (read or {}).get('about'))
            if failed and not (found and (found['sources'] or found.get('memory'))):  # nothing found is then no proof: say what wasn't searched
                names = ', '.join(failed)
                found = {**found, 'answer': found['answer'] + ' ' + search_ask.say(read, 'Older mail in {} could not be searched just now.', names)} if found else \
                    {'answer': search_ask.say(read, 'I found nothing about it. Older mail in {} could not be searched just now.', names), 'sources': []}
            if found:
                return {**found, 'answer': search_ask.say(read, 'I looked further: {}', found['answer'])} if first and tell else found
            if said and search_ask.no_question(said[-1]):  # no question after all
                return {'none': True}
            return {'answer': search_ask.say(read, 'I found nothing about it.'), 'sources': []}  # a question never ends in nothing; without 'messages' the page's own search stays
        if not ((staged or tell) and short and (mailbox or further)):
            return finish()
        if tell:
            shown, whole = sure if further else found, found
            if so_far:  # what they read already stands, also where the turn itself didn't call its answer short
                shown = {**(shown or found), 'answer': ' '.join(filter(None, (so_far[-1], search_ask.unsaid(shown['answer'], so_far[-1]) if shown else '')))}
            shown = shown if shown and (shown['sources'] or shown.get('memory')) else None
            tell(shown['answer'] if shown else '', further=True)
            rest = finish(shown)
            if not shown or rest.get('answer') == whole['answer']:
                return rest
            if rest.get('same'):
                return self.search_ask_listed(whole, rows, scope, mine, (read or {}).get('about'))
            return {**rest, 'answer': f"{shown['answer']}\n\n{rest['answer']}",
                    **{k: [*shown.get(k, ()), *(s for s in rest.get(k) or () if s not in shown.get(k, ()))] for k in ('sources', 'memory') if shown.get(k) or rest.get(k)}}
        token, waiting = secrets.token_hex(8), self.__dict__.setdefault('_ask_rest', {})
        while len(waiting) >= WAITING:  # pages that never asked on
            gone = waiting.pop(next(iter(waiting), ''), None)
            if gone:
                gone[1]()  # its search stops: nobody waits for it
        # looked into further, only what is sure shows: what comes adds to it and never takes it back
        shown = sure and {**{k: v for k, v in found.items() if k not in ('answer', 'sources', 'memory')}, **sure} if further else found
        if not (shown and (shown['sources'] or shown.get('memory'))):  # never "nothing found" while more is searched
            waiting[token] = ask_joined.Once(finish), let_go, 1
            return {'looking': True, **({'further': True} if further else {}), 'more': token}
        shown = self.search_ask_listed(shown, rows, scope, mine, (read or {}).get('about'))
        waiting[token] = ask_joined.Once(lambda: finish(shown)), let_go, 1
        return {**shown, **({'further': True} if further else {}), 'more': token}

    @staticmethod
    def search_ask_adds(first, found):
        """Whether an answer rests on something the one shown did not, so it takes its place; the same facts in other words don't."""
        ids = lambda a: {(m.get('type'), m['id']) for m in [*a['sources'], *(a.get('memory') or ())]}
        return bool(found and ids(found) - ids(first))

    def search_ask_listed(self, found, rows, scope, mine, subject=''):
        """The answer with 'messages': the others it read, to list under it. Of one person, or of a time or mailbox asked about as
        a whole, all of those; with a subject, or found by words or meaning only, just the ones its turn said are about the
        question ('about'), so a page never lists what only shares a word with it. Without 'messages' when the turn didn't say: the
        page's own search stays."""
        subject_of = 'beside' in (scope or {})  # about someone and a subject: what is about it, or else their newest
        about, who, found = found.get('about'), found.get('who'), {k: v for k, v in found.items() if k not in ('about', 'who')}
        maybe = (scope or {}).get('maybe') or ()
        if maybe and about and not (who and who['may']):  # it is none of them: what they wrote is no result
            about = [i for i in about if i not in scope['weighed']]
        if maybe and who and (may := [maybe[n - 1] for n in who['may'] if n <= len(maybe)]):  # who it may be, to pick from (graph_role keeps it)
            may = [p for p in maybe if p['name'] in found['answer']] or may  # the one the answer names, never another
            role = who['role'] or scope['means'] or scope['unknown']
            found['who'] = {'as': role, 'ask': who['ask'] or i18n.t('Who is “{}”?', scope['unknown']), 'people': [
                {'id': p['id'], 'name': p['name'], 'role': _with_label(p['label'], role)} for p in may]}
        searched = not scope or scope.get('unknown') is not None or bool(subject) and not (scope.get('name') or scope.get('node') or scope.get('each') or scope.get('web'))
        if searched and about is None:
            return found if not scope else {**found, 'messages': self.search_ask_rest(found, rows, scope, mine)}
        if searched:
            only = {*about, *((scope or {}).get('named') or ())}
            rows = [r for r in rows or () if r['id'] in only]
        elif subject_of:
            rows = [r for r in rows or () if r['id'] in about] if about else [r for r in rows or () if r['id'] not in scope['beside']]
        return {**found, 'messages': self.search_ask_rest(found, rows, scope or {}, mine)}

    @staticmethod
    def search_ask_rest(found, rows, scope, mine):
        """The other messages an answer read, newest first."""
        cited = {s['id'] for s in found['sources']}
        rest = sorted((s for s in search_ask.sources(rows, lambda b: shown_body(b)[0], search_ask.SCOPED_SOURCES, mine,
                                                     search_ask.WEB_SOURCES if scope.get('web') else search_ask.BROWSING) if s['id'] not in cited),
                      key=lambda s: s['at'], reverse=True)
        return [{k: s[k] for k in ('id', 'kind', 'title', 'from', 'at')} for s in rest[:4]]

    def search_ask_compared(self, orders, found, rows, area, narrowed, today):
        """Count where the messages an answer cites stand in the two orders of search (machine/search/compare_orders.py): counts
        only. Never fails an answer."""
        try:
            unread = None
            if not narrowed:
                given = {s['id'] for s in search_ask.sources(rows or [])}
                first = {i for _, new, _ in orders for i in new[:3]} - given
                unread = bool(first) and bool(self.search_ask_keep(
                    self.store.events(self.search_ask_within(area), event_ids=list(first), kinds=graph.MESSAGE_KINDS), area))
            compare_orders.note(self.store.connect, orders, [s['id'] for s in found['sources']] if found else [], today, unread)
        except Exception as error:  # noqa: BLE001 - a comparison, not part of the answer
            LOG.warning('search orders not compared error=%s', type(error).__name__)

    def search_ask_mailbox_start(self, question, plan, area, scope, started=None):
        """Starts the live search of the owner's own mailboxes for a question what is kept here may not answer
        (App.mailbox_find: read-only, Gmail's or Outlook's own search, never a mailbox shared from a Fleet), only those of
        the area in view (and of the person's or days' scope), at most MAILBOX_ACCOUNTS of them side by side, MAILBOX_FOUND
        messages each, one request at a time per mailbox. Nothing is kept yet (search_ask_mailbox). {'running': {account id: its
        search}, 'until', 'stop': what ends it (Until), 'query'}; None when there is nothing to search. started: one under way for
        the same question, which goes on when it searches the same words and is ended when it doesn't."""
        accounts = {a['id']: a for a in self.config.get('accounts', []) if a.get('id')}
        mail = [i for i in self.search_ask_within(area) if accounts[i].get('service', 'gmail') in SEARCHABLE and not accounts[i].get('shared')][:MAILBOX_ACCOUNTS]
        query = self.search_ask_mail_query(question, plan, area, scope)
        if started and (started['query'], list(started['running'])) == (query, mail):
            return started
        if started:
            started['stop'].set()
        if not mail or not query:
            return None
        pool = concurrent.futures.ThreadPoolExecutor(len(mail), thread_name_prefix='ask-mailbox')
        stop = Until(MAILBOX_SECONDS)
        running = {i: pool.submit(self.mailbox_find, [i], query, MAILBOX_FOUND, stop) for i in mail}
        pool.shutdown(wait=False)
        return {'running': running, 'stop': stop, 'until': stop.until, 'query': query}

    def search_ask_mailbox(self, search, area, scope, rows):
        """(rows, names of the mailboxes that couldn't be searched) of a search that was started. What it found is kept now,
        as collected mail (App.mailbox_keep: older mail is context, never news or a new to-do): only mail not already read for the question, Work never a thread about the owner's own life."""
        accounts = {a['id']: a for a in self.config.get('accounts', []) if a.get('id')}
        each, failed = [], {}
        for account, running in search['running'].items():
            try:
                got, wrong = running.result(max(0, search['until'] - time.monotonic()))
                each.append(self.mailbox_keep(got))
                failed.update(wrong)
            except concurrent.futures.TimeoutError:
                failed[account] = 'timeout'
            except Exception as error:  # noqa: BLE001 - a mailbox that can't be searched never costs the answer
                LOG.info('search ask mailbox error=%s', type(error).__name__)
                failed[account] = 'error'
        search['stop'].set()  # its time is over, or all are done: a slow mailbox isn't read on for an answer nobody waits for
        ids = [i for place in itertools.zip_longest(*each) for i in place if i is not None]  # each mailbox's best first: the turn reads only so many
        have, mail = {r['id'] for r in rows}, list(search['running'])
        found = [r for r in self.store.events(mail, event_ids=ids, kinds=list(graph.MESSAGE_KINDS)) if r['id'] not in have] if ids else []
        days = search_ask.bounds(scope['start'], scope['end'], scope['tz']) if scope and scope.get('start') else None
        found = [r for r in self.search_ask_keep(found, area) if not days or self.search_ask_in(r, days)]
        place = {e: n for n, e in enumerate(ids)}
        found.sort(key=lambda r: place.get(r['id'], len(place)))
        LOG.info('search ask mailbox accounts=%s found=%s new=%s failed=%s', len(mail), len(ids), len(found), len(failed))
        return found, [ask_connections.name(accounts[i], accounts.values()) for i in failed if i in accounts]

    def search_ask_mail_query(self, question, plan, area, scope=None):
        """The mailbox search's words (Gmail's syntax, which Outlook's search reads too): the person and the
        organizations or projects the question names, each as a phrase that must be there, and any one of the
        subject's words (all of them when nothing names who it is about), within the days asked about. '' when there is
        nothing to look for."""
        with self.store.connect() as db:
            named = [r['name'] for r in self.search_ask_named(db, question, self.search_ask_accounts(area))]
        anchors, taken, each = [], set(), (scope or {}).get('each') or []  # several with one label: any of them
        for a in [(plan.get('person') if not plan.get('relation') else '') or ('' if (scope or {}).get('each') else (scope or {}).get('name')) or '', *named]:
            if a.strip() and not (name_words(a) and name_words(a) <= taken):  # "Bluth" once "Bluth Company" is in
                anchors.append(a)
                taken |= name_words(a)
        subject = [w for w in re.findall(r'\w+', plan.get('about') or '') if len(w) > 2 and help_search.fold(w).casefold() not in taken][:MAILBOX_WORDS]
        if not anchors and not subject and not each:
            return ''
        phrase = lambda a: '"' + a.replace('"', '') + '"'
        parts = (['{' + ' '.join(map(phrase, each)) + '}'] if each else []) + [phrase(a) for a in anchors[:2]]
        if subject:
            parts.append(('{' + ' '.join(subject) + '}') if (anchors or each) and len(subject) > 1 else ' '.join(subject))
        if plan.get('start'):
            parts.append(f"after:{plan['start']:%Y/%m/%d}")
        if plan.get('end'):
            parts.append(f"before:{plan['end'] + dt.timedelta(days=1):%Y/%m/%d}")
        return ' '.join(parts)

    def search_ask_examples(self, people, area=None):
        """The suggested questions Search may offer, only where the answer has something to go on: of these people (the
        open to-dos' in view), the ones who wrote the owner last week, each with its days ({'id', 'name', 'from',
        'to'}). No one: no suggestion (a general "what changed this week?" read as a week of everything, mostly noise)."""
        tz = timeutil.local_tz()
        today = self.search_ask_today()
        start, end = search_ask.last_week(today)
        days = search_ask.bounds(start, end, tz)
        out = []
        ids = [str(p)[:300] for p in (people if isinstance(people, list) else [])[:EXAMPLE_PEOPLE] if p]
        accounts = self.search_ask_accounts(area)
        if not accounts:
            return {'people': []}
        with self.store.connect() as db:
            mine = self.search_ask_owner(db)
            rows = [graph.resolve(db, i) for i in ids]
        for row in rows:
            if not row or row['kind'] != 'person' or any(o['id'] == row['id'] for o in out):
                continue
            words = graph.name_words(row['name'], row['id'])
            ids_of = {str(i).lower() for i in [row['id'], *(json.loads(row['info'] or '{}').get('ids') or ())]}
            if self.search_ask_person_rows(row['id'], words, ids_of, days, area, 'person', mine, 50):
                out.append({'id': row['id'], 'name': row['name'], 'from': start.isoformat(), 'to': end.isoformat()})
        return {'people': out[:3]}
