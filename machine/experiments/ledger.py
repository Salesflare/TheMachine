"""Experiments on the owner's goals: what is proposed, the owner's approval of exactly that, and stopping it.

Off by default (config `goal_experiments`): with it off nothing here runs and no table is made.

An experiment is one row: its whole design (sealed) and a digest of it, the full SHA-256. Its to-do holds only a title;
the design is read live by the to-do's own box, so nothing that acts on a to-do's prepared step (a send in chat, by
voice, from a connected AI, an automated follow-up) finds anything there. No agent works on that to-do either
(todo_kinds `no_runs`: no Do it, chat run or handoff). A design never changes: a change is a new row (`parent_id`), and
the old one is replaced.

approve() is the only way one starts. It takes the digest the owner's page showed, only from the owner's dashboard,
and checks in one transaction that the stored design still has it, that the experiment waits for approval, isn't too
old, and that its goal is active with experiments on and nothing else is measured on the same thing. Its state then
moves on, so the same approval never counts twice. STEPS lists what an approved experiment may do; anything else is
refused when it is proposed. Today that is `start`: the measuring begins. Whatever else has to happen, the owner does.

What this can't cover: a program running as the owner's own account (an ordinary Do it or handoff on a self-hosted
Machine) can act as their dashboard. Experiments never start one, and every approval leaves a line in Activity and
a notice (app.py), so one the owner didn't give shows.

    ready --approve--> running -> finished
      |                   |
      declined, replaced, expired     stopped"""
from __future__ import annotations

import datetime as dt
import hashlib
import hmac
import json
import uuid

import goals
import i18n
import message_seal
import next_actions
import responsibilities
import timeutil
from machine import feature_flags, todo_states
from machine.owner_error import OwnerError
from machine.store import decision_rows, machine_cards

FLAG = 'goal_experiments'
SCHEMA = '''
CREATE TABLE IF NOT EXISTS experiments(id TEXT PRIMARY KEY,goal_id INTEGER NOT NULL,parent_id TEXT,state TEXT NOT NULL,design TEXT NOT NULL,
  digest TEXT NOT NULL,measures TEXT NOT NULL,suggestion_id TEXT,created_at TEXT NOT NULL,approved_at TEXT,starts_at TEXT,ends_at TEXT,
  ended_at TEXT,result TEXT);
CREATE INDEX IF NOT EXISTS experiments_goal ON experiments(goal_id,created_at);
CREATE INDEX IF NOT EXISTS experiments_todo ON experiments(suggestion_id);
'''
# The floor under every guard: whatever code tries, the database itself refuses to put words, a draft, a result or work on
# an experiment's to-do. Sealing the words it has (message_seal: a blob) is not a change of them.
_OURS, _STOP = "OLD.dedupe_key>='experiment:' AND OLD.dedupe_key<'experiment;'", "BEGIN SELECT RAISE(ABORT,'an experiment''s to-do is only its own code''s to write'); END"
TRIGGERS = {
    'experiment_todo_words': "CREATE TRIGGER experiment_todo_words BEFORE UPDATE OF title,body ON suggestions WHEN " + _OURS + " AND (typeof(NEW.title)<>'blob' OR typeof(NEW.body)<>'blob') "
                             'AND EXISTS(SELECT 1 FROM experiments e WHERE e.suggestion_id=OLD.id) ' + _STOP,
    'experiment_todo_work': 'CREATE TRIGGER experiment_todo_work BEFORE UPDATE ON suggestions WHEN ' + _OURS + ' AND (NEW.next_action IS NOT NULL OR NEW.outcome IS NOT NULL '
                            "OR NEW.done_when IS NOT NULL OR NEW.awaiting IS NOT NULL OR NEW.status IN " + todo_states.sql(todo_states.TAKEN_ON) + ') ' + _STOP,
}
TODO_KEY = 'experiment:'  # + its id: the dedupe key of its to-do
READY, RUNNING, FINISHED, STOPPED = 'ready', 'running', 'finished', 'stopped'
DECLINED, REPLACED, EXPIRED = 'declined', 'replaced', 'expired'
STEPS = ('start',)
KEEP_DAYS = 14  # a proposal waits this long: its baseline and what it found grow old
DAYS = (7, 120)  # how long one may measure
DESIGN_MAX = 60_000
# What every design says, and as what. `measures` names the one thing it is judged on; two never run on the same.
FIELDS = {'title': str, 'hypothesis': str, 'evidence': list, 'change': list, 'baseline': dict, 'metric': str, 'measures': str, 'kind': str,
          'days': int, 'guardrails': list, 'stop': str, 'risks': str, 'steps': list}


def on(config):
    return feature_flags.on(config, FLAG)


def has(db):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='experiments'").fetchone())


def ensure(db):
    if has(db):
        have = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND name LIKE 'experiment_todo_%'")}
        for name, sql in TRIGGERS.items():
            if name not in have:
                db.execute(sql)
    else:
        db.executescript(SCHEMA)
        for sql in TRIGGERS.values():
            db.execute(sql)
        if message_seal.is_protected(db):
            message_seal.ensure_triggers(db)


def checked(design):
    """The design with exactly the fields it needs, or ValueError. Its steps only from STEPS."""
    if not isinstance(design, dict) or set(design) != set(FIELDS):
        raise ValueError('an experiment says all of: ' + ', '.join(FIELDS))
    for name, kind in FIELDS.items():
        if type(design[name]) is not kind or not design[name]:
            raise ValueError(f'an experiment needs its {name}')
    if design['steps'][-1] != 'start' or len(set(map(str, design['steps']))) != len(design['steps']) or any(s not in STEPS for s in design['steps']):
        raise ValueError('an experiment can’t do that')
    if not DAYS[0] <= design['days'] <= DAYS[1] or len(design['title']) > 70:
        raise ValueError('that period or title doesn’t fit')
    if len(next_actions.canonical(design)) > DESIGN_MAX:
        raise ValueError('that experiment is too long')
    return design


def digest(experiment_id, goal_id, design):
    """What an approval is of: this experiment, on this goal, with every word of its design."""
    return hashlib.sha256(next_actions.canonical([experiment_id, goal_id, design]).encode()).hexdigest()


def get(db, experiment_id):
    row = db.execute('SELECT * FROM experiments WHERE id=?', (str(experiment_id or ''),)).fetchone() if has(db) else None
    if not row:
        raise OwnerError('That experiment is gone')
    return dict(row, design=json.loads(row['design']))


def of_todo(db, suggestion_id):
    """The experiment a to-do (its proposal, or its result: a key ending in ':result') is about, or None. By the to-do's own
    key, so it holds whatever state the row is in."""
    if not has(db):
        return None
    row = db.execute('SELECT dedupe_key FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    key = str(row['dedupe_key'] or '') if row else ''
    return key[len(TODO_KEY):].partition(':')[0] if key.startswith(TODO_KEY) else None


def is_experiment(db, suggestion_id):
    return of_todo(db, suggestion_id) is not None


def todo_view(db, suggestion_id):
    """What an experiment's to-do shows (todo_kinds): the design as it is stored, with the digest its button sends back."""
    experiment_id = of_todo(db, suggestion_id)
    if not experiment_id or not has(db):
        return None
    try:
        row = get(db, experiment_id)
    except OwnerError:
        return None
    if row['suggestion_id'] != suggestion_id:  # its result's to-do: the words are the to-do's own text
        return {'id': row['id'], 'goal_id': row['goal_id'], 'state': row['state'], 'result': True}
    return {k: row[k] for k in ('id', 'goal_id', 'state', 'design', 'digest', 'starts_at', 'ends_at')}


# On a goal ---------------------------------------------------------------------------------------------------------------

def option(goal):
    """The goal's own choice: {'state': 'on' or 'paused'}, or None."""
    return json.loads(goal['experiments']) if 'experiments' in goal.keys() and goal['experiments'] else None


def looks(db):
    """The active goals with experiments on and nothing waiting or running: [(goal, option)], the one longest not looked at
    first."""
    if not has(db) or not goals.has_column(db, 'experiments'):
        return []
    out = [(dict(g), option(g)) for g in db.execute("SELECT * FROM goals WHERE status='active' AND experiments IS NOT NULL")
           if not db.execute('SELECT 1 FROM experiments WHERE goal_id=? AND state IN (?,?)', (g['id'], READY, RUNNING)).fetchone()]
    return sorted((x for x in out if x[1]['state'] == 'on'), key=lambda x: x[1].get('looked') or '')


def note(db, goal_id, **facts):
    """What a look at the goal found (`why` no proposal, when it `looked`, what it had `seen`, the tokens it `used`), kept
    with the owner's choice. Nothing when they turned it off meanwhile."""
    row = db.execute('SELECT * FROM goals WHERE id=?', (goal_id,)).fetchone()
    now = option(row) if row else None
    if now:
        goals.save_experiments(db, goal_id, {**now, **facts})


def earlier(db, measures):
    """[(topic, result)] of the topics earlier experiments on this changed."""
    rows = db.execute("SELECT design,result FROM experiments WHERE measures=? AND approved_at IS NOT NULL", (measures,)).fetchall()
    return [(page['topic'], (json.loads(r['result']) if r['result'] else {}).get('result')) for r in rows for page in json.loads(r['design'])['change']]


def set_aside(db, goal_id):
    """The goal's newest proposal when the owner set it aside (Not needed), else None."""
    row = db.execute('SELECT * FROM experiments WHERE goal_id=? ORDER BY created_at DESC,rowid DESC LIMIT 1', (goal_id,)).fetchone() if has(db) else None
    return dict(row, design=json.loads(row['design'])) if row and row['state'] == DECLINED else None


BUDGETS = ('low', 'normal', 'high')


def change(db, goal_id, op, budget=None):
    """The owner's choice for a goal: on (with how much AI it may use), pause (nothing new is thought up or approved; what runs is still measured),
    resume, or stop (all of it ends)."""
    goals.ensure_experiments(db)
    ensure(db)
    if message_seal.is_protected(db):
        message_seal.ensure_triggers(db)  # the goal's new column too
    goal = goals._row(db, goal_id)
    now = option(goal)
    if op == 'on':
        if goal['status'] != 'active':
            raise OwnerError('Choose an active goal.')
        now = {**(now or {'state': 'on'}), **({'budget': budget} if budget in BUDGETS else {})}
    elif not now or op not in ('pause', 'resume', 'stop'):
        raise OwnerError('Experiments are off for this goal.')
    else:
        now = None if op == 'stop' else dict(now, state='paused' if op == 'pause' else 'on')
    goals.save_experiments(db, goal['id'], now)
    if op == 'stop':
        end_all(db, goal['id'])
    return goal['id']


def another(db, experiment_id):
    """Not this one, think again: the proposal is set aside, and its goal is looked at anew at the next step."""
    row = get(db, experiment_id)
    if row['state'] != READY:
        raise OwnerError('That experiment isn’t waiting for your OK any more.')
    end(db, row['id'], REPLACED)
    note(db, row['goal_id'], looked=None, seen=None)


def read_result(db, experiment_id):
    """The owner read what came of it: that to-do closes."""
    row = db.execute('SELECT id FROM suggestions WHERE dedupe_key=?', (TODO_KEY + str(experiment_id) + ':result',)).fetchone()
    if row:
        close(db, row['id'], 'Read.', timeutil.stamp())


def running(db):
    return [dict(r, design=json.loads(r['design'])) for r in db.execute('SELECT * FROM experiments WHERE state=?', (RUNNING,))] if has(db) else []


def end_all(db, goal_id):
    for row in db.execute('SELECT id,state FROM experiments WHERE goal_id=? AND state IN (?,?)', (goal_id, READY, RUNNING)).fetchall():
        end(db, row['id'], STOPPED if row['state'] == RUNNING else DECLINED)


def follow(db, goal_id):
    """After the goal itself changed: one that is done or removed has no experiments going, and a removed one keeps none
    of their words."""
    if not has(db):
        return
    goal = db.execute('SELECT status FROM goals WHERE id=?', (goal_id,)).fetchone()
    if goal and goal['status'] == 'active':
        return
    end_all(db, goal_id)
    if goals.has_column(db, 'experiments'):
        goals.save_experiments(db, goal_id, None)
    if not goal or goal['status'] == 'removed':
        todos = [r[0] for r in db.execute('SELECT suggestion_id FROM experiments WHERE goal_id=?', (goal_id,))]
        db.execute('DELETE FROM experiments WHERE goal_id=?', (goal_id,))
        machine_cards.reword_gone(db, todos, i18n.t('A test for a removed goal'))


# One experiment --------------------------------------------------------------------------------------------------------

def propose(store, config, goal_id, design, parent_id=None):
    """Keep a design and make its to-do. The id, or None when its goal doesn't take one now."""
    checked(design)
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        ensure(db)
        goal = db.execute("SELECT * FROM goals WHERE id=? AND status='active'", (goal_id,)).fetchone()
        accounts = responsibilities.watched({'boundary': goal['area']}, config) if goal else []
        if not on(config) or not goal or (option(goal) or {}).get('state') != 'on' or not accounts:
            return None
        if parent_id:
            before = get(db, parent_id)
            if before['goal_id'] != goal_id or before['state'] == RUNNING:
                return None
            if before['state'] == READY:
                end(db, parent_id, REPLACED)
        experiment_id, at = 'ex_' + uuid.uuid4().hex, timeutil.stamp()
        todo = _todo(store, db, accounts[0], goal, TODO_KEY + experiment_id, design['title'], i18n.t('Nothing happens until you start it.'), at)
        db.execute('INSERT INTO experiments(id,goal_id,parent_id,state,design,digest,measures,suggestion_id,created_at) VALUES(?,?,?,?,?,?,?,?,?)',
                   (experiment_id, goal_id, parent_id, READY, json.dumps(design, ensure_ascii=False), digest(experiment_id, goal_id, design),
                    design['measures'], todo, at))
        return experiment_id


def approve(db, config, experiment_id, shown):
    """The owner's press on exactly what their page showed (its digest): the experiment starts. The caller made sure it
    is the owner's dashboard (app.py), and holds the write lock."""
    if not on(config):
        raise OwnerError('Experiments are off on this Machine')
    row = get(db, experiment_id)
    if row['state'] != READY:
        raise OwnerError('That experiment isn’t waiting for your OK any more.')
    now = timeutil.clock()
    if now > dt.datetime.fromisoformat(row['created_at']) + dt.timedelta(days=KEEP_DAYS):
        raise OwnerError('That proposal is too old. A fresh one will come.')
    stored = digest(row['id'], row['goal_id'], checked(row['design']))
    if not (hmac.compare_digest(str(shown or '').encode(), stored.encode()) and hmac.compare_digest(row['digest'], stored)):
        raise OwnerError('This proposal changed since you opened it. Read it again first.')
    if not db.execute(f"SELECT 1 FROM suggestions WHERE id=? AND status NOT IN {todo_states.sql(todo_states.CLOSED)}", (row['suggestion_id'],)).fetchone():
        raise OwnerError('That experiment isn’t waiting for your OK any more.')
    goal = db.execute("SELECT * FROM goals WHERE id=? AND status='active'", (row['goal_id'],)).fetchone()
    if not goal or (option(goal) or {}).get('state') != 'on':
        raise OwnerError('Experiments are paused or off for this goal.')
    if db.execute('SELECT 1 FROM experiments WHERE state=? AND measures=?', (RUNNING, row['measures'])).fetchone():
        raise OwnerError('Another experiment is measuring the same thing. This one can start when it ends.')
    at, ends = now.isoformat(timespec='seconds'), (now + dt.timedelta(days=row['design']['days'])).isoformat(timespec='seconds')
    if db.execute('UPDATE experiments SET state=?,approved_at=?,starts_at=?,ends_at=? WHERE id=? AND state=? AND digest=?',
                  (RUNNING, at, at, ends, row['id'], READY, stored)).rowcount != 1:
        raise OwnerError('That experiment isn’t waiting for your OK any more.')
    decision_rows.write(db, 'experiment:' + row['id'], row['suggestion_id'], 'experiment', '', 'dashboard', at, who=decision_rows.AS_NAMED)
    close(db, row['suggestion_id'], 'The test started.', at)
    return get(db, row['id'])


def end(db, experiment_id, state):
    """It ends now, in this state; its to-do closes. Only one that waits or runs."""
    row = get(db, experiment_id)
    at = timeutil.stamp()
    if row['state'] not in (READY, RUNNING):
        return False
    if not db.execute('UPDATE experiments SET state=?,ended_at=? WHERE id=? AND state=?', (state, at, row['id'], row['state'])).rowcount:
        return False
    close(db, row['suggestion_id'], 'The test was stopped.' if state == STOPPED else 'The proposal was set aside.', at)
    return True


def close(db, suggestion_id, why, at):
    if db.execute(f'SELECT 1 FROM suggestions WHERE id=? AND status NOT IN {todo_states.sql(todo_states.CLOSED)}', (suggestion_id,)).fetchone():
        machine_cards.close_by_itself(db, suggestion_id, why, at)


def moved(db, suggestion_id, to):
    """Its to-do is about to change its status, in the same transaction (todo_moves.transition). Closing it another way (Mark
    done, Not needed, by a connected AI) withdraws a proposal at that moment and never starts anything; work never begins on it."""
    if to in (todo_states.ACCEPTED, todo_states.PREPARED, todo_states.INSTRUCTIONS):
        raise OwnerError(i18n.t('Start it or set it aside on the to-do.'))
    if to in todo_states.CLOSED and has(db):
        db.execute('UPDATE experiments SET state=?,ended_at=? WHERE suggestion_id=? AND state=?', (DECLINED, timeutil.stamp(), suggestion_id, READY))


def withdraw(db, before=None):
    """Every proposal still waiting (made before `before`) expires, and its to-do closes: old ones, and all of them when the
    feature is off or a backup was put back. The caller holds the write lock."""
    if has(db):
        for row in db.execute('SELECT id FROM experiments WHERE state=? AND created_at<?', (READY, before or '~')).fetchall():
            end(db, row['id'], EXPIRED)


def restored(db):
    """A backup or another computer's data: what waited for the owner's OK then was maybe answered since. It is proposed
    again, never approved from there."""
    withdraw(db)


def step(db, config):
    """The ten-minute step's part: with the feature off nothing keeps waiting; else only what grew old goes."""
    withdraw(db, None if not on(config) else (timeutil.clock() - dt.timedelta(days=KEEP_DAYS)).isoformat(timespec='seconds'))


def finish(store, config, experiment_id, result):
    """A running experiment is over: what it told is kept, and a to-do says it. False when it was stopped meanwhile."""
    from machine.experiments import results
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        row, at = get(db, experiment_id), timeutil.stamp()
        if not db.execute('UPDATE experiments SET state=?,ended_at=?,result=? WHERE id=? AND state=?',
                          (STOPPED if result['result'] == 'harm' else FINISHED, at, json.dumps(result), row['id'], RUNNING)).rowcount:
            return False
        goal = db.execute('SELECT * FROM goals WHERE id=?', (row['goal_id'],)).fetchone()
        accounts = responsibilities.watched({'boundary': goal['area']}, config) if goal else []
        if accounts:
            _todo(store, db, accounts[0], goal, TODO_KEY + row['id'] + ':result', i18n.t('Result: {}', row['design']['title'])[:90],
                  results.sentence(row['design'], result)[:699], at)
        return True


def _todo(store, db, account, goal, key, title, body, at):
    """A to-do of the experiments' own, on a signal of its own: no review reads onto it."""
    machine_cards.machine_signal(db, account, 'goal.proposal', key, at, i18n.t('A test for one of your goals'), '', {})
    event = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account, key)).fetchone()[0]
    todo = store.suggest(key, title, body, [event], owner_step=True, _db=db, work=goal['area'] == 'work', personal=goal['area'] == 'personal')
    machine_cards.make_own(db, todo['id'])
    return todo['id']


def activity(db, limit):
    """Every approval, as a line in Activity (activity_log.register): one the owner didn't give shows there."""
    if not has(db):
        return []
    rows = db.execute('SELECT e.id,e.approved_at,e.state,e.design,d.surface,s.id todo,s.title FROM experiments e LEFT JOIN decisions d '
                      "ON d.id='experiment:'||e.id LEFT JOIN suggestions s ON s.id=e.suggestion_id WHERE e.approved_at IS NOT NULL "
                      'ORDER BY e.approved_at DESC LIMIT ?', (limit,)).fetchall()
    stopped = i18n.t('Stopped')
    return [{'id': 'agents:' + r['id'], 'kind': 'agents', 'at': r['approved_at'], 'what': i18n.t('Test started: {}', json.loads(r['design'])['title']),
             'where': None, 'outcome': 'undone' if r['state'] == STOPPED else 'done', 'status': stopped if r['state'] == STOPPED else i18n.t('Started'),
             'by': i18n.t('Approved in the to-do'), 'actor': None, 'todo': {'id': r['todo'], 'title': r['title']} if r['todo'] else None,
             'detail': None, 'withdraw': None, 'undo': None} for r in rows]
