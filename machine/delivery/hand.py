"""He raises his hand (flag robot_invites; the rule is notify.invites): a to-do's notification as an invitation into Chat, in the
bubble of the robot on the one computer in use, in place of the notification.

Never both, and never neither. While his hand is offered the notification itself stays queued (deliver.deliver_one): the robot says it
showed it, and then nothing buzzes elsewhere; or it doesn't in WAIT seconds (the app gone, asleep, locked, presenting, another
computer), and the notification goes its usual way. What he says is asked at showing, as any notification's (app_notice), so it is
never older than the to-do. What is kept is one row of notify_prefs, ids and times only: a restart in the middle changes nothing.

Two kinds of robot ask (desk_look). One that knows hands (hand=1) says whether somebody touched the computer since its last look
(there=1), and names a hand as got only once somebody was there to see it. One from before them shows it as any bubble and can't tell
whether anybody sees it: it only gets what wouldn't have buzzed at all, so nothing can be missed by it."""
import datetime as dt
import json
import secrets

from machine import action_basis, notify, security_levels, todo_states
from machine.cards import blocker_questions
from machine.delivery import desk
from machine.text import body_after_title, code_text, first_sentence
import next_actions

FLAG = 'robot_invites'
KEY = '_hands'  # its row in notify_prefs
SHOW = 60     # seconds a robot from before hands is offered one: it shows it some seconds after its look
WAIT = 90     # seconds until the notification goes its usual way
UP = 120      # seconds his hand counts as up once shown, unless it was answered
LINK = 86400  # seconds the to-do's own link opens Chat, for a robot from before hands
FRESH = 600   # seconds a hand still answers for the notification it was offered for
# What a run is asked with the flag on (machine/app/preparation.py), kept in its outcome (machine/app/card_actions.py)
NOTHING = ("- Add nothing:true when the work came to nothing worth telling the owner about: you looked and found nothing, nothing changed, or it "
           "couldn't be done and there is no question for them. Leave it out when there is an answer, a choice, a draft or a result.\n")
KEPT = 12     # hands kept: a day's, and the last ones for HANDS_LEFT


def _read(db):
    notify.ensure(db)
    row = db.execute('SELECT value FROM notify_prefs WHERE key=?', (KEY,)).fetchone()
    return json.loads(row[0]) if row else {'rest': 0, 'hands': []}


def _write(db, kept):
    kept['hands'] = kept['hands'][-KEPT:]
    notify._stamp(db, KEY, json.dumps(kept))


def _lock(db):
    if not db.in_transaction:
        db.execute('BEGIN IMMEDIATE')  # a robot's look and the delivery may both change it


def _going(hand, at):
    """Offered, and a robot may still show it."""
    return hand['state'] == 'offered' and at - hand['at'] < WAIT and not desk.quiet(hand['desk']) and not notify.active()


def waiting(db, clock=notify.wall):
    """The to-do whose hand is offered now: its notification waits for that."""
    return next((h['todo'] for h in _read(db)['hands'] if _going(h, clock())), None)


def asked(db, todo):
    """Whether the owner asked for the work that is ready or stuck, by what its last run rests on (action_basis)."""
    row = db.execute('SELECT decision_id,action_id FROM preparations WHERE suggestion_id=?', (todo,)).fetchone()
    return bool(row) and action_basis.from_decision(db, row['decision_id'], row['action_id'], todo)['kind'] not in ('ahead', 'none')


def says(row, strip=lambda text: text):
    """The one sentence: the question it waits with, or the finding, from the result that is there. '' when there is neither."""
    if row.get('preparation_status') == 'blocked':
        found = blocker_questions(row.get('preparation_questions'))
        return first_sentence(found[0]['question']) if found and not row.get('preparation_error') else ''
    if row.get('status') != todo_states.PREPARED:
        return ''
    try:
        outcome = json.loads(row.get('outcome') or '{}') or {}
        needs = str(outcome.get('needs') or '').strip()
    except (TypeError, ValueError, AttributeError):
        outcome, needs = {}, ''
    if outcome.get('nothing'):  # the run's own word: it looked, and there is nothing to tell (NOTHING)
        return ''
    return first_sentence(needs if needs.endswith(('?', '？', '؟')) else body_after_title(row['title'], strip(row.get('body') or '')))


def _left(db, hand):
    """Shown, and nobody did anything with it: not opened, and no decision on that to-do since."""
    if hand.get('answered'):
        return False
    return not db.execute('SELECT 1 FROM decisions WHERE suggestion_id=? AND created_at>? AND source IN (SELECT value FROM json_each(?)) LIMIT 1',
                          (hand['todo'], dt.datetime.fromtimestamp(hand['at'], dt.timezone.utc).isoformat(), json.dumps(notify.OWNER_SOURCES))).fetchone()


def before(db, row, *, goes, calm, said, day, talking, clock=notify.wall):
    """What happens to this to-do's notification, in the delivery's own transaction: 'wait' (his hand is offered just now), 'up' (he
    raised it: nothing else buzzes) or '' (its usual way). goes: a notification may go (every check of today); calm: it would only have been
    quiet."""
    kept, at = _read(db), clock()
    run = (db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (row['id'],)).fetchone() or [None])[0]
    mine = next((h for h in kept['hands'] if h['todo'] == row['id'] and h['state'] in ('offered', 'shown')), None)
    if mine:  # how it went
        up = mine['state'] == 'shown'
        mine['state'] = 'up' if up else 'missed'
        _write(db, kept)
        if mine['run'] == run and at - mine['at'] < FRESH:  # else a newer result, or back from a snooze: a notification of its own
            return 'up' if up else ''
    robot = desk.for_hand(db, calm, clock) if goes and said else None
    if not robot:
        return ''
    shown = [h for h in kept['hands'] if h['state'] in ('shown', 'up')]
    last = shown[-notify.HANDS_LEFT:]
    if len(last) == notify.HANDS_LEFT and all(at - h['at'] >= UP and _left(db, h) for h in last):
        kept['rest'] = last[-1]['at'] + notify.HANDS_REST
        for h in last:  # counted once: after the rest it starts anew
            h['answered'] = True
        _write(db, kept)
    if not notify.invites({'goes': goes, 'asked': asked(db, row['id']), 'why': row['_why'], 'says': said, 'talking': talking(),
                           'up': any(at - h['at'] < UP and not h.get('answered') for h in kept['hands'] if h['state'] != 'missed'),
                           'today': sum(h['day'] == day for h in shown), 'rests': at < kept['rest']}):
        return ''
    # Just away from the dashboard: as a push, a minute after
    kept['hands'].append({'key': secrets.token_hex(4), 'todo': row['id'], 'desk': robot[0], 'knows': robot[1], 'day': day, 'run': run, 'state': 'offered',
                          'at': max(at, notify.last_seen() + notify.AWAY_GRACE)})
    _write(db, kept)
    return 'wait'


def look(db, ident, got, clock=notify.wall):
    """A robot looked: the hand it is offered, [{'key', 'id', 'kind': 'hand', 'snooze': []}]. got: the keys of what it showed."""
    at = clock()
    hand = next((h for h in _read(db)['hands'] if h['desk'] == ident and h['state'] == 'offered'), None)
    if not hand:
        return []
    if hand['key'] in got:
        _set(db, hand['key'], state='shown')
        return []
    if at < hand['at'] or not _going(hand, at) or not hand['knows'] and at - hand['at'] >= SHOW:
        return []
    return [{'key': hand['key'], 'id': hand['todo'], 'kind': 'hand', 'snooze': []}]


def _set(db, key, **to):
    _lock(db)
    kept = _read(db)
    for h in kept['hands']:
        if h['key'] == key:
            h.update(to)
    _write(db, kept)


def words(db, row, strip, text):
    """What he says for this to-do now (the one sentence, and the to-do's title under it), or None: then his hand isn't raised for it."""
    hand = next((h for h in _read(db)['hands'] if h['todo'] == row['id'] and h['state'] in ('offered', 'shown', 'up')), None)
    if not hand:
        return None
    said = says(row, strip) if text and row['status'] not in todo_states.CLOSED_OR_SNOOZED else ''
    if said:
        return said, code_text(row['title'])
    if hand['state'] == 'offered':
        _set(db, hand['key'], state='missed')
    return None


def opened_since(db, since):
    """The to-dos opened by his hand since then (an ISO time): the next morning summary doesn't tell them again."""
    at = dt.datetime.fromisoformat(since).timestamp()
    return {h['todo'] for h in _read(db)['hands'] if h.get('opened', 0) >= at}


def opened(db, todo, clock=notify.wall):
    """Show me was pressed, or its link opened."""
    for h in _read(db)['hands']:
        if h['todo'] == todo and h['state'] in ('offered', 'shown', 'up') and not h.get('answered'):
            _set(db, h['key'], answered=True, opened=clock(), state='shown' if h['state'] == 'offered' else h['state'])  # seen, whatever its robot says later


def linked(db, clock=notify.wall):
    """The to-do whose own link opens Chat: a robot from before hands has no other link for its Show me."""
    return next((h['todo'] for h in reversed(_read(db)['hands']) if h['state'] in ('offered', 'shown', 'up') and not h['knows']
                 and not h.get('answered') and clock() - h['at'] < LINK), None)
