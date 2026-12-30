"""A later run on the same to-do, without the earlier runs' starts (`later_run_short`, off by default): what the model gets of the session.

Every run but a chat's short one begins with a whole start: the rules, the to-do and its messages as they are now. The newest one
says all that an older one said, so in the runs before it their starts are a short marker, with what the owner said there, and a long
result of a call that only looked something up is one line. What the runs answered, what the owner said while they worked, and every
call that may have changed or sent something, with its result, stay word for word. From the newest whole start on nothing changes: a
chat's run gets the same beginning as the run before it, from the provider's cache.

Only what is sent: runtime_items keeps all of it. It goes by what is kept and nothing else, so each question of a run, also after a
restart, begins the same."""
from __future__ import annotations

import logging

from machine import feature_flags
from machine.engine import gate, sessions, tools
from machine.engine.tools import policy
from machine.runs import preparation_state, run_record

LOG = logging.getLogger('personal-assistant')
FLAG = 'later_run_short'
# What only a whole start says (preparation.preparation_prompt), never a chat's (chat_prompt); tests/test_engine_later.py holds them to it
WHOLE = ('This is a preparation task, not a signal-review task', 'This timer is not a new approval: do not send, submit or make changes.')
LONG = 600  # characters of a lookup's result that stay
# The last part: with all it had read in view, a run saw that a number typed in a form came from nowhere. Without, it took it for checked, and sent it
START = ('(Here began an earlier run on this to-do. Its start is left out: the newest one, further down, has everything as it is now.{} What it looked up is left out too, so a detail it typed or wrote '
         'below may have been a guess, or a stand-in. Before anything goes out with one, find where it comes from, here or by looking again; when you find nothing, it is missing: ask for it.)')
SAID = ' What the owner said for that run, word for word:\n{}\n'
LOOKED = '[Left out: what this earlier lookup found ({} characters). It changed nothing. Look again if you need it.]'


def whole(item):
    """Whether this item is a run's whole start."""
    return item.get('type') == 'message' and item.get('role') == 'user' and any(words in str(item.get('text')) for words in WHOLE)


def only_looked(name, arguments):
    """Whether a call can't have changed anything, whatever is switched on by now. One nobody knows may have."""
    try:
        params = gate.parsed(arguments)
    except gate.Refused:
        return False
    name = policy.plain_name(name)
    if name == gate.NAME:
        return params.get('action') in preparation_state.READ_ACTIONS[name] or preparation_state.only_looks(name, params)
    return tools.only_looks(name, params)


def owner_said(db, run):
    if not run_record._has(db):
        return ''
    return '\n'.join(r[0] for r in db.execute("SELECT text FROM run_turns WHERE run_id=? AND role='owner' AND text IS NOT NULL ORDER BY n", (run,)))


def items(config, connect, rows, job, message):
    """The session's items for the model. rows: [(run id, item)], all that is kept; message: what goes to it now, this run's start
    when nothing of it is kept yet."""
    plain = [item for _, item in rows]
    if not feature_flags.on(config, FLAG) or not run_record.on(config):  # without that record nobody knows what the owner said
        return plain
    first = {}
    for at, (run, _) in enumerate(rows):
        first.setdefault(run, at)
    starts = [run for run, at in first.items() if whole(plain[at])]
    newest = job if job not in first and whole({'type': 'message', 'role': 'user', 'text': message}) else starts[-1] if starts else None
    until = first.get(newest, len(rows)) if newest else 0
    if not until:
        return plain
    looked = {item['id'] for item in plain[:until] if item.get('type') == 'call' and only_looked(item.get('name'), item.get('arguments'))}
    out = []
    with connect() as db:
        for at, (run, item) in enumerate(rows[:until]):
            item = {k: v for k, v in item.items() if k not in ('counted', 'by')}  # the model counted the session with all of it
            if at == first[run] and item.get('type') == 'message' and item.get('role') == 'user' and sessions.BEFORE not in str(item.get('text')):
                # BEFORE: it also holds what was said in OpenClaw, and nothing else in the session does
                said = owner_said(db, run)
                item = {**item, 'text': START.format(SAID.format(said) if said else '')}
            elif item.get('type') == 'result' and item.get('call') in looked and len(str(item.get('output'))) > LONG:
                item = {**item, 'output': LOOKED.format(len(str(item['output'])))}
            out.append(item)
    out += plain[until:]
    before, after = (sum(len(str(i.get('text') or i.get('output') or i.get('arguments') or '')) for i in of) for of in (plain, out))
    LOG.info('engine later run short job=%s characters=%s to=%s', job, before, after)
    return out
