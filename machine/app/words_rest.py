"""A search by words shows its best messages; this names the others that match. A run was told 12 messages matched when
more did, and worked from an old mail whose correction was the thirteenth (ReviewApp.signals_action, where no search by
meaning is on). Where messages with every word are found, it also names the few nearest without them all: a correction
("The opening: one more") often lacks a word of the subject it corrects."""
import json

from machine import message_seal
from machine import answer_size
from machine.mail_senders import recipients
from machine.search.embeddings import search_words
from machine.shared_graph.private import thread_of
from machine.store.review import review_view
from machine.text import clamp

LISTED, LISTED_CHARS = 28, 4000  # messages named at most, and all their lines together
WEAKER = 8  # of the ones without every word, at most
# Told to the model. Always the same words: how many were left out for who may not see them never shows
ALSO = 'The messages in also_match match too, and only their heading is shown: read the ones that can matter with events and their event_ids.'
SOME = 'The messages in some_words have only some of these words, or are in the same thread: read the ones that can matter with events and their event_ids.'
MORE = 'More messages match than the limit: raise it, or search with other words.'  # a plain search

# The newest with a word in their title, by the word index alone (no scores: those take seconds on millions of messages).
# Only so many are looked at, however few of them this reader's accounts have
# (+: the thread or the word finds the rows; an account's or a time's index would read ever more as more is stored)
FITS = ('+e.account_id IN (SELECT value FROM json_each(:accounts)) AND e.deleted=0 AND +e.occurred_at>=:since AND e.id NOT IN (SELECT value FROM json_each(:found)) '
        'AND (:kinds IS NULL OR +e.kind IN (SELECT value FROM json_each(:kinds)))')
TITLED = ('SELECT e.id FROM (SELECT rowid AS id FROM event_search WHERE event_search MATCH :word ORDER BY rowid DESC LIMIT 60) t CROSS JOIN events e ON e.id=t.id '
          f'WHERE {FITS} LIMIT 10')
THREADED = f"SELECT e.id FROM events e WHERE json_extract(e.metadata,'$.thread_id') IN (SELECT value FROM json_each(:threads)) AND {FITS} ORDER BY +e.occurred_at DESC,e.id DESC LIMIT 10"


def weaker(db, accounts, query, found, kinds=None):
    """Ids of messages without every word that stand near the ones `found` (rows): in the same mail thread, or with some of
    the words in their title. Only from the time of the oldest one found: what corrects a message comes after it."""
    asked = {'accounts': json.dumps(list(accounts)), 'found': json.dumps([r['id'] for r in found]), 'since': min(r['occurred_at'] for r in found),
             'kinds': json.dumps(list(kinds)) if kinds else None}
    threads = [str(t) for t in dict.fromkeys(r['metadata'].get('thread_id') for r in found) if t]
    ids = [r[0] for r in db.execute(THREADED, {**asked, 'threads': json.dumps(threads)})] if threads else []
    has = {}  # {id: how many of the words its title has}
    for word in list(dict.fromkeys(w.casefold() for w in search_words(query) if not (w.isdigit() and len(w) < 4)))[:8]:  # a bare 15 says nothing
        if one := message_seal.match(db, [word], ''):
            for r in db.execute(TITLED, {**asked, 'word': 'title : ' + one}):
                has[r[0]] = has.get(r[0], 0) + 1
    return list(dict.fromkeys([*ids, *sorted(has, key=lambda i: (has[i], i), reverse=True)[:30]]))


def line(row, owner_ids=()):
    """Its id, when, who wrote it and its subject, as the results themselves show them (review_view)."""
    view = review_view({**row, 'body': ''}, 0, owner_ids=owner_ids)  # a long body takes longer than all the rest
    who = 'you' if view.get('owner_wrote') else ', '.join(recipients((view.get('metadata') or {}).get('from') or '')[:2])
    when = view.get('all_day_on') or view.get('local_time') or str(view['occurred_at'])[:16]
    return ', '.join([str(view['id']), when, *([clamp(who, 80)] if who else []), '"' + clamp(' '.join(str(view['title'] or '').split()), 140) + '"'])


def id_of(line):
    return int(line.split(',', 1)[0])


def named(rest, found, owner_ids=(), room=LISTED_CHARS * 5, weak=()):
    """{also_match, also_match_note} for the rows that match but aren't shown, or {}: those in a conversation of `found` (the
    ones shown or read before) first, as a correction usually is a reply, then the others; the newest first in both.
    weak: rows of weaker(), under some_words, after those: the same thread first, then the nearest titles."""
    def thread(row):
        return row['account_id'], thread_of(row['kind'], row['metadata'], row['id'])

    def words(row):
        return {w.casefold() for w in search_words(row['title'] or '')}
    near, titles = {thread(r) for r in found}, [words(r) for r in found]

    def far(row):  # 0: the title of one that was found, word for word
        mine = words(row)
        return min((1 - len(mine & t) / len(mine | t) for t in titles if mine | t), default=1)
    newest = lambda rows: sorted(rows, key=lambda r: (r['occurred_at'], r['id']), reverse=True)
    left, out = min(LISTED_CHARS, room // 5), {}
    first = sorted(newest(rest), key=lambda r: thread(r) not in near)[:LISTED]
    then = sorted(newest(weak), key=lambda r: (thread(r) not in near, far(r)))[:min(WEAKER, LISTED - len(first))]
    for key, rows, note in (('also_match', first, ALSO), ('some_words', then, SOME)):
        lines = []
        for row in rows:
            said = line(row, owner_ids)
            left -= answer_size.size(said) + 1
            if left < 0:
                break
            lines.append(said)
        if lines:
            out |= {key: lines, key + '_note': note}
    return out
