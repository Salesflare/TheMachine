"""The vectors a to-do's start searches with: what it is about (Store.facts_ranked) and what its notes are looked up by
(ObsidianApp.note_lines). Kept in memory. A start picks its draft rules and its facts by the same text, and the embedding
server takes one request at a time: asked twice, the second waited for the first. Here the second gets the first one's answer,
and a to-do that was asked about before (or ahead, embed_pass) asks nothing.

Those of the open to-dos asked ahead are also in todo_vectors, so that the first press after a restart asks nothing either:
two rows a to-do at most, sealed where messages are, gone when it closes (the trigger) or is deleted, or when newer to-dos take its place."""
import collections
import concurrent.futures
import hashlib
import json
import struct
import threading

from machine import todo_states
from machine.search import embeddings

KEPT = 300    # vectors at once
AHEAD = 60    # open to-dos, newest first, whose vector is asked for before anyone needs it
AT_ONCE = 4   # of them in one request, so a search waits for little


KINDS = ('about', 'notes')
TABLE = "CREATE TABLE IF NOT EXISTS todo_vectors(suggestion_id TEXT NOT NULL,kind TEXT NOT NULL,vector BLOB NOT NULL,PRIMARY KEY(suggestion_id,kind))"
CLOSED = (f"CREATE TRIGGER IF NOT EXISTS todo_vectors_closed AFTER UPDATE OF status ON suggestions WHEN new.status IN {todo_states.sql(todo_states.CLOSED)} "
          "BEGIN DELETE FROM todo_vectors WHERE suggestion_id=new.id; END")
MARK = 16  # bytes: which text, model and server a vector is of (AskedVectors.key), in front of it in its row, so sealed with it


def ensure(db):
    db.execute(TABLE)
    db.execute(CLOSED)


def packed(db, mark, vector):
    """A row's vector: its mark, the vector as it is, and a byte that makes it the length of one the connection's rows open (message_seal.attach)."""
    data = mark + struct.pack('<%df' % len(vector), *vector) + b'\x01'
    sealer = getattr(db, 'sealer', None) if getattr(db, 'protected', False) else None
    return sealer.seal_vector(data) if sealer else data


def reseal(db, sealer):
    """As embeddings.reseal, for these: sealed when messages become sealed, or with no sealer plain again."""
    for rowid, data in db.execute('SELECT rowid,vector FROM todo_vectors WHERE length(vector)%4<>0').fetchall():
        db.execute('UPDATE todo_vectors SET vector=? WHERE rowid=?', (sealer.seal_vector(data) if sealer else data, rowid))


class AskedVectors:
    def __init__(self):
        self.lock, self.kept, self.doing = threading.Lock(), collections.OrderedDict(), {}

    @staticmethod
    def key(settings, text):  # never the text itself
        said = json.dumps([settings.get('url'), settings.get('model', ''), int(settings.get('dims', 256)), text])
        return hashlib.sha256(said.encode()).digest()[:MARK]

    def load(self, db):
        """Those kept from before a restart, as this service starts to need them."""
        for (data,) in db.execute('SELECT vector FROM todo_vectors').fetchall():
            if len(data) % 4 == 1 and len(data) > MARK:  # else sealed with another key, or damaged: asked for again
                with self.lock:
                    self.kept.setdefault(data[:MARK], struct.unpack('<%df' % ((len(data) - MARK) // 4), data[MARK:-1]))

    def keep(self, connect, settings, asked):
        """todo_vectors as they should be: those of `asked` [(to-do, kind, text)] that are there, no others. Written only
        when one changed."""
        with self.lock:
            wanted = {(todo, kind): (mark, self.kept[mark]) for todo, kind, text in asked if (mark := self.key(settings, text)) in self.kept}
        with connect() as db:
            there = {(r[0], r[1]): bytes(r[2][:MARK]) for r in db.execute('SELECT suggestion_id,kind,vector FROM todo_vectors').fetchall()}
            gone = [k for k in there if k not in wanted]
            new = [(k[1], packed(db, mark, vector), k[0]) for k, (mark, vector) in wanted.items() if there.get(k) != mark]
            if gone:
                db.executemany('DELETE FROM todo_vectors WHERE suggestion_id=? AND kind=?', gone)
            if new:  # only for one that is still open: it may have closed meanwhile
                db.executemany('INSERT OR REPLACE INTO todo_vectors(suggestion_id,kind,vector) SELECT id,?,? FROM suggestions '
                               f'WHERE id=? AND status NOT IN {todo_states.sql(todo_states.CLOSED)}', new)

    def put(self, settings, text, vector):
        with self.lock:
            key = self.key(settings, text)
            self.kept[key] = vector
            self.kept.move_to_end(key)
            while len(self.kept) > KEPT:
                self.kept.popitem(last=False)

    def held(self, settings, text):
        """This text's vector when it is kept, else None: nothing is asked."""
        with self.lock:
            return self.kept.get(self.key(settings, text))

    def get(self, settings, text, timeout):
        """This text's vector: kept, the answer another start is waiting for already, or asked for now. EmbeddingError as
        embeddings.embed."""
        key = self.key(settings, text)
        with self.lock:
            if key in self.kept:
                self.kept.move_to_end(key)
                return self.kept[key]
            other = self.doing.get(key)
            # background work gives way to searches, so nobody waits for its request here, and it waits for no one's
            mine = concurrent.futures.Future() if other is None and not getattr(embeddings.LANE, 'background', False) else None
            if mine:
                self.doing[key] = mine
        if other and not getattr(embeddings.LANE, 'background', False):
            return embeddings.shared(other, timeout)
        try:
            vector = embeddings.embed(settings, [text], timeout)[0]
        except BaseException as error:
            if mine:
                self.done(key)
                mine.set_exception(error)
                mine.exception()  # nobody may be waiting
            raise
        self.put(settings, text, vector)
        if mine:
            self.done(key)
            mine.set_result(vector)
        return vector

    def done(self, key):
        with self.lock:
            self.doing.pop(key, None)

    def ahead(self, settings, texts):
        """Asks for the first AT_ONCE of these that aren't kept. How many it got."""
        with self.lock:
            missing = [t for t in dict.fromkeys(texts) if self.key(settings, t) not in self.kept][:AT_ONCE]
        if not missing:
            return 0
        # the program on this computer runs at the lowest priority and is ended when late: the time every pass gives it
        for text, vector in zip(missing, embeddings.embed(settings, missing, 120 if settings.get('program') else 30)):
            self.put(settings, text, vector)
        return len(missing)
