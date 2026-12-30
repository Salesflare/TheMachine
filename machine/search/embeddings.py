"""Related signals by meaning (optional): local embedding vectors next to the FTS5 keyword index.

Off unless config has an `embeddings` block ({"url", "model", "dims"}) without `enabled: false`.
Text goes only to that server: meant to be a local one on 127.0.0.1, such as llama.cpp's
`llama-server --embedding` with an EmbeddingGemma GGUF, or any OpenAI-compatible /v1/embeddings
endpoint. `model` is the name the server reports (llama-server's --alias) and is recorded per
vector, so switching models re-embeds. Vectors are Matryoshka-truncated to `dims`, renormalized
and stored as float32 little-endian per event version; deleting an event deletes its vector.
A long meeting or conversation gets more vectors, one per passage after the part the first one covers
(`event_passages`, with where each starts in the body), so a hit can hand back the part that matched.
Search is cosine over the caller's explicit accounts only, fused with FTS5
(reciprocal rank) when there is a query. It scores every vector first from a small in-memory copy (FineIndex, about
20 MB per 100k vectors at 256 dims, kept current from event_vector_changes), then reads only the vectors that lead
and scores those exactly, so the best are nearly always the ones that comparing each stored vector finds.

Every input is cut to fit the server (`max_input_tokens`, counted conservatively: at most one token
per UTF-8 byte, `bytes_per_token`) and requests are split to stay under `max_batch_tokens`. An input
the server still refuses is set aside per event version (`event_vector_skips`, with the error class)
so it never blocks the others."""
from __future__ import annotations

import array
import bisect
import collections
import concurrent.futures
import contextlib
import functools
import http.client
import itertools
import json
import math
import operator
import os
import re
import select
import sqlite3
import struct
import subprocess
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

try:
    import resource
except ImportError:  # Windows
    resource = None

from machine import message_seal
from machine import timing, unspaced
from machine.config import LOG
from machine.search import compare_orders, local, word_ranking
from machine.sources import browser_history

SCHEMA = '''CREATE TABLE IF NOT EXISTS event_vectors(event_id INTEGER PRIMARY KEY REFERENCES events(id) ON DELETE CASCADE,
  version INTEGER NOT NULL,model TEXT NOT NULL,dims INTEGER NOT NULL,vector BLOB NOT NULL)'''
# An event version the server refused on its own (error class only); a new version or model tries again.
SKIP_SCHEMA = '''CREATE TABLE IF NOT EXISTS event_vector_skips(event_id INTEGER PRIMARY KEY REFERENCES events(id) ON DELETE CASCADE,
  version INTEGER NOT NULL,model TEXT NOT NULL,reason TEXT NOT NULL,at REAL NOT NULL)'''
# The rest of a long signal, a passage per row: `start` and `chars` are in the body as it is read (whitespace runs
# as one space, review_view's body_offset). No text here: a passage is read from the event's own (sealed) body.
PASSAGE_SCHEMA = '''CREATE TABLE IF NOT EXISTS event_passages(event_id INTEGER NOT NULL REFERENCES events(id) ON DELETE CASCADE,
  seq INTEGER NOT NULL,version INTEGER NOT NULL,model TEXT NOT NULL,dims INTEGER NOT NULL,start INTEGER NOT NULL,chars INTEGER NOT NULL,
  vector BLOB NOT NULL,PRIMARY KEY(event_id,seq))'''
SCHEMAS = (SCHEMA, SKIP_SCHEMA, PASSAGE_SCHEMA)
# Which signals' vectors or passages changed (written by triggers, whoever writes them), so the in-memory index (Index)
# reads only those again. Ids only; the oldest rows go once CHANGES_KEPT are newer (an index that far behind is read anew).
CHANGES_SCHEMA = 'CREATE TABLE IF NOT EXISTS event_vector_changes(seq INTEGER PRIMARY KEY AUTOINCREMENT,event_id INTEGER NOT NULL)'
CHANGE_TRIGGERS = tuple(
    f'CREATE TRIGGER IF NOT EXISTS {table}_changed_{op} AFTER {op.upper()}{columns} ON {table} BEGIN '
    f'INSERT INTO event_vector_changes(event_id) {ids}; END'
    for table, watched in (('event_vectors', 'event_id,version,model,dims,vector'), ('event_passages', 'event_id,seq,version,model,dims,vector'))
    for op, columns, ids in (('insert', '', 'VALUES(new.event_id)'), ('update', ' OF ' + watched, 'SELECT old.event_id UNION SELECT new.event_id'),
                             ('delete', '', 'VALUES(old.event_id)')))
CHANGES_KEPT = 50000
# Kinds whose late parts are worth finding by meaning: meetings and support conversations. Mail is left out: quoted
# history is cut before embedding, and what is long in its own words is mostly newsletters (keywords still find those).
PASSAGE_KINDS = frozenset({'meeting.notes', 'meeting.transcript', 'zoom.summary', 'zoom.transcript', 'google_meet.notes',
                           'google_meet.transcript', 'teams.notes', 'teams.transcript', 'granola.notes', 'granola.transcript', 'fireflies.notes', 'fireflies.transcript',
                           'notion.notes', 'notion.transcript', 'salesflare.meeting', 'intercom.conversation'})
# A passage: whole lines up to PASSAGE_BYTES, ended early at a new paragraph or speaker's turn once it has
# PASSAGE_SOFT. About 250 to 400 tokens: what a retrieval model matches a short question against best, far inside
# EmbeddingGemma's 2,048-token input with its title, and a quarter of the CPU time of a full input each.
PASSAGE_SOFT, PASSAGE_BYTES, PASSAGE_TITLE = 1000, 1600, 100
PASSAGES_MOST = 200  # per signal (about 250 KB of text); beyond that keywords still find it
# One background pass (passage_pass) embeds at most PASSAGE_BATCH passages and looks at PASSAGE_LOOK signals.
PASSAGE_BATCH, PASSAGE_LOOK = 4, 200
TURN = re.compile(r'(?:\[?\d{1,2}:\d{2}(?::\d{2})?\]?\s+)?[^\s:][^:]{0,40}:(?:\s|$)|#{1,6}\s')  # "Ann Example: ...", "[00:12] Ann: ...", a heading
SKIP_SECONDS = 86400  # a set-aside input is tried once more a day later (a server bug may be fixed by then)
BODY_CHARS = 2000
# Cosine at 256 dims. Signal-to-signal matches that were really related scored 0.6-0.87, a query's
# 0.4-0.5; below these they were mostly unrelated (EmbeddingGemma 300M on a real mailbox, October 2026).
FLOOR, QUERY_FLOOR = 0.6, 0.4
MAX_LIMIT = 20
RRF_K = 60
QUOTED = re.compile(r'(?<!\n)\n*\[Quoted earlier messages:.*', re.S)  # the stored marker and the history after it
QUERY_PREFIX = 'task: search result | query: '
# Per input and per request, in tokens. llama-server refuses an input longer than its physical batch
# (-ub, 2048 in deploy/embeddinggemma.service, also EmbeddingGemma's context) with HTTP 500, and
# OpenAI's /v1/embeddings takes 8,191 tokens per input and 300,000 per request. A local request stays at 4,096
# tokens counted a byte each, mostly 1,000 to 2,000 real ones: on a small 2-core server (about 130 tokens a second on
# the one core it gets) some 10 to 30 seconds at worst, so it never nears its timeout while the server also serves
# OpenClaw, and a search waits behind one such request at most. 8,192 and 64 inputs took over 2 minutes there.
LIMITS = {'local': (2048, 4096, 16), 'openai': (8191, 300000, 2048)}  # input, request, inputs per request
SPECIAL_TOKENS = 16  # room for BOS/EOS and the like the server adds
# The server restarting (unreachable), busy (timeout), or the service's own queue full (busy): a wait, not a fault.
WAITS = frozenset({'unreachable', 'timeout', 'busy'})
SHORT_TURN = 1  # texts of background work in one request to a server that searches use too: it can't be stopped once it runs
QUIET = 4.0  # seconds background work leaves the server free after a search, and once a start begins: more questions of the same press come then
QUIET_MOST = 30.0  # and at most so long for one request, or on a busy day it would never get on
HELD_LONG = 1.0  # seconds a request to the server takes before the service log says whose it was
TURN_WAIT = 600  # seconds background work waits for its turn in the queue before it gives up (busy)
PREPARATION_WAIT = 3.0  # shared by all embedding batches in one preparation start, including time in the queue
PREPARATION_COOLDOWN = 30.0
PREPARATION_SKIPS = frozenset({'preparation_budget', 'preparation_cooldown'})
PREPARATION_RETRY_LATER = WAITS | {'http_429', 'http_502', 'http_503', 'http_504'}
_PREPARATION_FAILURE = (None, 0.0)  # (configured endpoint and model, retry time); one endpoint per service


def settings(config):
    """The `embeddings` block when the feature is on, else None (empty or `enabled: false`). Without a block of the
    owner's, the program and model that came by themselves (local.py, with the flag `meaning_search`), once they are here."""
    block = (config or {}).get('embeddings')
    if block is None or block == local.SHIPPED:
        return local.settings(config or {})
    if not isinstance(block, dict) or block.get('enabled') is False or not (block.get('url') or block.get('program')):
        return None
    return block


class EmbeddingError(Exception):
    """A redacted failure class (never the text or the server's reply)."""


def waiting(error):
    """The server restarting or busy (WAITS): tried again later, not a fault."""
    return isinstance(error, EmbeddingError) and str(error) in WAITS


class Waited(Exception):
    """A turn did not come in time."""


def asker():
    """Who asks, for the service log: a start, background work or a search, and the thread it runs on (the code's own names)."""
    kind = 'background' if getattr(LANE, 'background', False) else 'start' if getattr(LANE, 'preparation', None) is not None else 'search'
    return kind + '/' + (re.sub(r'[^a-z]+', '-', threading.current_thread().name.lower()).strip('-') or '-')


class Turns:
    """One request at a time to the embedding server from all of the service's threads, a search first: on a small
    server parallel requests only share its cores and each takes longer. Background work (foreground=False) waits
    while a search waits, and a moment after one (QUIET); a search waits behind at most the one request already running,
    within its own timeout."""

    def __init__(self):
        self.ready = threading.Condition()
        self.busy, self.searches = False, 0
        self.quiet = 0.0  # until then background work lets the server be
        self.holder = ('-', 0, 0, 0.0)  # who has the server now: (asker, texts, characters, since)

    @contextlib.contextmanager
    def turn(self, foreground, timeout, texts=()):
        """Seconds left of `timeout` once it is this caller's turn (a search's wait counts; background work's does
        not). EmbeddingError('busy') when the turn did not come in time. A search that waited in vain, and a request
        that took HELD_LONG, leave a line in the service log: who, how many texts and seconds, never a text."""
        came = time.monotonic()
        try:
            with self._turn(foreground, timeout) as left:
                self.holder = (asker(), len(texts), sum(map(len, texts)), time.monotonic())
                try:
                    yield left
                finally:
                    (who, count, size, since), waits = self.holder, self.searches
                    if (took := time.monotonic() - since) >= HELD_LONG and (foreground or waits):
                        LOG.info('embedding request took=%.1fs by=%s texts=%d chars=%d searches_waiting=%d', took, who, count, size, waits)
                    self.holder = ('-', 0, 0, 0.0)
        except Waited:
            who, count, size, since = self.holder
            LOG.info('embedding wait in vain waited=%.1fs by=%s behind=%s running=%.1fs texts=%d chars=%d', time.monotonic() - came, asker(), who,
                     time.monotonic() - since if since else 0, count, size)
            raise EmbeddingError('busy') from None

    def coming(self):
        """Someone's searches come in a moment (a start begins): no background work before them."""
        with self.ready:
            self.quiet = time.monotonic() + QUIET

    @contextlib.contextmanager
    def _turn(self, foreground, timeout):
        deadline, came = None, time.monotonic()
        rest = lambda: 0 if foreground else min(self.quiet, came + QUIET_MOST) - time.monotonic()
        with self.ready:
            self.searches += foreground
            try:
                while self.busy or (not foreground and self.searches) or rest() > 0:
                    clock = time.monotonic()
                    deadline = deadline or clock + (timeout if foreground else TURN_WAIT)
                    if clock >= deadline:
                        raise Waited
                    self.ready.wait(min(deadline - clock, rest()) if rest() > 0 else deadline - clock)
                self.busy = True
            finally:
                self.searches -= foreground
                self.ready.notify_all()
        try:
            left = deadline - time.monotonic() if foreground and deadline is not None else timeout
            if left <= 0:
                raise Waited
            yield left
        finally:
            with self.ready:
                self.busy = False
                self.quiet = time.monotonic() + QUIET if foreground else self.quiet
                self.ready.notify_all()


TURNS, OWN_TURNS = Turns(), Turns()  # OWN_TURNS: the background's, where searches have their own way (apart)


def document(title, body):
    """EmbeddingGemma's document prompt: title plus the new text of the message."""
    body = invisible(QUOTED.sub('', body or ''))
    body = '\n'.join(line for line in body.splitlines() if not line.lstrip().startswith('>'))
    body = re.sub(r'\s+', ' ', body).strip()[:BODY_CHARS]
    title = re.sub(r'\s+', ' ', invisible(title or '')).strip()[:300] or 'none'
    return f'title: {title} | text: {body}'


def query_text(query):
    """What is embedded for a question, as `related` asks it."""
    return QUERY_PREFIX + query.strip()[:BODY_CHARS]


def ensure(db):
    """The tables, and what earlier versions lack: event_vectors.passages (NULL: not split yet; else how many
    passages this version has, 0 for a short one). Existing vectors stay as they are."""
    for schema in SCHEMAS:
        db.execute(schema)
    if 'passages' not in {r[1] for r in db.execute('PRAGMA table_info(event_vectors)')}:
        db.execute('ALTER TABLE event_vectors ADD COLUMN passages INTEGER')
    db.execute('CREATE INDEX IF NOT EXISTS event_vectors_unsplit ON event_vectors(event_id) WHERE passages IS NULL')
    db.execute(CHANGES_SCHEMA)
    for trigger in CHANGE_TRIGGERS:
        db.execute(trigger)
    # Notes and transcripts taken off a meeting kept their vectors until December 2026. Few, by the index on each kind.
    for (event_id,) in db.execute("SELECT id FROM events WHERE kind='meeting.notes' AND deleted=1 "
                                  "UNION ALL SELECT id FROM events WHERE kind='meeting.transcript' AND deleted=1").fetchall():
        forget(db, event_id)
    trim_changes(db)


def trim_changes(db):
    """The change log without what is CHANGES_KEPT behind its newest row."""
    db.execute('DELETE FROM event_vector_changes WHERE seq<=(SELECT max(seq) FROM event_vector_changes)-?', (CHANGES_KEPT,))


def lines(body):
    """The message's own lines (no quoted history): (offset in the body as read, text, starts a paragraph or a turn)."""
    quoted = QUOTED.search(body)
    at, out, fresh = 0, [], True
    for line in (body[:quoted.start()] if quoted else body).split('\n'):
        text = ' '.join(line.split())
        if not text:
            fresh = True
            continue
        if text.startswith('>'):
            fresh = True
        else:
            turn, piece = fresh or bool(TURN.match(text)), 0
            most = PASSAGE_SOFT if text.isascii() else PASSAGE_SOFT // 4  # in bytes at worst
            while piece < len(text):  # a line longer than a passage: runs of whole words
                end = len(text) if len(text) - piece <= most else text.rfind(' ', piece + 1, piece + most + 1)
                end = end if end > piece else min(piece + most, len(text))
                out.append((at + piece, text[piece:end], turn and not piece))
                piece = end + (text[end:end + 1] == ' ')
            fresh = False
        at += len(text) + 1
    return out


def passages(title, body, settings=None):
    """[(start, chars, document)] for what the first vector (document) leaves out of a long body, in order; [] when
    that one covers it all. Deterministic for a body, so a pass can stop anywhere and go on later."""
    if len(body or '') <= BODY_CHARS:
        return []  # as passage_pass: a short one has its first vector and its words
    covered = len(cut(document(title, body), settings or {})) - len(document(title, ''))
    rest, own = [], 0
    for line in lines(body or ''):
        own += len(line[1]) + 1
        if own - 1 > covered:
            rest.append(line)
    groups, size = [], 0
    for line in rest:
        cost = len(line[1].encode()) + 1
        if not groups or size + cost > PASSAGE_BYTES or (line[2] and size >= PASSAGE_SOFT):
            groups.append([])
            size = 0
        groups[-1].append(line); size += cost
    if len(groups) > 1 and sum(len(t.encode()) + 1 for _, t, _ in groups[-1]) < PASSAGE_SOFT // 4:
        groups[-2:] = [groups[-2] + groups[-1]]  # a few closing words go with what came before
    name = re.sub(r'\s+', ' ', invisible(title or '')).strip()[:PASSAGE_TITLE] or 'none'
    return [(group[0][0], group[-1][0] + len(group[-1][1]) - group[0][0], f'title: {name} | text: ' + invisible(' '.join(t for _, t, _ in group)))
            for group in groups[:PASSAGES_MOST]]


def body_reformatted(db, event_id, title, old, new, settings):
    """Keep vectors whose embedding inputs did not change when an event was reformatted in place."""
    if document(title, old) != document(title, new):
        db.execute('DELETE FROM event_vectors WHERE event_id=?', (event_id,))
        db.execute('DELETE FROM event_vector_skips WHERE event_id=?', (event_id,))
    elif max(len(old), len(new)) <= BODY_CHARS or passages(title, old, settings) == passages(title, new, settings):
        return
    else:
        db.execute('UPDATE event_vectors SET passages=NULL WHERE event_id=?', (event_id,))
    db.execute('DELETE FROM event_passages WHERE event_id=?', (event_id,))


def forget(db, event_id):
    """A signal deleted at its source (or no longer shared with the owner): its vectors and passages go with its text."""
    for table in ('event_vectors', 'event_passages', 'event_vector_skips'):
        db.execute(f'DELETE FROM {table} WHERE event_id=?', (event_id,))


def passage_text(body, start, chars=None):
    """The body as read from `start` (a hit's passage), `chars` long or to its end."""
    return ' '.join((body or '').split())[start:None if chars is None else start + chars]


def invisible(text):
    """Without format characters (zero-width spaces, bidi marks, tag characters): they mean nothing to
    the model but cost tokens, a few per character, and mail can hide thousands of them."""
    return ''.join(c for c in text if unicodedata.category(c) != 'Cf') if not text.isascii() else text


def limits(settings):
    """(tokens per input, tokens per request, inputs per request, UTF-8 bytes per token): config
    overrides, else the provider's. One byte per token is the safe bound for byte-level tokenizers
    (SentencePiece with byte fallback, tiktoken); a provider known to do better can raise it."""
    host = urllib.parse.urlsplit(settings.get('url', '')).hostname or ''
    per_input, per_request, inputs = LIMITS['openai' if host == 'api.openai.com' else 'local']
    per_input = max(int(settings.get('max_input_tokens') or per_input), SPECIAL_TOKENS + 32)
    per_request = max(int(settings.get('max_batch_tokens') or per_request), per_input)
    inputs = max(int(settings.get('max_batch_inputs') or inputs), 1)
    return per_input, per_request, inputs, max(float(settings.get('bytes_per_token') or 1.0), 1.0)


def fit(text, per_input, bytes_per_token=1.0):
    """The text cut (at a character boundary) so its worst-case token count fits one input."""
    budget = int((per_input - SPECIAL_TOKENS) * bytes_per_token)
    data = text.encode()
    return text if len(data) <= budget else data[:budget].decode('utf-8', 'ignore')


# A program here takes about 1 MB of memory for each token of the longest request it ever got, and never gives it back. 2,000
# letters are some 500 tokens in most languages, and 2,000 figures 2,000.
TOKENS_MOST = 800
PIECES = re.compile(r'[^\W\d_]+|\s?\d|[^\w\s]|_')


def lighter(text, most=TOKENS_MOST):
    """The text up to where it is about `most` tokens, counted as this model's tokenizer splits: a figure or a sign each, a
    word one for every four letters, a code of mixed letters more. Counted on the high side for other scripts."""
    if len(text) <= most:
        return text
    count = 0
    for piece in PIECES.finditer(text):
        word = piece[0]
        if not word.isalpha():
            count += len(word)
        elif not word.isascii():
            count += len(word) if ord(word[0]) >= 0x2e80 else (len(word) + 1) // 2
        else:
            count += (len(word) + 3) // 4 if len(word) <= 24 and (word.islower() or word.istitle()) else -(-len(word) * 2 // 3)
        if count > most:
            return text[:piece.start()] or text[:most]
    return text


def cut(text, settings):
    """The text as it is sent: within the server's limit (fit), and for a program here no more than it should take at once."""
    per_input, _, _, per_token = limits(settings)
    text = fit(text, per_input, per_token)
    return text if urllib.parse.urlsplit(settings.get('url') or '').hostname == 'api.openai.com' else lighter(text)


def tokens(text, bytes_per_token=1.0):
    """Worst-case tokens for one input."""
    return math.ceil(len(text.encode()) / bytes_per_token) + SPECIAL_TOKENS


def batches(texts, settings):
    """The (fitted) texts in consecutive groups, each within the request limits."""
    _, per_request, inputs, per_token = limits(settings)
    group, used = [], 0
    for text in (cut(t, settings) for t in texts):
        cost = tokens(text, per_token)
        if group and (used + cost > per_request or len(group) >= inputs):
            yield group
            group, used = [], 0
        group.append(text); used += cost
    if group:
        yield group


def endpoint(settings):
    """The configured server's /v1/embeddings: an http(s) address with a host and no user or password in it,
    so a config value can never make urllib read a local file or another scheme."""
    url = str(settings.get('url') or '').rstrip('/')
    try:
        parts = urllib.parse.urlsplit(url)
    except ValueError:
        raise EmbeddingError('bad_url') from None
    if parts.scheme not in ('http', 'https') or not parts.hostname or parts.username is not None or parts.password is not None:
        raise EmbeddingError('bad_url')
    return url if url.endswith('/embeddings') else url + '/v1/embeddings'


class Helper:
    """The small program that makes vectors on this computer (search-core): started when there is something to embed, asked
    and answered in lines of JSON over its own pipes (no port), and ended after IDLE quiet seconds, so at rest it takes no
    memory. It maps its model file: starting takes some 20 ms, and a second one shares the file's pages, so a search has
    its own (SEARCHES) and never waits behind the background's messages (BACKGROUND, at the lowest priority)."""
    IDLE, ANSWER = 60, 64 << 20  # seconds; bytes an answer may have
    MEMORY = 128 << 20  # bytes of its own it may take (Linux; the longest text needs under 64 MB), the mapped model not counted: a fault in it can't fill the server

    def __init__(self, before=()):
        self.before = before
        self.lock, self.child, self.key, self.quiet = threading.Lock(), None, None, None

    def ask(self, settings, texts, timeout):
        """The raw vectors. Whatever goes wrong ends the program; the next call starts it again."""
        key = (settings['program'], settings['file'])
        with self.lock:
            if self.quiet:
                self.quiet.cancel()
            if self.child is None or self.key != key or self.child.poll() is not None:
                self.end()
                try:
                    self.child = subprocess.Popen([*self.before, key[0], 'embed', key[1]], stdin=subprocess.PIPE, stdout=subprocess.PIPE, bufsize=0)
                except OSError:
                    raise EmbeddingError('unreachable') from None
                self.key = key
                os.set_blocking(self.child.stdin.fileno(), False)  # line waits for both ways, never longer than its deadline
                if resource and hasattr(resource, 'prlimit'):
                    with contextlib.suppress(OSError):  # it ended already
                        resource.prlimit(self.child.pid, resource.RLIMIT_DATA, (self.MEMORY, self.MEMORY))
            try:
                answer = self.line(json.dumps({'id': 1, 'texts': texts, 'dims': int(settings.get('dims', 256)), 'most': limits(settings)[0]}).encode() + b'\n', time.monotonic() + timeout)
            except EmbeddingError:
                self.end()
                raise
            self.quiet = threading.Timer(self.IDLE, self.rest)
            self.quiet.daemon = True
            self.quiet.start()
        try:
            vectors = json.loads(answer)['vectors']
            sums = [sum(map(abs, vector)) for vector in vectors]
        except (ValueError, KeyError, TypeError):
            sums = []
        if len(sums) != len(texts):
            self.rest()  # what it says next can't be trusted either
            raise EmbeddingError('bad_response')
        if not all(0 < total < math.inf for total in sums):
            raise EmbeddingError('no_vector')
        return vectors

    def line(self, ask, deadline):
        read, write, answer = self.child.stdout.fileno(), self.child.stdin.fileno(), bytearray()
        ready = select.poll()
        ready.register(read, select.POLLIN)
        ready.register(write, select.POLLOUT)
        ask = memoryview(ask)
        try:
            while not answer.endswith(b'\n'):
                left = deadline - time.monotonic()
                events = dict(ready.poll(left * 1000)) if left > 0 else None
                if not events:
                    raise EmbeddingError('timeout')
                if write in events and ask:
                    ask = ask[os.write(write, ask[:1 << 16]):]
                    if not ask:
                        ready.unregister(write)
                if read in events:
                    part = os.read(read, 1 << 20)
                    if not part:
                        raise EmbeddingError('ended')
                    answer += part
                    if len(answer) > self.ANSWER:
                        raise EmbeddingError('bad_response')
        except OSError:
            raise EmbeddingError('ended') from None
        return bytes(answer)

    def rest(self):
        with self.lock:
            self.end()

    def end(self):
        child, self.child = self.child, None
        if child:
            child.kill()
            child.stdin.close(); child.stdout.close(); child.wait()


SEARCHES, BACKGROUND = Helper(), Helper(('nice', '-n', '19'))
SERVED = {}  # url -> (checked at, model ids the server reports)
APART_REST = 60  # seconds the server for searches alone (`search_url`) is left be after it didn't take one
_APART_FAILED = {}  # its url -> until when


def apart(settings):
    """Whether searches have their own way to a vector, so the background's work never holds one up: the program (Helper) or a second server."""
    return bool(settings.get('program') or settings.get('search_url'))


def request(settings, texts, timeout=120):
    """POST to the embedding server; returns the raw vectors in input order. The server must report
    the configured model in /v1/models (llama-server echoes any requested name), so a swap never
    mixes vectors. With `program` instead of `url`, the program on this computer makes them (Helper)."""
    if settings.get('program'):
        return (BACKGROUND if getattr(LANE, 'background', False) else SEARCHES).ask(settings, texts, timeout)
    deadline, own = time.monotonic() + timeout, settings.get('search_url')
    if own and not getattr(LANE, 'background', False) and time.monotonic() >= _APART_FAILED.get(own, 0):
        try:
            return _served({**settings, 'url': own}, texts, timeout)
        except EmbeddingError as error:  # it is down, or serves something else: the one that has always done it
            _APART_FAILED[own] = time.monotonic() + APART_REST
            LOG.warning('embeddings search server not used error=%s rest=%ds', error, APART_REST)
            timeout = deadline - time.monotonic()
            if timeout <= 0:
                raise
    return _served(settings, texts, timeout)


def _served(settings, texts, timeout):
    """request, of the server at `url`."""
    deadline = time.monotonic() + timeout

    def left():
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise EmbeddingError('timeout')
        return remaining

    body = json.dumps({'model': settings.get('model', ''), 'input': texts}).encode()
    request = urllib.request.Request(endpoint(settings), body, {'Content-Type': 'application/json'})
    try:
        checked, served = SERVED.get(settings['url'], (-1e9, ()))
        if time.monotonic() - checked > 600:
            with urllib.request.urlopen(endpoint(settings).rsplit('/', 1)[0] + '/models', timeout=min(10, left())) as response:
                served = {m.get('id') for m in json.load(response).get('data', [])}
            SERVED[settings['url']] = (time.monotonic(), served)
        if settings.get('model') not in served:
            raise EmbeddingError('model_mismatch')
        with urllib.request.urlopen(request, timeout=left()) as response:
            data = json.load(response)['data']
        left()  # A response that arrived after the budget is not used.
    except urllib.error.HTTPError as error:
        raise EmbeddingError(f'http_{error.code}') from None
    except (urllib.error.URLError, OSError, http.client.HTTPException) as error:
        raise EmbeddingError('timeout' if 'timed out' in str(error) else 'unreachable') from None
    except (ValueError, KeyError, TypeError):
        raise EmbeddingError('bad_response') from None
    if len(data) != len(texts):
        raise EmbeddingError('bad_response')
    return [item['embedding'] for item in sorted(data, key=lambda d: d.get('index', 0))]


LANE = threading.local()


@contextlib.contextmanager
def preparing(most=None):
    """Give a start one shared embedding budget, without changing explicit searches or background indexing. most: seconds of a part that
    has something else to go by; running out of so few says nothing of the server, so the others still ask it."""
    TURNS.coming()
    before = getattr(LANE, 'preparation', None), getattr(LANE, 'preparation_most', None)
    LANE.preparation = PREPARATION_WAIT if most is None else min(most, PREPARATION_WAIT)
    LANE.preparation_most = LANE.preparation
    try:
        yield
    finally:
        LANE.preparation, LANE.preparation_most = before


def preparing_took():
    """The seconds of this start's part (preparing) that went to waiting for vectors so far."""
    left = getattr(LANE, 'preparation', None)
    return 0.0 if left is None else LANE.preparation_most - left


def preparation_vectors(settings, texts, timeout, foreground):
    global _PREPARATION_FAILURE
    key = (settings.get('url') or settings['program'], settings.get('model', ''))
    start = time.monotonic()
    deadline = start + min(timeout, LANE.preparation)

    def available():
        failed, retry = _PREPARATION_FAILURE
        if key == failed and time.monotonic() < retry:
            raise EmbeddingError('preparation_cooldown')

    available()
    raw = []
    try:
        for group in batches(texts, settings):
            left = deadline - time.monotonic()
            if left <= 0:
                raise EmbeddingError('preparation_budget')
            with TURNS.turn(foreground, left, group) as room:
                available()  # another prep may have failed while this one waited in the queue
                try:
                    raw += request(settings, group, room)
                except EmbeddingError as error:
                    if str(error) in PREPARATION_RETRY_LATER and not (str(error) == 'timeout' and LANE.preparation_most < PREPARATION_WAIT):
                        _PREPARATION_FAILURE = (key, time.monotonic() + PREPARATION_COOLDOWN)
                    raise
        return raw
    except EmbeddingError as error:
        if str(error) == 'busy' and LANE.preparation_most >= PREPARATION_WAIT:  # even the queue took the remaining budget; give it time to drain
            _PREPARATION_FAILURE = (key, time.monotonic() + PREPARATION_COOLDOWN)
        raise
    finally:
        LANE.preparation -= time.monotonic() - start


def shared(answer, timeout):
    """The answer of a request another thread has under way (a future), within this thread's own time for a preparation.
    Counts as this thread's own request does: its wait, and its failure."""
    start, budget = time.monotonic(), getattr(LANE, 'preparation', None)
    try:
        return answer.result(max(0.0, timeout if budget is None else min(timeout, budget)))
    except (EmbeddingError, concurrent.futures.TimeoutError) as error:
        failed = error if isinstance(error, EmbeddingError) else EmbeddingError('busy' if budget is None else 'preparation_budget')
        if getattr(LANE, 'failures', None) is not None:
            LANE.failures.append(str(failed))
        raise failed from None
    finally:
        if budget is not None:
            LANE.preparation = budget - (time.monotonic() - start)


@contextlib.contextmanager
def watched():
    """A list that gets the class of every embedding call that failed in this thread meanwhile: what the caller then made
    without meaning (by words) is a stand-in, not to be kept for later."""
    before, LANE.failures = getattr(LANE, 'failures', None), []
    try:
        yield LANE.failures
    finally:
        LANE.failures = before


@contextlib.contextmanager
def background():
    """Embedding in this thread is background work (the service's embedding worker): it takes its turn after any
    search someone waits on (TURNS). Every other caller is a search, a chat or a preparation and goes first."""
    LANE.background = True
    try:
        yield
    finally:
        LANE.background = False


def embed(settings, texts, timeout=120):
    """Normalized vectors at the configured Matryoshka size; long texts are cut to fit the server and
    big lists go in several requests, each in its turn (TURNS)."""
    try:
        return _embed(settings, texts, timeout)
    except EmbeddingError as error:
        if getattr(LANE, 'failures', None) is not None:
            LANE.failures.append(str(error))
        raise


def _embed(settings, texts, timeout):
    dims = int(settings.get('dims', 256))
    raw = []
    foreground = not getattr(LANE, 'background', False)
    if foreground and getattr(LANE, 'preparation', None) is not None:
        raw = preparation_vectors(settings, texts, timeout, foreground)
    else:
        turns = OWN_TURNS if apart(settings) and not foreground else TURNS
        # on a server that searches use too, background work gives way after every few texts: a search waits for the request that runs
        few = len(texts) or 1 if foreground or apart(settings) else SHORT_TURN
        for group in batches(texts, settings):
            for at in range(0, len(group), few):
                part = group[at:at + few]
                with turns.turn(foreground, timeout, part) as left:
                    raw += request(settings, part, left)
    result = []
    for vector in raw:
        if len(vector) < dims:
            raise EmbeddingError('bad_response')
        vector = vector[:dims]
        norm = math.sqrt(sum(x * x for x in vector)) or 1.0
        result.append([x / norm for x in vector])
    return result


def pack(vector):
    return struct.pack('<%df' % len(vector), *vector)


def pack_small(vector):
    """A vector in a quarter of the room: 8 bits a value, in steps of its largest value / 127. The step (float32), a signed
    byte a value, zeros up to a multiple of four, and a byte with how many zeros: so its length is always one more than a
    multiple of four, that of `pack` a multiple of four, and that of a sealed one three more."""
    step, zeros = max(map(abs, vector), default=0.0) / 127 or 1.0, -len(vector) % 4
    return struct.pack('<f', step) + bytes(round(v / step) & 255 for v in vector) + bytes(zeros) + bytes([zeros])


def stored(db, settings, vector):
    """What to write for a vector: with the program, small and, where messages are sealed, sealed too (a vector says
    something of its text). Reading it needs nothing: the connection's rows open it (message_seal.attach). With a server of
    the person's own, as before."""
    if not settings.get('program'):
        return pack(vector)
    small, sealer = pack_small(vector), getattr(db, 'sealer', None) if getattr(db, 'protected', False) else None
    return sealer.seal_vector(small) if sealer else small


def reseal(db, sealer):
    """The small vectors kept so far sealed, or with no sealer plain again (this connection's rows open them): when messages
    become sealed, and back (machine/store/seal_all.py)."""
    for table, small, put in (
            ('event_vectors', 'SELECT rowid,vector FROM event_vectors WHERE length(vector)%4<>0', 'UPDATE event_vectors SET vector=? WHERE rowid=?'),
            ('event_passages', 'SELECT rowid,vector FROM event_passages WHERE length(vector)%4<>0', 'UPDATE event_passages SET vector=? WHERE rowid=?')):
        if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone():
            for rowid, blob in db.execute(small).fetchall():
                db.execute(put, (sealer.seal_vector(blob) if sealer else blob, rowid))


def dims_of(blob):
    """How many values a stored vector has, in either form; -1 for one still sealed, or cut short."""
    extra = len(blob) % 4
    return len(blob) // 4 if not extra else len(blob) - 5 - blob[-1] if extra == 1 and len(blob) > 4 else -1


def unpack(blob):
    if len(blob) % 4 == 1:
        step, n = struct.unpack_from('<f', blob)[0], dims_of(blob)
        return tuple(step * v for v in memoryview(blob)[4:4 + n].cast('b'))
    return struct.unpack('<%df' % (len(blob) // 4), blob)


def floats(blob):
    """A blob's vector as one float32 array where floats are stored little-endian, as pack writes them, else unpack. For
    a vector compared once: a copy of its bytes, not a tuple of floats, about 20% quicker to read and score."""
    return array.array('f', blob) if sys.byteorder == 'little' and len(blob) % 4 == 0 else unpack(blob)


def closeness(vector, blob):
    """Cosine of a normalized vector and a stored one; a small one without unpacking it (math.sumprod runs in C)."""
    if len(blob) % 4 == 1 and dims_of(blob) == len(vector):
        return math.sumprod(vector, memoryview(blob)[4:4 + len(vector)].cast('b')) * struct.unpack_from('<f', blob)[0]
    return cosine(vector, floats(blob))


# Browser history and raw Gateway logs stay in the local word index; neither goes to an embedding model.
NEVER_EMBEDDED = "e.kind NOT LIKE 'browser.%' AND e.kind<>'gateway.alert'"


# What still waits for a vector, answered from these two alone: without them every look read all messages and all vectors.
LEFT_INDEXES = {
    'events_to_embed': 'CREATE INDEX IF NOT EXISTS events_to_embed ON events(history,occurred_at,version,kind) WHERE deleted=0',
    'event_vectors_current': 'CREATE INDEX IF NOT EXISTS event_vectors_current ON event_vectors(event_id,version,model,dims)'}


def left_indexes(connect):
    """Makes LEFT_INDEXES, once, while pages are answered (serve.late_indexes). Both tables are read through first, which
    holds up nobody: making an index holds the write lock, and most of its time is reading from the disk."""
    with connect() as db:
        missing = [name for name in LEFT_INDEXES if not has_index(db, name)]
        if missing:
            db.execute('SELECT sum(length(kind)+history+deleted) FROM events NOT INDEXED').fetchone()
            db.execute('SELECT sum(dims) FROM event_vectors NOT INDEXED').fetchone()
    for name in missing:
        with connect() as db:
            db.execute(LEFT_INDEXES[name])


def has_index(db, name):
    return db.execute("SELECT 1 FROM sqlite_master WHERE type='index' AND name=?", (name,)).fetchone() is not None


def pending(db, settings, limit, newest=True, history=False, but=None, ids=None, text=True):
    """Live signals without a vector for their current version, model and size. history: history rows instead
    (machine/store/history.py), newest first, which the service embeds only once no signal waits, at a slower pace
    (machine/app/history.py history_embed_step). but: a kind left out, whose turn comes later. ids: only among these.
    Found by id first: only the few that are left have their text read (text=False: the ids alone)."""
    order = ('e.occurred_at' if history else 'e.id') + (' DESC' if newest else ' ASC')
    small = 'INDEXED BY event_vectors_current ' if has_index(db, 'event_vectors_current') else ''  # or SQLite takes the rows, vectors and all
    return [dict(r) for r in db.execute(
        f"SELECT e.id{',e.version,e.title,e.body' if text else ''} FROM events e WHERE e.id IN ("
        f'SELECT e.id FROM events e LEFT JOIN event_vectors v {small}ON v.event_id=e.id '
        'LEFT JOIN event_vector_skips s ON s.event_id=e.id AND s.version=e.version AND s.model=? AND s.at>? '
        f'WHERE e.deleted=0 AND {NEVER_EMBEDDED} AND e.history={int(bool(history))} AND (v.event_id IS NULL OR v.version<>e.version OR v.model<>? OR v.dims<>?) AND s.event_id IS NULL '
        f"AND e.kind<>? {'' if ids is None else 'AND e.id IN (SELECT value FROM json_each(?)) '}"
        f'ORDER BY {order} LIMIT ?) ORDER BY {order}',
        (settings.get('model', ''), time.time() - SKIP_SECONDS, settings.get('model', ''), int(settings.get('dims', 256)), but or '', *([] if ids is None else [json.dumps(ids)]), limit))]


def pending_ids(connect, settings, limit, **which):
    with connect() as db:
        return [r['id'] for r in pending(db, settings, limit, text=False, **which)]


def save(db, settings, rows, vectors):
    # A slow older request must not overwrite a newer version's vector. Passages of what the signal said before go
    # with it; the new version's follow in the background (passage_pass).
    db.executemany('DELETE FROM event_passages WHERE event_id=? AND EXISTS(SELECT 1 FROM events WHERE id=? AND version=? AND deleted=0)',
                   [(r['id'], r['id'], r['version']) for r in rows])
    db.executemany('INSERT OR REPLACE INTO event_vectors(event_id,version,model,dims,vector) '
                   'SELECT ?,?,?,?,? WHERE EXISTS(SELECT 1 FROM events WHERE id=? AND version=? AND deleted=0)',
                   [(r['id'], r['version'], settings.get('model', ''), len(v), stored(db, settings, v), r['id'], r['version']) for r, v in zip(rows, vectors)])


def refused(error):
    """An HTTP error that may be about one input (llama-server answers 500 to one too long), not
    about the server or the account (auth, missing route, rate limit). The program that ended on it, or
    had no numbers for it, too."""
    if str(error) in ('ended', 'no_vector'):
        return True
    code = str(error)[5:] if str(error).startswith('http_') else ''
    return code.isdigit() and code not in {'401', '403', '404', '405', '408', '429'}


def embed_isolating(settings, rows, texts, timeout=120):
    """([(row, vector)], [(row, error class)]): a refused request is split in halves until each
    refused input stands alone, so one bad input never holds back the rest."""
    try:
        return list(zip(rows, embed(settings, texts, timeout))), []
    except EmbeddingError as error:
        if not refused(error):
            raise
        if len(rows) == 1:
            return [], [(rows[0], str(error))]
    half = len(rows) // 2
    done, failed = embed_isolating(settings, rows[:half], texts[:half], timeout)
    more, failed_more = embed_isolating(settings, rows[half:], texts[half:], timeout)
    return done + more, failed + failed_more


def skip(db, settings, failed):
    db.executemany('INSERT OR REPLACE INTO event_vector_skips(event_id,version,model,reason,at) '
                   'SELECT ?,?,?,?,? WHERE EXISTS(SELECT 1 FROM events WHERE id=? AND version=? AND deleted=0)',
                   [(r['id'], r['version'], settings.get('model', ''), reason, time.time(), r['id'], r['version']) for r, reason in failed])


def embed_pending(connect, settings, limit=16, newest=True, history=False, but=None, ids=None):
    """One small pass: read, embed outside any transaction, write. Returns the number of events done
    (embedded, or set aside because the server refused that one input while it took the others)."""
    with connect() as db:
        rows = pending(db, settings, limit, newest, history, but, ids)
    if not rows:
        return 0
    done, failed = embed_isolating(settings, rows, [document(r['title'], r['body']) for r in rows])
    blame(settings, done, failed)
    with connect() as db:
        save(db, settings, [r for r, _ in done], [v for _, v in done])
        skip(db, settings, failed)
        trim_changes(db)
    return len(rows)


def blame(settings, done, failed):
    """Nothing went through: an input, or the server? A tiny probe tells; the server's failure is raised."""
    if failed and not done:
        try:
            embed(settings, [document('none', 'ok')])
        except EmbeddingError:
            raise EmbeddingError(failed[0][1]) from None


def passage_pass(connect, settings, budget=PASSAGE_BATCH, look=PASSAGE_LOOK):
    """One small pass over signals whose current vector has no passages yet, live ones before history, newest
    first: short ones and other kinds are marked done, a long one gets its next passages, at most `budget` of them
    in all (one request, outside any transaction). A long transcript takes several passes and is found by what it
    has so far. (passages embedded, whether more wait)."""
    model, dims = settings.get('model', ''), int(settings.get('dims', 256))
    marked, work, left = [], [], budget  # (passages, event_id, version); (event, version, seq, start, chars, text)
    with connect() as db:
        rows = db.execute('SELECT v.event_id id,v.version,v.model,v.dims,e.version now,e.deleted,e.kind,length(e.body) size FROM event_vectors v '
                          'CROSS JOIN events e ON e.id=v.event_id WHERE v.passages IS NULL ORDER BY e.history,e.id DESC LIMIT ?', (look,)).fetchall()
        for r in rows:
            if (r['version'], r['model'], r['dims'], r['deleted']) != (r['now'], model, dims, 0) or r['kind'] not in PASSAGE_KINDS or r['size'] <= BODY_CHARS:
                marked.append((0, r['id'], r['version']))  # not current (its new vector starts over), or nothing to split
                continue
            if left <= 0:
                break
            event = db.execute('SELECT title,body FROM events WHERE id=?', (r['id'],)).fetchone()
            parts = passages(event['title'], event['body'], settings)
            have = db.execute('SELECT count(*) FROM event_passages WHERE event_id=? AND version=? AND model=? AND dims=?', (r['id'], r['version'], model, dims)).fetchone()[0]
            take = parts[have:have + left]
            left -= len(take)
            work += [(r['id'], r['version'], have + n, *part) for n, part in enumerate(take)]
            if have + len(take) >= len(parts):
                marked.append((len(parts), r['id'], r['version']))
    done, failed = embed_isolating(settings, work, [w[5] for w in work]) if work else ([], [])
    blame(settings, done, failed)
    with connect() as db:
        # The lock first, then the writes, and what still waits read after them: an implicit transaction (an empty
        # executemany opens one too) holds a read open while its first write waits for the lock, up to the whole timeout
        db.execute('BEGIN IMMEDIATE')
        db.executemany('INSERT OR REPLACE INTO event_passages(event_id,seq,version,model,dims,start,chars,vector) SELECT ?,?,?,?,?,?,?,? '
                       'WHERE EXISTS(SELECT 1 FROM events e JOIN event_vectors v ON v.event_id=e.id WHERE e.id=? AND e.version=? AND e.deleted=0 AND v.version=e.version)',
                       [(w[0], w[2], w[1], model, len(v), w[3], w[4], stored(db, settings, v), w[0], w[1]) for w, v in done])
        # A passage the server refused on its own ends that signal's split where it is: the others go on.
        marked = [(w[2], w[0], w[1]) for w, _ in failed] + marked
        db.executemany('UPDATE event_vectors SET passages=? WHERE event_id=? AND version=? AND passages IS NULL', marked)
        trim_changes(db)
        db.commit()
        return len(done), bool(db.execute('SELECT 1 FROM event_vectors WHERE passages IS NULL LIMIT 1').fetchone())


def backfill(connect, settings, batch=16, out=print):
    """Embed every pending event, oldest first (the service works newest first), with progress."""
    with connect() as db:
        total = len(pending(db, settings, 10 ** 9))
    done, started = 0, time.monotonic()
    out(f'{total} events to embed with {settings.get("model")} at {settings.get("dims", 256)} dims')
    failures = 0
    while True:
        try:
            count = embed_pending(connect, settings, batch, newest=False)
        except EmbeddingError as error:  # e.g. the server restarting: wait, then go on
            failures += 1
            if failures > 5:
                raise
            out(f'local model unavailable ({error}); retrying in {30 * failures} s')
            time.sleep(30 * failures)
            continue
        failures = 0
        if not count:
            break
        done += count
        rate = done / max(time.monotonic() - started, 0.001)
        out(f'{done}/{total} embedded, {rate:.1f}/s, about {max(total - done, 0) / rate / 60:.0f} min left')
    return done


class Hit(tuple):
    """(event_id, similarity), as `related` always answered, with where the match is: `start` is the offset of the
    passage that matched best in the body as read (review_view's body_offset) and `chars` its length; None and 0
    when it was the signal's start (or its words only)."""
    def __new__(cls, event_id, similarity, start=None, chars=0):
        self = super().__new__(cls, (event_id, similarity))
        self.start, self.chars = start, chars
        return self


def starts(found):
    """{event_id: offset} of the hits whose best match is a later passage of their body."""
    return {hit[0]: hit.start for hit in found if getattr(hit, 'start', None)}


def cosine(a, b):
    """Dot product of two normalized vectors. math.sumprod runs in C: a search scores every stored vector against the
    query (20k and more), some 4x quicker than a Python sum. Unequal lengths compare their shared part, as zip did."""
    if len(a) != len(b):
        n = min(len(a), len(b))
        a, b = a[:n], b[:n]
    return math.sumprod(a, b)


class Unindexed(Exception):
    """What the in-memory index can't hold (a vector of another length, a passage number past KEY): search reads every
    stored vector, as before."""


SHIFT = 12  # Index keys: event_id << SHIFT, plus seq + 1 for a passage
INDEXES, INDEX_LOCK, INDEXES_KEPT = {}, threading.Lock(), 2  # (database file, model, dims) -> Index, the newest used last
KEEP_UP = 1000  # so many changes since the last search are read between two passes of the vectors' worker (keep_up)
RELOAD_AT = 5000  # so many changes since the last search are read at a time (Index.refresh)
LAST_CHANGE = 'SELECT coalesce(max(seq),0) FROM event_vector_changes'
# Reading every vector into the index takes some 40 us each in plain Python: up to INLINE vectors a search does it on
# the spot, more are read by a thread of their own while searches read every vector, as before, until it is done.
INLINE, BUILDING, FAILED, RETRY_S = 20000, {}, {}, 600  # BUILDING: key -> the Build at work; FAILED: key -> when an index couldn't be read (Unindexed)
WAIT, LOOK = 4, .4  # seconds a search waits at most for an index that is nearly read, and between two looks at how far it is (wait_for_index)
GENTLE_EACH, GENTLE_REST, HURRY = 250, .03, threading.Event()  # warm: rests this long after so many vectors, until a search waits (HURRY)
SEARCHED = [0.0]  # when this process last had a search someone waited on (time.time())
PORTION = 1 << 18  # bytes of vectors read before they go to their columns (Index.read_all)


def signals(db):
    """The ids of the messages that are no history (events_to_embed answers it by itself)."""
    return {r[0] for r in db.execute('SELECT id FROM events WHERE history=0 AND deleted=0')}


class Index:
    """One model and size's stored vectors (signals' and their passages') in memory, for search to score them all at
    once instead of reading each from the database: a row of bytes per vector (put, of SmallIndex and FineIndex), kept by
    column: one run of bytes per column, a byte per slot.

    Read whole, the signals' vectors come first and history's after them: a search that never lists history scores the
    signals and what was added since (parts), not a mailbox of years for every message a to-do rests on."""

    total, read_so_far = None, 0  # vectors to read and read, while all are (read_all)
    first = whole = 0  # slots before `first` were a signal's when all was read, those from there to `whole` history's; added since: past `whole`

    def __init__(self, ident, dims, gentle=False):
        self.ident, self.dims, self.seq, self.gentle = ident, dims, -1, gentle
        self.rough = self.width = (dims + 3) // 4  # bytes per slot: of the code all are scored by, and in all
        self.keys, self.free = array.array('q'), []  # per slot: its key, or -1 when free
        # per column: every slot's byte; new slots wait in `added`, one vector after another, until a search (or a
        # change) moves them over a column at a time (a byte at a time took seconds for a big index)
        self.columns, self.added = [bytearray() for _ in range(self.width)], bytearray()

    def settle(self):
        """The added vectors moved over to their columns."""
        if self.added:
            for j, column in enumerate(self.columns):
                column += self.added[j::self.width]
            self.added = bytearray()

    def held(self):
        """Bytes of stored values kept."""
        return sum(map(len, self.columns)) + len(self.added)

    def ahead(self, db, connect):
        """Whether a search that began after this one was here first, so the index is newer than this one's view. It serves
        as it is: its scores only choose what is then read and compared in that view. An older database put back isn't that:
        there even a new look finds less than the index has seen."""
        if self.seq <= db.execute(LAST_CHANGE).fetchone()[0]:
            return False
        with connect() as now:
            return self.seq <= now.execute(LAST_CHANGE).fetchone()[0]

    def refresh(self, db, model, whole=True):
        """Up to date with the database as this transaction sees it: the changed signals read again, the oldest RELOAD_AT
        changes at a time (the rest with the next search or keep_up), or all of it when the change log doesn't reach back
        to what this has (False instead when not `whole`)."""
        low, top = db.execute('SELECT min(seq),max(seq) FROM event_vector_changes').fetchone()
        top = top or 0
        if 0 <= self.seq <= top and (low is None or low <= self.seq + 1):
            changes = db.execute('SELECT seq,event_id FROM event_vector_changes WHERE seq>? ORDER BY seq LIMIT ?', (self.seq, RELOAD_AT)).fetchall()
            self.read(db, model, list({r[1] for r in changes}))
            self.seq = changes[-1][0] if len(changes) == RELOAD_AT else top
            return True
        if not whole:
            return False
        self.__init__(self.ident, self.dims, self.gentle)
        self.read(db, model, None)
        self.seq = top
        return True

    def read(self, db, model, changed):
        """Every vector of the model and size (changed None), or the changed signals' again. Of a deleted one nothing stays."""
        if changed is None:
            return self.read_all(db, model)
        if not changed:
            return
        self.settle()  # a freed slot is rewritten in the columns
        gone = set(changed)
        for slot, key in enumerate(self.keys):
            if key >> SHIFT in gone:
                self.keys[slot] = -1
                self.free.append(slot)
        args = (model, self.dims, json.dumps(changed))
        for event_id, blob in db.execute('SELECT event_id,vector FROM event_vectors WHERE model=? AND dims=? AND event_id IN (SELECT value FROM json_each(?))', args):
            self.put(event_id << SHIFT, blob)
        for event_id, seq, blob in db.execute('SELECT event_id,seq,vector FROM event_passages WHERE model=? AND dims=? AND event_id IN (SELECT value FROM json_each(?))', args):
            if not 0 <= seq < (1 << SHIFT) - 1:
                raise Unindexed('seq')
            self.put((event_id << SHIFT) + seq + 1, blob)
        for slot in self.free:
            for column in self.columns:
                column[slot] = 0

    def read_all(self, db, model):
        """Every vector, the signals' from the front and history's from the back, in portions: into room that has its size
        from the start, as a big index that grew was in memory twice for a while and kept room to spare."""
        args, live = (model, self.dims), signals(db)
        n = db.execute('SELECT (SELECT count(*) FROM event_vectors WHERE model=?1 AND dims=?2)+(SELECT count(*) FROM event_passages WHERE model=?1 AND dims=?2)',
                       args).fetchone()[0]
        self.keys, self.columns, self.total = array.array('q', bytes(8 * n)), [bytearray(n) for _ in self.columns], n
        near, far = (type(self)(self.ident, self.dims, self.gentle) for _ in range(2))
        front, back = 0, n

        def put(event_id, key, blob):
            nonlocal front, back
            some = near if event_id in live else far
            some.put(key, blob)
            if len(some.added) >= PORTION:
                moved(some)

        def moved(some):
            nonlocal front, back
            size = len(some.keys)
            if size > back - front:
                raise Unindexed('count')
            if some is near:
                at, front = front, front + size
            else:
                at = back = back - size
            self.keys[at:at + size] = some.keys
            for j, column in enumerate(self.columns):
                column[at:at + size] = some.added[j::self.width]
            self.read_so_far = front + n - back
            some.__init__(self.ident, self.dims, self.gentle)
        for event_id, blob in db.execute('SELECT event_id,vector FROM event_vectors WHERE model=? AND dims=?', args):
            put(event_id, event_id << SHIFT, blob)
        for event_id, seq, blob in db.execute('SELECT event_id,seq,vector FROM event_passages WHERE model=? AND dims=?', args):
            if not 0 <= seq < (1 << SHIFT) - 1:
                raise Unindexed('seq')
            put(event_id, (event_id << SHIFT) + seq + 1, blob)
        moved(near)
        moved(far)
        if front != back:
            raise Unindexed('count')
        self.first, self.whole = front, n

    def parts(self, run):
        """Of a run with a value per slot, the slots a search of the signals alone scores."""
        return run[:self.first] + run[self.whole:]

    def place(self, key, row):
        """The slot these bytes went to: a free one, else a new one."""
        if self.free:
            slot = self.free.pop()
            self.keys[slot] = key
            self.settle()
            for column, value in zip(self.columns, row):
                column[slot] = value
            return slot
        self.keys.append(key)
        self.added += row
        if self.gentle and len(self.keys) % GENTLE_EACH == 0 and not HURRY.is_set():
            time.sleep(GENTLE_REST)
        return len(self.keys) - 1


FIRST, TAIL = 400, 50  # vectors a search scores exactly at first (99% of the true ten best are among them), and those it judges the rest by
LEVELS = (-1.5, -0.5, 0.5, 1.5)


@functools.lru_cache(None)
def level_table(edge):
    """A signed byte to its level: below -edge, below 0, below edge, the rest."""
    return bytes((0 if s < -edge else 1 if s < 0 else 2 if s < edge else 3) for s in (b - 256 if b > 127 else b for b in range(256)))


def code(blob):
    """A stored vector in two bits a value, four to a byte, the first in the lowest bits. The middle level is one typical
    value wide (1 / square root of the size), the same for every model and value."""
    if len(blob) % 4 != 1:
        blob = pack_small(unpack(blob))
    n = len(blob) - 5  # with the zeros that fill it up
    edge = min(127, max(1, round(n ** -0.5 / struct.unpack_from('<f', blob)[0])))
    levels, out = blob[4:-1].translate(level_table(edge)), 0
    for i in range(4):
        out |= int.from_bytes(levels[i::4], 'little') << 2 * i
    return out.to_bytes(n // 4, 'little')


def code_tables(vector, top=63):
    """Per byte of a code, what each of its 256 values adds to a score, as whole numbers 0 to `top` in one scale for all."""
    raw = []
    vector = [*vector, *(0.0,) * (-len(vector) % 4)]
    for at in range(0, len(vector), 4):
        a, b, c, d = ([q * level for level in LEVELS] for q in vector[at:at + 4])
        raw.append([w + x + y + z for z in d for y in c for x in b for w in a])
    span = max(max(r) - min(r) for r in raw) or 1.0
    return [bytes(int((v - low) * top / span + 0.5) for v in r) for r in raw for low in (min(r),)]


def added(columns, n, group):
    """Per slot the sum of its byte in each of the columns, two bytes each. So many of them (group) stay under 256 together, and
    are added a byte a slot, all slots in one whole number, before every other slot moves out of the way of its neighbor."""
    columns, pairs = iter(columns), (n + 1) // 2
    low, even, odd = int.from_bytes(b'\xff\0' * pairs, 'little'), 0, 0
    while some := [int.from_bytes(column, 'little') for column in itertools.islice(columns, group)]:
        some = sum(some)
        even, odd = even + (some & low), odd + (some >> 8 & low)
    out = array.array('H', bytes(2 * n))
    out[::2] = array.array('H', even.to_bytes(2 * pairs, 'little'))
    out[1::2] = array.array('H', odd.to_bytes(2 * pairs, 'little')[:n // 2 * 2])
    return out


class SmallIndex(Index):
    """In two bits a value (code), for the program on a small server: 72 bytes per vector at 256 dims, 7 MB per 100k. Its
    scores are rough: the best FIRST are scored exactly from the database, more when those don't fill the answer
    (Ranks.close).

    A search scores every code against the question's own full values: a table lookup per byte (bytes.translate) and one
    sum in whole numbers over all vectors at once, so C does the work."""

    def put(self, key, blob):
        if dims_of(blob) != self.dims:
            raise Unindexed('dims')
        self.place(key, code(blob))

    def scores(self, vector, short=False):
        """Per slot (short: only those of parts) a whole number under 1 << 15, higher for a closer vector."""
        self.settle()
        n = len(self.keys) - (self.whole - self.first if short else 0)
        if not n or len(vector) != self.dims:
            return None
        tables = code_tables(vector, min(63, ((1 << 15) - 1) // self.rough))
        return added(((self.parts(column) if short else column).translate(table) for column, table in zip(self.columns, tables)), n, 4)

    def bounds(self, probes, skip, live=None):
        """A Ranks of this moment for the probes, or None. Nothing of it changes with the index later on.
        live: the ids of the signals, for a search that lists no history: only theirs are scored."""
        short, moved = live is not None and self.whole > self.first, ()
        keys = self.parts(self.keys) if short else array.array('q', self.keys)
        if short and (late := live - {key >> SHIFT for key in keys}):
            moved = [key for key in self.keys[self.first:self.whole] if key >= 0 and key >> SHIFT in late]
            if len(moved) > RELOAD_AT:
                return self.bounds(probes, skip)
        found = [self.scores(vector, short) for vector, _ in probes]
        return Ranks(keys, found, probes, skip, moved) if found and all(s is not None for s in found) else None


class Ranks:
    """Every vector's rough score against each probe. moved: keys without one, always compared exactly."""

    def __init__(self, keys, scores, probes, skip, moved=()):
        self.keys, self.scores, self.probes, self.skip, self.moved = keys, scores, probes, skip, list(moved)

    def best(self, most):
        """[keys, best first] per question vector: its `most` best (and what ties with the last)."""
        return [[self.keys[i] for i in slots] for slots in self.slots(most)]

    def slots(self, most):
        out = []
        for scores in self.scores:
            every = max(1, len(scores) // 20000)  # a sample says from about which score on they are
            sample, at = sorted(scores[::every], reverse=True), int(most / every * 1.5) + 3
            while True:
                cut = sample[at] if at < len(sample) else 0
                near = [i for i in self.over(scores, cut) if self.keys[i] >= 0]
                if len(near) >= most or not cut:
                    break
                at *= 4
            near = sorted((-scores[i], self.keys[i], i) for i in near)
            last = near[min(most, len(near)) - 1][0] if near else 0
            out.append([i for score, _, i in near if score <= last])
        return out

    @staticmethod
    def over(scores, cut):
        """The slots with at least this score: 1 << 15 minus the cut added to all at once sets their highest bit."""
        n = len(scores)
        raised = int.from_bytes(scores.tobytes(), 'little') + int.from_bytes(struct.pack('<H', (1 << 15) - cut) * n, 'little')
        return [m.start() for m in re.finditer(rb'[\x80-\xff]', raised.to_bytes(2 * n, 'little')[1::2])]

    @staticmethod
    def close(db, args, ranks, keep, visible=None):
        """The `keep` closest events over their floor, scored exactly."""
        most = FIRST
        while True:
            near = ranks.best(most)
            within = (*args, json.dumps(sorted({key >> SHIFT for keys in (*near, ranks.moved) for key in keys} - ranks.skip)))
            best = {}
            for event_id, *_, blob in itertools.chain(db.execute(_VECTOR_READ[True], within), db.execute(_PASSAGE_READ[True], within)):
                score = max((c - floor, c) for vector, floor in ranks.probes for c in (closeness(vector, blob),))
                best[event_id] = max(score, best.get(event_id, score))
            order = sorted((i for i in best if best[i][0] >= 0), key=lambda i: (*best[i], i), reverse=True)
            found = set(order[:keep] if visible is None else itertools.islice(iter_visible(db, order, visible), keep))
            # Too few, for they are hidden, of another kind or in another account? Further down there may be more, until
            # what is found there is no longer close to what was asked.
            if len(found) >= keep or most >= len(ranks.keys) or not any(
                    still_close(db, keys[-TAIL:], *probe) for keys, probe in zip(near, ranks.probes)):
                return found
            most *= 4


# Four bits a value: where one level ends and the next begins, in typical values (1 / square root of the size), and what each
# stands for: fitted to real vectors, in which a few places hold far larger values than the rest, one of them in every vector
FINE_ENDS = (-4.59, -3.5, -2.56, -1.82, -1.26, -.79, -.39, 0, .39, .79, 1.26, 1.82, 2.56, 3.5, 4.59)
FINE = (-5.17, -4.01, -2.99, -2.13, -1.5, -1.01, -.58, -.19, .19, .58, 1.01, 1.5, 2.13, 2.99, 4.01, 5.17)
REFINED, NEARLY, CHUNK = 2000, .04, 64  # vectors whose finer score is worked out at first; how far such a score can be off; events read at a time


@functools.lru_cache(None)
def fine_table(edge):
    return bytes(bisect.bisect_right(FINE_ENDS, (b - 256 if b > 127 else b) / edge) for b in range(256))


class FineIndex(SmallIndex):
    """The same with a second code of four bits a value beside it: 200 bytes per vector at 256 dims, 20 MB per 100k. All are
    scored by the first, the best REFINED by the second, in memory, and only the few that lead are read from the database
    (FineRanks.close): a busy disk takes as long for each of them as for all the rest together."""

    def __init__(self, ident, dims, gentle=False):
        super().__init__(ident, dims, gentle)
        self.width += (dims + 1) // 2
        self.columns = [bytearray() for _ in range(self.width)]

    def put(self, key, blob):
        if dims_of(blob) != self.dims:
            raise Unindexed('dims')
        if len(blob) % 4 != 1:
            blob = pack_small(unpack(blob))
        edge = max(1, self.dims ** -0.5 / (struct.unpack_from('<f', blob)[0] or 1))
        levels = blob[4:4 + self.dims].translate(fine_table(round(edge, 1))) + bytes(self.dims % 2)
        self.place(key, code(blob) + (int.from_bytes(levels[::2], 'little') | int.from_bytes(levels[1::2], 'little') << 4).to_bytes(len(levels) // 2, 'little'))

    def bounds(self, probes, skip, live=None):
        if ranks := super().bounds(probes, skip, live):
            ranks.__class__, ranks.index, slots = FineRanks, self, range(len(self.keys))
            ranks.at = slots if len(ranks.keys) == len(slots) else [*slots[:self.first], *slots[self.whole:]]  # as parts: the slot of each key
            ranks.first = ranks.rows(max(REFINED, len(ranks.keys) // 300))
        return ranks


class FineRanks(Ranks):
    def rows(self, most):
        """Per question vector [keys, their finer codes by column] of the `most` best by the first code (the index held). A
        slot that changed since the first scores is left out: what is there now is of a later moment than this search's."""
        index, out = self.index, []
        for slots in self.slots(most):
            at = [(self.at[i], self.keys[i]) for i in slots]
            at = [(slot, key) for slot, key in at if slot < len(index.keys) and index.keys[slot] == key]
            pick = operator.itemgetter(*(slot for slot, _ in at), 0, 0)  # two more, so it is always a tuple
            out.append(([key for _, key in at], [bytes(pick(c)[:-2]) for c in index.columns[index.rough:]]))
        return out

    def only(self, ids):
        """From here on ranks only these events."""
        some = [i for i, key in enumerate(self.keys) if key >> SHIFT in ids]
        self.keys, self.at = array.array('q', [self.keys[i] for i in some]), [self.at[i] for i in some]
        self.scores = [array.array('H', [scores[i] for i in some]) for scores in self.scores]

    def near(self, rows):
        """Per question vector [(its closeness by the finer code, key)] of these rows, best first."""
        out, unit = [], len(self.probes[0][0]) ** -0.5
        for (vector, _), (keys, columns) in zip(self.probes, rows):
            values = [*vector, *(0.0,) * (len(vector) % 2)]
            raw = [[a * v + b * w for w in FINE for v in FINE] for a, b in zip(values[::2], values[1::2])]
            lows, span = [min(r) for r in raw], max(max(r) - min(r) for r in raw) or 1.0
            tables = (bytes(int((v - low) * 255 / span + 0.5) for v in r) for r, low in zip(raw, lows))
            sums, base = added((c.translate(t) for c, t in zip(columns, tables)), len(keys), 1), sum(lows)
            out.append(sorted((((base + n * span / 255) * unit, key) for n, key in zip(sums, keys)), reverse=True))
        return out

    @staticmethod
    def close(db, args, ranks, keep, visible=None):
        """As Ranks.close, reading few: those that lead by their finer scores, until enough of them may be shown. When the
        filters let few of the best through, the best of the events they do are looked at, asked for once."""
        most, rows, exact, read, scoped = max(REFINED, len(ranks.keys) // 300), ranks.first, {}, set(ranks.skip), False

        def compare(ids):
            within, best = (*args, json.dumps(ids)), {}
            read.update(ids)
            for event_id, *_, blob in itertools.chain(db.execute(_VECTOR_READ[True], within), db.execute(_PASSAGE_READ[True], within)):
                score = max((c - floor, c) for vector, floor in ranks.probes for c in (closeness(vector, blob),))
                best[event_id] = max(score, best.get(event_id, score))
            shown = visible_ids(db, list(best), visible) if visible is not None and best else best
            exact.update((i, best[i]) for i in shown if best[i][0] >= 0)
            return len(best) * 4 >= len(ids)  # whether the search's filters let a fair part of them through
        if moved := {key >> SHIFT for key in ranks.moved} - read:
            compare(sorted(moved))
        while True:
            near, lead, size = ranks.near(rows), {}, CHUNK
            for found, (_, floor) in zip(near, ranks.probes):
                for c, key in found:
                    if c - floor < -NEARLY:
                        break
                    if key >> SHIFT not in read:
                        lead[key >> SHIFT] = max(c - floor, lead.get(key >> SHIFT, -4))
            order = sorted(lead, key=lambda i: -lead[i])
            fair = True
            while order and len(exact) < keep + CHUNK // 2 and (fair or scoped):
                fair = compare(sorted(order[:size]))
                order, size = order[size:], size * 2
            # the last ones by the first code say whether there may be close ones further down
            further = any(c >= floor for found, (keys, _), (_, floor) in zip(near, rows, ranks.probes)
                          for last in (set(keys[-TAIL:]),) for c, key in found if key in last)
            if len(exact) >= keep + CHUNK // 2 or (fair or scoped) and (most >= len(ranks.keys) or not further):
                return set(sorted(exact, key=lambda i: (*exact[i], i), reverse=True)[:keep])
            if fair or scoped:
                most *= 4
            else:
                ranks.only((set(json.loads(args[5])) if args[5] else {r[0] for r in db.execute(_IDS, args)}) - read)
                scoped = True
            with INDEX_LOCK:
                rows = ranks.rows(most)


def still_close(db, keys, vector, floor):
    """Whether any of these stored vectors is over the floor."""
    for key in keys:
        event_id, seq = key >> SHIFT, key & (1 << SHIFT) - 1
        row = db.execute('SELECT vector FROM event_passages WHERE event_id=? AND seq=?', (event_id, seq - 1)).fetchone() if seq else \
            db.execute('SELECT vector FROM event_vectors WHERE event_id=?', (event_id,)).fetchone()
        if row and closeness(vector, row[0]) >= floor:
            return True
    return False


def indexes_held():
    """Bytes of vectors kept in memory for search."""
    return sum(index.held() for index in list(INDEXES.values()))


def keep_index(key, index):
    """The index kept as the newest used (INDEX_LOCK held), the oldest let go past INDEXES_KEPT."""
    INDEXES.pop(key, None)
    INDEXES[key] = index
    while len(INDEXES) > INDEXES_KEPT:
        INDEXES.pop(next(iter(INDEXES)))


class Build:
    """An index being read by a thread (build_index): how far it is, and when it is over."""

    def __init__(self):
        self.index, self.over = None, threading.Event()


def build_index(connect, key, ident, model, dims, gentle=False, kind=Index):
    """A thread's: every vector into a new index, in a snapshot of its own; searches use it from then on."""
    index, build = kind(ident, dims, gentle), BUILDING.get(key) or Build()
    build.index = index
    try:
        with connect() as db:
            if not db.in_transaction:
                db.execute('BEGIN')
            index.refresh(db, model)
        index.gentle = False  # what comes later is little, and a search may be waiting for it
    except Exception:  # Unindexed, or the database busy or gone: searches go on reading every vector, and try later
        index = None
    with INDEX_LOCK:
        BUILDING.pop(key, None)
        if index is None:
            FAILED[key] = time.monotonic()
        else:
            keep_index(key, index)
    build.over.set()


def wait_for_index(connect, settings):
    """Before a search opens the database: an index that is being read, or has to be, gets up to WAIT seconds when it will be there by
    then at the pace it is read. Reading every vector beside it takes far longer, holds the database for as long and slows both. When it
    won't be, the search goes on at once and reads every vector, as it did. Nothing is held while this waits."""
    model, dims = settings.get('model', ''), int(settings.get('dims', 256))
    if WAIT <= 0 or not BUILDING and any(key[1:] == (model, dims) for key in list(INDEXES)):
        return
    with connect() as db:
        path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '')
        with held_index(db, connect, model, dims, False, bool(settings.get('program'))) as index:  # begins one, and hurries one read quietly
            if index is not None:
                return
    build, began, seen = BUILDING.get((path, model, dims)), time.monotonic(), None
    while build and not build.over.wait(min(LOOK, max(0, began + WAIT - time.monotonic()))):
        at, (read, total) = time.monotonic(), (build.index.read_so_far, build.index.total) if build.index else (0, None)
        if at - began >= WAIT:
            break
        if seen and (not total or read <= seen[1] or at - began + (total - read) * (at - seen[0]) / (read - seen[1]) > WAIT):
            break
        seen = seen or (at, read)


@contextlib.contextmanager
def held_index(db, connect, model, dims, gentle=False, small=False):
    """The in-memory index of this database file, model and size, up to date and held (one search at a time) in a read
    transaction begun under the hold, so the index, the vectors search reads and their signals are one snapshot. None
    (search reads every vector) while a big one is being read (build_index), for a database without a file or the change
    log, or on a big-endian machine. gentle: nobody waits (warm), so any size is read by the thread, with rests.
    small: a SmallIndex, else a FineIndex."""
    kind = SmallIndex if small else FineIndex
    path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '')
    if not path or sys.byteorder != 'little' or not db.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='event_vector_changes'").fetchone():
        yield None
        return
    try:
        stat = os.stat(path)
    except OSError:
        yield None
        return
    key, ident = (path, model, dims), (stat.st_dev, stat.st_ino)
    with INDEX_LOCK:
        began = not db.in_transaction
        if began:
            db.execute('BEGIN')
        try:
            index = INDEXES.get(key)  # it stays there when what follows is broken off: the same changes are read again
            try:
                later = index is not None and index.ident == ident and index.ahead(db, connect)
                if index is not None and (index.ident != ident or not later and index.seq > (db.execute(LAST_CHANGE).fetchone()[0])):
                    index = None  # of another database than what is here now
                old = index is not None and not later and not index.refresh(db, model, whole=False)  # it serves until the new one is there
                if key in BUILDING and not gentle:
                    HURRY.set()  # a search came while it was read quietly
                if (index is None or old) and key not in BUILDING and time.monotonic() - FAILED.get(key, -RETRY_S) >= RETRY_S:
                    # only whether there are more than INLINE: counting them all read the whole table, in this search's own time
                    size = db.execute('SELECT count(*) FROM (SELECT 1 FROM event_vectors WHERE model=?1 AND dims=?2 UNION ALL '
                                      'SELECT 1 FROM event_passages WHERE model=?1 AND dims=?2 LIMIT ?3)', (model, dims, INLINE + 1)).fetchone()[0]
                    if size > INLINE or (gentle and size):
                        BUILDING[key] = Build()
                        HURRY.clear()
                        threading.Thread(target=build_index, args=(connect, key, ident, model, dims, gentle, kind), name='meaning-index', daemon=True).start()
                    else:
                        index = kind(ident, dims)
                        index.refresh(db, model)
            except Unindexed:
                FAILED[key], index = time.monotonic(), None
            if index is not None:
                keep_index(key, index)
            else:
                INDEXES.pop(key, None)
            yield index
        finally:
            if began and db.in_transaction:
                db.commit()


def warm(connect, settings):
    """Read the vectors into memory before anyone searches, with rests so nothing else waits for it (GENTLE_REST)."""
    with connect() as db, held_index(db, connect, settings.get('model', ''), int(settings.get('dims', 256)), True, bool(settings.get('program'))):
        pass


def keep_up(connect, settings):
    """The vectors made since the last search, taken into the in-memory index a few at a time (KEEP_UP). While a long history gets its
    vectors, the first search after some quiet hours read them all itself, on a cold disk, and held the database for as long. Only an index
    that is there: whether to have one is warm's to say."""
    model, dims = settings.get('model', ''), int(settings.get('dims', 256))
    with connect() as db:
        path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '')
        index = INDEXES.get((path, model, dims))
        if index is None or (db.execute('SELECT max(seq) FROM event_vector_changes').fetchone()[0] or 0) - index.seq < KEEP_UP:
            return
        with held_index(db, connect, model, dims, True, bool(settings.get('program'))):
            pass


# Words that only shape a question ("what's the", "wat is de", "c'est quoi le"), in the dashboard's languages: the word
# match leaves them out while other words remain, so a question matches on what it asks about, not on every message
# with "what" and "the" in it.
QUESTION_WORDS = frozenset((
    'a an the is are was were be do does did can could will would should of for to in on at by with from about and or '
    'what whats which who whom whose where when why how it its this that these those my our your me we you there any some '
    'de het een is zijn was waren wat wie welk welke waar wanneer waarom hoe van voor op aan met bij in en of om dat die '
    'dit deze mijn ons onze je jouw we er ook nog nu '
    'der die das ein eine ist sind war was wer wo wann warum wie welche mein unser und oder für mit von zu im '
    'le la les un une des du est sont quel quelle quels quelles qui où quand pourquoi comment mon ma mes notre et ou pour '
    'el los las una es son qué que cuál cuáles quién dónde cuándo por cómo mi nuestro para con del '
    'il lo gli le uno di che chi dove quando perché come qual quale è sono mio nostro per '
    'o os as um uma é são quem onde porque como meu nosso com da do'
).split())
RELATED_WORDS = 16  # words of a to-do's own title and its evidence's titles a words-based "Possibly related" asks for
RELATED_ASKED = 40  # the same with the words of the newest message itself (related_area)
RELATED_SKIP_WORDS = frozenset({'re', 'fw', 'fwd', 'aw', 'wg', 'tr', 'antw'})  # reply and forward prefixes


def related_query(title, titles=(), most=RELATED_WORDS):
    """The words a words-based "Possibly related" searches for: the to-do's title first, then its evidence's titles,
    each word once, without a question's filler words (QUESTION_WORDS) and reply or forward prefixes."""
    words, seen = [], set()
    for word in re.findall(r'\w+', ' '.join([title or '', *titles])):
        key = word.casefold()
        if len(key) > 2 and not key.isdigit() and key not in seen and key not in QUESTION_WORDS and key not in RELATED_SKIP_WORDS:
            seen.add(key)
            words.append(word)
    return ' '.join(words[:most])


def search_words(query):
    """The words a keyword search matches on: without the question's own words while any other word is left."""
    words = [w for w in re.findall(r'\w+', query) if len(w) > 1]
    asked = [w for w in words if w.casefold() not in QUESTION_WORDS]
    return asked or words


TITLES = 5000  # of a common word ("the") the newest so many titles
TITLED = ('SELECT e.id FROM (SELECT rowid AS id FROM event_search WHERE event_search MATCH :words AND rowid>='
          '(SELECT min(rowid) FROM (SELECT rowid FROM event_search WHERE event_search MATCH :words ORDER BY rowid DESC LIMIT :most)) ORDER BY rank LIMIT -1) AS hits '
          'CROSS JOIN events e ON e.id=hits.id WHERE e.account_id IN (SELECT value FROM json_each(:accounts)) AND e.deleted=0 LIMIT :limit')


def title_ids(db, accounts, query, limit):
    """Keyword matches with every word asked in their title (bm25 first): a meeting, an email or a note searched by its
    own title. Read in the search index, so it works sealed too."""
    words = search_words(query)
    if not words:
        return []
    with word_ranking.stoppable(db):
        return seen_first(db, lambda most: [r[0] for r in db.execute(TITLED, {
            'words': 'title : (' + message_seal.match(db, words, ' AND ') + ')', 'accounts': json.dumps(list(accounts)), 'most': TITLES, 'limit': most})], limit)


def best_word_hits(db, accounts, query, n, pool=30):
    """The n keyword matches with every word asked in their title first (title_ids), then those with the most of the
    words asked, then by bm25: a long mail with the place and the code asked comes before a short line that only names
    the place."""
    titled = title_ids(db, accounts, query, n)
    words, ids = {w.casefold() for w in search_words(query)}, fts_ids(db, accounts, query, pool)
    if len(words) >= 2 and len(ids) > 1:
        has = {r[0]: words & set(re.findall(r'\w+', f'{r[1]} {r[2]}'.casefold()))
               for r in db.execute('SELECT id,title,body FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
        ids = sorted(ids, key=lambda i: -len(has.get(i, ())))
    return (titled + [i for i in ids if i not in titled])[:n]


def word_passages(rows, query, width=1200):
    """[(event_id, offset)] of these signals, best first, each with the part of its body that answers the query best by its
    words. A word counts for as much as it is rare in all of these texts, and a sentence that returns in them (quoted
    history, a signature, a fixed line) as said once in all. offset is 0 at a body's start; offsets as review_view reads
    a body (`starts`)."""
    asked = {w.casefold() for w in search_words(query)}
    places, returns = {}, collections.Counter()
    for r in rows:
        text, found = re.sub(r'\s+', ' ', r['body'] or '').strip(), []
        for sentence in re.finditer(r'.+?(?:[.!?](?= )|$)', text):
            shape = re.sub(r'\d+', '#', sentence.group().strip().casefold())
            returns[shape] += 1
            found += [(sentence.start() + m.start(), m.group().casefold(), shape) for m in re.finditer(r'\w+', sentence.group()) if m.group().casefold() in asked]
        places[r['id']] = found
    often = collections.Counter()
    for found in places.values():
        for _, word, shape in found:
            often[word] += 1 / returns[shape]
    ranked = []
    for n, r in enumerate(rows):
        found, titled = places[r['id']], sum(1 / (1 + often[w]) for w in asked & {w.casefold() for w in re.findall(r'\w+', r['title'] or '')})
        worth = []
        for i, (at, _, _) in enumerate(found):
            words = {}
            for _, word, shape in itertools.takewhile(lambda x: x[0] < at + width, itertools.islice(found, i, None)):
                words[word] = max(words.get(word, 0), 1 / returns[shape])
            worth.append(sum(share / often[w] for w, share in words.items()))
        best, start = max(worth, default=0), 0
        if worth:  # from as late as keeps nearly all of it: the answer stands near its start, not past its end
            first = worth.index(best)
            at = max(at for (at, _, _), much in zip(found[first:], worth[first:]) if at < found[first][0] + width and much >= 0.9 * best)
            start = at - 300 if at > 600 else 0
        best += titled
        ranked.append((-best, n, r['id'], start))
    return [(event_id, start) for _, _, event_id, start in sorted(ranked)]


def words_lead(order, word_hits, room):
    """order (best first) with each of word_hits (the best keyword matches, best first) in its first `room` places: a
    message with the rare words asked (a name, a place) is never buried under ones that only mean something alike."""
    lead = [i for i in word_hits if i not in order[:room]][:room]
    if not lead:
        return list(order)
    cut = room - len(lead)
    return order[:cut] + lead + [i for i in order[cut:] if i not in lead]


# Which stored vectors a search ranks, of signals and of their passages: ?1 the accounts, ?2 and ?3 the model, ?4 history too,
# ?5 the kinds, ?6 the events, ?7 to ?8 the days; one not asked for is NULL (_candidates), as none of them picks an index:
# CROSS JOIN reads each vector, then its event by id. A plain join walked every event of the accounts (most have no
# vector) by events_account_time and looked each vector up: a search took twice as long. _AMONG: only some events', by the
# vector's key.
_SCOPE = ('AND (?4 OR e.history=0) AND (?5 IS NULL OR e.kind IN (SELECT value FROM json_each(?5))) AND (?6 IS NULL OR e.id IN (SELECT value FROM json_each(?6))) '
          'AND (?7 IS NULL OR (e.occurred_at>=?7 AND e.occurred_at<?8))')
_VECTORS = ('FROM event_vectors v CROSS JOIN events e ON e.id=v.event_id WHERE e.account_id IN (SELECT value FROM json_each(?1)) '
            f'AND e.deleted=0 AND v.version=e.version AND v.model=?2 AND v.dims=?3 {_SCOPE}')
_PASSAGES = ('FROM event_passages p CROSS JOIN events e ON e.id=p.event_id WHERE e.account_id IN (SELECT value FROM json_each(?1)) '
             f'AND e.deleted=0 AND p.version=e.version AND p.model=?2 AND p.dims=?3 {_SCOPE}')
_AMONG_VECTORS = f'{_VECTORS} AND v.event_id IN (SELECT value FROM json_each(?9))'
_AMONG_PASSAGES = f'{_PASSAGES} AND p.event_id IN (SELECT value FROM json_each(?9))'
# By events_account_time: each account, and the days as a range of it (or it read every event)
_IDS = ("SELECT e.id FROM json_each(?1) a CROSS JOIN events e WHERE e.account_id=a.value AND e.occurred_at>=coalesce(?7,'') "
        f"AND e.occurred_at<coalesce(?8,'~') AND e.deleted=0 {_SCOPE}")
_VECTOR_READ = {True: f'SELECT v.event_id,v.vector {_AMONG_VECTORS}', False: f'SELECT v.event_id,v.vector {_VECTORS}'}
# In stored order either way: of a signal's equally close passages (the same words twice) the first stays.
_PASSAGE_READ = {True: f'SELECT p.event_id,p.start,p.chars,p.vector {_AMONG_PASSAGES} ORDER BY p.rowid',
                 False: f'SELECT p.event_id,p.start,p.chars,p.vector {_PASSAGES} ORDER BY p.rowid'}


def _candidates(accounts, model, dims, signals_only, kinds, only_ids, days=None):
    """The values (?1 to ?8) of the events a search may rank."""
    listed = lambda values: None if values is None else json.dumps(list(values))
    return (json.dumps(list(accounts)), model, dims, not signals_only, listed(kinds), listed(only_ids), *(days or (None, None)))


def visible_ids(db, ids, visible):
    """Check only the events the ranker found, using the store's normal reads (also for sealed text)."""
    return {r['id'] for r in db.execute('SELECT * FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                       (json.dumps(ids),)) if visible(r)} if ids else set()


def seen_first(db, read, limit, event=lambda i: i):
    """The first `limit` of what read(most) gives, best first. On a connected AI's own connection to the store
    (machine/app/ask_seen.py: db.seen, whether it may see a message) only of what it may see: read further until there are enough, so
    what it may not see never takes a place. event(item): its message's id."""
    seen, most = getattr(db, 'seen', None), limit
    if seen is None:
        return read(limit)
    while True:
        found = read(most)
        may = visible_ids(db, [event(i) for i in found], seen)
        shown = [i for i in found if event(i) in may]
        if len(shown) >= limit or len(found) < most:
            return shown[:limit]
        most *= 4


# What a keyword search may find (events e). A condition that is not asked is NULL. None of them picks an index: the words
# do, so each only looks at a row already read
FITS = ('e.account_id IN (SELECT value FROM json_each(:accounts)) AND e.deleted=0 AND (:signals=0 OR e.history=0) '
        'AND (:kinds IS NULL OR e.kind IN (SELECT value FROM json_each(:kinds))) '
        'AND (:ids IS NULL OR e.id IN (SELECT value FROM json_each(:ids))) '
        'AND (:since IS NULL OR e.occurred_at>=:since AND e.occurred_at<:until) '
        f"AND (:browsed_since IS NULL OR {browser_history.SHOWN.format(e='e')} AND e.occurred_at>=:browsed_since AND e.occurred_at<:browsed_until) "
        'AND (:skip IS NULL OR e.id NOT IN (SELECT value FROM json_each(:skip)))')
# Ranked in the word index first, then each message read in that order until there are enough: reading every match was most of a cold search
FOUND_RANKED = ('SELECT e.id FROM (SELECT rowid AS id FROM event_search WHERE event_search MATCH :words ORDER BY rank LIMIT -1) AS hits '
                f'CROSS JOIN events e ON e.id=hits.id WHERE {FITS} LIMIT :limit')
FOUND_NEWEST = f'SELECT e.id FROM event_search JOIN events e ON e.id=event_search.rowid WHERE event_search MATCH :words AND {FITS} ORDER BY e.occurred_at DESC,e.id DESC LIMIT :limit'


WORD_SEEN = 'SELECT count(*) FROM event_search WHERE event_search MATCH ?'
WORD_SCORES = 'SELECT rowid,rank FROM event_search WHERE event_search MATCH ? AND rowid>=?'
WORD_NEWEST = 'SELECT min(rowid) FROM (SELECT rowid FROM event_search WHERE event_search MATCH ? ORDER BY rowid DESC LIMIT ?)'
FITTING = f'SELECT e.id FROM events e WHERE e.id IN (SELECT value FROM json_each(:found)) AND {FITS}'
MANY_MATCHES, PROBE = 5000, 2000  # below so many matches all are ranked; so many are scored first
COMMON_SHARE, WORTH, MOST_SETS, BEST_MOST, BEST_WORDS = .1, .3, 24, 200, 16  # best_by_words says None past these


def heavy_sets(weights, need):
    """The smallest sets (places in `weights`, heaviest first) that weigh more than `need` together, or None past MOST_SETS."""
    out, rest = [], [sum(weights[i:]) for i in range(len(weights) + 1)]

    def go(i, have, left):
        if left < 0:
            out.append(have)
            return len(out) <= MOST_SETS
        if i == len(weights) or rest[i] <= left:
            return True
        return go(i + 1, [*have, i], left - weights[i]) and go(i + 1, have, left)
    return out if go(0, [], need) else None


def in_order(db, asked, order, visible=None):
    """The ids of `order` that fit what is asked (FITS), in that order: a few are read first, then more at a time."""
    order, step = iter(order), 64
    while part := list(itertools.islice(order, step)):
        fits = {r[0] for r in db.execute(FITTING, {**asked, 'found': json.dumps(part)})}
        yield from (i for i in part if i in fits) if visible is None else iter_visible(db, (i for i in part if i in fits), visible)
        step = min(step * 2, 1000)


def best_by_words(db, words, asked, limit, visible=None):
    """What ranking every match gives (FOUND_RANKED), without scoring every match, or None when that is the quicker way.

    bm25 gives a word at most 2.2 times its weight, and a common word weighs little. So the scores of a few messages (with the
    rarest words, or the newest) set a bar, and only messages whose words together can still reach it are scored: nothing the
    full ranking has in its first `limit` is missed. A list of a word's messages is read twice for each time the word is in a
    question to the index (its weight, then the matches): that is what `read` adds up."""
    match, seen, weight = functools.partial(message_seal.match, db), {}, {}
    full, times = asked['words'], collections.Counter(words)  # a word asked twice counts twice
    if limit > BEST_MOST or len(times) > BEST_WORDS:
        return None
    total = db.execute('SELECT max(id) FROM events').fetchone()[0] or 0
    for word in times:
        if (one := match([word], '')) and (n := db.execute(WORD_SEEN, (one,)).fetchone()[0]):
            seen[word], weight[word] = n, times[word] * (max(1e-6, math.log((total - n + .5) / (n + .5))) if n < total else 1e-6)
    words, every = sorted(weight, key=weight.get, reverse=True), sum(n * times[w] for w, n in seen.items())
    if every <= MANY_MATCHES or seen[words[0]] > COMMON_SHARE * every:
        return None

    def scores(few):
        """{id: score} of the messages this finds, by all the words: its own part, which counts twice, taken off again."""
        once = dict(db.execute(WORD_SCORES, (few, 0)).fetchall())
        return {i: score - once[i] for i, score in db.execute(WORD_SCORES, (f'({few}) AND ({full})', 0))} if once else {}

    def fitting(found, most):
        order = sorted(found, key=lambda i: (round(found[i], 9), i))
        fits = set()
        for start in range(0, len(order), 1000):
            fits.update(r[0] for r in db.execute(FITTING, {**asked, 'found': json.dumps(order[start:start + 1000])}))
            if visible is None and len(fits) >= most:
                break
        order = [i for i in order if i in fits]
        return order[:most] if visible is None else list(itertools.islice(iter_visible(db, order, visible), most))
    rare = [w for w, n in zip(words, itertools.accumulate(seen[w] for w in words)) if n <= PROBE]
    probe = scores(match(rare, ' OR ')) if sum(seen[w] for w in rare) >= limit else \
        dict(db.execute(WORD_SCORES, (full, db.execute(WORD_NEWEST, (full, PROBE)).fetchone()[0])).fetchall())
    first = fitting(probe, limit)
    if len(first) < limit:
        return None  # a narrow search
    bar = -probe[first[-1]] - 1e-9
    need, weights = bar / 2.2 * (1 - 1e-9), [weight[w] for w in words]
    # Either all with one of the words that the others can't do without, or with one of the smallest sets that can
    keep, light = len(words), 0.0
    while keep > 1 and light + weights[keep - 1] <= need:
        keep -= 1
        light += weights[keep]
    ways = [(6 * sum(seen[w] for w in words[:keep]), match(words[:keep], ' OR '))]
    keep, light = len(words), 0.0
    while (sets := heavy_sets(weights[:keep], need - light)) is None:  # too many: the lightest count as there
        keep -= 1
        light += weights[keep]
    if sets and [] not in sets:
        ways.append((4 * sum(seen[words[i]] for s in sets for i in s), ' OR '.join(f"({match([words[i] for i in s], ' AND ')})" for s in sets)))
    read, few = min(ways)
    if read > WORTH * 3 * every:
        return None
    return fitting({i: score for i, score in scores(few).items() if -score >= bar}, limit)


def fts_ids(db, accounts, query, limit, signals_only=False, *, kinds=None, only_ids=None, visible=None, browsing_days=None,
            days=None, match=None, newest=False, skip=(), few=False):
    """Keyword ranking (bm25) within the accounts; any word may match, rarer words weigh more. A question's own words
    (search_words) are left out. Over a large history the rarest words choose what is ranked (word_ranking). When that holds too few
    for a narrow search (one area, one kind) every match in its accounts is ranked after all. Given ids, some days or small accounts: only theirs are ranked (word_ranking.among). few: these accounts hold few of all messages, so only theirs
    are ranked (word_ranking.within)."""
    visible = visible or getattr(db, 'seen', None)
    words = search_words(unspaced.spread(query) if getattr(db, 'protected', False) else query)
    if not words and not match:
        return []
    asked = {'accounts': json.dumps(list(accounts)), 'signals': int(bool(signals_only)),
             'kinds': None if kinds is None else json.dumps(list(kinds)), 'ids': None if only_ids is None else json.dumps(list(only_ids)),
             'since': days[0] if days else None, 'until': days[1] if days else None,
             'browsed_since': browsing_days[0] if browsing_days else None, 'browsed_until': browsing_days[1] if browsing_days else None,
             'skip': json.dumps(list(skip)) if skip else None}
    asked |= {'words': match or message_seal.match(db, words, ' OR '), 'limit': limit if visible is None else -1}
    if few and not match and not newest:
        return list(itertools.islice(in_order(db, asked, word_ranking.within(db, words, functools.partial(message_seal.match, db), accounts), visible), limit))
    if not newest and (theirs := word_ranking.among(db, asked)) is not None:
        return list(itertools.islice(in_order(db, asked, theirs, visible), limit))
    made = None
    if not (newest or match or browsing_days) and (made := word_ranking.ranking(db, words, functools.partial(message_seal.match, db))):
        found = list(itertools.islice(in_order(db, asked, made.ids, visible), limit))
        if len(found) == limit or made.whole:
            return found
    if not (newest or match) and (best := best_by_words(db, words, asked, limit, visible)) is not None:
        return best
    if made and (theirs := word_ranking.among(db, asked, word_ranking.LISTED)) is not None:  # many matches, and few that fit
        return list(itertools.islice(in_order(db, asked, theirs, visible), limit))
    rows = (r[0] for r in db.execute(FOUND_NEWEST if newest else FOUND_RANKED, asked))
    return list(rows if visible is None else itertools.islice(iter_visible(db, rows, visible), limit))


RARE = (600, 100, 5000)  # rare_first ranks at least this many messages, or one in this many, and never more than this (a cold disk)
FEW_LISTED = 24          # fewer than this many it may list: what it may not list (another area, history) took the places
# Those it may list, by their index alone. The + keeps the word index in the lead: these are looked up in, once made
LISTED = 'WITH listed AS MATERIALIZED (SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(:accounts)) AND history=0) '


def rare_first(db, accounts, query, limit, now, age=30, older=2, most=None, fits=None):
    """Keyword matches for a list nobody typed the words of (a to-do and its newest message, so dozens): only the rarest
    words choose and rank, as many as have `most` messages together (RARE). The others say little and push the right one
    down, and scoring what has one is most of a large history. One pass gives both orders: newer first (`age` days old
    counts for half), and `older` places at the end for the best whatever their age. fits(id): whether it may be listed.
    How rare a word is comes from the whole index, which is quick; when that leaves too few to list (a large import of the
    other area has the same words), from the messages of these accounts alone, which is slower."""
    asked = {'accounts': json.dumps(list(accounts)), 'now': now, 'since': 0}
    asked['words'] = json.dumps(list(dict.fromkeys(m for w in search_words(query) if (m := message_seal.match(db, [w.casefold()], ' OR ')))))
    rows = []
    for head, among in (('', ''), (LISTED, ' AND +event_search.rowid IN listed')):
        total = db.execute(head + ('SELECT count(*) FROM listed' if head else 'SELECT max(id) FROM events'), asked if head else ()).fetchone()[0] or 0
        room = asked['most'] = most or min(max(RARE[0], total // RARE[1]), RARE[2])
        seen = {word: n for word, n in db.execute(head + 'SELECT w.value,(SELECT count(*) FROM (SELECT 1 FROM event_search WHERE event_search MATCH w.value' + among + ' LIMIT :most+1)) '
                                                         'FROM json_each(:words) w', asked) if n}
        rarest, words = sorted(seen, key=seen.get), []
        for word in rarest:
            room -= seen[word]
            if room < 0:
                break
            words.append(word)
        if not rarest:
            break
        match = {**asked, 'words': ' OR '.join(words or rarest[:5])}
        if not words:  # only common ones: the newest messages with one of the five rarest
            match['since'] = db.execute(head + 'SELECT min(id) FROM (SELECT event_search.rowid AS id FROM event_search WHERE event_search MATCH :words' + among
                                        + ' ORDER BY event_search.rowid DESC LIMIT :most)', match).fetchone()[0]
        rows = db.execute(head + 'SELECT e.id,event_search.rank AS score,max(0,julianday(:now)-julianday(e.occurred_at)) AS days FROM event_search CROSS JOIN events e ON e.id=event_search.rowid '
                          'WHERE event_search MATCH :words' + among + ' AND event_search.rowid>=:since AND e.account_id IN (SELECT value FROM json_each(:accounts)) AND e.deleted=0 AND e.history=0', match).fetchall()
        if len(rows) >= FEW_LISTED:
            break
    found = []
    for order, places in ((lambda r: r['score'] / (1 + r['days'] / age), limit - older), (lambda r: r['score'], limit)):
        ids = (r['id'] for r in sorted(rows, key=order) if r['id'] not in found)
        found += itertools.islice(ids if fits is None else (i for i in ids if fits(i)), places - len(found))
    return found


def iter_visible(db, ids, visible):
    """Read ranked rows in order. Callers may stop as soon as their page fills."""
    ids = iter(ids)
    while batch := list(itertools.islice(ids, 32)):
        allowed = visible_ids(db, batch, visible)
        yield from (i for i in batch if i in allowed)


def fuse(rankings, similarity):
    """Reciprocal rank fusion: combine lists whose scores are on different scales. Closeness breaks ties."""
    fused = {}
    for ranking in rankings:
        for rank, item in enumerate(ranking, 1):
            fused[item] = fused.get(item, 0) + 1 / (RRF_K + rank)
    return sorted(fused, key=lambda i: (-fused[i], -similarity.get(i, 0)))


WORDS_NEWEST = 300  # messages counted per word where a page waits for it (words_weigh)
WORDS_WEIGH = 0.3  # what having all the words asked adds to a closeness: chosen on the dev part of evals/meaning-search
WORDS_ASKED, WORDS_SEEN, WORDS_READ = 16, 20000, 20000  # words of a question that count; messages counted per word; characters read of each
UNSPACED = re.compile('[\u3040-\u30ff\u3400-\u9fff]+')


def plain_words(text):
    """The words of a text as the keyword index matches them (no case, no accents); of a run of Japanese or Chinese,
    written without spaces, its pairs of neighboring signs."""
    text = text.casefold()
    if not text.isascii():
        text = unicodedata.normalize('NFC', ''.join(c for c in unicodedata.normalize('NFKD', text) if not unicodedata.combining(c)))
    out = set()
    for word in re.findall(r'\w+', text):
        for run in UNSPACED.findall(word):
            out.update(run[i:i + 2] for i in range(max(1, len(run) - 1)))
        out.update(w for w in UNSPACED.sub(' ', word).split() if len(w) > 1)
    return out


def words_weigh(db, query, newest=None):
    """{word asked: its weight}, by how rare it is among the messages: a name or a code counts and "meeting" hardly does. A word in
    WORDS_SEEN messages or more is common; they aren't counted on. newest: count only so many, the newest ones, and take from how far
    back they go how many there are in all, so the work stays the same however many messages are stored."""
    asked = list(dict.fromkeys(w for word in search_words(query) for w in sorted(plain_words(word))))[:WORDS_ASKED]
    total, weigh = db.execute('SELECT max(id) FROM events').fetchone()[0] or 1, {}
    for w in asked:
        match = message_seal.match(db, [w], ' OR ')
        if newest:
            last = db.execute('SELECT rowid FROM event_search WHERE event_search MATCH ? ORDER BY rowid DESC LIMIT 1 OFFSET ?', (match, newest - 1)).fetchone()
            if last:  # so many, from here to the newest message
                seen = max(newest, round(newest * total / max(1, total - last[0] + 1)))
            else:  # fewer than that
                seen = db.execute('SELECT count(*) FROM event_search WHERE event_search MATCH ?', (match,)).fetchone()[0]
        else:
            seen = db.execute('SELECT count(*) FROM (SELECT 1 FROM event_search WHERE event_search MATCH ? LIMIT ?)', (match, WORDS_SEEN)).fetchone()[0]
        weigh[w] = math.log(1 + (max(total - seen, 0) + .5) / (seen + .5))
    return weigh


ABOUT_SHARE, ABOUT_CLOSE = 0.5, 0.55  # a listed message has this much of what was asked, or is this close in meaning: evals/meaning-search/first5.py
FEW_WORDS = 3  # up to this many words are keywords to look up; more is a sentence, as the palette tells them apart (PAL_SENTENCE)


def few_words(query):
    """Whether a search is a few keywords, not a sentence or a question: by its length alone. Of Japanese or Chinese,
    written without spaces, three signs count as a word."""
    text = str(query or '')
    count = sum(-(-len(run) // 3) for run in UNSPACED.findall(text)) + len(re.findall(r'\w+', UNSPACED.sub(' ', text)))
    return count <= FEW_WORDS and not re.search(r'[?？¿؟]', text)


def weak(db, query, rows, close=None):
    """The ids among rows (id, title, body, metadata) that hardly have to do with what was searched: less than ABOUT_SHARE of
    the words asked, each weighing by how rare it is, and not ABOUT_CLOSE in meaning (close: {id: closeness}). The search itself
    takes a message with any one of the words. Who sent it counts as its words; so does another ending ("invoice",
    "invoices"), and the last word counts from its first two letters, as it may still be typed."""
    weigh = words_weigh(db, query, WORDS_NEWEST)
    whole, typed = sum(weigh.values()), plain_words((search_words(query) or [''])[-1])
    if not whole:
        return set()

    def has(w, words):
        return w in words or len(w) >= 4 and any(len(v) >= 4 and abs(len(v) - len(w)) <= 3 and (v.startswith(w) or w.startswith(v)) for v in words) \
            or w in typed and any(v.startswith(w) for v in words)
    out = set()
    for r in rows:
        if (close or {}).get(r['id']) is not None and close[r['id']] >= ABOUT_CLOSE:
            continue
        meta = r.get('metadata') if isinstance(r.get('metadata'), dict) else {}
        words = plain_words(' '.join([r['title'] or '', (r['body'] or '')[:WORDS_READ], *(str(meta.get(k) or '') for k in ('from', 'sender_display', 'chat_name', 'host', 'url'))]))
        if sum(v for w, v in weigh.items() if has(w, words)) < ABOUT_SHARE * whole:
            out.add(r['id'])
    return out


def words_share(db, query, ids):
    """{event_id: how much of what was asked it has, 0 to 1}: each word weighs by how rare it is among the messages
    (words_weigh)."""
    weigh = words_weigh(db, query)
    whole = sum(weigh.values())
    if not whole:
        return {}
    return {r['id']: sum(weigh[w] for w in weigh.keys() & plain_words(f"{r['title'] or ''} {(r['body'] or '')[:WORDS_READ]}")) / whole for r in db.execute(
        'SELECT id,title,body FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(ids)),))}


def joined(rankings, margins, share):
    """What either search found, by closeness (over its floor) plus WORDS_WEIGH times the share of the words asked. Their
    places in the two lists (fuse) say too little: a question in another language matches many messages on one common word."""
    found = dict.fromkeys(i for ranking in rankings for i in ranking)
    return sorted(found, key=lambda i: -(margins.get(i, 0) + WORDS_WEIGH * share.get(i, 0)))


def related(connect, settings, accounts, event_ids=(), query='', limit=8, floor=None, exclude=(), timeout=30, query_floor=None,
            signals_only=False, *, kinds=None, only_ids=None, query_vector=None, visible=None, days=None, search_db=None, keyword_visible=None, indexed=False, page=False):
    """[Hit: (event_id, similarity or None)] best first, only from `accounts`, never the given/excluded ids. A long
    signal scores by its best part (its start or a later passage, Hit.start) and shows once. signals_only:
    never history (what a preparation reads: no model reads history). `kinds` and `only_ids` narrow candidates in both rankings.
    Probes are the given events' own vectors (each candidate scores its best match, against `floor`)
    and the query (against the lower `query_floor`). With a query the meaning and keyword rankings
    are fused (reciprocal rank), or joined by closeness and words with `closeness_ranking`. `query_vector` lets a caller do the embedding before checking access.
    indexed: while there is no in-memory index (it is being read), only the keyword matches are scored by meaning: reading every vector
    takes a minute on a long history.
    page: a person looks at the page for it: the same, but only while the index is being read and won't be there in a moment (wait_for_index).
    `visible(db)` supplies a row predicate for both rankings, before any rank cutoff."""
    if not accounts:
        raise ValueError('Explicit account_ids are required')
    limit = min(max(int(limit), 1), 40)
    floor = float(settings.get('floor', FLOOR) if floor is None else floor)
    query_floor = float(settings.get('query_floor', QUERY_FLOOR) if query_floor is None else query_floor)
    model, dims = settings.get('model', ''), int(settings.get('dims', 256))
    seeds = [int(i) for i in event_ids or ()]
    skip = set(seeds) | {int(i) for i in exclude or ()}
    with connect() as db:
        rows = [dict(r) for r in db.execute(
            'SELECT e.id,e.version,e.title,e.body,v.version vector_version,v.vector,v.model,v.dims FROM events e LEFT JOIN event_vectors v ON v.event_id=e.id '
            f'WHERE e.deleted=0 AND {NEVER_EMBEDDED} AND e.account_id IN (SELECT value FROM json_each(?)) AND e.id IN (SELECT value FROM json_each(?))',
            (json.dumps(list(accounts)), json.dumps(seeds)))] if seeds else []
    current = lambda r: r['vector'] and r['vector_version'] == r['version'] and r['model'] == model and r['dims'] == dims
    probes = [(r['id'], r['version'], unpack(r['vector'])) for r in rows if current(r)]
    missing = [r for r in rows if not current(r)]
    vector_needed = query.strip() and query_vector is None
    texts = [document(r['title'], r['body']) for r in missing] + ([query_text(query)] if vector_needed else [])
    if texts:
        vectors = embed(settings, texts, timeout)
        if missing:  # just arrived: embed now, and keep the vector
            with connect() as db:
                save(db, settings, missing, vectors[:len(missing)])
        probes += [(r['id'], r['version'], v) for r, v in zip(missing, vectors)]
    asked = vectors[len(missing)] if vector_needed else query_vector
    if asked and not getattr(LANE, 'background', False) and getattr(LANE, 'preparation', None) is None:
        SEARCHED[0] = time.time()
    scored, part = [], {}  # (margin over its floor, similarity, event_id); event_id -> (margin, similarity, start, chars) of its best later passage
    margins = {}  # event_id -> how far over its floor (or below it) its best comparison is
    keep = max(limit * 3, 30)
    if (probes or asked) and search_db is None and not indexed:
        entered = time.monotonic()
        wait_for_index(connect, settings)
        timing.spent('index_wait', time.monotonic() - entered)

    with (contextlib.nullcontext(search_db) if search_db is not None else connect()) as db:
        if not db.in_transaction:
            db.execute('BEGIN')  # words, bounds, exact scores and privacy use the same SQLite snapshot
        shown = visible(db) if visible else None
        if shown is not None:
            checked = {}
            check = shown

            def shown(row):
                i = row['id']
                if i not in checked:
                    checked[i] = check(row)
                return checked[i]
        with timing.phase('words'):
            keyword = fts_ids(db, accounts, query, keep, signals_only, kinds=kinds, only_ids=only_ids,
                              visible=keyword_visible or shown, days=days, skip=skip) if query.strip() else []
        if probes or asked:
            # A seed may have changed/deleted while its embedding request was running.
            versions = {r[0]: r[1] for r in db.execute('SELECT id,version FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(seeds),))} if seeds else {}
            live_probes = [vector for event_id, version, vector in probes if versions.get(event_id) == version]
            alone, size = bool(asked) and not live_probes, len(asked) if asked else 0
            args = _candidates(accounts, model, dims, signals_only, kinds, only_ids, days)
            # The in-memory index's estimates leave out what can't rank; those that can (and the keyword matches, whose
            # similarity is shown) are read and scored exactly below. Without an index every vector is.
            small = bool(settings.get('program'))
            entered = time.monotonic()
            with held_index(db, connect, model, dims, False, small) as index:
                words_only = index is None and (indexed or page and any(key[1:] == (model, dims) for key in list(BUILDING)))
                timing.spent('meaning_index', time.monotonic() - entered)
                # among a few named signals the rough scores of all say little: those are all read
                # none at all (an empty answer, not None): nothing is close enough, so only the keyword matches are read
                bounds = index.bounds([(vector, floor) for vector in live_probes] + ([(asked, query_floor)] if asked else []), skip,
                                      signals(db) if signals_only else None) if index is not None and (not small or only_ids is None) else None
            within = bounds.close(db, args, bounds, keep, shown) if bounds is not None else None
            among = only_ids if within is None else sorted(within | set(keyword or ()))  # None: every vector is read
            if among is None and words_only:
                among = sorted(keyword)
            if among is not None:
                args = (*args, json.dumps(list(among)))

            def compare(blob):
                """(margin over its floor, similarity) of the vector's best comparison, None without any. A search by its
                query alone (Messages, the palette) compares each vector once: read as an array (floats), one sumprod, no
                lists."""
                if alone:
                    vector = floats(blob)
                    c = math.sumprod(asked, vector) if len(vector) == size else cosine(asked, vector)
                    return c - query_floor, c
                vector = unpack(blob)
                return max([(c - floor, c) for c in (cosine(p, vector) for p in live_probes)] + [(c - query_floor, c) for c in ([cosine(asked, vector)] if asked else [])], default=None)
            entered = time.monotonic()
            for event_id, blob in db.execute(_VECTOR_READ[among is not None], args):
                if event_id in skip:
                    continue
                best = compare(blob)
                if best:
                    margins[event_id] = best[0]
                if best and best[0] >= 0:
                    scored.append((*best, event_id))
            for event_id, start, chars, blob in db.execute(_PASSAGE_READ[among is not None], args):
                if event_id in skip:
                    continue
                best = compare(blob)
                if best:
                    margins[event_id] = max(best[0], margins.get(event_id, best[0]))
                if best and best[0] >= 0 and best > part.get(event_id, (-1, 0))[:2]:
                    part[event_id] = (*best, start, chars)
            timing.spent('vectors', time.monotonic() - entered)
            if shown is not None and within is None:
                # If the index was unavailable, check exact hits in score order until the same semantic cutoff.
                exact = {i: (m, s) for m, s, i in scored}
                for i, p in part.items():
                    exact[i] = max(exact.get(i, (-1, 0)), p[:2])
                order = sorted(exact, key=lambda i: (*exact[i], i), reverse=True)
                allowed = set(itertools.islice(iter_visible(db, order, shown), keep)) | set(keyword)
                scored = [s for s in scored if s[2] in allowed]
                part = {i: p for i, p in part.items() if i in allowed}
    if part:  # one line per signal: its best part
        whole = {i: (m, s) for m, s, i in scored}
        part = {i: p for i, p in part.items() if p[:2] > whole.get(i, (-1, 0))}
        scored = [(m, s, i) for m, s, i in scored if i not in part] + [(p[0], p[1], i) for i, p in part.items()]
    scored.sort(reverse=True)
    similarity = {i: s for _, s, i in scored}
    hit = lambda i: Hit(i, round(similarity[i], 3) if i in similarity else None, *part.get(i, (0, 0, None, 0))[2:])
    semantic = [i for _, _, i in scored[:keep]]
    if not query.strip():
        return [hit(i) for i in semantic[:limit]]
    ranking = settings.get('closeness_ranking')

    def by_closeness():
        with (contextlib.nullcontext(search_db) if search_db is not None else connect()) as db:
            return joined((semantic, keyword), margins, words_share(db, query, {*semantic, *keyword}))
    if ranking is True and semantic:
        best = by_closeness()[:limit]
    else:
        best = fuse((semantic, keyword), similarity)
        if ranking == 'compare' and semantic and compare_orders.wanted():
            started = time.monotonic()
            try:
                compare_orders.add(best[:limit], by_closeness()[:limit], time.monotonic() - started)
            except (sqlite3.Error, ValueError):
                pass  # only the comparison misses this search
        best = best[:limit]
    return [hit(i) for i in best]
