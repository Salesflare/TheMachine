"""The questions an AI visibility service asks for the owner's brand, one by one: how often each named the brand on each
day, which competitors its answers name and which pages they cite. What experiments on AI visibility are measured on
(judge.py). Kept only while experiments are on (config `goal_experiments`), written by the service's connector
(connectors/trakkr.py, connectors/rankshift.py) as it syncs, for tracked questions only.

ai_question_days is evidence: one row per question and day as the service gave it (`who` is '' for the brand, else a competitor), never a day it gave nothing for. The
service may restate its last days, so a day is written again until it settles. ai_questions says what each question
is now."""
from __future__ import annotations

import datetime as dt
import json
import sqlite3

from machine import message_seal
from machine import timeutil
from machine import feature_flags

FLAG = 'goal_experiments'
SCHEMA = '''
CREATE TABLE IF NOT EXISTS ai_questions(account_id TEXT NOT NULL,brand TEXT NOT NULL,question_id TEXT NOT NULL,text TEXT NOT NULL,topic TEXT,
  active INTEGER NOT NULL DEFAULT 1,rivals TEXT,pages TEXT,read_from TEXT,updated_at TEXT NOT NULL,PRIMARY KEY(account_id,brand,question_id));
CREATE TABLE IF NOT EXISTS ai_question_days(account_id TEXT NOT NULL,brand TEXT NOT NULL,question_id TEXT NOT NULL,day TEXT NOT NULL,
  who TEXT NOT NULL DEFAULT '',share REAL NOT NULL,answers INTEGER,PRIMARY KEY(account_id,brand,question_id,who,day));
'''
SOURCES = ('rankshift', 'trakkr')
FAILED = (sqlite3.Error, ValueError, TypeError, AttributeError)  # what a connector lets pass here: the rest of its sync goes on
MAX = 300        # questions kept per brand
HISTORY = 180    # days back a question's first read goes, where the service has them
BACKFILL = 40    # questions whose history is read per sync: the rest on the next ones
PAGES, RIVALS = 6, 6  # kept per question
COMPARED = 4      # competitors whose own numbers per question are kept, where the service has them: what the brand is held against


def on(config):
    return feature_flags.on(config, FLAG)


def has(db):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='ai_question_days'").fetchone())


def ensure(db):
    if not has(db):
        db.executescript(SCHEMA)
        if message_seal.is_protected(db):
            message_seal.ensure_triggers(db)


def _words(value, limit):
    return ' '.join(str(value or '').split())[:limit]


def keep(db, account_id, brand, questions, days):
    """What a sync read of one brand. questions: [{'id', 'text', 'topic', 'rivals', 'pages'}], all it tracks now (one that is
    gone is no longer active, its days stay); days: [(question id, day, share 0-1, answers or None[, competitor])]."""
    ensure(db)
    at = timeutil.stamp()
    kept = {}
    for q in questions[:MAX]:
        if q.get('id') and _words(q.get('text'), 300):
            kept[str(q['id'])[:80]] = q
    db.execute('UPDATE ai_questions SET active=0 WHERE account_id=? AND brand=?', (account_id, brand))
    for qid, q in kept.items():
        rivals = json.dumps([_words(r, 80) for r in q['rivals'][:RIVALS]], ensure_ascii=False) if q.get('rivals') is not None else None
        pages = json.dumps(q['pages'][:PAGES], ensure_ascii=False) if q.get('pages') is not None else None
        db.execute('INSERT INTO ai_questions(account_id,brand,question_id,text,topic,active,rivals,pages,updated_at) VALUES(?,?,?,?,?,1,?,?,?) '
                   'ON CONFLICT(account_id,brand,question_id) DO UPDATE SET text=excluded.text,topic=coalesce(excluded.topic,topic),active=1,'
                   'rivals=coalesce(excluded.rivals,rivals),pages=coalesce(excluded.pages,pages),updated_at=excluded.updated_at',
                   (account_id, brand, qid, _words(q['text'], 300), _words(q.get('topic'), 80) or None, rivals, pages, at))
    written = 0
    for qid, day, share, answers, *who in days:
        if str(qid) in kept and isinstance(share, (int, float)) and 0 <= share <= 1:
            dt.date.fromisoformat(day)
            db.execute('INSERT INTO ai_question_days(account_id,brand,question_id,day,share,answers,who) VALUES(?,?,?,?,?,?,?) '
                       'ON CONFLICT(account_id,brand,question_id,who,day) DO UPDATE SET share=excluded.share,answers=excluded.answers',
                       (account_id, brand, str(qid)[:80], day, float(share), answers, _words(who[0], 80) if who else ''))
            written += 1
    return written


def first_time(db, account_id, brand):
    """Whether nothing of this brand was kept yet."""
    ensure(db)
    return not db.execute('SELECT 1 FROM ai_question_days WHERE account_id=? AND brand=?', (account_id, brand)).fetchone()


def unread(db, account_id, brand):
    """The active questions whose history was not read yet, at most BACKFILL."""
    ensure(db)
    return [r[0] for r in db.execute('SELECT question_id FROM ai_questions WHERE account_id=? AND brand=? AND active=1 AND read_from IS NULL '
                                     'ORDER BY question_id LIMIT ?', (account_id, brand, BACKFILL))]


def history_read(db, account_id, brand, question_ids, first):
    db.executemany('UPDATE ai_questions SET read_from=? WHERE account_id=? AND brand=? AND question_id=?',
                   [(first, account_id, brand, q) for q in question_ids])


def brands(db, config, area):
    """[(account id, brand)] with questions kept, on this side (work or personal) and still connected."""
    from machine import todo_areas
    if not has(db):
        return []
    mine = {a['id'] for a in config.get('accounts', []) if a.get('service') in SOURCES and a.get('enabled', True)
            and (todo_areas.area_of_account(a) or '').partition(':')[0] == area}
    return [(r[0], r[1]) for r in db.execute('SELECT DISTINCT account_id,brand FROM ai_questions WHERE active=1 ORDER BY 1,2') if r[0] in mine]


def site(db, config, account_id, brand):
    """(the brand's own domain as the service gives it, or '', the domains of the owner's mail in that service's own company).
    Another side's or company's mail never counts."""
    from machine.graph import core as graph
    from machine import own_addresses
    from machine import todo_areas
    areas = {a['id']: todo_areas.area_of_account(a) or '' for a in config.get('accounts', [])}
    side, _, company = areas.get(account_id, '').partition(':')
    mail = set()
    for a in config.get('accounts', []):
        its_side, _, its = areas[a['id']].partition(':')
        if its_side == side and (its == company or not its or not company):
            mail |= {own_addresses.email_domain(e) for e in (a.get('email'), *(a.get('owner_emails') or ()))}
    row = db.execute('SELECT state FROM checkpoints WHERE account_id=?', (account_id,)).fetchone()
    given = ((json.loads(row[0]) if row else {}).get('sites') or {}).get(brand)
    return own_addresses.clean_domain(given), mail - {''} - graph.FREEMAIL


def of(db, account_id, brand):
    """[{'id', 'text', 'topic', 'rivals', 'pages'}] of the active questions."""
    rows = db.execute('SELECT * FROM ai_questions WHERE account_id=? AND brand=? AND active=1 ORDER BY question_id', (account_id, brand)).fetchall()
    return [{'id': r['question_id'], 'text': r['text'], 'topic': r['topic'], 'rivals': json.loads(r['rivals'] or '[]'), 'pages': json.loads(r['pages'] or '[]')}
            for r in rows]


def readings(db, account_id, brand, question_ids=None, who=''):
    """[(question id, day, share)] of the brand (or a competitor), all or of these questions: what judge.py reads."""
    rows = db.execute('SELECT question_id,day,share FROM ai_question_days WHERE account_id=? AND brand=? AND who=? ORDER BY day', (account_id, brand, who)).fetchall()
    wanted = None if question_ids is None else set(question_ids)
    return [tuple(r) for r in rows if wanted is None or r[0] in wanted]


def compared(db, account_id, brand, question_ids=None):
    """{competitor: its readings}"""
    names = [r[0] for r in db.execute("SELECT DISTINCT who FROM ai_question_days WHERE account_id=? AND brand=? AND who<>'' ORDER BY who", (account_id, brand))]
    return {name: readings(db, account_id, brand, question_ids, name) for name in names}


def fingerprint(db, account_id, brand):
    """Changes when there is something new to read: a new question or day."""
    row = db.execute('SELECT count(*),max(day) FROM ai_question_days WHERE account_id=? AND brand=?', (account_id, brand)).fetchone()
    return f'{row[0]}:{row[1]}:' + ','.join(q['id'] for q in of(db, account_id, brand))
