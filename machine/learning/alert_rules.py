"""What the owner said about an alert holds for the next one (2026-12). A problem in the computer's own logs becomes a to-do without a
review, so "no to-do for these" was learned, and two more came the day after.

The review that makes a fact of the owner's note on such a to-do also says which alerts it is about: the kind of problem
(system_logs' kinds), the unit or any, and whether one that stays broken still counts (machine/prompts/batch_review.py ALERT_NOTES).
Kept beside the fact (learning_state, 'alert_rule:<fact id>'), and matched by plain code when an alert comes up
(Store.system_log_cards): no model call then. Forgetting the fact ends it, bringing it back brings it back."""
import json

from machine import system_logs
from machine.learning import loop

KEY = 'alert_rule:'
KINDS = ('crashed', *system_logs.RANK, 'hyprland_config')
ANY = 'any'


def of_decision(db, decision_id):
    """What the alert's to-do that a note is on was about ({'kind', 'name', 'unit', ...}), else None."""
    row = db.execute("SELECT e.metadata FROM decisions d JOIN suggestions s ON s.id=d.suggestion_id JOIN events e ON e.id=json_extract(s.event_ids,'$[0]') "
                     "WHERE d.id=? AND s.origin='machine' AND e.kind='machine.system_log'", (str(decision_id or ''),)).fetchone()
    try:
        found = json.loads(row[0] or '{}') if row else None
    except ValueError:
        return None
    return found if isinstance(found, dict) and found.get('kind') in KINDS else None


def named(found):
    return str(found.get('unit') or found.get('program') or found.get('name') or '')


def save(db, fact_id, decision_id, given):
    """Keep which alerts a fact is about. Only from a note on an alert's own to-do, and only its kind and its unit or any: a
    review can't end other alerts with it. Whether it was kept."""
    found = of_decision(db, decision_id)
    if not found or not isinstance(given, dict) or given.get('kind') != found['kind'] or given.get('unit') not in (named(found), ANY):
        return False
    loop.state_set(db, KEY + str(int(fact_id)), json.dumps({'kind': found['kind'], 'unit': given['unit'], 'still_broken': given.get('still_broken') is not False}))
    return True


def sort_once(db, limit=3):
    """[(fact id, text, what its alert was about)] of facts made from such a note before these were kept: the next review that
    runs anyway says which alerts they are about, once ('none' is an answer too)."""
    loop.ensure(db)
    rows = db.execute("SELECT f.id,f.text,f.decision_id FROM facts f JOIN decisions d ON d.id=f.decision_id JOIN suggestions s ON s.id=d.suggestion_id "
                      "WHERE f.removed_at IS NULL AND s.origin='machine' AND s.dedupe_key>='syslog:' AND s.dedupe_key<'syslog;' "
                      "AND NOT EXISTS(SELECT 1 FROM learning_state l WHERE l.key=?||f.id) ORDER BY f.id DESC LIMIT ?", (KEY, limit)).fetchall()
    return [(r[0], r[1], found) for r in rows if (found := of_decision(db, r[2]))]


def sort(db, fact_id, given):
    """The review's answer for one of sort_once: kept, or that it is about none."""
    row = db.execute('SELECT decision_id FROM facts WHERE id=? AND removed_at IS NULL', (int(fact_id),)).fetchone()
    if not row or not of_decision(db, row[0]):
        return False
    done = save(db, fact_id, row[0], given)
    if not done:
        loop.state_set(db, KEY + str(int(fact_id)), json.dumps({'kind': None}))
    return done


def current(db, fact_id):
    """The fact as it stands now: itself, or the one it was condensed into; None when it was forgotten."""
    for _ in range(20):
        row = db.execute('SELECT removed_at,merged_into FROM facts WHERE id=?', (fact_id,)).fetchone()
        if not row or not row[0]:
            return fact_id if row else None
        into = str(row[1] or '')
        if not into.startswith('fact:'):
            return None
        fact_id = int(into[5:])
    return None


def covers(db, finding):
    """The id of the current fact that says this problem gets no to-do, else None. One with still_broken (as kept unless the
    owner said not even then) never covers a unit that is down now."""
    loop.ensure(db)
    for key, value in db.execute("SELECT key,value FROM learning_state WHERE key>=? AND key<? ORDER BY key", (KEY, KEY[:-1] + ';')).fetchall():
        rule = json.loads(value)
        if rule['kind'] == finding['kind'] and rule['unit'] in (named(finding), ANY) and not (rule['still_broken'] and finding.get('down')):
            fact = current(db, int(key[len(KEY):]))
            if fact:
                return fact
    return None
