"""A page made by the owner's model with queries of its own (page_query.py): the run around it. One run a page, of the engine's kind `pagemaker`
(machine/engine/tools/page_maker.py); its page under construction lives here, in memory, and is gone with it.

What is kept with a page: `made` {asked: what they said, at, missing: what wasn't found, read: every message it looked at (page_gone.py)}, and its blocks, each with `made`: their values are those of that moment. While a run is on,
`making` {job, asked, quiet, tries}; what is on screen meanwhile (a first look, then the page before it is read once more) isn't kept. A run that fails or takes longer than MOST
says so, with Try again, and what was there stays. What the owner wrote on a page themselves stays when it is made again, and what they took off stays off. A page they open that is older than a day is made again behind it."""
import datetime as dt
import threading
import uuid

import model_service
import models
import timeutil
from i18n import t
from machine.config import LOG
from machine.knowledge import living_pages, note_pages, page_gone, page_query, page_work

KIND = 'pagemaker'
MOST = 180          # seconds of one run (engine/kinds)
LONG = 60           # seconds after which the page says that this one takes longer
MEASURED = ('openai/gpt-6.2-sol', 'openai-codex/gpt-6.2-sol')  # the models it was measured with, on the owner's ChatGPT plan (evals/pages/README.md)
OLD = 24 * 3600     # seconds after which a page that is opened is made again
ASKED = 4           # sentences that are kept: the first, and the last changes
NOW = {}            # job -> what is being made (Making), the round it is in, the look on screen, what it does now
OWN = ('text', 'list')  # blocks that hold the owner's own words
LOCK = threading.Lock()


def request(app, job, message='', quiet=False):
    return {'action': 'start', 'kind': KIND, 'background': quiet, 'job_id': job, 'message': message, 'thinking': 'medium'}


def on(app):
    """Whether pages are made this way here: our own engine takes the run."""
    if app.config.get('pages_by_queries') is not True:  # evals/pages/README.md
        return False
    model = str(models.openclaw_model(app.config) or '').partition('@')[0]
    if model not in MEASURED or models.key_configured(app.config, model):  # Included AI, Claude and paid keys: not until it is measured there
        return False
    loop = app.own_loop()
    return bool(loop and loop.takes(request(app, 'x')))


def fits(page):
    """A page that is empty or was made this way is changed this way; one shaped before from ready-made parts stays with those."""
    making = page.get('making') or {}
    return not page['blocks'] or bool(page.get('made') or making.get('job') or making.get('why') == 'gone')


def older(page):
    """Whether a page is one from ready-made parts, that “Make it again” makes this way."""
    return not fits(page) and any(b['type'] not in OWN for b in page['blocks']) and not page_work.active(page) and not page_work.waits(page)


def said(asked, off=()):
    """The request as the model gets it: the first sentence, what they said about the page since, and what they took off it."""
    return asked[0] + ('\nThe page is there. What they said about it since, the last one goes first where they differ: ' + ' / '.join(asked[1:]) if len(asked) > 1 else '') \
        + ('\nThey took these parts off the page, leave them out unless they ask for them now: ' + ' / '.join(off) if off else '')


def taken_off(page):
    """The names of the parts that were made and that the owner removed."""
    made, there = page.get('made') or {}, {b['key'] for b in page.get('blocks') or ()}
    return list(dict.fromkeys([*(made.get('off') or ()), *(title for key, title in made.get('parts') or () if title and key not in there)]))[-6:]


def by_hand(page):
    """Whether the owner took off, renamed or moved a part since it was made, or shows a chart as a table."""
    there = [b for b in page['blocks'] if b.get('made')]
    return [[b['key'], b.get('title') or ''] for b in there] != [list(p) for p in (page.get('made') or {}).get('parts') or ()] or any(b.get('as') == 'table' for b in there)


def with_own(blocks, kept):
    """The new parts, with what the owner wrote where it stood: on top, under the same number of parts, else at the end."""
    made, before, out = [b for b in kept if b.get('made') or b['type'] not in OWN], 0, [[] for _ in range(len(blocks) + 1)]
    for b in kept:
        if b.get('made') or b['type'] not in OWN:
            before += 1
        else:
            out[-1 if before == len(made) or before > len(blocks) else before].append(b)
    return [b for n, own in enumerate(out) for b in [*own, *blocks[n:n + 1]]]


def begin(app, node, sentence=None, quiet=False, asked=None):
    """Starts a page's run: with a new sentence, once more with those it was made from, or with asked, those of a page from before. False when it can't go now."""
    held = app.background_pause(owner=not quiet, job=KIND)
    if held and quiet:
        return False
    job = uuid.uuid4().hex
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        page = living_pages.kept(db, node)
        making = page.get('making') or {}
        before = making['asked'] if making.get('job') and not making.get('quiet') or making.get('why') == 'gone' else (page.get('made') or {}).get('asked') or []  # said while it is being made: that goes along
        if not asked:
            asked = ([*before[:1], *before[1:][-(ASKED - 2):], sentence] if before else [sentence]) if sentence else before or making.get('asked')
        if not asked:
            return False
        with LOCK:  # known before it is on the page: what it reads first takes seconds, and lost() looks meanwhile
            NOW.pop(making.get('job'), None)  # the run this one takes the place of ends at its next call
            NOW[job] = dict(made=None, node=node, round=None, look=None, doing=None, at=timeutil.clock().timestamp())
        page.update(making=dict(job=job, asked=asked, quiet=quiet, began=timeutil.now()), wants=None)
        living_pages.save(db, page)
    try:
        made = page_query.Making(app, said(asked, taken_off(page)), lambda prompt: review(app, prompt), show=lambda look: seen(job, look))
    except Exception as error:  # noqa: BLE001 - the page says that it didn't work, with a way on
        LOG.warning('page not begun error=%s', type(error).__name__)
        with LOCK:
            NOW.pop(job, None)
        stopped(app, node, job, 'failed')
        return False
    with LOCK:
        if job not in NOW:  # stopped meanwhile, or asked for something else
            return False
        NOW[job].update(made=made, at=timeutil.clock().timestamp())
    receipt = app.preparation_gateway(request(app, job, made.rules + '\n\n' + made.first, quiet))
    if receipt.get('status') != 'admitted':
        with LOCK:
            NOW.pop(job, None)
        stopped(app, node, job, 'limit' if receipt.get('error') in ('usage_limited', 'rate_limited') else 'failed')
        return False
    return True


def review(app, prompt):
    """The look at the finished page by the owner's own model, without tools."""
    try:
        return model_service.run(app.config, prompt, models.openclaw_model(app.config), 'low', timeout=25, purpose='page_review')
    except Exception as error:  # noqa: BLE001 - a page nobody could look at once more is still a page
        LOG.warning('page not reviewed error=%s', type(error).__name__)
        return ''


def seen(job, look):
    with LOCK:
        if job in NOW:
            NOW[job]['look'] = look


def call(app, job, turn, name, arguments):
    """One call of the run's model: (what it reads, whether the page is ready). turn: which answer of the model it belongs to."""
    with LOCK:
        now = NOW.get(job)
    if not now:
        return 'This page is no longer being made. Stop.', True
    if now['round'] is not None and now['round'] != turn:
        now['made'].turn()
    now['round'], now['doing'] = turn, doing(name)
    answer, over = now['made'].call(name, arguments)
    if over:
        done(app, job)
    return answer, over


def doing(name):
    """What this call does, for the line on the page (pgStep in dashboard/pages-change.js). What it searches for is written for the search, not for the owner."""
    return dict(do=dict(query='data', find='look', write_down='read').get(name, 'check'))


def done(app, job):
    """The page as it was handed in, saved."""
    with LOCK:
        now = NOW.pop(job, None)
    if not now:
        return
    page, quiet = now['made'].ready(), False
    with app.store.connect() as db:
        read = page_query.events_read(now['made'].desk, db)

    def ready(db, kept):
        nonlocal quiet
        making = kept['making']
        quiet = bool(making.get('quiet'))
        if page_gone.missing(db, read):  # deleted while it was being made
            return dict(kept, making=page_gone.again(making['asked']))
        if quiet and not making.get('gone') and (by_hand(kept) or (kept.get('made') or {}).get('asked') != making['asked']):  # they changed it, or took a change back, while it ran: theirs stays
            return dict(kept, making=None, tried=timeutil.now())
        blocks = [dict(b, key=f'q{n}', made=True, names=list(b['names']), sources=[i for i in b['sources'] if i > 0]) for n, b in enumerate(page['blocks'], 1)]
        for b in blocks:
            for k in ('results', 'shows', 'handed', 'read', 'bars'):
                b.pop(k, None)
            if b['type'] == 'chart':
                b.update(own=b['series'][0]['name'], others=[], change=None, **{'with': [x['name'] for x in b['series'][1:]], 'as': 'line'})
        parts = [[b['key'], b.get('title') or ''] for b in blocks]
        off = [x for x in taken_off(kept) if x not in {title for _, title in parts}]
        named = bool(kept.get('named') or older(dict(kept, making=None)) and kept['title'] and kept['title'] != kept.get('auto'))  # a name of their own
        after = dict(kept, named=named, title=kept['title'] if named else page['title'], blocks=with_own(blocks, kept['blocks']), last=max(kept.get('last') or 0, len(blocks)), made=dict(asked=making['asked'], at=timeutil.now(), missing=page['not_found'], parts=parts, off=off, read=read), making=None)
        return living_pages.changed(kept, after) if not making.get('quiet') and kept['blocks'] else after
    if update(app, now['node'], job, ready) and not quiet:  # one made again by itself: nobody waits for it
        page_work.done(app, now['node'])


def over(app, job):
    """The run ended (machine/engine/runner.py). Well: the page is there. Else the last page it had, or that it stopped."""
    with LOCK:
        now = NOW.get(job)
    if not now:
        return
    if now['made'].page:
        return done(app, job)
    with LOCK:
        NOW.pop(job, None)
    stopped(app, now['node'], job, 'failed')


def stopped(app, node, job, why):
    def ended(db, page):
        if page['making'].get('gone'):
            return dict(page, making=page_gone.again(page['making']['asked']))
        if page['making'].get('quiet'):
            return dict(page, making=None, tried=timeutil.now())
        return dict(page, making=dict(page['making'], job=None, why=why))
    update(app, node, job, ended)


def stop(app, node):
    """They pressed Stop: what was there stays."""
    with app.store.connect() as db:
        job = (living_pages.kept(db, node).get('making') or {}).get('job')
    if job:
        with LOCK:
            NOW.pop(job, None)
        app.preparation_gateway({'action': 'stop', 'kind': KIND, 'job_id': job, 'probe': True})
        stopped(app, node, job, 'stopped')


def update(app, node, job, change):
    """change(db, page) saved, while the page is still this run's. Whether it was."""
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        page = living_pages.kept(db, node)
        if not page or (page.get('making') or {}).get('job') != job:
            return False
        living_pages.save(db, change(db, page))
    return True


def lost(app):
    """Runs that ended with the app, or took too long: said on their page, with Try again."""
    with app.store.connect() as db:
        pages = [living_pages.kept(db, note_pages.node_id(r['id'])) for r in note_pages.living_all(db)]
    for page in pages:
        making = page.get('making') or {}
        if not making.get('job'):
            continue
        with LOCK:
            now = NOW.get(making['job'])
        if not now or timeutil.clock().timestamp() - now['at'] > MOST + 60:
            with LOCK:
                NOW.pop(making['job'], None)
            stopped(app, page['id'], making['job'], 'failed')


def opened(app, page):
    """They look at this page: one of more than a day old is made again, behind what is there."""
    made = page.get('made')
    if not made or page.get('making'):
        return
    if by_hand(page):
        return  # changed by hand since: made again only when they ask
    at = max(made['at'], page.get('tried') or '')
    if timeutil.clock().timestamp() - dt.datetime.fromisoformat(at.replace('Z', '+00:00')).timestamp() > OLD:
        app.routine_spawn(lambda key: begin(app, page['id'], quiet=True), 'page-old:' + page['id'])


def shown(page, out, there):
    """What the dashboard gets on top of the page's own shape (page_shape.view): where it comes from, what wasn't found, the work, and a first look."""
    made, making = page.get('made') or {}, page.get('making') or {}
    with LOCK:
        now = NOW.get(making.get('job')) or {}
    look = now.get('look') if not page['blocks'] else None  # a page that is there stays until the new one is ready
    if look:
        out.update(title=out['title'] or look['title'], blocks=[dict(b, made=True, key=f'look{n}') for n, b in enumerate(look['blocks'], 1)], look=True)
    if made:
        out.update(missing=made['missing'], read_at=made['at'], services=[dict(id='own/' + n, service='made', name=n, state='ok', updated=made['at']) for n in dict.fromkeys(names(page['blocks']))])
        found = there([i for b in page['blocks'] for i in b.get('sources') or ()])
        out['messages'] = sorted(found.values(), key=lambda m: m['occurred_at'], reverse=True)
    if making:
        out['work'] = dict(state='running' if making.get('job') else 'part', why=making.get('why'), until=None, doing=now.get('doing'), say=making['asked'][-1], quiet=bool(making.get('quiet')), fast=True, long=bool(now) and timeutil.clock().timestamp() - now['at'] > LONG)
    return out


def names(blocks):
    called = dict(person=t('People'), person_app=t('People'), organization=t('Organizations'), project=t('Projects'), project_move=t('Projects'), board=t('Projects'), todo=t('To-dos'), promise=t('Promises'),
                  calendar=t('Calendar'), calendar_person=t('Calendar'), document=t('Documents'), goal=t('Goals'), routine=t('Routines'), metric=t('Numbers'))
    return [called[n] for b in blocks for n in b.get('names') or () if n in called]


def waits(job):
    """Whether this run's page isn't handed in yet."""
    with LOCK:
        return job in NOW
