"""Which facts a review gets once they no longer all fit its prompt (the `facts` blocks of recall.py's review).

While everything learned fits the review's fact cap, the review gets all of it, as before (Store.facts_text). Past the
cap the list used to be cut in one order, so the same facts missed every review. Now, inside the same cap:

- Standing facts keep their place, first and in a fixed order: the ones about no one (no person, organization or
  project they are tied to, fact_about), which hold for any batch and so are close to none in particular, and the
  ones the owner wrote or brought back themselves (kept_at). At most STANDING_SHARE of the cap; when they are more
  than that, the ones said or used most lately, as the old cut chose, and the others go with the rest.
- The rest (the facts about someone or something) is picked for the batch: first each waiting signal's nearest fact
  by plain cosine (NEAREST or more, in up to NEAREST_SHARE of the room), the one a new message most likely makes
  outdated: an old event weighed down by its age, or a fact about someone the message only names, lost out to the
  facts about the batch's people before (evals/review-contradictions). Then the ones about a person,
  organization or project that a waiting signal is with (fact_about, graph_events), then the ones closest in meaning
  to the signals that wait for this review, from the vectors already stored for facts and signals (no embedding
  call, no model call). Without meaning search, or before any vector is there, the ones said or used most lately
  instead, as before.
- What the owner wrote when they dismissed a to-do (Not needed with a reason) never competes with the rest: rules() gives
  those facts first of all, under their own words, in room of their own (RULES_LIMIT). In December 2026 they had a turn
  once in tens of reviews, behind hundreds of notes from old messages, and the same kinds of to-dos came back.
- The owner's own facts go before the notes read from their old messages ('history:'), which count from the day of their
  message (said_on), not from the day a pass read them.
- A part of the room (TURN_SHARE) goes by turns: the fact a review saw longest ago goes in, whatever else was
  picked, so none is left out forever. "Saw" is the use log (memory_use, purpose review); a fact no review saw yet
  goes first, so a new one is shown at once.

The picked part is a block of its own that the prompt puts after everything that changes slowly: it differs from
one review to the next, and a cached prompt prefix ends at the first byte that differs (machine/prompts/review.py).
It is listed in id order, so two batches that pick the same facts give the same bytes.

A review's pick is not a use of the fact: facts.used_at (recency order, facts.LAST_USE) is neither
read nor written here."""
import json
import re

from machine.people import fact_links
from machine.search import embeddings
from machine.learning import memory_use
from machine.config import LOG
from machine.prompts.review import FACTS_YOU
from machine.store.events import SET_ASIDE_AFTER
from machine.store.facts import AI_FACTS_HEAD, FACTS_FLOOR, ai_fact_by, area_facts, fact_line, fact_weight, note_facts, suggestion_scope, with_about
from timeutil import now

LIMIT = 3000          # the review's fact cap in characters, as Store.facts_text has it
RULES_LIMIT = 2400    # beside it, for the rules from dismissed to-dos: about 25 of them, 600 tokens, in the cached part
RULES_HEAD = ('What the owner wrote when they dismissed a to-do. A message one of these covers, judged by meaning, gets no to-do, '
              'unless it asks for the owner themselves or brings something new that only they can settle:')
RULES_REST = 'Other facts:'
STANDING_SHARE = 0.5  # of the cap, at most, for the standing facts
TURN_SHARE = 0.2      # of the picked part's room, for the facts whose turn it is
NEAREST = 0.45        # cosine of a fact to one waiting signal to go in as its nearest (retained_facts.FLOOR's "close")
NEAREST_SHARE = 0.5   # of the picked part's room left after the turns, at most, for the signals' nearest facts
BATCH_SIGNALS = 120   # waiting signals read from each end (newest, and waiting longest), as a review's batch is made
BATCH_HEAD = ('{more} the owner told you earlier (true unless newer evidence says otherwise; ' + FACTS_YOU
              + '). These fit this batch best; there are others, not shown this time:')


def said_on(fact):
    """When a fact was last said or used: a note from an old message counts from that message's day, until it is said again or used."""
    found = re.match(r'history:(\d{4}-\d{2}-\d{2}):', str(fact.get('decision_id') or ''))
    return found[1] if found and fact['last_use'] == fact['created_at'] else fact['last_use']


def lately(facts):
    """The most lately said or used first, the owner's own before the notes from their old messages."""
    return sorted(facts, key=lambda f: (not str(f.get('source') or '').startswith('history:'), said_on(f), f['created_at'], f['id']), reverse=True)


def cost(fact):
    return len(fact_line(fact, True)) + 1


def batch_head(standing):
    return BATCH_HEAD.format(more='More facts' if standing else 'Facts')


def cut_size(store, facts, limit):
    """The characters the list took when it was cut at limit in one order (Store.facts_text): what the two blocks
    together stay within, so the prompt never grows."""
    out, size = [], 0
    recent = lately(facts)
    for f in sorted(recent, key=lambda f: bool(ai_fact_by(f))):
        size += cost(f)
        if size > limit:
            break
        out.append(f)
    return len(store.facts_block(out, True)) + 2


def pick(facts, limit, standing_ids=(), scores=None, seen=None, floor=FACTS_FLOOR, due=(), nearest=()):
    """(standing, picked, how) for a list that doesn't fit limit characters. standing: the standing facts, in id
    order. picked: the rest that fits, in id order. how: {fact id: 'about', 'closeness', 'recency' or 'rotation'}.
    scores: {fact id: closeness to the batch}, or None when meaning can't rank (then the most lately said or used
    lead). seen: {fact id as text: when a review last had it}. due: the ids of the facts about a record that a
    waiting signal is with, which go before the closest. nearest: each waiting signal's closest fact (closeness),
    which goes first of all, in up to NEAREST_SHARE of the room."""
    seen = seen or {}
    standing, size = [], 0
    recent = lately(facts)
    for f in recent:  # the ones said or used most lately when even they are too many, as the old cut chose
        if f['id'] in standing_ids and not ai_fact_by(f) and size + cost(f) <= limit * STANDING_SHARE:
            standing.append(f); size += cost(f)
    standing.sort(key=lambda f: f['id'])
    rest = [f for f in facts if f not in standing]
    room = limit - size - len(batch_head(standing)) - 1 - (len(AI_FACTS_HEAD) + 9 if any(ai_fact_by(f) for f in rest) else 0)
    turns = sorted(rest, key=lambda f: (seen.get(str(f['id']), ''), -f['id']))  # never seen first, the newest of those first
    reserve = max(int(room * TURN_SHARE), cost(turns[0])) if turns else 0  # its turn always fits
    if scores is None:
        ranked = [f for f in recent if f not in standing]
    else:
        ranked = sorted((f for f in rest if scores.get(f['id'], 0) >= floor), key=lambda f: -scores[f['id']])
    theirs = sorted((f for f in recent if f['id'] in due and f not in standing), key=lambda f: -(scores or {}).get(f['id'], 0))
    picked, how, used = [], {}, 0
    near = [f for i in nearest for f in rest if f['id'] == i]
    for label, queue, most in (('closeness', near, int((room - reserve) * NEAREST_SHARE)), ('about', theirs, room - reserve),
                               ('recency' if scores is None else 'closeness', ranked, room - reserve), ('rotation', turns, room)):
        for f in queue:
            if f['id'] not in how and used + cost(f) <= most:
                picked.append(f); how[f['id']] = label; used += cost(f)
    return standing, sorted(picked, key=lambda f: f['id']), how


def waiting(db, accounts, each=BATCH_SIGNALS):
    """The ids of the signals that wait for a review: the newest and the ones waiting longest, the two ends a batch is
    made from (Store.begin_analysis). The batch itself is claimed after the prompt is built."""
    if not accounts:
        return []
    sql = (f"SELECT id FROM events WHERE account_id IN ({','.join('?' for _ in accounts)}) AND deleted=0 "
           'AND analyzed_version<version AND deferrals<? ')
    found = {}
    for order in ('ORDER BY id DESC LIMIT ?', 'ORDER BY deferrals,ingested_at,id LIMIT ?'):
        found.update((r[0], True) for r in db.execute(sql + order, (*accounts, SET_ASIDE_AFTER, each)))
    return list(found)


def about_waiting(db, signals):
    """The ids of the facts about a person, organization or project that one of these signals is with."""
    on = [r[0] for r in db.execute('SELECT DISTINCT node_id FROM graph_events WHERE event_id IN (SELECT value FROM json_each(?))', (json.dumps(list(signals)),))] if signals else []
    return {r[0] for r in db.execute('SELECT fact_id FROM fact_about WHERE removed_at IS NULL AND node_id IN (SELECT value FROM json_each(?))',
                                     (json.dumps(fact_links.every_id(db, on)),))} if on else set()


def closeness(db, facts, signals, settings, at=None):
    """({fact id: how close it is to these signals}, nearest). The first: its best cosine against any of them, weighed
    by how much the fact still counts (as a preparation weighs it, Store.facts_for). nearest: for each signal, in
    their order, the id of the one fact closest to it by plain cosine, when that is NEAREST or more: the fact a new
    message most likely changes, which an old event weighed down by its age or the facts about the batch's people
    would otherwise crowd out. (None, []) when there is nothing to rank by: no signal has a vector, or no fact has
    one. Stored vectors only."""
    marks = ','.join('?' for _ in signals)
    probes = [embeddings.unpack(r[0]) for r in db.execute(
        'SELECT v.vector FROM events e JOIN event_vectors v ON v.event_id=e.id AND v.version=e.version '
        f'WHERE e.id IN ({marks}) AND v.model=? AND v.dims=?', (*signals, settings.get('model', ''), int(settings.get('dims', 256))))] if signals else []
    key = f"{settings.get('model', '')}:{int(settings.get('dims', 256))}"
    stored = {r[0]: embeddings.unpack(r[1]) for r in db.execute('SELECT fact_id,vector FROM fact_vectors WHERE model=?', (key,))}
    have = [f for f in facts if f['id'] in stored]
    if not probes or not have:
        return None, []
    at = at or now()
    cosines = {f['id']: [embeddings.cosine(stored[f['id']], p) for p in probes] for f in have}
    nearest = []
    for n in range(len(probes)):
        best = max(cosines, key=lambda i: cosines[i][n])
        if cosines[best][n] >= NEAREST and best not in nearest:
            nearest.append(best)
    return {f['id']: max(cosines[f['id']]) * (0.5 + 0.5 * fact_weight(f, at)) for f in have}, nearest


def last_seen(db):
    """{fact id as text: when a review last had it in its prompt}, from the use log."""
    return {r[0]: r[1] for r in db.execute("SELECT row_id,max(at) FROM memory_use WHERE kind='fact' AND purpose='review' GROUP BY row_id")}


def review_area(accounts):
    """The one area all the accounts a review reads are in (suggestion_scope per account), or None when they span both
    or there are none."""
    areas = {suggestion_scope([a['id']], accounts) for a in accounts or () if a.get('id')}
    return next(iter(areas)) if len(areas) == 1 else None


class ReviewFacts:
    """One review's facts: standing() is the block where the facts always were, for_batch() the picked one."""

    def __init__(self, app, limit=LIMIT):
        self.app, self.limit, self.parts, self.allowed, self.dismissed = app, limit, None, None, []

    def rules_first(self, db, facts):
        """The facts without the rules from dismissed to-dos, which go in self.dismissed: the latest that fit RULES_LIMIT,
        in id order. The others stay with the rest."""
        ids = {r[0] for r in db.execute("SELECT f.id FROM facts f JOIN decisions d ON d.id=f.decision_id WHERE f.removed_at IS NULL AND f.kind='fact' "
                                        "AND d.choice='reject' AND d.source IN ('telegram','dashboard')")}
        kept, size = set(), 0
        for f in lately([f for f in facts if f['id'] in ids and not ai_fact_by(f)]):
            if size + cost(f) <= RULES_LIMIT:
                kept.add(f['id']); size += cost(f)
        self.dismissed = [f for f in sorted(facts, key=lambda f: f['id']) if f['id'] in kept]
        return [f for f in facts if f['id'] not in kept]

    def chosen(self):
        if self.parts is None:
            store = self.app.store
            facts = self.in_area(store, [f for f in store.facts() if f['kind'] == 'fact'])
            with store.connect() as db:
                facts = self.rules_first(db, facts)
            if sum(cost(f) for f in facts) <= self.limit:
                self.parts = (None, [], {}, {})  # they all fit: the whole list, as before
                return self.parts
            limit = cut_size(store, facts, self.limit)
            scores, seen, standing_ids, due, nearest = None, {}, set(), set(), []
            settings = embeddings.settings(self.app.config)
            try:
                with store.connect() as db:
                    about = {r[0] for r in db.execute('SELECT fact_id FROM fact_about WHERE removed_at IS NULL')}
                    kept = {r[0] for r in db.execute("SELECT id FROM facts WHERE removed_at IS NULL AND kind='fact' AND kept_at IS NOT NULL")}
                    standing_ids = kept | {f['id'] for f in facts if f['id'] not in about}  # about no one: for any batch
                    seen = last_seen(db)
                    signals = waiting(db, [a['id'] for a in self.app.config.get('accounts', [])])
                    due = about_waiting(db, signals)
                    if settings:
                        scores, nearest = closeness(db, facts, signals, settings)
            except Exception as error:  # a busy database or a missing table never costs the review its facts
                LOG.error('review facts error=%s', type(error).__name__)
            standing, picked, how = pick(facts, limit, standing_ids, scores, seen, due=due, nearest=nearest)
            self.parts = (standing, picked, how, scores or {})
        return self.parts

    def in_area(self, store, facts):
        """The facts a review of these accounts may read: when they are all in one area (review_area), those that may
        go in work of that area (area_facts: a Personal fact stays out of a Work-only review); else all of them."""
        accounts = self.app.config.get('accounts', [])
        area = review_area(accounts)
        if area:
            with store.connect() as db:
                facts = area_facts(db, with_about(db, facts), area, accounts)
        self.allowed = {f['id'] for f in facts}
        return facts

    def standing(self):
        """The rules from dismissed to-dos, then the standing facts: what differs least from one review to the next."""
        rest, rules = self.others(), self.dismissed
        if not rules:
            return rest
        note_facts(rules, 'always', True)
        return RULES_HEAD + '\n' + self.app.store.facts_block(rules, True) + (f'\n{RULES_REST}\n{rest}' if rest else '')

    def others(self):
        standing = self.chosen()[0]
        if standing is None:
            return self.app.store.facts_text(self.limit, ids=True, only=(self.allowed or set()) - {f['id'] for f in self.dismissed})
        note_facts(standing, 'always', True)
        return self.app.store.facts_block(standing, True)

    def for_batch(self):
        standing, picked, how, scores = self.chosen()
        if not picked:
            return ''
        note_facts(picked, lambda f: how[f['id']], True, scores={i: s for i, s in scores.items() if how.get(i) == 'closeness'})
        return batch_head(standing) + '\n' + self.app.store.facts_block(picked, True)

