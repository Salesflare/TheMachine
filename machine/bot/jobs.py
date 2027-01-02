"""What the bot was asked and what it says back, kept so a restart loses nothing and repeats nothing.

Tables (this module owns them): bot_jobs (one message or button press, and how far its work is), bot_conversations
(which to-do a conversation is about now) and bot_outbox (replies until they are sent, each once per job and seq). The words are sealed
(message_seal.DERIVED). Rows go after KEPT_DAYS, and at once when this Machine leaves the Fleet they came through."""
import datetime as dt
import json
import re

import timeutil
from machine.store import main_chat

KEPT_DAYS = 7           # a conversation goes on from its earlier questions, a Stop finds its work
ASKED_DAYS = 60         # only where a message was, as the Slack collector reads a thread's first message again for 30 days
CONVERSATION_DAYS = 30  # since its last message
BEFORE = 3              # earlier questions a new one may go on from
TEXT_MAX = 3500         # the wire's

MESSAGE = re.compile(r'[A-Z0-9]{1,40}:\d{1,20}\.\d{1,10}')

NEW, RUNNING, WATCHING = 'new', 'running', 'watching'  # watching: its to-do runs, and its progress is passed on
NEEDS = 'needs'  # answered, and its question waits for a source to be connected (machine/app/ask_connect.py)
DONE, REFUSED, EXPIRED, GONE = 'done', 'refused', 'expired', 'gone'


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS bot_jobs(id TEXT PRIMARY KEY,fleet TEXT NOT NULL,conversation TEXT NOT NULL,kind TEXT NOT NULL,'
               'state TEXT NOT NULL,verdict TEXT,suggestion_id TEXT,message TEXT,body TEXT NOT NULL,said TEXT,said_at TEXT,'
               'seq INTEGER NOT NULL DEFAULT 0,tries INTEGER NOT NULL DEFAULT 0,created_at TEXT NOT NULL,expires_at TEXT NOT NULL)')
    db.execute('CREATE TABLE IF NOT EXISTS bot_conversations(fleet TEXT NOT NULL,conversation TEXT NOT NULL,suggestion_id TEXT NOT NULL,'
               'alone INTEGER NOT NULL DEFAULT 0,updated_at TEXT NOT NULL,PRIMARY KEY(fleet,conversation))')
    db.execute('CREATE TABLE IF NOT EXISTS bot_outbox(job_id TEXT NOT NULL,seq INTEGER NOT NULL,fleet TEXT NOT NULL,suggestion_id TEXT,'
               'kind TEXT NOT NULL,body TEXT NOT NULL,tries INTEGER NOT NULL DEFAULT 0,'
               'next_at TEXT NOT NULL,created_at TEXT NOT NULL,PRIMARY KEY(job_id,seq))')


def stamp(at=None):
    return (at or timeutil.clock()).astimezone(dt.timezone.utc).isoformat(timespec='seconds')


def in_seconds(seconds):
    return stamp(timeutil.clock() + dt.timedelta(seconds=seconds))


# ---------------------------------------------------------------- jobs
def add(db, ident, fleet, conversation, kind, body, expires_at, state=NEW):
    """Keeps a job. False for one it has already."""
    return db.execute('INSERT OR IGNORE INTO bot_jobs(id,fleet,conversation,kind,state,message,body,created_at,expires_at) VALUES(?,?,?,?,?,?,?,?,?)',
                      (ident, fleet, conversation, kind, state, place(body.get('message')), json.dumps(body), stamp(), expires_at)).rowcount == 1


def place(message):
    """Where the message itself is in the chat app ({'channel', 'ts'}), as the collector names it (events.source_id); None
    when the cloud doesn't say."""
    found = message if isinstance(message, dict) else {}
    named = f"{found.get('channel')}:{found.get('ts')}"
    return named if MESSAGE.fullmatch(named) else None


def asked_at(db, messages):
    """Which of these messages this Machine's person wrote to the bot."""
    return {r[0] for r in db.execute('SELECT message FROM bot_jobs WHERE message IN (SELECT value FROM json_each(?))', (json.dumps(messages),))}


def collected(db, account):
    """Those the collector had kept before their job came."""
    return [r[0] for r in db.execute('SELECT DISTINCT j.message FROM bot_jobs j JOIN events e ON e.account_id=? AND e.source_id=j.message AND e.deleted=0', (account,))]


def read(row):
    """A job's row with its message opened, or None."""
    return {**dict(row), 'body': json.loads(row['body'])} if row else None


def job(db, ident):
    return read(db.execute('SELECT * FROM bot_jobs WHERE id=?', (ident,)).fetchone())


def ready(db):
    """The jobs to start now: presses first, then the oldest message of each conversation without one under way."""
    rows = db.execute("SELECT * FROM bot_jobs j WHERE state='new' AND (kind='action' OR NOT EXISTS (SELECT 1 FROM bot_jobs o WHERE o.fleet=j.fleet "
                      "AND o.conversation=j.conversation AND o.kind<>'action' AND (o.state='running' OR o.state='new' AND o.rowid<j.rowid))) "
                      "ORDER BY kind<>'action',rowid").fetchall()
    return [read(r) for r in rows]


def watched(db):
    return [read(r) for r in db.execute("SELECT * FROM bot_jobs WHERE state='watching' ORDER BY rowid")]


def claim(db, ident):
    return db.execute("UPDATE bot_jobs SET state='running',tries=tries+1 WHERE id=? AND state='new'", (ident,)).rowcount == 1


def interrupted(db):
    """At a start: what was under way when the service stopped is taken up again."""
    db.execute("UPDATE bot_jobs SET state='new' WHERE state='running'")


def decided(db, ident, verdict, body):
    """Kept before anything is done about it, so a restart never reads the message twice (body: with what was read from it)."""
    db.execute('UPDATE bot_jobs SET verdict=?,body=? WHERE id=?', (verdict, json.dumps(body), ident))


def in_chat_gone(db, ident=None):
    """The owner deleted this line of Chat, or the whole chat: the words kept here for its work go too (body is sealed: no compare on it)."""
    db.execute("UPDATE bot_jobs SET body='{}',said=NULL WHERE verdict='chat' AND state NOT IN ('new','running','watching') AND (? IS NULL OR id=?)", (ident, ident))


def tied(db, entry, suggestion_id):
    """This message works on that to-do, and so does what is written next in its conversation, privately or not as this
    message is (run.work)."""
    db.execute('UPDATE bot_jobs SET suggestion_id=? WHERE id=?', (suggestion_id, entry['id']))
    db.execute('INSERT INTO bot_conversations(fleet,conversation,suggestion_id,alone,updated_at) VALUES(?,?,?,?,?) ON CONFLICT(fleet,conversation) '
               'DO UPDATE SET suggestion_id=excluded.suggestion_id,alone=excluded.alone,updated_at=excluded.updated_at',
               (entry['fleet'], entry['conversation'], suggestion_id, int(bool(entry['body'].get('alone'))), stamp()))


def watch(db, ident):
    db.execute("UPDATE bot_jobs SET state='watching' WHERE id=? AND state IN ('running','needs')", (ident,))


def needs(db, ident):
    db.execute("UPDATE bot_jobs SET state='needs' WHERE id=? AND state IN ('running','needs')", (ident,))


def current(db, entry):
    """The to-do this conversation is about, and whether it was asked for privately: {'suggestion_id', 'alone'} or None."""
    row = db.execute('SELECT suggestion_id,alone FROM bot_conversations WHERE fleet=? AND conversation=?', (entry['fleet'], entry['conversation'])).fetchone()
    return dict(row) if row else None


def before(db, entry):
    """What this person asked just before in this conversation, oldest first, with what they were answered: [(the message, answered)].
    An answer they wanted for themselves is not told again: ''."""
    rows = db.execute("SELECT body,said FROM bot_jobs WHERE fleet=? AND conversation=? AND verdict='question' AND id<>? ORDER BY rowid DESC LIMIT ?",
                      (entry['fleet'], entry['conversation'], entry['id'], BEFORE)).fetchall()
    found = [(json.loads(r['body']), r['said'] or '') for r in reversed(rows)]
    return [(body, '' if body.get('alone') and not entry['body'].get('alone') else said) for body, said in found]


def about(db, suggestion_id):
    """The newest message that works on this to-do, or None."""
    return read(db.execute('SELECT * FROM bot_jobs WHERE suggestion_id=? ORDER BY rowid DESC LIMIT 1', (suggestion_id,)).fetchone())


def told_privately(db, fleet):
    """The newest message on each to-do worked on through this Fleet, when it ended with an answer to the person alone: newest first."""
    newest = {}
    for row in db.execute('SELECT * FROM bot_jobs WHERE fleet=? AND suggestion_id IS NOT NULL ORDER BY rowid DESC', (fleet,)):
        newest.setdefault(row['suggestion_id'], row)
    found = [read(row) for row in newest.values() if row['state'] == DONE]
    return [j for j in found if j['kind'] in ('dm', 'reaction') or j['body'].get('alone')]


# ---------------------------------------------------------------- replies
def reply(db, entry, kind, text, final=False, stop=False, state=DONE, asks=False, shown=(), react=None, light=False):
    """Puts a reply in the outbox, and with final ends the job in the same transaction. False once the job is over, so
    nothing is ever said twice. It goes where the message was written, or to the person alone when they asked for that.
    asks: the work waits for what they write back. shown: the drafts it shows whole, [[revision, digest]], kept as
    shown once it went out (App.bot_send); never sent to the cloud. react: a reaction on their message (chat_reactions.for_slack).
    light: a channel may show a joke of the cloud's while they wait."""
    if not db.in_transaction:
        db.execute('BEGIN IMMEDIATE')  # looked at and ended as one: of two threads, one has the last word
    row = db.execute('SELECT seq,state,suggestion_id FROM bot_jobs WHERE id=?', (entry['id'],)).fetchone()
    if not row or row['state'] not in (NEW, RUNNING, WATCHING, NEEDS):
        return False
    seq, text = row['seq'] + 1, str(text or '').strip()
    text = text if len(text) <= TEXT_MAX else text[:TEXT_MAX - 1].rstrip() + '…'
    body = {'job': entry['id'], 'seq': seq, 'kind': kind, 'text': text, 'final': bool(final), **({'to': 'dm'} if entry['body'].get('alone') else {})}
    if stop:
        body['stop_ref'] = entry['id']
    if asks:
        body['asks'] = True
    if react:
        body['react'] = react
    if light:
        body['light'] = True
    if shown:
        body['shown'] = [list(pair) for pair in shown]
    db.execute("DELETE FROM bot_outbox WHERE job_id=? AND kind='status'", (entry['id'],))  # only the latest progress counts
    db.execute('INSERT INTO bot_outbox(job_id,seq,fleet,suggestion_id,kind,body,next_at,created_at) VALUES(?,?,?,?,?,?,?,?)',
               (entry['id'], seq, entry['fleet'], row['suggestion_id'], kind, json.dumps(body), stamp(), stamp()))
    db.execute('UPDATE bot_jobs SET seq=?,said=?,said_at=?,state=? WHERE id=?', (seq, text, stamp(), state if final else row['state'], entry['id']))
    return True


def due(db):
    """The first waiting reply of each job, when its time has come."""
    return db.execute("SELECT * FROM bot_outbox o WHERE next_at<=? AND NOT EXISTS (SELECT 1 FROM bot_outbox e WHERE "
                      "e.job_id=o.job_id AND e.seq<o.seq) ORDER BY rowid", (stamp(),)).fetchall()


def waiting(db):
    return db.execute("SELECT count(*) FROM bot_outbox").fetchone()[0]


def sent(db, row):
    """It went out, or the cloud won't take it: never sent again, and its words go."""
    db.execute('DELETE FROM bot_outbox WHERE job_id=? AND seq=?', (row['job_id'], row['seq']))


def reply_body(row):
    return json.loads(row['body'])


def later(db, row, seconds):
    db.execute('UPDATE bot_outbox SET tries=tries+1,next_at=? WHERE job_id=? AND seq=?', (in_seconds(seconds), row['job_id'], row['seq']))


def ended(db, ident, state):
    """The job is over and says nothing more."""
    db.execute('UPDATE bot_jobs SET state=? WHERE id=?', (state, ident))
    db.execute('DELETE FROM bot_outbox WHERE job_id=?', (ident,))


# ---------------------------------------------------------------- what goes
def expire(db):
    """Jobs past their time end without a word: the cloud took them back."""
    for row in db.execute("SELECT id FROM bot_jobs WHERE state IN ('new','running','watching','needs') AND expires_at<=?", (stamp(),)).fetchall():
        ended(db, row['id'], EXPIRED)
    db.execute("DELETE FROM bot_outbox WHERE job_id IN (SELECT id FROM bot_jobs WHERE expires_at<=?)", (stamp(),))


def prune(db):
    old = in_seconds(-KEPT_DAYS * 86400)
    db.execute('DELETE FROM bot_jobs WHERE created_at<? AND (message IS NULL OR created_at<?)', (old, in_seconds(-ASKED_DAYS * 86400)))
    db.execute("UPDATE bot_jobs SET body='{}',said=NULL,verdict=NULL,suggestion_id=NULL WHERE created_at<?", (old,))  # body is sealed: no compare on it
    db.execute('DELETE FROM bot_outbox WHERE created_at<?', (old,))
    db.execute('DELETE FROM bot_conversations WHERE updated_at<?', (in_seconds(-CONVERSATION_DAYS * 86400),))


def keep_only(db, fleets):
    """Everything from a Fleet this Machine is no longer in goes (fleets: the ones it is in)."""
    keep = json.dumps(sorted(fleets))
    db.execute('DELETE FROM bot_jobs WHERE fleet NOT IN (SELECT value FROM json_each(?))', (keep,))
    db.execute('DELETE FROM bot_conversations WHERE fleet NOT IN (SELECT value FROM json_each(?))', (keep,))
    db.execute('DELETE FROM bot_outbox WHERE fleet NOT IN (SELECT value FROM json_each(?))', (keep,))


def forget(db, fleets):
    """A Work Fleet's data leaves this Machine (work_removal.purge). fleets: its ids, or None for every Fleet."""
    ensure(db)
    main_chat.left(db, fleets)
    if fleets is None:
        return keep_only(db, ())
    gone = json.dumps(sorted(fleets))
    db.execute('DELETE FROM bot_jobs WHERE fleet IN (SELECT value FROM json_each(?))', (gone,))
    db.execute('DELETE FROM bot_conversations WHERE fleet IN (SELECT value FROM json_each(?))', (gone,))
    db.execute('DELETE FROM bot_outbox WHERE fleet IN (SELECT value FROM json_each(?))', (gone,))
