"""The vectors of what a to-do is about, kept in memory (Store.facts_ranked). A start picks its draft rules and its facts by
the same text, and the embedding server takes one request at a time: asked twice, the second waited for the first. Here
the second gets the first one's answer, and a to-do that was asked about before (or ahead, embed_pass) asks nothing."""
import collections
import concurrent.futures
import hashlib
import threading

from machine.search import embeddings

KEPT = 300    # vectors at once
AHEAD = 60    # open to-dos, newest first, whose vector is asked for before anyone needs it
AT_ONCE = 4   # of them in one request, so a search waits for little


class AskedVectors:
    def __init__(self):
        self.lock, self.kept, self.doing = threading.Lock(), collections.OrderedDict(), {}

    @staticmethod
    def key(settings, text):  # never the text itself
        return settings.get('url'), settings.get('model', ''), int(settings.get('dims', 256)), hashlib.sha256(text.encode('utf-8', 'replace')).digest()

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
