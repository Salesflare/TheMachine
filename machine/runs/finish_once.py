"""An approved last step (kind finish: Submit, Book, Pay...) goes out once, also when a run on it ended without saving what happened.

A run can time out, hit a usage limit or be cut off after its click and before its result is saved. What it did is read from its
own calls (preparation_calls), never from what it said:
- unsure(): a run since the approval used a tool that may have changed something, so its outcome is unknown. The next run
  checks first (machine/app/preparation.py), whoever starts it.
- alone(): that next run was going to start by itself, with nobody having pressed anything since. It doesn't: the to-do stops and
  asks them to look."""
import json

from machine.runs import preparation_state

STOPPED = 'This was cut off in the middle of its last step, and I can’t see whether that step went through. Check it before you tap Try again.'
DETAILS = 'A run on the approved last step ended without a result after it had used the browser or another tool that can change something, so it isn’t repeated by itself.'
# Tools and browser steps that change nothing outside. Any other one, also one not known here, may have been the step itself
READS = ('assistant_signals', 'read', 'write', 'edit', 'web_search', 'web_fetch', 'memory_search', 'memory_get', 'service_lookup', 'owner_notes', 'own_records', 'pdf',
         'view_image', 'image', 'wait', 'process', 'skills_read', 'skills_search', 'tool_search', 'tool_describe', 'browser_route')
LOOKS = ('open', 'navigate', 'snapshot', 'screenshot', 'pdf', 'console', 'status', 'start', 'stop', 'profiles', 'tabs', 'focus', 'close')


def _changes(tool, params):
    if tool == 'browser':
        params = preparation_state.decoded(params)
        return not isinstance(params, dict) or params.get('action') not in LOOKS
    return tool not in READS


def _acted(db, suggestion_id, since, job_id):
    """Whether another run of this to-do that began since then used a tool that may have changed something."""
    return any(_changes(tool, params) for tool, params in db.execute(
        'SELECT c.tool,c.params FROM preparation_calls c JOIN preparation_runs r USING(job_id) WHERE r.suggestion_id=? AND r.job_id!=? AND r.started_at>=?',
        (suggestion_id, job_id, since)))


def _approved(db, action_id):
    """Since when what its runs did isn't known: the approval, or a later result that says nothing was submitted."""
    row = db.execute('SELECT a.payload,a.created_at,d.created_at FROM action_jobs a LEFT JOIN decisions d ON d.id=a.approval_id WHERE a.id=?', (action_id,)).fetchone()
    result = json.loads(row[0]).get('finish_result') or {}
    return max(row[2] or row[1], result.get('at') or '' if result.get('state') == 'not_performed' else '')


def unsure(db, job):
    return _acted(db, job['suggestion_id'], _approved(db, job['action_id']), job['job_id'])


def alone(db, job):
    asked = db.execute('SELECT p.created_at FROM preparations p JOIN decisions d ON d.id=p.decision_id WHERE p.job_id=?', (job['job_id'],)).fetchone()
    return _acted(db, job['suggestion_id'], asked[0] if asked else _approved(db, job['action_id']), job['job_id'])
