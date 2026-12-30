"""What The Machine keeps itself, for a page (machine/knowledge/living_pages.py): the owner's boards with who moves through their stages, their
projects, to-dos, goals and routines, with page_kept's people, organizations, birthdays, promises, meetings and documents. The first place a page looks: plain code reads it from the database each time the
page is shown, so it is live and costs no model.

Each source has the shape of a service in page_figures.connected (living_pages.sources adds them). Its numbers are counts over the page's days (`count`), next to as many
days before when it was kept that long, so they go in a row of numbers, never in a chart; its tables are read only when they are shown.
A stage change is known from project_moves, by when it happened; who stands where, and since when, is as the board itself says."""
import datetime as dt
import functools
import json

import timeutil
from i18n import t
from machine import todo_states
from machine.knowledge import page_kept
from machine.graph import core as graph
from machine.routines import core as routines
from machine.routines import goals
from machine.store import done_tally

BOARD, OWN = 'board', 'own'  # how their ids start: board/3/stages, own/todos/weeks
MOST = 12  # the model picks from the boards changed last, and the ones on the page (page_shape.outline)
KEPT_DAYS = 730


LATEST = ("SELECT b.*,(SELECT max(coalesce(p.stage_at,p.created_at)) FROM projects p WHERE p.board_id=b.id) lately FROM boards b "
          'ORDER BY coalesce(lately,b.created_at) DESC')


def latest(db):
    """The source of the board that changed last, if there is one."""
    return {f'{BOARD}/{r["id"]}' for r in db.execute(LATEST + ' LIMIT 1')}


def connected(app, db, wanted=None):
    """{id: source}. wanted: only the ones a page uses (their ids); None is all there is, to pick from."""
    out = {}
    for row in db.execute(LATEST).fetchall():
        sid = f'{BOARD}/{row["id"]}'
        if wanted is None or sid in wanted:
            out[sid] = dict(board(db, row), quiet=len(out) >= MOST)
    for sid, make in {f'{OWN}/projects': projects, f'{OWN}/todos': todos, f'{OWN}/goals': goal_list, f'{OWN}/routines': routine_list}.items():
        found = make(app, db, sid + '/') if wanted is None or sid in wanted else None
        if found:
            out[sid] = dict(found, id=sid, service=OWN, state='ok', updated=None, since=None, first=None, last=None)
    for sid, found in page_kept.connected(app, db, wanted).items():
        out[sid] = dict(found, id=sid, service=OWN, state='ok', updated=None, since=None, first=None, last=None)
    return out


def board_names(db):
    """[{id, name}] of every board, for the page's picker."""
    return [dict(id=f'{BOARD}/{r["id"]}', name=r['name']) for r in db.execute('SELECT id,name FROM boards ORDER BY is_default DESC,id')]


def today():
    return timeutil.clock(timeutil.local_tz()).date()


def day_of(at):
    return timeutil.local_day(at).isoformat()


def link(node, text):
    """A cell that opens what it names."""
    return dict(to=node, text=text)


def counting(days_seen, known_from):
    """count(days) of [(day, what)]: (how many different ones in the last days, today included; the same in as many days before,
    None when it wasn't kept that long)."""
    def count(days):
        end, parts = today(), []
        for _ in range(2):
            first = end - dt.timedelta(days=days)
            parts.append(len({what for day, what in days_seen if first.isoformat() < day <= end.isoformat()}))
            end = first
        return parts[0], parts[1] if known_from and known_from <= (end + dt.timedelta(days=1)).isoformat() else None
    return count


def standing(number):
    """count(days) of something that is so now, whatever the period."""
    return lambda days: (number, None)


def tile(name, count, good=''):
    return dict(name=name, unit='', good=good, series={}, count=count)


def within(day, days):
    return day > (today() - dt.timedelta(days=days)).isoformat()


# --- boards ---------------------------------------------------------------------------------------------------------------

def board(db, row):
    prefix, names = f'{BOARD}/{row["id"]}/', graph.stage_names(row)
    listed = [s for s in json.loads(row['stages'])]
    main = [s['name'] for s in listed if not s.get('side')] or names
    last, now = main[-1], timeutil.now()
    everyone = {p['id']: p for p in db.execute('SELECT id,name,stage,stage_at,created_at,closed_at,outcome,value,close_date FROM projects WHERE board_id=? AND merged_into IS NULL', (row['id'],))}
    here = [dict(id=p['id'], name=p['name'], stage=p['stage'] if p['stage'] in names else names[0], days=timeutil.days_since(p['stage_at'] or p['created_at'], now),
                 value=p['value'], outcome=p['outcome'], close_date=p['close_date'], at=p['stage_at']) for p in everyone.values() if not p['closed_at']]
    steps, was = [], {}
    for m in db.execute('SELECT m.project_id,m.stage,m.at,p.name FROM project_moves m JOIN projects p ON p.id=m.project_id '
                        'WHERE coalesce(m.board_id,p.board_id)=? AND p.merged_into IS NULL ORDER BY m.at,m.id', (row['id'],)):
        before = was.get(m['project_id'])
        if m['stage'] != before:
            steps.append(dict(id=m['project_id'], name=m['name'], was=before, to=m['stage'], day=day_of(m['at'])))
            was[m['project_id']] = m['stage']
    known = steps[0]['day'] if steps else None
    came = {s['id']: s['day'] for s in reversed(steps) if s['was'] is None}
    ended = [s for s in steps if s['to'] == last]
    was_stalled = any(s['to'] == graph.STALLED for s in steps) or any(p['stage'] == graph.STALLED for p in here)
    counted = lambda found: counting([(s['day'], s['id']) for s in found], known)  # noqa: E731
    still = lambda days: sorted((p for p in here if p['days'] >= days and p['stage'] not in (last, graph.STALLED)), key=lambda p: -p['days'])  # noqa: E731
    node = lambda p: link(f'project:{p["id"]}', p['name'])  # noqa: E731

    valued = any(p['value'] is not None for p in here)
    worth = lambda i: '' if everyone[i]['value'] is None else dict(money=everyone[i]['value'])  # noqa: E731

    def stages(days):
        return [[name, str(sum(p['stage'] == name for p in here)), average([p['days'] for p in here if p['stage'] == name])] for name in names if name != graph.STALLED or was_stalled]

    metrics = {
        'now': tile(t('On the board now'), standing(len(here))),
        'moved': tile(t('Moved to another stage'), counted([s for s in steps if s['was'] is not None]), 'up'),
        'new': tile(t('New on the board'), counted([s for s in steps if s['was'] is None]), 'up'),
        'reached': tile(t('Reached {}', last), counted(ended), 'up'),
        'still': tile(t('Didn’t move'), lambda days: (len(still(days)), None)),
    }
    tables = {
        'stages': dict(name=t('Projects per stage'), columns=[t('Stage'), t('Projects now'), t('Days there, average')], rows=stages, top=12, fixed=True),
        'each': dict(name=t('Where each project is'), columns=[t('Project'), t('Stage'), t('Since')], fixed=True,
                     rows=lambda days: [[node(p), p['stage'], day_of(p['at']) if p['at'] else ''] for p in sorted(here, key=lambda p: (names.index(p['stage']), -p['days']))]),
        'moves': dict(name=t('Who moved'), columns=[t('Project'), t('Move'), t('When')],
                      rows=lambda days: [[node(s), f'{s["was"] or t("New")} → {s["to"]}', s['day']] for s in reversed(steps) if within(s['day'], days)]),
        'still': dict(name=t('Who didn’t move'), columns=[t('Project'), t('Stage'), t('Days there')], rows=lambda days: [[node(p), p['stage'], str(p['days'])] for p in still(days)]),
        'reached': dict(name=t('Who reached {}', last), columns=[t('Project'), t('When'), t('Value') if valued else t('Days it took')],
                        rows=lambda days: [[node(s), s['day'], worth(s['id']) if valued else str((dt.date.fromisoformat(s['day']) - dt.date.fromisoformat(came[s['id']])).days) if came.get(s['id'], s['day']) != s['day'] else '']
                                           for s in reversed(ended) if within(s['day'], days)]),
    }
    if valued:  # drawn by the board's own Pipeline box, which does the sums
        tables['value'] = dict(name=t('Pipeline value'), columns=[], rows=lambda days: [], fixed=True, pipeline=dict(
            stages=listed + ([dict(name=graph.STALLED, side=True)] if row['side'] else []), projects=[{k: p[k] for k in ('value', 'outcome', 'stage', 'close_date', 'at')} for p in here]))
        tables['worth'] = dict(name=t('What each project is worth'), columns=[t('Project'), t('Stage'), t('Value')], fixed=True,
                               rows=lambda days: [[node(p), p['stage'], '' if p['value'] is None else dict(money=p['value'])] for p in sorted(here, key=lambda p: -(p['value'] or 0))])
    return dict(id=f'{BOARD}/{row["id"]}', service=BOARD, name=row['name'], own='', state='ok', updated=None, since=None, first=known, last=None,
                about=' · '.join(filter(None, [row['about'], ' > '.join(main)]))[:300],
                metrics={prefix + k: m for k, m in metrics.items()}, tables={prefix + k: v for k, v in tables.items()})


def average(days):
    return str(round(sum(days) / len(days))) if days else ''


# --- the rest -------------------------------------------------------------------------------------------------------------

def later(app, read):
    """The rows of a table, read with a connection of its own when it is shown, once."""
    @functools.lru_cache(8)
    def rows(days):
        with app.store.connect() as db:
            return read(db, days)
    return rows


def last_messages(db):
    """{project: when its last message was}. With many messages on projects the index of all messages is read through, a tenth of their size: each of those messages looked
    up on its own is a read from the disk at another place."""
    links, newest = db.execute('SELECT (SELECT count(*) FROM event_projects),(SELECT max(id) FROM events)').fetchone()
    events = 'events e INDEXED BY events_account_time CROSS JOIN event_projects x' if links * 50 > (newest or 0) else 'event_projects x CROSS JOIN events e'
    return {r[0]: r[1] for r in db.execute(f'SELECT x.project_id,max(e.occurred_at) FROM {events} ON x.event_id=e.id WHERE e.occurred_at<=? '
                                           'AND e.id NOT IN (SELECT id FROM events WHERE deleted=1) GROUP BY x.project_id', (timeutil.now(),))}


def projects(app, db, prefix):
    if not db.execute('SELECT 1 FROM projects WHERE closed_at IS NULL AND merged_into IS NULL LIMIT 1').fetchone():
        return None

    def still(db, days):
        now, ends, out = timeutil.now(), {}, []
        for b in db.execute('SELECT id,stages FROM boards'):
            main = [s['name'] for s in json.loads(b['stages']) if not s.get('side')]
            ends[b['id']] = main[-1:]
        for r in db.execute('SELECT id,name,stage,board_id,stage_at,created_at FROM projects WHERE closed_at IS NULL AND merged_into IS NULL AND board_id IS NOT NULL ORDER BY coalesce(stage_at,created_at)'):
            there = timeutil.days_since(r['stage_at'] or r['created_at'], now)
            if there >= days and r['stage'] not in (*ends.get(r['board_id'], ()), graph.STALLED):
                out.append([link(f'project:{r["id"]}', r['name']), r['stage'], str(there)])
        return out

    def rows(db, days):
        lasts = last_messages(db)
        listed = db.execute('SELECT p.id,p.name,b.name board,p.stage FROM projects p LEFT JOIN boards b ON b.id=p.board_id WHERE p.closed_at IS NULL AND p.merged_into IS NULL ORDER BY p.id').fetchall()
        return [[link(f'project:{r["id"]}', r['name']), f'{r["board"]}: {r["stage"]}' if r['board'] else '', day_of(lasts[r['id']]) if r['id'] in lasts else '']
                for r in sorted(listed, key=lambda r: lasts.get(r['id'], ''), reverse=True)]
    return dict(name=t('Projects'), own='', metrics={}, tables={prefix + 'open': dict(
        name=t('Open projects'), columns=[t('Project'), t('Stage'), t('Last message')], rows=later(app, rows), fixed=True),
        prefix + 'still': dict(name=t('Projects that didn’t move, on all boards'), columns=[t('Project'), t('Stage'), t('Days there')], rows=later(app, still))})


def area(side):
    return {'work': t('Work'), 'personal': t('Personal')}.get(side, '')


def todos(app, db, prefix):
    first = db.execute('SELECT min(created_at) FROM suggestions').fetchone()[0]
    if not first:
        return None
    since = (timeutil.clock() - dt.timedelta(days=KEPT_DAYS)).isoformat()
    made = [(day_of(at), i) for i, at in enumerate(json.loads(db.execute('SELECT json_group_array(created_at) FROM suggestions WHERE created_at>=?', (since,)).fetchone()[0]))]
    done = [(day_of(at), i) for i, (at, _) in enumerate(done_tally.owner_dones(db, since))]
    waiting = db.execute('SELECT count(*) FROM suggestions WHERE status IN (SELECT value FROM json_each(?))', (json.dumps(todo_states.WAITING_ON_OWNER),)).fetchone()[0]

    def rows(db, days):
        return [[link(f'card:{r["id"]}', r['title']), day_of(r['created_at'])] for r in db.execute(
            'SELECT id,title,created_at FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) ORDER BY created_at', (json.dumps(todo_states.WAITING_ON_OWNER),))]
    return dict(name=t('To-dos'), own='', metrics={
        prefix + 'made': tile(t('To-dos made'), counting(made, day_of(first))), prefix + 'done': tile(t('To-dos you finished'), counting(done, day_of(first)), 'up'),
        prefix + 'waiting': tile(t('Waiting for you'), standing(waiting))}, tables={
        prefix + 'weeks': dict(name=t('To-dos per week'), columns=[t('Week of'), t('Made'), t('You finished')], rows=lambda days: weekly(days, [(d, 1) for d, _ in made], [(d, 1) for d, _ in done])),
        prefix + 'waiting': dict(name=t('Waiting for you'), columns=[t('To-do'), t('Since')], rows=later(app, rows), fixed=True)})


def weekly(days, *series):
    """[Monday, what each series adds up to that week], newest first, over the weeks the days touch. A series: [(day, number)]."""
    monday, out = today() - dt.timedelta(days=today().weekday()), []
    while monday + dt.timedelta(days=6) > today() - dt.timedelta(days=days):
        week = monday.isoformat(), (monday + dt.timedelta(days=6)).isoformat()
        out.append([week[0], *(f'{sum(n for day, n in s if week[0] <= day <= week[1]):,.0f}' for s in series)])
        monday -= dt.timedelta(days=7)
    return out


def goal_list(app, db, prefix):
    items = goals.view(db)['items']
    return items and dict(name=t('Goals'), own='', metrics={}, tables={prefix + 'all': dict(
        name=t('Goals'), columns=[t('Goal'), t('Area'), t('Reached')], rows=lambda days: [[g['text'], area(g['area']), day_of(g['done_at']) if g['done_at'] else ''] for g in items], fixed=True)})


def routine_list(app, db, prefix):
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='routines'").fetchone():
        return None
    found = db.execute("SELECT id,name,state,next_due FROM routines WHERE state IN ('on','paused') ORDER BY name").fetchall()
    rows = [[r['name'], day_of(at) if (at := routines.last_run(db, r['id'])) else '', t('Paused') if r['state'] == 'paused' else day_of(r['next_due']) if r['next_due'] else ''] for r in found]
    return rows and dict(name=t('Routines'), own='', metrics={}, tables={prefix + 'all': dict(
        name=t('Routines'), columns=[t('Routine'), t('Last run'), t('Next run')], rows=lambda days: rows, fixed=True)})
