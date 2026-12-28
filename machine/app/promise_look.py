"""A second look at each promise a review recorded (flag promise_look): about half of them wait on the other person first
("I'll book once you choose") or were never promised. The small model reads each new one once, and only where it says no
does the better model read it too; both must say no (machine/prompts/promise_look.py, measured in evals/promise-look).

One set aside is closed with the reason in its note (promise_log SET_ASIDE): it is in To-dos, Promises, Set aside, where
Put back opens it again for good. Whatever goes wrong, no such model on this AI, no room, no answer, one that can't be read,
the promise stays as it is. It runs once a minute beside the reviews (promise_step), long before a promise is checked."""
import datetime as dt
import json
import threading
import time

import chat_model
import i18n
import model_service
from machine import feature_flags, model_reply, owner_name
from machine.config import LOG
from machine.prompts.promise_look import promise_look_answer, promise_look_prompt
from machine.store import ahead_budget, judged_words, message_view
from machine.store.conversation import conversation_ids, event_anchor
from machine.store.promise_aside import SET_ASIDE
from machine.store.promises import promise_logged, promise_who_named, set_promise_aside
from machine.store.review import own_message
from machine.store.voices import OWN_KINDS
from models import small_model
from timeutil import local_day_text, local_tz, now

FIRST, THEN = 'gpt-6-luna', 'gpt-6.1-terra'  # the pair evals/promise-look measured
SECONDS = 60
HOURS = 24  # how old a promise may be: what no model could read by then stays
AT_ONCE = 10  # promises read in one go
RETRY = 1800  # seconds after a turn that got no answer
BEFORE, AFTER = 6, 2  # messages of the conversation shown around the one with the promise
NOTE_MAX = 200


def pair(app):
    """(the small model, how much it thinks, the better one) on the owner's own AI; None when it doesn't have both."""
    small = small_model(app.config)
    if not small:
        return None
    provider, _, name = small[0].rpartition('/')
    better = f'{provider}/{THEN}'
    if name != FIRST or not chat_model.allowed(app.config, better):
        return None
    return (*small, better)


def waiting(db, skip=lambda promise_id: False):
    """The promises to look at: open, new, from a message, and untouched since: one the owner or a later message moved,
    reopened or agreed to stays theirs. skip: left out (their turns gave no answer)."""
    since = (dt.datetime.fromisoformat(now()) - dt.timedelta(hours=HOURS)).isoformat()
    rows = db.execute(
        "SELECT p.* FROM promises p JOIN events e ON e.id=p.event_id WHERE p.status='open' AND p.together=0 AND p.refund IS NULL AND p.created_at>=? AND e.deleted=0 "
        "AND e.kind IN (SELECT value FROM json_each(?)) AND NOT EXISTS (SELECT 1 FROM promise_log l WHERE l.promise_id=p.id AND l.kind NOT IN ('twin','checked')) "
        'ORDER BY p.id', (since, json.dumps(list(OWN_KINDS)))).fetchall()
    return [dict(r) for r in rows if not skip(r['id'])][:AT_ONCE]


def prompt(app, db, promise):
    """What the models read of one promise: its conversation around the message it was read from."""
    anchor, ids = event_anchor(db, [promise['event_id']]), [promise['event_id']]
    if anchor:
        ids += [r['id'] for r in conversation_ids(db, anchor, 'before')[:BEFORE]] + [r['id'] for r in conversation_ids(db, anchor, 'after')[:AFTER]]
    said = []
    for r in db.execute('SELECT id,kind,occurred_at,title,body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at,id', (json.dumps(ids),)):
        meta = json.loads(r['metadata'] or '{}')
        who = 'the owner' if own_message(dict(r), app.store.owner_user_ids) else message_view.sender_name(r['kind'], meta) or 'someone else'
        at = dt.datetime.fromisoformat(r['occurred_at']).astimezone(local_tz())
        said.append((f'{at:%Y-%m-%d %H:%M}', who, judged_words.words(r['kind'], meta, r['title'], r['body']), r['id'] == promise['event_id']))
    return promise_look_prompt(owner_name.full_name(app.config), local_day_text(now()), said, promise_who_named(db, promise), i18n.language_name())


def ask(app, text, model, thinking=None):
    """(True keep, False drop or None unclear, the reason)."""
    given = app.__dict__.get('promise_look_turn')  # tests: (prompt, model)
    return promise_look_answer(given(text, model) if given else
                               model_service.run(app.config, text, model, thinking, timeout=SECONDS, purpose='promise_look'))


def today(db):
    """(looked at, set aside) since midnight."""
    start = dt.datetime.fromisoformat(now()).astimezone(local_tz()).replace(hour=0, minute=0, second=0, microsecond=0).astimezone(dt.timezone.utc).isoformat()
    n = dict(db.execute('SELECT kind,count(*) FROM promise_log WHERE at>=? AND kind IN (?,?) GROUP BY kind', (start, 'looked', SET_ASIDE)).fetchall())
    aside = n.get(SET_ASIDE, 0)
    return n.get('looked', 0) + aside, aside


def look(app, promises, models):
    """Each promise read by the small model, and by the better one where that says drop. Stops at a turn without an answer."""
    small, thinking, better = models
    counts = dict.fromkeys(('kept', 'aside', 'unclear'), 0)
    failed = ''
    for p in promises:
        try:
            with app.store.connect() as db:
                text = prompt(app, db, p)
            keep, why = ask(app, text, small, thinking)
            if keep is False:
                keep, why = ask(app, text, better)
        except Exception as error:  # noqa: BLE001 - no answer: this one and the rest stay, asked again later
            failed = type(error).__name__
            model_reply.waiting(app, 'promise-look').failed([p['id']], error)
            app._promise_look_retry = time.monotonic() + RETRY
            break
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if keep is False and set_promise_aside(db, p, why[:NOTE_MAX] or i18n.t('Not a promise yet')):
                counts['aside'] += 1
                continue
            counts['unclear' if keep is None else 'kept'] += 1
            promise_logged(db, p['id'], 'looked')
    with app.store.connect() as db:
        looked, aside = today(db)
    LOG.info('promise look kept=%d aside=%d unclear=%d error=%s today=%d aside_today=%d', counts['kept'], counts['aside'], counts['unclear'], failed or '-', looked, aside)
    return counts['aside']


def step(app):
    """Once a minute: the new promises looked at, in a thread of their own."""
    if not feature_flags.on(app.config, 'promise_look') or time.monotonic() < getattr(app, '_promise_look_retry', 0):
        return
    thread = getattr(app, '_promise_look_thread', None)
    if thread and thread.is_alive():
        return
    wait = model_reply.waiting(app, 'promise-look')
    if wait.resting():
        return
    with app.store.connect() as db:
        promises = waiting(db, wait.spent)
    if not promises:
        return
    if app.__dict__.get('promise_look_turn'):  # tests: in line
        look(app, promises, (FIRST, None, THEN))
        return
    models = pair(app)
    if not models or not ahead_budget.better_room(getattr(app, 'included_budget_seen', (None, None))[1], time.time()) or app.background_pause(job='promise-look'):
        return
    app._promise_look_thread = threading.Thread(target=look, args=(app, promises, models), name='promise-look', daemon=True)
    app._promise_look_thread.start()
