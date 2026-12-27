"""How often a to-do was worth it, per week, by where it came from and by what made it: for The Machine team's own eyes, in the hosted
health report once the control plane asks for it (todo_worth_report) and in `assistant activity`, so a fall shows within two weeks and says where. In December 2026 it fell for three weeks
before anyone looked.

Counted the way Learning's How it's going counts it (machine/store/profile.py _quality_of): a to-do is worth it once the owner pressed
Do it or Send or it was done, dismissed when the owner said Not needed. One that closed by itself, was merged, or was turned down by a teammate or a connected AI counts in none. A week is the one a
to-do was made in (the Machine's own days, from Monday), so its numbers move until its to-dos are decided. Eight weeks go along each time.

Whole numbers, and only names that are in this file or in kinds.py: a connector someone wrote themselves is 'other'. Never a title, a
name, an address, an account or an id."""
import datetime as dt

from machine import kinds

LAYER = 1  # counts of to-dos per week, read from a plain connection
WEEKS = 8
# A fall: the last week that ended SETTLED days ago or more (most of its to-dos are decided by then) against the BEFORE weeks before it,
# by FALL points or more, with ENOUGH decided on both sides and more than chance does with that many. The control plane looks the
# same way at hosted Machines (its cloud/todo_worth.py).
SETTLED, BEFORE, FALL, ENOUGH = 3, 4, 5, 30
COUNTS = ('made', 'worth_it', 'dismissed')
# What made it, by how its key starts; the rest came from a review of messages
MAKERS = {'syslog': 'computer_logs', 'follow-up': 'follow_up', 'meetprep': 'meeting_prep', 'promise': 'promise', 'owner': 'owner', 'ai': 'connected_ai',
          'fleet-brief': 'team_brief', 'fleet': 'fleet', 'fleet-review': 'fleet', 'opportunity': 'opportunity', 'birthday': 'birthday', 'touch': 'stay_in_touch',
          'discover': 'discovery', 'goal': 'goal', 'experiment': 'experiment', 'reorder': 'reorder', 'notes-ready': 'meeting_notes', 'care': 'responsibility'}


def maker(key, reviewed):
    """review (its keys start with the account of its messages, store/review_saves.derived_key), one of MAKERS, or other."""
    head = str(key or '').split(':')[0]
    return 'review' if reviewed else MAKERS.get(head) or ('routine' if head.startswith('routine') else 'other')


def report(db, tz, current):
    """[{'week': 'YYYY-MM-DD', 'what': 'all' | 'from:<kind>' | 'by:<maker>', 'made', 'worth_it', 'dismissed'}], the oldest week first.
    `db`: a plain sqlite3 connection to the events database."""
    if not {'suggestions', 'events', 'decisions', 'ref_suggestion_accounts'} <= {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}:
        return []
    today = dt.datetime.fromisoformat(current).astimezone(tz).date()
    first = today - dt.timedelta(days=today.weekday() + 7 * (WEEKS - 1))
    since = dt.datetime.combine(first, dt.time(), tz).astimezone(dt.timezone.utc).isoformat()
    out = {}
    for key, status, at, kind, reviewed, pressed in db.execute(
            "SELECT s.dedupe_key,s.status,s.created_at,(SELECT e.kind FROM events e WHERE e.id=json_extract(s.event_ids,'$[0]')),"
            "EXISTS(SELECT 1 FROM ref_suggestion_accounts a WHERE a.suggestion_id=s.id AND s.dedupe_key LIKE a.ref||':%'),"
            "EXISTS(SELECT 1 FROM decisions d WHERE d.suggestion_id=s.id AND d.source IN ('telegram','dashboard') AND d.choice IN ('accept','send')) "
            "FROM suggestions s WHERE s.created_at>=? AND s.created_at<=? "
            "AND NOT EXISTS(SELECT 1 FROM decisions d WHERE d.suggestion_id=s.id AND (d.id LIKE 'followed-up:%' OR d.id LIKE 'expired:%')) "
            "AND (s.status!='rejected' OR EXISTS(SELECT 1 FROM decisions d WHERE d.suggestion_id=s.id AND d.choice='reject' AND d.actor='owner'))", (since, current)):
        if kind == 'assistant.test':
            continue
        day = dt.datetime.fromisoformat(at).astimezone(tz).date()
        week = (day - dt.timedelta(days=day.weekday())).isoformat()
        for what in ('all', 'from:' + (kind if kind in kinds.KINDS else 'other'), 'by:' + maker(key, reviewed)):
            row = out.setdefault((week, what), dict.fromkeys(COUNTS, 0))
            row['made'] += 1
            row['worth_it'] += status != 'rejected' and bool(pressed or status == 'completed')
            row['dismissed'] += status == 'rejected'
    return [{'week': week, 'what': what, **row} for (week, what), row in sorted(out.items())]


def share(row):
    """Worth it in percent of the decided ones, None without any."""
    decided = row['worth_it'] + row['dismissed']
    return round(100 * row['worth_it'] / decided) if decided else None


def fell(rows, today):
    """'Worth it fell: 87% in the week of ..., 95% in the 4 before (most extra dismissals: ...)', or None. today: a date."""
    last = today - dt.timedelta(days=SETTLED)
    last -= dt.timedelta(days=last.weekday() + 7)
    earlier = [(last - dt.timedelta(days=7 * n)).isoformat() for n in range(1, BEFORE + 1)]
    one, before = {}, {}
    for r in rows:
        side = one if r['week'] == last.isoformat() else before if r['week'] in earlier else None
        if side is not None:
            good, bad = side.get(r['what'], (0, 0))
            side[r['what']] = (good + r['worth_it'], bad + r['dismissed'])
    (good, bad), (was_good, was_bad) = one.get('all', (0, 0)), before.get('all', (0, 0))
    n, was_n = good + bad, was_good + was_bad
    if min(n, was_n) < ENOUGH:
        return None
    drop, pool = was_good / was_n - good / n, (good + was_good) / (n + was_n)
    if drop * 100 < FALL or drop < 2 * (pool * (1 - pool) * (1 / n + 1 / was_n)) ** 0.5:
        return None
    extra = {}
    for what, (g, b) in one.items():
        wg, wb = before.get(what, (0, 0))
        extra[what] = b - (g + b) * (wb / (wg + wb) if wg + wb else was_bad / was_n)
    most = ', '.join(f'{w} {one[w][1]} of {sum(one[w])}' for w in sorted(extra, key=lambda w: -extra[w]) if w != 'all' and extra[w] >= 1)
    return (f'Worth it fell: {round(100 * good / n)}% in the week of {last.isoformat()}, {round(100 * was_good / was_n)}% in the {BEFORE} weeks before'
            + (f' (dismissed more than before: {most})' if most else ''))


def lines(rows, today=None):
    """The report as text for `assistant activity`: what, then per week worth it % (decided), and a fall on a line of its own."""
    weeks = sorted({r['week'] for r in rows})
    if not weeks:
        return []
    by = {(r['what'], r['week']): r for r in rows}
    out = ['', 'Worth it, per week a to-do was made in: % (decided)', ' ' * 28 + ''.join(f'{w[5:]:>10}' for w in weeks)]
    for what in sorted({r['what'] for r in rows}, key=lambda w: (w != 'all', w)):
        cells = [by.get((what, w)) for w in weeks]
        out.append(f'{what:<28}' + ''.join(f"{(str(share(c)) + '% (' + str(c['worth_it'] + c['dismissed']) + ')') if c and share(c) is not None else '-':>10}" for c in cells))
    down = fell(rows, today) if today else None
    return out + (['', down] if down else [])
