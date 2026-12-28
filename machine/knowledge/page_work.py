"""The work on a page (machine/knowledge/living_pages.py): what has to be found in the owner's messages takes the time it needs. It is
kept with the page (`work`), so closing the page, a restart or an update never loses it. One page at a time, as a run of our own
engine that only reads (kind 'page') and hands over one table at a time; a table is on the page as soon as it is ready.

A block that waits has `wait`. What a run gives for it is checked here before it is shown: every row names the messages it comes
from, they must be there and be the owner's to see on a page (a row goes when they all are gone), and every number in the row must be in them, or be a count of
messages The Machine does itself. What isn't is left out, and what couldn't be found is said on the page (`missing`).

work: {job, say, state, at, tries, until, asked, looked, doing, new}. state: 'waiting' (for another page, or the plan's limit: `until`), 'running',
or 'part': it ended with blocks that still wait, and Go on carries on with those. new: sentences the run has not read yet.
Without our engine, or with a model it can't ask, the tables are read one by one in plain code (living_pages.look_up)."""
import datetime as dt
import json
import logging
import re
import threading
import uuid
from email.utils import parseaddr

import timeutil
from i18n import t
from machine import kinds
from machine import said_dates
from machine.graph import describe
from machine.knowledge import living_pages, note_pages, page_fill
from machine.knowledge import page_shape as shape
from machine.people.follow_ups import READ_CHANNELS
from machine.routines import triggers as routine_triggers
from machine.search import newest
from machine.store import events as event_store
from machine.store import steering
from machine.store.review import own_message

LOG = logging.getLogger('personal-assistant')
_steps = threading.Lock()
KIND = 'page'
TOKENS = (40_000, 60_000)  # of one run, in and out: from the first it only saves, at the second it ends
MOST = 1500   # seconds before a run is stopped, more than its own limit
TRIES = 3     # starts of the same work that failed on the way
NO_FURTHER = ('runtime_timeout', 'runtime_aborted', 'review_not_finished')  # it had its time and chance: the owner says whether it goes on
AGAIN = 60    # seconds before the next of them
OLD = 86_400  # a table is read again when its page is opened and it is older
CLOSEST = 6   # messages whose conversations and senders are looked at too (around)
SENDER_DAYS = 400
ROWS, RESTS = 150, 5  # of a table (a page shows the first 30), and the messages kept with each row
COLUMNS, SHORT = 3, 60  # as many as a phone shows side by side; characters of what wasn't found
GIVEN = 14_000  # characters of messages a run begins with
LOOKS = 2  # searches before a run may say that nothing is there
JOINED = re.compile(r'(?:[^;\n]{2,60};\s*){2,}|(?:[^\W\d_][\w.’\'-]{0,40}(?: [^\W\d_][\w.’\'-]{0,40}){0,3}, ){3,}')  # a list of names in one cell
GONE = 'This page’s work is over. End this turn.'
SAVE_NOW = 'You have read enough for this page. Save now what you have, and say in missing what you could not find.'


# --- what is kept ----------------------------------------------------------------------------------------------------------

def waits(page):
    return [b for b in page.get('blocks') or () if b.get('wait')]


def active(page):
    return (page.get('work') or {}).get('state') in ('waiting', 'running')


def pages(db):
    """Every page with work that isn't over, as {id, title, ...} without its numbers."""
    for row in note_pages.living_all(db):
        kept = json.loads(row['data'] or '{}')
        if active(kept):
            yield dict(kept, id=note_pages.node_id(row['id']), title=row['title'], changed=row['updated_at'])


def of_job(db, job):
    return next((p for p in pages(db) if job and p['work'].get('job') == job), None)


def update(app, node, change, stamp=False):
    """The page changed by change(page), in one transaction; what change returned. stamp: it counts as changed for the list."""
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        row = note_pages.living(db, note_pages.parse_id(node))
        if not row:
            return None
        page = dict(json.loads(row['data'] or '{}'), id=node, title=row['title'], changed=row['updated_at'])
        got = change(page)
        note_pages.save_living(db, row['id'], page['title'], {k: v for k, v in page.items() if k not in ('id', 'title', 'changed')},
                               timeutil.now() if stamp else row['updated_at'])
        return got


def pending(app, op, near=True, service=None, new=True):
    """A sentence's `find` as a block that waits to be filled. service: one that isn't connected, for what to say when nothing is there."""
    talks, records = living_pages.talks(app), living_pages.figures.RECORDS
    return dict(EMPTY if new else {}, find=shape.line(op['find'], 300), terms=shape.strings(list(dict.fromkeys(op['terms'] if isinstance(op.get('terms'), list) else ())), 48, 60), wait=True, near=near, missing='', want=[shape.plain_head(c.rstrip(' ?')) for c in shape.strings(op.get('columns'), COLUMNS, 40)], replied_in=next((shape.plain_head(c.rstrip(' ?')) for c in shape.strings(op.get('columns'), COLUMNS, 40)[1:] if str(op.get('replied') or '').rstrip(' ?').casefold() == c.rstrip(' ?').casefold()), ''),
                **{'from': [s for s in shape.strings(op.get('from'), 4, 40) if s in records or s in talks]},
                **({'service': service} if service else {}),
                **({'language': shape.line(op['language'], 30)} if isinstance(op.get('language'), str) and op['language'].strip() else {}))


EMPTY = dict(columns=[], rows=[], sources=[], mark='', at='', unsure=False, read=None)


# --- started, told more, stopped, gone on with --------------------------------------------------------------------------------

def wanted(page, say):
    """The page has blocks that wait: work for them. True when a run that is busy hears of it, for the caller to tell it."""
    if not waits(page):
        return False
    work = page.get('work') or {}
    if work.get('quiet'):
        work['quiet'] = None  # now they wait for it
    if work.get('state') == 'running' and work.get('job'):
        work['new'] = [*(work.get('new') or []), dict(id=uuid.uuid4().hex, text=say)]
        return True
    if not active(page):  # read by hand just now (by_hand), it sees by itself what came with this
        page['work'] = dict(state='waiting', say=say, at=timeutil.now(), asked=work.get('asked') or [], looked=work.get('looked') or [], tries=0)
    page['work']['asked'] = [*page['work']['asked'], say][-5:]
    return False


def tell(app, node):
    """A run that is busy hears what the owner said since. One that can't be told (steering.hears) begins again: what is filled stays."""
    with app.store.connect() as db:
        page = next((p for p in pages(db) if p['id'] == node), None)
        job = page and page['work'].get('job')
        hears = bool(job) and steering.hears(db, app.config, job)
    loop = app.own_loop()
    if job and hears and loop:
        return loop.tell_runs()
    if job:
        stop_run(app, job)

        def again(page):
            if (page.get('work') or {}).get('job') == job:
                said = [n['text'] for n in page['work'].get('new') or ()]
                page['work'].update(state='waiting', job=None, new=[], tries=0, asked=[*page['work']['asked'], *said][-5:])
        update(app, node, again)
    go(app)


def go(app):
    """The next step of the work, in a thread of its own; one that is asked for while a step runs follows on it."""
    app.__dict__['_page_again'] = True

    def steps(key):
        while app.__dict__.get('_page_again') and _steps.acquire(blocking=False):  # one at a time: whoever has it goes round again
            try:
                while app.__dict__.pop('_page_again', False):
                    step(app)
            finally:
                _steps.release()
    app.routine_spawn(steps, 'page-work')


def stop(app, node):
    """The owner's Stop: what is filled stays, and the rest can be gone on with."""
    job = []

    def stopped(page):
        if active(page):
            job.append(page['work'].get('job'))
            page['work'].update(state='part', why='stopped', job=None, new=[], doing=None)
    update(app, node, stopped)
    if job and job[0]:
        stop_run(app, job[0])
    go(app)  # another page may have waited for this one


def stop_run(app, job):
    if loop := app.own_loop():
        loop.halt(job)
    app.preparation_gateway({'action': 'stop', 'kind': KIND, 'job_id': job, 'probe': True})


def go_on(app, node):
    def again(page):
        for block in page['blocks']:
            if block.get('missing') and not block.get('rows'):
                block.update(wait=True, missing='', deep=True)  # looked at already: now a run that searches further
        if waits(page) and not active(page):
            work = page.get('work') or {}
            page['work'] = dict(state='waiting', say=work.get('say') or page['title'], at=timeutil.now(), asked=work.get('asked') or [], looked=work.get('looked') or [], tries=0)
    update(app, node, again)
    go(app)


def opened(app, page):
    """The owner opened this page: its tables older than a day are read again when their messages changed. Never for a page nobody opens."""
    now = timeutil.clock().timestamp()
    age = lambda b: now - dt.datetime.fromisoformat(str(b.get('looked') or b['at']).replace('Z', '+00:00')).timestamp()
    old = [b['key'] for b in page['blocks'] if b.get('find') and b.get('at') and not b.get('wait') and b.get('terms') is not None and age(b) > OLD]
    if old and not active(page):
        app.routine_spawn(lambda key: look_again(app, page['id'], old), 'page-old:' + page['id'])
    return bool(old)


def look_again(app, node, keys):
    with app.store.connect() as db:
        row = note_pages.living(db, note_pages.parse_id(node))
        blocks = {b['key']: b for b in json.loads(row['data'] or '{}').get('blocks') or ()} if row else {}
    moved = {k for k in keys if k in blocks and living_pages.evidence(app, blocks[k])[1] != blocks[k].get('mark')}

    def again(page):
        for block in page['blocks']:
            if block['key'] in keys:
                block['looked'] = timeutil.now()
                if block['key'] in moved and not active(page):
                    block['wait'] = 'again'
        if waits(page) and not active(page):
            page['work'] = dict(state='waiting', say=page['title'], at=timeutil.now(), asked=[], looked=[], tries=0, quiet=True)
    update(app, node, again)
    if moved:
        go(app)


# --- the steps ---------------------------------------------------------------------------------------------------------------

def step(app):
    """What runs is looked at, what ended is settled, and the page that waits longest is begun. Safe to call at any time."""
    with app.store.connect() as db:
        found = list(pages(db))
    busy = False
    for page in found:
        if page['work']['state'] == 'running':
            busy = settle(app, page) or busy
    if busy:
        return
    with app.store.connect() as db:
        now = timeutil.clock().timestamp()
        ready = sorted((p for p in pages(db) if p['work']['state'] == 'waiting' and (p['work'].get('until') or 0) <= now), key=lambda p: p['work']['at'])
    if ready:
        begin(app, ready[0])


def begin(app, page):
    node, work = page['id'], page['work']
    if not waits(page):
        return over(app, node)
    held = app.background_pause(owner=not work.get('quiet'), job=KIND)
    if held:
        until = held.get('until') if isinstance(held, dict) else None
        return update(app, node, lambda p: p['work'].update(why='limit', until=max(until or 0, timeutil.clock().timestamp() + 300)))
    job = uuid.uuid4().hex

    def begun(page):
        if (page.get('work') or {}).get('state') == 'waiting':
            page['work'].update(state='running', job=job, began=timeutil.now(), why=None, until=None, new=[], doing=None)
            return dict(page, work=dict(page['work']))
    if not (page := update(app, node, begun)):
        return None  # stopped meanwhile
    if living_pages.page_look.is_one(page):  # a new page, looked up in steps
        return ask_run(app, node, job, {'action': 'start', 'kind': living_pages.page_look.KIND, 'background': False, 'job_id': job, 'message': living_pages.page_look.start(app, page), **app.page_looker()})
    page_fill.fill(app, page, job)
    with app.store.connect() as db:
        page = of_job(db, job)
    if not page:
        return None  # stopped, or everything on it is over
    if not waits(page) and not page['work'].get('new'):
        return over(app, node)
    message = start(app, page)
    model = getattr(app, 'background_override', lambda kind: None)(KIND)  # never a larger one than background work gets
    request = {'action': 'start', 'kind': KIND, 'background': bool(work.get('quiet')), 'job_id': job, 'message': message, **(dict(zip(('provider', 'model'), model)) if model else {})}
    loop = app.own_loop()
    if not loop or not loop.takes(request):
        return by_hand(app, page)
    with app.store.connect() as db:
        if not of_job(db, job):
            return None  # stopped, or begun again with what they said, while this was looked up
    ask_run(app, node, job, request)


def ask_run(app, node, job, request):
    receipt = app.preparation_gateway(request)
    if receipt.get('status') != 'admitted':
        failed(app, node, job, receipt)


def settle(app, page):
    """Whether this page's run still goes. One that ended is settled."""
    work = page['work']
    if not work.get('job'):  # read in plain code by a step that ended with the app
        update(app, page['id'], lambda p: p['work'].update(state='waiting'))
        return False
    age = timeutil.clock().timestamp() - dt.datetime.fromisoformat(work['began'].replace('Z', '+00:00')).timestamp()
    receipt = app.preparation_gateway({'action': 'stop' if age > MOST else 'status', 'kind': living_pages.page_look.KIND if living_pages.page_look.is_one(page) else KIND, 'job_id': work['job'], 'probe': True})
    if receipt.get('status') in ('pending', 'admitted', 'unavailable') and age < 2 * MOST:
        return True
    failed(app, page['id'], work['job'], receipt)
    return False


def failed(app, node, job, receipt):
    """This run is over, well or not. Blocks that still wait: once more by itself when it was cut off, else for Go on."""
    error, clock = receipt.get('error') if receipt.get('status') != 'ok' else None, timeutil.clock().timestamp()
    if error in NO_FURTHER:
        error = None

    def ended(page):
        work = page.get('work') or {}
        if work.get('job') != job:
            return None
        said = [n['text'] for n in work.get('new') or ()]
        if not waits(page):
            return 'over'
        work.update(job=None, new=[], doing=None, asked=[*work['asked'], *said][-5:])
        if said:  # said when it had just ended
            work.update(state='waiting')
        elif error in ('usage_limited', 'rate_limited'):
            work.update(state='waiting', why='limit', until=max(receipt.get('retry_at') or 0, clock + 300))
        elif error and work['tries'] + 1 < TRIES:
            work.update(state='waiting', tries=work['tries'] + 1, until=clock + AGAIN)
        else:
            return partly(page, 'failed' if error else 'more')
        return work['state']
    state = update(app, node, ended)
    LOG.info('page work ended state=%s status=%s error=%s', state, receipt.get('status'), error)
    if state == 'over':
        over(app, node)
    elif state == 'part':
        done(app, node)
    elif state == 'waiting':
        app.__dict__['_page_again'] = True


def partly(page, why):
    """It ended with blocks that still wait. Tables only looked at again by themselves stay as they were, and nobody has to hear of it."""
    if page['work'].get('quiet'):
        for block in waits(page):
            block['wait'] = None
        page['work'] = None
        return None
    page['work'].update(state='part', why=why, job=None, new=[], doing=None)
    return 'part'


def over(app, node):
    """Everything is filled, or said to be missing. Before a page says that nothing was found, what The Machine keeps itself is looked at."""
    living_pages.kept_instead(app, node)

    def ended(page):
        work = page.get('work') or {}
        page['work'] = None
        only = page['blocks'][0] if len(page['blocks']) == 1 else {}
        if only.get('service') and only.get('missing') and not only.get('rows'):  # nothing without that service: it fills in once that is connected
            page.update(blocks=[], wants=dict(say=work.get('say') or only['find'], why='connect', service=only['service'], name=only.get('service_name') or only['service']))
        return work.get('quiet')
    if not update(app, node, ended, stamp=True):
        done(app, node)


def done(app, node):
    """The owner hears of it only when they aren't looking at the page."""
    seen = app.__dict__.get('_page_seen', {}).get(node, 0)
    if timeutil.clock().timestamp() - seen > 30 and (tell_owner := getattr(app, 'page_ready', None)):
        tell_owner(node)


def by_hand(app, page):
    """The blocks that wait, each read with one question to the small model, in this step's own thread."""
    node, known = page['id'], shape.name_words((), [w for said in page['work']['asked'] for w in said.split()[1:]])
    update(app, node, lambda p: p['work'].update(job=None, new=[]))
    for block in waits(page):
        update(app, node, lambda p: p['work'].update(doing=dict(do='search', what=block.get('title') or block['find'])))
        slow, found = False, None
        try:
            found = living_pages.look_up(app, living_pages.model(app, 120), dict(block, op='find'), before=block if block.get('wait') == 'again' else None, near=block.get('near', True), known=known)
        except living_pages.Slow:
            slow = True

        def fill(page):
            here = next((b for b in page['blocks'] if b['key'] == block['key'] and b.get('find') == block['find'] and b.get('wait')), None)
            if not here or slow:  # stopped meanwhile: what was found still comes
                return
            if found:
                here.pop('rests', None)
                here.pop('unsure', None)
                here.update({k: v for k, v in found.items() if k != 'title'})
                filled(page, here, found['title'])
            elif here.get('wait') == 'again':
                here.update(wait=None)
            else:
                nothing(here, here.get('title') or here['find'])
        update(app, node, fill, stamp=True)

    def ended(page):
        if (page.get('work') or {}).get('state') != 'running':
            return None
        if any((b['key'], b['find']) not in tried for b in waits(page)):  # asked for meanwhile
            page['work'].update(state='waiting', doing=None)
            app.__dict__['_page_again'] = True
            return None
        return partly(page, 'more') if waits(page) else 'over'
    tried = {(b['key'], b['find']) for b in waits(page)}
    state = update(app, node, ended)
    if state:
        (over if state == 'over' else done)(app, node)


def filled(page, block, title):
    """This block has what it waited for; what it came in place of goes. title: its name with the names in its messages as they are."""
    if block.pop('called', None) == block['title']:  # unless the owner named it since
        block['title'] = title
    block.update(wait=None, looked=None)
    for k in ('given', 'was', 'deep'):
        block.pop(k, None)
    instead = block.pop('instead', None) or ()
    page['blocks'] = [b for b in page['blocks'] if b['key'] not in instead]


def read_of(rows):
    """The messages a table's rows rest on (looked in, for one that found nothing), for the line under it: how many, and from which month to which. Counted here, never
    by a model. other: notes or meetings are among them."""
    days = sorted(local(r).date().isoformat()[:7] for r in rows)
    return dict(n=len(days), first=days[0], last=days[-1], other=any(r['kind'] not in READ_CHANNELS for r in rows)) if days else None


def nothing(block, missing, read=None):
    """Nothing was found for this block: it says so. One that showed something else before shows that again; what it was to come in place of stays."""
    was = block.pop('was', None)
    block.pop('instead', None)
    block.update(was if was and block.get('rows') else dict(EMPTY, read=read), wait=None, missing=(block.get('title') or block.get('find') or missing)[:SHORT + 20])


# --- what a run is told ---------------------------------------------------------------------------------------------------------

def asks(block):
    """One block that waits, as a run is told of it."""
    return {k: v for k, v in dict(block=block['key'], title=block.get('title'), find=block['find'], words=block.get('terms'), where=block.get('from'),
                                  language=block.get('language'), columns=block.get('columns') if block['wait'] == 'again' else None).items() if v}


def around(app, block, messages, most):
    """The second look, in plain code and in no language: what else is in the conversations of the messages that fit best, and what else the
    same people sent. An answer rarely repeats the subject, and the next booking or invoice can be in another language."""
    have, found = {m['id'] for m in messages}, []
    with app.store.connect() as db:
        rows = visible(app, db, [m['id'] for m in messages[:CLOSEST]])
        since, asked = (timeutil.clock() - dt.timedelta(days=SENDER_DAYS)).isoformat(), set()
        for row in (rows[m['id']] for m in messages[:CLOSEST] if m['id'] in rows):
            beside = [i for side in ('after', 'before') for i in event_store.conversation_ids(db, row, '0000', '9999', 6, side=side)]
            beside = {i: r for i, r in visible(app, db, beside).items() if routine_triggers.thread_key(r) == routine_triggers.thread_key(row)}  # a channel holds many
            address = parseaddr(str((row['metadata'] or {}).get('from') or ''))[1].casefold()
            who = (row['account_id'], row['kind'], address)
            theirs = '@' in address and who not in asked and not own_message(row, app.store.owner_user_ids)  # to or from the owner is nearly everything
            asked.add(who)
            found.append([*sorted(beside, key=lambda i: abs(local(beside[i]) - local(row)))[:4], *(newest.first_ids(db, [row['account_id']], [row['kind']], 4, after=since, who=address) if theirs else ())])
        order = [i for i in dict.fromkeys(i for at in range(8) for ids in found for i in ids[at:at + 1]) if i not in have][:2 * most]  # of each a few
        more = visible(app, db, order)
    return [living_pages.brief(more[i], block) for i in order if i in more][:most]


def start(app, page):
    """What a run begins with: the owner's words, the tables to fill, and for each the messages plain code finds for it, so most
    pages need no search at all."""
    blocks, given, ids = waits(page), {}, {}
    for block in blocks[:4]:
        near = living_pages.by_meaning(app, block) if block.get('near', True) else ()
        messages, _ = living_pages.evidence(app, block, near, most=60)
        most, room = 24 // min(len(blocks), 4), GIVEN // min(len(blocks), 4)
        for n, m in enumerate(messages):  # short ones, like wishes, all fit: a list is only whole when all of them were read
            room -= len(m['title']) + len(m['body']) + 80
            if room < 0:
                break
            most = max(most, n + 1)
        ids[block['key']] = []
        for m in [*messages[:most], *around(app, block, messages, min(most, 24) // 2)]:
            given.setdefault(m['id'], m)
            ids[block['key']].append(m['id'])

    def note(page):
        for b in page['blocks']:
            if b['key'] in ids:
                b['given'] = ids[b['key']]
    update(app, page['id'], note)
    work = page['work']
    return '\n'.join(x for x in [
        'Fill the tables of the owner’s page that wait. What they said, oldest first: ' + json.dumps(work['asked'] or [work['say']], ensure_ascii=False),
        'PAGE ' + json.dumps(dict(title=page['title'], days=page['days'], has=[b.get('title') for b in page['blocks'] if not b.get('wait') and b.get('title')]), ensure_ascii=False),
        'TABLES ' + json.dumps([asks(b) for b in blocks], ensure_ascii=False),
        f'TODAY {timeutil.clock(timeutil.local_tz()):%A %Y-%m-%d}. Accounts: ' + ', '.join(a['id'] for a in app.config['accounts'] if living_pages.names.account_service(a) != 'browser'),
        'Searched before, for the same tables: ' + json.dumps(work['looked'][-12:], ensure_ascii=False) if work.get('looked') else '',
        'FOUND (messages, notes and meetings that may hold it; id is what a row’s from names; sender is often the firm, shop or hotel it is about; a longer one is cut):\n' + json.dumps(list(given.values()), ensure_ascii=False) if given else
        'Nothing was found with the words above: try other words.',
    ] if x)


# As machine/store/steering.py for a to-do's run (machine/engine/runner.py `talk`): the same questions, asked of the page's own work

def waiting(db, job):
    page = of_job(db, job)
    return [(n['id'], n['text']) for n in page['work'].get('new') or ()] if page else []


def words(app, job, text):
    with app.store.connect() as db:
        page = of_job(db, job)
    return ('The owner says this now, while you work on their page. It goes before what they said earlier: ' + json.dumps(text, ensure_ascii=False)
            + '\nThe tables that wait now; any other is done or no longer wanted: ' + json.dumps([asks(b) for b in waits(page)] if page else [], ensure_ascii=False))


def read(db, job, ident):
    """The run read this sentence. False: its page's work is over."""
    page = of_job(db, job)
    if not page:
        return False
    work = page['work']
    said = [n['text'] for n in work['new'] if n['id'] == ident]
    work.update(new=[n for n in work['new'] if n['id'] != ident], asked=[*work['asked'], *said][-5:])
    note_pages.save_living(db, note_pages.parse_id(page['id']), page['title'], {k: v for k, v in page.items() if k not in ('id', 'title', 'changed')}, page['changed'])
    return True


# --- what a run gives ------------------------------------------------------------------------------------------------------------

def doing(app, job, args):
    """The line on the page of what happens now, from the run's own call; and what it searched for, for a next run."""
    with app.store.connect() as db:
        page = of_job(db, job)
    if not page:
        return
    what = ' '.join(str(args.get('query') or args.get('words') or args.get('person') or '').split())[:80]

    def note(page):
        if active(page) and page['work'].get('job') == job:
            page['work']['doing'] = dict(do='search', what=what) if what else dict(do='read', what='')
            if what and what not in page['work']['looked']:
                page['work']['looked'] = [*page['work']['looked'], what][-20:]
    update(app, page['id'], note)


def visible(app, db, ids):
    """{id: message} of those that may be on a page: the owner's accounts, today's rules, and never a page they visited."""
    accounts = [a['id'] for a in app.config['accounts'] if living_pages.names.account_service(a) != 'browser']
    withheld = event_store.message_check(db, app.config)
    rows = app.store.events(accounts, event_ids=ids, search_db=db) if ids and accounts else []
    return {r['id']: r for r in rows if r['kind'] not in kinds.BROWSING and not withheld(r)}


def save(app, args):
    """One table of the run's page (page_save): its rows, or what is missing. The answer names the rows left out and why."""
    job = str(args.get('_page_run') or '')
    key, given, missing = args.get('block'), args.get('rows') or [], ' '.join(str(args.get('missing') or '').split())
    if not isinstance(given, list) or not (given or missing):
        raise ValueError('Give rows, or say in missing what could not be found')
    columns = [shape.plain_head(c) for c in shape.strings(args.get('columns'), 6, 60)]
    if given and not 2 <= len(columns) <= COLUMNS:
        raise ValueError(f'columns: 2 or {COLUMNS} short names, the first for what each row is about. Leave out what they did not ask for')
    ids, replied = {i for row in given if isinstance(row, dict) for i in numbers_in(row)}, [i for i in range(len(columns)) if any(isinstance(row, dict) and has_answer(row, i) for row in given)]
    with app.store.connect() as db:
        page = of_job(db, job)
        if not page:
            raise ValueError(GONE)
        block = next((b for b in page['blocks'] if b['key'] == key), {})
        if not given and block.get('find') and not args.get('_page_more') and len(page['work'].get('looked') or ()) < LOOKS:
            told = update(app, page['id'], lambda p: next((b.update(refused=b.get('refused', 0) + 1) or b['refused'] for b in p['blocks'] if b['key'] == key), 9))
            if told <= LOOKS:  # then it is taken as it is: a run that won't look further must end
                raise ValueError('Search first: at least two times, with other words, also in the other languages their messages are in, and with the names of firms or people that send such messages')
        read = visible(app, db, [*sorted(ids)[:400], *sorted({*whole(args.get('_page_ids')), *whole(block.get('given'))} - ids)[:600]])
        there = {i: dict(r, answered=answered(app, db, r)) if replied else r for i, r in read.items() if i in ids}
    own = {living_pages.sender(r).split('<')[0].strip().casefold() for r in there.values() if own_message(r, app.store.owner_user_ids)} - {''}
    rows, rests_on, left_out, rested = [], [], [], set()  # rested: every message a kept row rests on, more than are kept with it
    for n, row in enumerate(given[:ROWS]):
        try:
            cells, rests = checked(row, len(columns), there, args.get('_page_soft'))
            named(cells[0], [there[i] for i in rests], own)
            if any(JOINED.search(c + ', ') for c in cells):
                raise ValueError('one row for each name, never a list of them in a cell')
        except ValueError as error:
            left_out.append(dict(row=n + 1, why=str(error)))
            continue
        if cells not in rows:
            rows.append(cells)
            rests_on.append(rests[:RESTS])
            rested.update(rests)
    rows = one_way(rows)
    if given:
        missing = asked_for(missing, page)
    if re.search(r'\d', missing) and not figures_of(missing) <= figures_of(json.dumps([b.get('find') for b in page['blocks']])):
        raise ValueError('missing says only what could not be found, without numbers')

    def fill(page):
        if (page.get('work') or {}).get('job') != job:
            raise ValueError(GONE)
        if page['work'].get('new'):
            raise ValueError(steering.READ_FIRST)
        block = next((b for b in page['blocks'] if b['key'] == key), None)
        if not block or not block.get('find'):
            left = [b['key'] for b in waits(page)]
            raise ValueError(f'No table {str(key)[:20]} waits. Waiting: {", ".join(left) or "none, so end this turn"}.')
        if rows:
            known = shape.name_words([r['body'] for r in there.values()], [*(living_pages.sender(r).split('<')[0] for r in there.values()), *(w for said in page['work']['asked'] for w in said.split()[1:])])
            keep = block.get('columns') if block.get('wait') == 'again' and len(block['columns']) == len(columns) else None
            block.pop('beside', None)
            block.update(columns=keep or [shape.sentence(c, block.get('language', ''), known) for c in columns], rows=rows, rests=rests_on, sources=list(dict.fromkeys(i for ids in rests_on for i in ids)),
                         at=timeutil.now(), replied=replied[:1], missing=missing, more=max(0, len(given) - ROWS), unsure=args.get('all') is False or bool(left_out) or bool(args.get('_page_more')), read=read_of([there[i] for i in rested]))
            filled(page, block, shape.sentence(block['title'] or block['find'][:100], block.get('language', ''), known))
        elif missing and not given:
            if block.get('wait') == 'again':
                block.update(wait=None)  # what it had stays
            else:
                nothing(block, missing, read_of(read.values()))
        return [b['key'] for b in waits(page)]
    left = update(app, page['id'], fill, stamp=True)
    if rows:
        marked(app, page['id'], key)
        others = beside(app, page['id'], job, dict(block, columns=columns, rows=rows), rested) if not args.get('_page_whole') else ()  # it read them all (page_fill)
        if others:
            return dict(saved=True, left=left, **({'left_out': left_out[:12]} if left_out else {}), not_in_a_row=others,
                        now='These seem to belong in it too and are in no row. Save the whole table again with a row for each that does.')
    return dict(saved=bool(rows or missing and not given), left=left, **({'left_out': left_out[:12]} if left_out else {}))


POINTS, COMMAS = re.compile(r'(?<![\d.,])\d{1,3}(?:\.\d{3})+(?:,\d\d?)?(?![.,]?\d)'), re.compile(r'(?<![\d.,])\d{1,3}(?:,\d{3})+(?:\.\d\d?)?(?![.,]?\d)')
MONEY = re.compile(r'[€$£¥]|\b[A-Z]{3}\b')


def one_way(rows):
    """Amounts of one column written alike: next to €14,250, a €12.480 from another sender would read as twelve euros."""
    for at in range(1, len(rows[0]) if rows else 0):
        cells = [r[at] for r in rows if MONEY.search(r[at])]
        points, commas = sum(bool(POINTS.search(c)) for c in cells), sum(bool(COMMAS.search(c)) for c in cells)
        if not points or not commas:
            continue
        other = POINTS if points <= commas else COMMAS
        for row in rows:
            if MONEY.search(row[at]):
                row[at] = other.sub(lambda m: m[0].translate(str.maketrans('.,', ',.')), row[at])
    return rows


def asked_for(missing, page):
    """Of what a run says it couldn't find next to the rows it did, the parts the owner named, and months: "December, the quote of Oak". What
    it says about its own search ("no other messages", "currency not confirmed") is no news about what they asked."""
    asked = {w for text in (page['title'], *(page['work'].get('asked') or ()), *(b.get('find') or '' for b in page['blocks'])) for w in re.findall(r'\w{3,}', describe.folded(text))}
    ours = lambda part: [w for w in re.findall(r'\w{3,}', describe.folded(part)) if not w.isdigit()]  # noqa: E731
    fits = lambda part: (words := ours(part)) and len(words) < 6 and (all(w in asked for w in words) or all(w in said_dates.MONTHS for w in words))  # noqa: E731
    return ', '.join(p.strip(' .') for p in re.split(r'[,;]', missing) if fits(p))[:SHORT]


def beside(app, node, job, block, rested):
    """What a table should have had as well: the messages found for it that no row rests on, looked at with one small question once a run. The run
    hears which ones are one more of what was asked for; those it still leaves out are counted on the page."""
    told, more = block.get('told') == job, None
    ids = block.get('should') or [] if told else [m['id'] for m in living_pages.evidence(app, block, most=page_fill.READ)[0]]
    with app.store.connect() as db:
        rows = visible(app, db, [*ids, *rested])
    talk = lambda r: (r['account_id'], routine_triggers.thread_key(r))  # noqa: E731 - not their own answers, nor what is in a conversation the table has already
    covered = {talk(rows[i]) for i in rested if i in rows}
    left = [i for i in ids if i in rows and i not in rested and talk(rows[i]) not in covered and not own_message(rows[i], app.store.owner_user_ids)][:100]
    briefs = [living_pages.brief(rows[i], block, 200 if len(left) < 50 else 120) for i in left]
    if told or not left:
        more = left
    else:
        try:
            more = shape.belong(living_pages.model(app, 20), block, briefs)
        except living_pages.Slow:
            pass
        LOG.info('page second look left=%d more=%s', len(left), None if more is None else len(more))

    def note(page):
        for b in page['blocks']:
            if b['key'] == block['key']:
                b.update(beside=more or [], told=job, **({} if told else {'should': [*(more or ()), *rested]}), **({'unsure': True} if more is None else {}))
    update(app, node, note)
    if told and len(more) <= len(block.get('beside') or ()):  # heard before; not when a row fell out since
        return []
    return [dict(id=m['id'], sender=m['sender'], title=m['title'][:80], text=m['body']) for m in briefs if m['id'] in (more or ())]


def marked(app, node, key):
    """What the table rests on as it is now (living_pages.evidence), to know a day later whether it changed."""
    with app.store.connect() as db:
        row = note_pages.living(db, note_pages.parse_id(node))
        block = next((b for b in json.loads(row['data'] or '{}').get('blocks') or () if b['key'] == key), None) if row else None
    if not block:
        return
    mark = living_pages.evidence(app, block)[1]

    def note(page):
        for b in page['blocks']:
            if b['key'] == key and b.get('at') == block['at']:
                b['mark'] = mark
    update(app, node, note)


# --- every number from its message ------------------------------------------------------------------------------------------------

def whole(ids):
    return [i for i in ids if type(i) is int] if isinstance(ids, list) else []


def numbers_in(row):
    """The message ids a row names, for itself and for its counts."""
    cells = row.get('cells') if isinstance(row.get('cells'), list) else []
    return {*whole(row.get('from')), *(i for c in cells if isinstance(c, dict) for i in whole(c.get('count')) + whole([c.get('sent')]) + whole([c.get('answered')]))}


def has_answer(row, at):
    cells = row.get('cells')
    return isinstance(cells, list) and at < len(cells) and isinstance(cells[at], dict) and 'answered' in cells[at]


def answered(app, db, row):
    """Whether the owner wrote back in the same conversation, among the next messages."""
    if own_message(row, app.store.owner_user_ids):
        return True
    after = event_store.conversation_ids(db, row, row['occurred_at'], '9999', 6, side='after')
    return any(own_message(r, app.store.owner_user_ids) and routine_triggers.thread_key(r) == routine_triggers.thread_key(row) for r in visible(app, db, after).values())


def named(name, given, own):
    """The first cell of a row as a person: never the owner, and never one name made of two people's. own: the owner's names on their messages."""
    if name.casefold() in own:
        raise ValueError('that is the owner’s own message: no row, but it can say something in the row of who they wrote to')
    words = [w for w in name.split() if w.isalpha()]
    text = {w for r in given for w in re.findall(r'\w+', describe.folded(' '.join([living_pages.sender(r), r['title'], r['body']])))}
    if len(words) == len(name.split()) == 2 and all(w[0].isupper() for w in words):
        for r in given:
            sender = re.findall(r'\w+', describe.folded(living_pages.sender(r).split('<')[0]))
            if len(sender) == 2 and len(set(sender) & {describe.folded(w) for w in words}) == 1 and any(describe.folded(w) not in text for w in words):
                raise ValueError(f'the sender of that message is {living_pages.sender(r).split("<")[0].strip()}')


def checked(row, width, there, soft=False):
    """(cells, the ids they rest on) of a row whose numbers its messages have; ValueError says what isn't in them.
    soft: a cell that isn't is left empty, when the row has another."""
    if not isinstance(row, dict) or not isinstance(row.get('cells'), list) or len(row['cells']) != width:
        raise ValueError(f'cells has one value for each of the {width} columns')
    rests = [i for i in dict.fromkeys(whole(row.get('from'))) if i in there]
    cells = []
    for cell in row['cells']:
        sent = cell.get('sent') if isinstance(cell, dict) else None
        if isinstance(cell, dict) and 'answered' in cell:
            if not whole([cell['answered']]) or cell['answered'] not in there:
                raise ValueError('answered is the id of a message you read')
            cells.append(t('Yes') if there[cell['answered']].get('answered') else t('Not yet'))
        elif isinstance(cell, dict) and sent is None:
            counted = [i for i in dict.fromkeys(whole(cell.get('count'))) if i in there]
            if not counted:
                raise ValueError('count is a list of ids of messages you read')
            rests += [i for i in counted if i not in rests]
            cells.append(str(len(counted)))
        elif sent is not None:
            if not whole([sent]) or sent not in there:
                raise ValueError('sent is the id of a message you read')
            rests += [sent] if sent not in rests else []
            cells.append(local(there[sent]).date().isoformat())
        else:
            cells.append('' if cell is None else ' '.join(str(cell).split())[:300])
    if not cells or not cells[0]:
        raise ValueError('the first cell says what the row is about')
    if not rests:
        raise ValueError('from: the ids of the messages this row comes from')
    given_in = [there[i] for i in rests]
    for at, (cell, given) in enumerate(zip(cells, row['cells'])):
        lost = [] if isinstance(given, dict) else not_said(cell, given_in)
        if lost and soft and at and sum(map(bool, cells)) > 2:
            cells[at] = ''
            continue
        if lost:
            raise ValueError(f'{lost[0]} isn’t in the messages named in from. Write it as they do, name the message that has it, or leave the cell empty; '
                             'a number of messages is {"count":[their ids]}, the day one was sent {"sent":its id}')
    return cells, rests


NUMBER = re.compile(r'\d+(?:[.,\u00a0\u202f’\' ]\d{3}(?!\d))*(?:[.,]\d+)?')
TIMES = {'k': 1000, 'm': 1_000_000, 'mln': 1_000_000, 'bn': 1_000_000_000}


def figures_in(text):
    """[(a number as written, the values it can mean)]: "3.200" is 3200 or 3.2, "3.2k" also 3200."""
    out = []
    for found in NUMBER.finditer(text):
        word = found[0]
        bare = re.sub(r'[\u00a0\u202f’\' ]', '', word)
        parts, means = re.split(r'[.,]', bare), set()
        means.add(float(''.join(parts)) if len(parts) == 1 or all(len(p) == 3 for p in parts[1:]) else None)
        if len(parts) > 1:
            means.add(float(''.join(parts[:-1]) + '.' + parts[-1]))
        means.discard(None)
        if after := re.match(r'\s?(k|mln|m|bn)\b', text[found.end():], re.I):
            means |= {n * TIMES[after[1].lower()] for n in means}
        out.append((word, {round(n, 4) for n in means}))
    return out


def figures_of(text):
    return {n for _, means in figures_in(text) for n in means}


TECHNICAL = re.compile(r'(?:^|_)(?:ids?|uid|version|index|offset|hash|etag|ts|at)$|Id$', re.I)  # what a service keeps with a message that says nothing in it
SLASHED = re.compile(r'(?<![\d./-])(\d{1,2})([./-])(\d{1,2})(?:\2(\d{4}|\d{2}))?(?![\d/-])')
FROM_DAY = re.compile(r'(?<![\d:.,/€$£%-])(\d{1,2})(?:st|nd|rd|th|er|e|º|\.)?(?:\s*[-–—/&+,~〜]\s*|(?:\s+[^\W\d_]{1,5}(?:/[^\W\d_]{1,2})?){1,3}\s+)$', re.I)  # "from 14 to" 18 February, in any language
TO_DAY = re.compile(r'\s*(?:[-–—/&+,~〜]\s*|[^\W\d_]{1,5}\s+)(\d{1,2})(?:st|nd|rd|th)?\b(?!\s*(?:[:.,h]\d|[ap]\.?m\b|uur\b|uhr\b|h\b|%))', re.I)  # February 14 "to 18"
DASHED = re.compile(rf'(?<![\d:.,/€$£%-])(\d{{1,2}})\.?\s*[-–—]\s*(\d{{1,2}})(?:\.?\s+(?P<name>{said_dates._M})\b|[./](?P<month>\d{{1,2}})(?![\d]))', re.I)  # 14-18 Feb, 14.-18.02.2027
TO_DAY_CJK = re.compile(r'\s*(?:[-–—~〜～至到]|から|부터|에서)\s*(\d{1,2})\s*[日号일]')
CLOCK = re.compile(r'(?<![\d:.,])([01]?\d|2[0-3]):([0-5]\d)(?::\d\d)?(?![\d:])')


def local(row):
    return dt.datetime.fromisoformat(row['occurred_at'].replace('Z', '+00:00')).astimezone(timeutil.local_tz())


def not_said(cell, rows, own=False):
    """The dates, times and numbers in a cell that none of these messages has. A date is one they write, in any of our languages, a
    meeting's own day, or a weekday they name in the two weeks after; a time is one they write, or a meeting's own; any other number stands in them
    as a number. The day a message was sent is no date in it, as it would pass for a due date (own: it may be, where a cell can't say so).
    Not checked: whether a date they do write is the one the column asks for."""
    text, lost = cell, []
    said, sent = [' '.join([r['title'], r['body']]) for r in rows], [(local(r), own or str(r.get('kind')).startswith(('calendar.', 'meeting.', 'zoom.'))) for r in rows]

    def take(found, ok):
        nonlocal text
        text = text.replace(found, ' ', 1)
        if not ok:
            lost.append(found)
    for words, year, month, day in dates_in(cell):
        take(words, any(on_day(year, month, day, body, *at) for body, at in zip(said, sent)))
    for m in list(CLOCK.finditer(text)):
        clock = (int(m[1]), int(m[2]))
        take(m[0], any(mine and (at.hour, at.minute) == clock or clock in {(c.hour, c.minute) for c, _ in said_dates.clocks(body)} | {(int(x[1]), int(x[2])) for x in CLOCK.finditer(body)}
                       for body, (at, mine) in zip(said, sent)))
    known = {float(at.year) for at, _ in sent}.union(*(figures_of(body) for body in said), *(figures_of(values_of(r['metadata'] or {})) for r in rows))
    return lost + [w for w, means in figures_in(text) if not means & known]


def dates_in(text):
    """[(the words, year or None, month, day)] of the dates written out in a text."""
    out = [(m[0], int(m[1]), int(m[2]), int(m[3])) for m in said_dates.ISO.finditer(text)]
    out += [(m[0].strip(), int(m['y']) if m['y'] else None, said_dates.MONTHS[(m['m1'] or m['m2']).lower()], int(m['d1'] or m['d2'])) for m in said_dates.DATE.finditer(text)]
    return out + [(m[0].strip(), int(m['y']) if m['y'] else None, int(m['m']), int(m['d'])) for m in said_dates.CJK.finditer(text)]


def ranges_in(text):
    """The other days of what is written as one with a date: "14 to 18 February", "February 14-18", "14, 15 and 18 February", "2月14日から18日"."""
    out = []
    for m in said_dates.DATE.finditer(text):
        year, month = int(m['y']) if m['y'] else None, said_dates.MONTHS[(m['m1'] or m['m2']).lower()]
        if m['d1']:
            start = m.start()
            while before := FROM_DAY.search(text[max(0, start - 40):start]):
                out.append((before[1], year, month, int(before[1])))
                start -= len(before[0])
        elif not m['y'] and (after := TO_DAY.match(text, m.end())):
            out.append((after[1], None, month, int(after[1])))
    for m in DASHED.finditer(text):
        month = said_dates.MONTHS[m['name'].lower()] if m['name'] else int(m['month'])
        out += [(d, None, month, int(d)) for d in m.groups()[:2]]
    for m in said_dates.CJK.finditer(text):
        if after := TO_DAY_CJK.match(text, m.end()):
            out.append((after[1], int(m['y']) if m['y'] else None, int(m['m']), int(after[1])))
    return out


def on_day(year, month, day, body, at, mine):
    """Whether a message from `at` has this day in it. mine: its own day counts."""
    years = {year} if year else {at.year, at.year + 1}
    if mine and (at.month, at.day) == (month, day) and at.year in years:
        return True
    for _, y, m, d in dates_in(body) + ranges_in(body):
        if (m, d) == (month, day) and (y in years if y and year else not y and years & {at.year - 1, at.year, at.year + 1} or not year):
            return True
    for m in SLASHED.finditer(body):  # 14/11 is written both ways round
        y = int(m[4]) + (2000 if len(m[4]) == 2 else 0) if m[4] else None
        if (month, day) in ((int(m[1]), int(m[3])), (int(m[3]), int(m[1]))) and (y in years if y and year else not year or bool(years & {at.year - 1, at.year, at.year + 1})):
            return True
    named = {said_dates.DAYS[w] for w in re.findall(r'[^\W\d_]+(?:-feira)?', body.lower()) if len(w) > 3 and w in said_dates.DAYS}
    return any(((on := at.date() + dt.timedelta(n)).month, on.day) == (month, day) and on.year in years and on.weekday() in named for n in range(1, 15))


def values_of(kept):
    """What a service keeps with a message (a deal's amount), as text, without its ids and times."""
    if isinstance(kept, dict):
        return ' '.join(values_of(v) for k, v in kept.items() if not TECHNICAL.search(str(k)))
    return ' '.join(map(values_of, kept)) if isinstance(kept, list) else '' if kept is None or isinstance(kept, bool) else str(kept)
