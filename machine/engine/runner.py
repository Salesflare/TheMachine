"""Start, status and stop of a to-do's run in our own engine, with the requests and receipts of helpers/preparation-run.mjs."""
from __future__ import annotations

import contextlib
import datetime as dt
import hashlib
import json
import logging
import queue
import socket
import sqlite3
import threading
import time
from pathlib import Path

from machine import locale_prefs
import model_fallback
from machine.runs import run_record
import model_check
import timeutil
from machine import claude_plan, claude_signin, feature_flags, mail_senders, openclaw_off
from machine.credentials import own_chatgpt
from machine.engine import checks, claude_program, codes, finish, host, kinds, sessions, steps_back, tools, turn_log, writing
from machine.engine.kinds import rules
from machine.engine.route import WINDOW, after, more_there, next_way, on_claude, reads_pictures, route, signs_in_there
from machine.sources.connectors import google_changes_prompt
from machine.knowledge import page_making, page_work
from machine.routines import finding_run
from machine.engine.tools import commands, documents, hand_over, owner_settings, policy, skill_list
from machine.store import model_use, runtime_items, steering

LOG = logging.getLogger('personal-assistant')
FLAG = 'own_loop'
TOLD = {'preparation': steering, 'page': page_work}  # the runs that hear what the owner says while they work, and who keeps it
OWNER_LIMIT = 40_000  # characters of USER.md, as the plugin gives (review-recovery.ts USER_MD_LIMIT)
ROOT = Path(__file__).resolve().parents[2]
GO_ON = '(The Machine started again in the middle of this. Go on from the last step above; what is done there is done.)'
NEXT_MODEL = '(Go on from the last step above; what is done there is done. When there is only the message, begin with that.)'  # nothing about the change: it isn't the model's to tell
TOO_BIG = '(Too big to be shown to you: {}. Say so where it matters; don\'t guess what is in it.)'
BLIND = ("(You can't be shown the pictures that came with this: {}. The model in use here can't read pictures, whatever is said above about images in this "
         "message. Say so in the first sentence of your answer, and ask the owner to type what matters in them. Don't open or search for them, or for what may be "
         "in them, and don't guess. Of the rest, do what the owner's own words are enough for.)")
PICTURES_AGAIN = '\n(The pictures that came with the start are with this message again.)'
# Why a run failed, in the words OpenClaw's receipts use too (preparation_state.REVIEW_REASONS)
WHY = {'auth_failed': 'auth_failed', 'provider_error': 'provider_error', 'no_model': 'model_unavailable', 'not_eligible': 'not_eligible', 'context_overflow': 'context_overflow'}
WORK = {'review': 'review', 'routine': 'routine', 'profile': 'other', 'skills': 'other', 'page': 'other', 'pagemaker': 'other', 'connector': 'other', 'finding': 'other'}  # what these runs are for (Route.for_work); of a to-do's run the app knows
HANDED_ON = '{"error": "Not done: this to-do was handed over, so this run is over."}'
HANDED = {'type': 'done', 'status': 'error', 'error': sessions.HANDED_OVER}  # its to-do goes on in OpenClaw
CUT_OFF = {'type': 'done', 'status': 'lost', 'error': 'cut_off'}  # nobody can say what became of its last step (sessions.unsure)
NOT_FINISHED = {'type': 'done', 'status': 'error', 'error': 'review_not_finished'}  # stopped without the save its kind must end with, however often it was told
LOCKED = 300  # seconds a run waits for a database somebody else writes to, beside the 20 of each try (Store.BUSY_TIMEOUT)
RECENT = dt.timedelta(minutes=30)  # a run cut off longer ago isn't taken up again: what it was looking at has changed


def instructions(config, now, kind=kinds.KINDS['preparation'], switched=None):
    """The same for every run of a kind on a day, the date last, so the model's prompt cache holds it."""
    def part(path, heading, limit, only=str):
        try:
            text = only(path.read_text(encoding='utf-8')).strip()
        except OSError:
            return ''
        return f'\n\n## {heading}\n' + (text if len(text) <= limit else text[:limit] + '\n[…shortened]')
    workspace = Path((config or {}).get('openclaw_workspace') or Path.home() / '.openclaw' / 'workspace').expanduser()
    guides = {path: (ROOT / path, path, 40_000) for path in ('docs/submitting-a-connector.md', 'docs/adding-a-source.md')}
    parts = {**guides, 'PREPARATION.md': (ROOT / 'PREPARATION.md', 'Preparation rules', 30_000),
             'AGENTS.md': (ROOT / 'AGENTS.md', 'Assistant instructions (AGENTS.md, the parts for reviews)', 50_000, rules.for_reviews), 'USER.md': (workspace / 'USER.md', 'About the owner (USER.md)', OWNER_LIMIT)}
    has = {tool['name'] for tool in tools.tools_for(kind, switched)}
    offered = '\n'.join(filter(None, (switched.skills, skill_list.elsewhere(switched.skills_there, hand_over.NAME in has)))) if switched and 'read' in has else ''
    return kind.who.replace('{tools}', rules.tools_told(has)) + ''.join(rules.fitting(part(*parts[name]), (has | rules.lent(switched)) - ({hand_over.BROWSER} if hand_over.stands_in(kind, switched) else set())) if name == 'PREPARATION.md' else part(*parts[name]) for name in kind.parts) + (f'\n\n## Skills\n{offered}' if offered else '') + f'\n\nToday is {now:%A %Y-%m-%d} ({now.tzname()}).'


class Run:
    """One run as the app sees it (and machine/engine/tools: all of the first two lines). told: what the app wrote to it."""

    def __init__(self, job, session, kind, act, config=None, config_path='', told=()):
        self.job, self.session, self.kind, self.act = job, session, kind, act
        self.config, self.config_path, self.told = config, config_path, told
        self.before = ()  # the session's items from before this run; after a restart, all there are
        self.ways, self.background = [], True  # its models so far, the last one its own now; and whether nobody asked for it
        self.thinking = None  # the level its start asked for; None: the owner's (thinking.py)
        self.kept, self.message, self.connect = None, '', None
        self.attached = ()  # the pictures that came with its message: only here, never kept
        self.work = WORK.get(kind.name)
        self.switched = None  # what the owner switched off in OpenClaw (tools/owner_settings.py), as it was at the start
        self.handed = False  # its to-do goes on in OpenClaw
        self.lifts = None  # when the usage limit it ran into is over, as its provider said
        self.told_open = 0  # how often it stopped too early and heard what is still open
        self.resumed, self.broke, self.steps, self.outputs = False, False, False, {}  # broke: the engine ended, the run may go on; steps: with another model
        self.read, self.checked, self.held = [], False, None  # for checks.py: what it was given and read, and a save held back once
        self.telling, self.told_now, self.hears = threading.RLock(), {}, False  # the owner's messages it was told while it worked and hasn't read: id -> words
        self.closing, self.closed, self.blocked, self.waits = threading.Lock(), False, False, False  # waits: its result leaves the owner a step (finish.waits); blocked: it ended on something the owner has to do
        self.stopped, self.done, self.over, self.lines = False, None, threading.Event(), queue.SimpleQueue()
        self.spent = False  # it used what its kind may (Kind.tokens): it only saves now
        self.asked = []  # each model call: its times and tokens (engine/src/run.rs `asked`)
        self.no_answer = None  # why the last one gave none
        self.turns = turn_log.Turns()
        self.writing = writing.Writing()  # the draft in the save it is writing
        self.times = {'request': time.monotonic()}  # and when it went to the engine, and its first call came back

    @property
    def way(self):
        return self.ways[-1] if self.ways else None

    def ends(self, said):
        """Nothing more of it is done. How it ended is asked for once that is kept too (end)."""
        if said.get('error') == 'usage_limited' and self.lifts:
            said = {**said, 'retry_at': self.lifts}  # as OpenClaw's runs say it: the app waits until then (model_pacing.note_usage_limit)
        self.done = self.done or said

    def end(self, said):
        self.ends(said)
        self.over.set()

    def let_go(self):
        """It is over: what its tools hold ends too, once. Not on the engine's reader: a tool may take a moment."""
        with self.closing:
            closed, self.closed = self.closed, True
        self.writing.over()
        if not closed:
            tools.close(self, self.blocked)


MOST_OUT = 16_000  # tokens of one answer
START_SHARE = 0.6  # of a model's window, at most, for a start's message: a session is folded at 70%


class Runner:
    """The runs of this app. app: action(name, args), store and config, as App has them. engine: the program (host.Host)."""

    def __init__(self, app, engine=None, now=timeutil.clock, claude=None):
        self.app, self.now, self.lock, self.runs = app, now, threading.Lock(), {}
        self.elsewhere = {}  # the starts OpenClaw was given (machine/app/preparation.py)
        self.engine, self.claude = engine or host.of(app.config), claude or claude_program.of(app.config)

    def takes(self, request):
        """Whether this request is ours: a to-do's start while the flag is on, and whatever is about a run we started."""
        if request.get('action') != 'start':
            return request.get('job_id') in self.runs or self.ran(request.get('job_id'))
        if request.get('job_id') in self.elsewhere and not openclaw_off.on(self.app.config):
            return False
        kind = kinds.of(request.get('kind'))
        if not feature_flags.on(self.app.config, FLAG) or kind is None or (way := self.route(request)) is None:
            return False
        if request.get('attachments') and not openclaw_off.on(self.app.config) and not reads_pictures(self.app.config, way):
            return False
        if not kinds.on(self.app.config, kind.name) or kind.name == 'review' and not self.reviews(request):
            return False
        if kind.name == 'routine' and self.gbrain():
            return False
        there = owner_settings.of(self.app.config, way, kind.skills)
        if there.openclaw and self.stepped_back(kind.name):
            return False
        kept = there.keeps(kind.tools)
        if kept:
            LOG.info('run stays with OpenClaw settings=%s', ', '.join(kept))
        if kept or self.limited(request, way) or self.better_there(request):
            return False
        return documents.fitted(self.app.config, request) or openclaw_off.on(self.app.config)  # last: it takes a second for a big picture

    def start_chars(self, request):
        """The characters this start's message may have here, by its model's own window; None when it goes to OpenClaw. A character is
        at most about one token in any language, so a start always leaves room for its rules, its tools and what it reads."""
        plain = {k: v for k, v in request.items() if k != 'attachments'}  # what a picture is made to fit takes time, and changes nothing here
        if not self.takes({**plain, 'action': 'start'}):
            return None
        way = self.route(request)
        if way is None or request.get('attachments') and not openclaw_off.on(self.app.config) and not reads_pictures(self.app.config, way):
            return None
        return int(min(way.window, WINDOW) * START_SHARE)

    def limited(self, request, way):
        """Whether its model's usage limit is reached while a fallback that runs only in OpenClaw carries the work: there from
        the start, where one here would be refused and wait for the reset."""
        over = getattr(self.app, 'limit_fallback', lambda: None)()
        return bool(over) and not openclaw_off.on(self.app.config) and way.provider == model_fallback.configured(self.app.config)[0].partition('/')[0] \
            and next_way(self.app.config, over, self.background(request)) is None

    def better_there(self, request):
        """Whether this goes on in a session that was handed to OpenClaw (tools/hand_over.py), or whose last run here ended because its
        model gave no answer, while OpenClaw has a fallback for it that doesn't run here, or a ChatGPT sign-in of its own beside the
        one that failed: the same start would end the same way."""
        session = request.get('session_job_id')
        if not session or session == request.get('job_id') or openclaw_off.on(self.app.config):
            return False
        with self.app.store.connect() as db:
            ended = runtime_items.last_error(db, session)
        if ended == sessions.HANDED_OVER:
            return owner_settings.of(self.app.config).openclaw
        if ended not in steps_back.NO_ANSWER:
            return False
        way = self.route(request) if ended != 'usage_limited' else None  # that limit is the plan's, there too
        return bool(way) and way.api == 'chatgpt' and signs_in_there(self.app.config) or more_there(self.app.config, self.background(request))

    def reviews(self, request):
        """Whether this review is ours. OpenClaw's: every one while GBrain is on (its lookups aren't here yet), and the first one after a
        review of ours that failed, so one that can't go well here never keeps the owner's signals waiting."""
        if self.gbrain():
            return False
        if openclaw_off.on(self.app.config):  # there is no other: tried again here
            return True
        with self.app.store.connect() as db:
            last = db.execute('SELECT run_id,status FROM review_runs WHERE finished_at IS NOT NULL ORDER BY finished_at DESC LIMIT 1').fetchone()
            return not last or last[1] == 'ok' or not runtime_items.known(db, last[0])

    def stepped_back(self, kind):
        """Until when this kind of work is OpenClaw's, as it kept failing here (steps_back.py)."""
        if kind not in steps_back.WORK or not feature_flags.ours_by_default(self.app.config):
            return None
        with self.app.store.connect() as db:
            return steps_back.until(db, self.app.config, kind, self.now())

    def gbrain(self):
        given = self.app.config.get('gbrain')
        return isinstance(given, dict) and given.get('on') is True

    def tool_names(self, request):
        kind = kinds.of(request.get('kind'))
        return {tool['name'] for tool in tools.tools_for(kind, owner_settings.of(self.app.config, self.route(request), kind.skills))}

    def ran(self, job):
        with self.app.store.connect() as db:
            return runtime_items.known(db, job)

    def route(self, request):
        background = self.background(request)
        way = route(self.app.config, request.get('provider'), request.get('model'), background, request.get('thinking'))
        if way and way.api == claude_program.API and openclaw_off.on(self.app.config):  # that program can't change to the owner's fallback halfway, as after() has it for the others
            over = getattr(self.app, 'limit_fallback', lambda: None)()
            way = over and next_way(self.app.config, over, background, request.get('thinking')) or way
        return way

    @staticmethod
    def background(request):
        """Whether nobody asked for this run: so unless the request says it. A ChatGPT plan needs the owner's second yes for it."""
        return request.get('background') is not False

    def engine_of(self, run):
        """What this run's model is asked by: the owner's `claude` program on their Claude plan, else our engine."""
        return self.claude if run.way and run.way.api == claude_program.API else self.engine

    def wanted(self, run):
        """Whether the owner still wants this run, right before its first word goes out. While a to-do's start is in hand, a Stop is in
        the app's record alone (action_runs.py stop_stale_runs); once it runs, a Stop comes here."""
        still = getattr(self.app, 'still_starting', None)
        return not run.stopped and (still is None or run.kind.name != 'preparation' or run.resumed or len(run.ways) > 1 or bool(run.told_open) or still({'job_id': run.job}))

    def handle(self, request):
        return getattr(self, request['action'])(request)

    def run(self, job, session, kind, told=()):
        run = Run(job, session, kind, self.act, self.app.config, getattr(self.app, 'config_path', '') or '', told)
        run.connect = self.app.store.connect
        run.kept = runtime_items.Record(self.app.store.connect, session, job, lambda: self.now().isoformat())
        run.before = run.kept.items()
        run.unheard = lambda: self.unheard(run)
        return run

    def start(self, request):
        """Its receipt, or None when the engine couldn't be started: nothing ran, and OpenClaw takes it."""
        job, session, kind = request['job_id'], request.get('session_job_id') or request['job_id'], kinds.of(request.get('kind'))
        if self.found(job) or self.run(job, session, kind).kept.left()[0]:  # the same start twice is one run, after a restart too, also a lost one
            return {'run_id': job, 'status': 'admitted'}
        run = self.run(job, session, kind, (request['message'], request.get('browsing_context') or ''))
        run.background, run.thinking, way = self.background(request), request.get('thinking'), self.route(request)
        run.work = run.work or request.get('purpose')
        if way is None:  # its sign-in ended since takes()
            return None
        run.ways.append(way)
        with self.lock:
            if self.runs.setdefault(job, run) is not run:
                return {'run_id': job, 'status': 'admitted'}
        try:
            return self.begin(run, request)
        except Exception:  # a busy database, say: nothing was asked of the engine, so the same start may come again
            with self.lock:
                self.runs.pop(job, None)
            raise

    def begin(self, run, request):
        job, session, kind, way = run.job, run.session, run.kind, run.way
        with self.app.store.connect() as db:
            said = sessions.elsewhere(db, session, job, True) if session != job else ''
            runtime_items.open_run(db, job, session, kind.name, request.get('provider'), request.get('model'), self.now().isoformat(), run.background, run.thinking)
        if session != job and not said and not run.before:
            said = sessions.LOST
        run.attached, left = documents.attached(request)
        blind = bool(run.attached) and not reads_pictures(self.app.config, way)
        if blind:  # said once and plainly, or it goes looking for them with its tools
            run.attached, left = [], [one['fileName'] for one in request['attachments']]
        run.message = '\n\n'.join(t for t in (request.get('browsing_context'), said, request['message'], (BLIND if blind else TOO_BIG).format(', '.join(left)) if left else '') if t)
        try:
            self.ask(run, run.message, images=run.attached)
        except (OSError, RuntimeError) as error:
            LOG.error('engine start failed error=%s: this run goes to OpenClaw', type(error).__name__)
            with self.lock:
                del self.runs[job]
            with self.app.store.connect() as db:
                runtime_items.forget_run(db, job)
            return None
        threading.Thread(target=self.follow, args=(run,), name='engine-run', daemon=True).start()
        return {'run_id': job, 'status': 'admitted'}

    def ask(self, run, message, seconds=None, rounds=None, images=()):
        """The engine goes on with what is kept of this run's session, and this message; with what is left of its time and rounds."""
        way, kind, session = run.way, run.kind, run.session
        run.switched = run.switched or owner_settings.of(self.app.config, run.way, kind.skills)
        message = rules.start(message, run.switched, lambda gog: google_changes_prompt(self.app.config, gog))
        told = {'route': self.told(run, way), 'session': session,
                'instructions': instructions(self.app.config, self.now().astimezone(timeutil.local_tz()), kind, run.switched), 'items': run.kept.items(), 'tools': tools.tools_for(kind, run.switched),
                'message': message, 'images': list(images),
                'cache_key': 'machine-' + hashlib.sha256(f"{socket.gethostname()} {self.app.config.get('database')}".encode()).hexdigest()[:24], 'seconds': seconds or kind.seconds, 'rounds': rounds or kind.rounds,
                'last': kind.last, 'fold': kind.fold, 'stream': kind.stream, 'routes': True, **({'writes': [tools.signals.NAME]} if kind.name == 'preparation' else {}),
                'max_output': min(MOST_OUT, way.window // 4)}  # a session is folded at 70% of a context: its answer has to fit too
        run.read = checks.given(told)
        engine = self.engine_of(run)
        if engine is self.claude:
            told['goes_on'] = kind.name == 'preparation'  # its chat can go on in the same session; no other kind's does
        run.hears = run.hears or kind.name in TOLD and self.can_hear(run)  # also asked once more after it was switched off
        if run.hears:
            told['hears'] = True
        with run.telling:
            run.told_now.clear()  # what the one before it was told and didn't read, this one hears: it is in its first question
            told['message'] = '\n\n'.join([told['message'], *self.not_told(run)])
            engine.start(run.job, told, lambda said: self.hear(run, said), **({'wanted': lambda: self.wanted(run)} if engine is self.claude else {}))
        run.times.setdefault('handed', time.monotonic())

    def can_hear(self, run):
        """Whether what the owner says goes into it, or a message did before the app started again: it hears that one also when steering is off by now."""
        with self.app.store.connect() as db:
            return steering.hears(db, self.app.config, run.job) or bool(TOLD[run.kind.name].waiting(db, run.job))

    def tell_runs(self):
        for run in list(self.runs.values()):
            if run.done is None:
                self.steer(run)

    def steer(self, run):
        """What the owner said since goes to the engine, for its next question to the model. In their order, each once."""
        if not run.hears or run.stopped or run.done:
            return
        with run.telling:
            for text in self.not_told(run):
                self.engine_of(run).send({'type': 'tell', 'run': run.job, 'text': text})

    def not_told(self, run):
        if not run.hears:
            return []
        with self.app.store.connect() as db:
            left = [one for one in TOLD[run.kind.name].waiting(db, run.job) if one[0] not in run.told_now]
            out = steering.gone_out(db, run.job) if left and run.kind.name == 'preparation' else ()
        if not left:
            return []
        if run.kind.name == 'page':
            new = {ident: codes.clean(run, page_work.words(self.app, run.job, text)) for ident, text in left}
            run.told_now.update(new)
            return list(new.values())
        had = '\n'.join(i.get('text') or '' for i in run.kept.items() if i.get('role') == 'user')
        rules, new = self.app.rules_for_a_note('\n'.join([run.message, *run.told_now.values(), had])), {}
        if there := [ident for ident, _ in left if steering.ID.format(ident) in had]:  # asked with it, and ended before that was written down
            self.has_read(run, there)
            left = [one for one in left if one[0] not in there]
        for ident, text in left:
            new[ident] = codes.clean(run, steering.words(ident, text + self.app.message_files(ident, run.job), out, rules))
            rules = ''
        run.told_now.update(new)
        return list(new.values())

    def read_now(self, run, items):
        """The engine hands over what goes into a question to the model right before it asks: these words of the owner's are read."""
        texts = '\n\n'.join(i.get('text') or '' for i in items if i.get('type') == 'message' and i.get('role') == 'user')
        with run.telling:
            read = [ident for ident, text in run.told_now.items() if text in texts]
            if read:
                self.has_read(run, read)

    def has_read(self, run, read):
        run.held = None  # a save held back from before is not what they asked for any more
        with self.app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            taken = all([page_work.read(db, run.job, ident) if run.kind.name == 'page' else steering.read(db, run.job, ident, self.now().isoformat()) for ident in read])
        for ident in read:
            run.told_now.pop(ident, None)
        if not taken:
            self.halt(run.job)
            return
        LOG.info('engine run read %d new message(s) of the owner', len(read))

    def unheard(self, run):
        """Why this run changes nothing more now, asked between the steps of one call; '' for one that hears nothing or has read it all."""
        if not run.hears or run.kind.name != 'preparation':  # a page's save says so itself
            return ''
        with self.app.store.connect() as db:
            return steering.refusal(db, run.job, True, False)

    def told(self, run, way):
        """A route as the engine gets it, with what this run is for and whether a tool or a message may show its model a picture."""
        return {**way.for_work(run.work).told(), 'sees': documents.sees(self.app.config, way), 'pictures': reads_pictures(self.app.config, way)}

    def draft_of(self, job):
        """(the draft this run is saving, as far as it is written; whether it is being written now), for the owner's page."""
        run = self.runs.get(job)
        return run.writing.draft(run) if run and not run.over.is_set() else ('', False)

    def call_of(self, job):
        """The Machine's own call this run's model is putting down right now, as far as it goes, for the line on its to-do."""
        run = self.runs.get(job)
        return run.writing.call() if run and not run.over.is_set() else None

    def found(self, job):
        """The run going under this id, taken up again when the app ended in the middle of it; else None."""
        with self.lock:
            return self.runs.get(job) or self.taken_up(job)

    def taken_up(self, job):
        """Once, and only when it is known what became of each step: what only looks is asked again, and of the rest
        The Machine's own record says whether it was done. Where it can't say, the run is lost and the person is told so."""
        with self.app.store.connect() as db:
            row = runtime_items.run(db, job)
        kind = row and kinds.of(row['kind'])
        if not kind:
            return None
        run = self.run(job, row['session'], kind)
        items, waiting, at, since = run.kept.left()
        checks.taken_up(run, since)
        if row['status'] == 'lost':
            return None
        if row['status']:
            run.end({'status': row['status'], 'error': row['error']})
        elif not waiting and self.answered(run, since):
            self.over(run, self.answered(run, since))
        else:
            run.background, run.thinking, way = row['background'], row['thinking'], self.route(row)
            run.ways += [way] if way else []
            ended = {}
            with self.app.store.connect() as db:
                for call in waiting:
                    if not tools.together(run, call['name'], call['arguments']):
                        ended[call['id']] = (sessions.outcome(db, job, call) if policy.RULES[kind.name].journal else
                                             sessions.reviewed(db, job, call) if kind.name == 'review' else json.dumps({'error': kind.cut_off}) if kind.cut_off else None)
                if None in ended.values():
                    runtime_items.mark(db, job, status='lost', error='cut_off')
                    return None
            if 'saved' in ended.values():
                run.held = None  # a later save went through
                self.over(run, {'status': 'ok', 'text': ''})
                self.runs[job] = run
                return run
            if row['resumed'] or not items or run.way is None or self.now() - dt.datetime.fromisoformat(at) > RECENT:
                return None
            run.kept.add([{'type': 'result', 'call': call, 'output': output} for call, output in ended.items()])
            run.work = run.work or self.work(job)
            try:
                self.again(run)
            except (OSError, RuntimeError):
                return None
            threading.Thread(target=self.follow, args=(run,), name='engine-run', daemon=True).start()
        self.runs[job] = run
        return run

    def work(self, job):
        """What a run taken up again is for, as the app works it out again; None when it can't: never a guess."""
        try:
            return self.app.action('run_purpose', {'job_id': job}).get('purpose')
        except Exception as error:  # noqa: BLE001 - only a count hangs on it, never the run
            LOG.warning('run purpose unknown error=%s', type(error).__name__)

    def answered(self, run, items):
        """How this run had ended when only its end wasn't written down: with its last word, or with a save that ends it. None
        when it goes on: also when it may not stop yet and can still be told so."""
        last = items[-1] if items else {}
        if last.get('type') == 'message' and last.get('role') == 'assistant':
            if not self.left_open(run):
                return {'status': 'ok', 'text': last.get('text')}
            return self.unfinished(run, {'status': 'ok', 'text': last.get('text')}) if self.told_open(run) >= run.kind.told else None
        asked = {i['id']: i for i in items if i.get('type') == 'call'}
        if any(i.get('type') == 'result' and i['call'] in asked and hand_over.went(asked[i['call']]['name'], i['output']) for i in items):
            return HANDED
        call = asked.get(last.get('call'))
        return {'status': 'ok', 'text': ''} if call and finish.ends(run.kind, call['arguments'], last['output']) else None

    @staticmethod
    def unfinished(run, said):
        """The end of a run that was told and still saved nothing. A to-do's is the app's to judge, with its own retry."""
        return said if run.kind.name == 'preparation' else NOT_FINISHED

    def left_open(self, run):
        if not run.kind.must_end or run.held or self.used_up(run):  # held: that save goes through at the end (save_held)
            return ''
        try:
            with self.app.store.connect() as db:
                return finish.left_open(run.kind, db, run.job)
        except sqlite3.Error as error:  # it ends as it did; the app looks for itself
            LOG.error('engine open work unknown error=%s', type(error).__name__)
            return ''

    @staticmethod
    def told_open(run):  # what is kept can have been folded away
        return max(run.told_open, finish.told_open(run.kind, run.kept.left()[0]))

    def stopped_early(self, run, said):
        """Its end, or None when it goes on: a kind that must end with a save and stopped without one is told so, a time or two
        (Kind.told), in the same run and within its time and rounds. After that, or with nothing left, it is over (unfinished)."""
        if said['status'] != 'ok' or self.stopped_by_owner(run) or not (words := self.left_open(run)):
            return said
        seconds, rounds = int(run.kind.seconds - (time.monotonic() - run.times['request'])), run.kind.rounds - len(run.asked)
        if seconds > 30 and rounds > 0 and self.told_open(run) < run.kind.told:
            try:
                run.told_open += 1
                self.ask(run, words, seconds, rounds)
                LOG.info('engine run told what is still open')
                if run.stopped:  # meanwhile, when the engine didn't have it
                    self.engine_of(run).send({'type': 'stop', 'run': run.job})
                return None
            except (OSError, RuntimeError) as error:
                LOG.error('engine run not finished error=%s', type(error).__name__)
        return self.unfinished(run, said)

    def again(self, run):
        """This run goes on in a fresh engine, once; on another model of the owner's Claude plan, once for each. Raises when it can't."""
        steps, run.steps = run.steps, False
        if run.resumed and not steps or run.stopped:
            raise RuntimeError('not a second time')
        run.broke = False
        if steps:
            run.ways.append(on_claude(self.app.config, run.way.provider, run.way.model, run.thinking) or run.way)
            LOG.info('engine goes on with another model of the plan')
        else:
            run.resumed = True
            with self.app.store.connect() as db:
                runtime_items.mark(db, run.job, resumed=1)
            LOG.warning('engine run goes on after a restart')
        kept = run.kept.left()[0]
        self.ask(run, ((NEXT_MODEL if steps else GO_ON) + (PICTURES_AGAIN if run.attached else '')) if kept else run.message, images=run.attached)

    def hear(self, run, said):
        """On the one reader of all runs, so nothing here waits: not for the disk, not for a tool."""
        if said['type'] == 'writing':
            return run.writing.hear(said)
        if said['type'] == 'asked':
            run.no_answer = said.get('error')
        if said['type'] == 'route' and said['error'] == 'usage_limited' and said.get('wait'):
            run.lifts = run.lifts or int(time.time()) + said['wait']  # of more than one: its own model's
        if said['type'] == 'done' and said['status'] == 'lost' and not run.stopped and not run.resumed:
            run.broke = True  # the engine ended: follow() goes on with it
        elif said['type'] == 'done' and said.get('error') == 'no_model' and not run.stopped and run.way.api == claude_program.API and (claude_plan.there(run.config, run.way.model) or run.way.model) != run.way.model:
            run.broke = run.steps = True  # the owner's plan doesn't have that model: follow() goes on with the next one
        elif said['type'] == 'done' and said['status'] != 'ok' and (run.stopped or not run.held):
            run.ends(said)
            threading.Thread(target=self.ended, args=(run, said), name='engine-run-over', daemon=True).start()
        run.lines.put(said)

    def ended(self, run, said):
        """Stopped or broken: known now, also with a tool still busy, and that tool ends too. Kept first: whoever hears of it may start the
        next run at once, and where that one goes is read from how this one ended."""
        try:
            if said['status'] != 'lost':  # with its engine gone the app may be ending too: the next one sees what is left to do
                self.keep_end(run, said)
        except (OSError, sqlite3.Error) as error:
            LOG.error('engine run end not kept error=%s', type(error).__name__)  # over() tries again
        finally:
            run.end(said)
            run.let_go()

    def follow(self, run):
        """This run to its end, whatever breaks here: one nobody follows any more would read as running for good."""
        try:
            self.lines(run)
        except Exception as error:  # noqa: BLE001 - a full disk, a database locked for minutes
            LOG.error('engine run given up error=%s', type(error).__name__)
            if run.over.is_set():
                return  # how it ended is kept and told: it isn't lost
            run.stopped = True
            with contextlib.suppress(OSError, sqlite3.Error):  # what broke may be the disk
                with self.app.store.connect() as db:
                    busy = db.execute('SELECT 1 FROM preparation_calls WHERE job_id=? AND finished_at IS NULL LIMIT 1', (run.job,)).fetchone()
                self.settled(run.job, run.kind.name, 'lost', 'cut_off' if busy else 'runtime_lost')  # busy: the owner looks first (sessions.unsure)
            run.end({'status': 'lost'})  # before the engine says it stopped, which would read as the owner's own stop
            self.engine_of(run).send({'type': 'stop', 'run': run.job})
        finally:
            run.let_go()
            run.read, run.before, run.outputs = [], (), {}  # it stays in the app's list of runs; all it read needn't: megabytes

    def patient(self, run, write):
        """What a run must keep, tried again while somebody else writes to the database: its work is worth the wait. `write` is one
        transaction, so a try that failed left nothing."""
        until, said = time.monotonic() + LOCKED, False
        while True:
            try:
                return write()
            except sqlite3.OperationalError as error:
                if (getattr(error, 'sqlite_errorcode', None) or 0) & 255 not in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED) or time.monotonic() > until:
                    raise
                if not said:
                    LOG.warning('engine run waits for the database job=%s', run.job)
                said = True
                stop = getattr(self.app, 'stop', None)
                if stop.wait(0.5) if stop is not None else time.sleep(0.5):
                    raise

    def lines(self, run):
        """Its lines in order: what to keep is kept before a call that comes after it is done."""
        lookups = []
        while True:
            said = run.lines.get()
            if said['type'] == 'items':
                items = [tools.kept(run, item) for item in said['items']]
                self.patient(run, lambda items=items: run.kept.add(items))
                for item in said['items']:
                    run.outputs.pop(item.get('call'), None)  # kept now
                if run.told_now:
                    self.patient(run, lambda said=said: self.read_now(run, said['items']))
            elif said['type'] == 'fold':
                items = [tools.kept(run, item) for item in said['items']]
                self.patient(run, lambda items=items: run.kept.fold(items))
                if said.get('ms') is not None:  # not from an older engine
                    LOG.info('engine folded a session job=%s seconds=%.1f before=%s after=%s window=%s', run.job, said['ms'] / 1000, said['before'], said['after'], run.way.window)
            elif said['type'] == 'asked':
                run.asked.append(said)
                run.turns.asked(said)
                if run.kind.tokens:
                    run.spent = self.used(run) >= run.kind.tokens[0]
                self.counted(run, lambda db, run=run, said=said: model_use.asked(db, run.job, self.now().isoformat(), run.way, said))
                told = getattr(self.app, 'preparation_model_call_action', None) if run.kind.name == 'preparation' else None
                if told:  # its timing line, as the bridge tells it for OpenClaw's runs (run_timing.py); no action of the run's
                    told('preparation_model_call', {'job_id': run.job, 'duration_ms': said.get('whole_ms'), 'first_byte_ms': said.get('first_ms'), 'ok': not said.get('error')})
            elif said['type'] == 'call':
                run.times.setdefault('first_call', time.monotonic())
                call = threading.Thread(target=self.call, args=(run, said), name='engine-call', daemon=True)
                if tools.together(run, said['name'], said['arguments']):
                    call.start()
                    lookups.append(call)
                    continue
                while lookups:
                    lookups.pop().join()
                call.run()
            elif said['type'] == 'route':
                self.reroute(run, said['error'])
            elif said['type'] == 'done':
                while lookups:
                    lookups.pop().join()
                if run.broke:
                    if self.app_stops():
                        return  # left as it is: the next start takes it up, as after a restart of the app
                    said = self.went_on(run) or said
                    if said['type'] != 'done':
                        continue
                said = self.stopped_early(run, {**said, **HANDED} if run.handed and not run.stopped else said)
                if said is None:
                    continue
                return self.over(run, said)

    def reroute(self, run, error):
        """Its model gave no answer: another one, or a fresh token for this one. The engine ends the run when there is none."""
        try:
            way = after(self.app.config, run.ways, error, run.background, run.thinking)
        except Exception as failed:  # noqa: BLE001 - the run then ends with what went wrong, not here
            LOG.error('engine route failed error=%s', type(failed).__name__)
            way = None
        run.ways += [way] if way else []
        self.engine_of(run).send({'type': 'route', 'run': run.job, 'route': way and self.told(run, way)})

    def app_stops(self):
        """Whether the app itself is being stopped: systemd ends all of a service's programs at the same moment, so an engine that
        ended may only be the first of them. Its run would be taken up here, for a second, and that is allowed once."""
        stop = getattr(self.app, 'stop', None)
        return stop is not None and stop.wait(1)

    def went_on(self, run):
        """The engine ended, not the app: what became of each call is known here, so the run can always go on. Returns
        its end when it had ended, None when it is lost."""
        try:
            run.kept.add([tools.kept(run, {'type': 'result', 'call': i['id'], 'output': run.outputs.get(i['id'], sessions.NOT_DONE)}) for i in run.kept.left()[1]])
            ended = self.answered(run, run.kept.left()[3])
            if ended:
                return {'type': 'done', **ended}
            self.again(run)
            return {'type': 'again'}
        except (OSError, RuntimeError) as error:
            LOG.error('engine run lost error=%s', type(error).__name__)
            return None

    def over(self, run, said):
        if run.done:
            run.over.wait()  # ended() is keeping it
        self.save_held(run)
        if run.handed and not run.stopped and not commands.ended(run):
            said = CUT_OFF  # OpenClaw never starts beside a command of ours: the owner looks first
        self.patient(run, lambda: self.keep_end(run, said))
        LOG.info('engine run ended kind=%s status=%s error=%s', run.kind.name, said['status'], said.get('error'))
        if run.kind.name in TOLD:
            LOG.info('engine run turns job=%s %s', run.job, run.turns.line())
        run.attached = ()  # a run that is over stays in the list; its pictures needn't
        said = codes.clean(run, said)
        run.end(said)
        self.said(run, said)
        if run.kind.name == 'preparation' and (ended := getattr(self.app, 'preparation_ended', None)):
            ended(run.job)
        if run.kind.name == 'page':
            page_work.go(self.app)
        if run.kind.name == 'pagemaker':
            page_making.over(self.app, run.job)
        if run.kind.name == 'finding':
            used = [a['usage'] for a in run.asked if a.get('usage')]
            finding_run.ended(run.job, said['status'], said.get('error'), [sum(u.get(k) or 0 for u in used) for k in ('input', 'output')],
                              f'{run.way.provider}/{run.way.model}' if run.way else '')

    def keep_end(self, run, said):
        if not run.over.is_set():
            self.look_again(run, said.get('error'))  # first: whoever reads how it ended finds the sign-in noted
        self.settled(run.job, run.kind.name, said['status'], said.get('error') or self.why(run, said['status']) or said.get('error'))

    def look_again(self, run, error):
        """The check of the AI goes now, when a run ended on something it can tell: a sign-in that ended, a provider that is down."""
        if error == 'auth_failed' and run.way and run.way.api == claude_program.API:
            claude_signin.refused()  # everything waits for them to sign in again, or for the check, to say it is fine
        elif error not in ('provider_error', 'connection_error', 'no_model'):  # is it down? Then work nobody waits for is held until it answers (App.ai_away)
            return
        with self.app.store.connect() as db:
            model_check.ask_recheck(db)

    def why(self, run, status):
        """What its row says beside how it ended, for steps_back: a to-do's run that left no result, or one whose time went while it
        waited for a model that gave no answer."""
        if status == 'ok' and run.kind.name == 'preparation' and not run.stopped and self.left_open(run):
            return steps_back.NOT_SAVED
        return run.no_answer if status == 'timed_out' else None

    def settled(self, job, kind, status, error):
        """How a run ended is kept, and said once when this one gives its kind of work to OpenClaw."""
        ours = not self.stepped_back(kind)
        with self.app.store.connect() as db:
            runtime_items.mark(db, job, status=status, error=error)
        if ours and self.stepped_back(kind) and owner_settings.of(self.app.config).openclaw:
            LOG.warning('kind=%s goes to OpenClaw for a day, or until the next version: two runs in a row failed in our engine, the last status=%s error=%s', kind, status, error)

    def call(self, run, said):
        """A tool call: decided on and done here. Once the run is stopped or over, nothing of it is."""
        if run.stopped or run.done or run.broke:
            return
        begun, broke = time.monotonic(), None
        said = checks.instead(run, said)
        output = HANDED_ON if run.handed else checks.before(run, said['name'], said['arguments'], self.now(), lambda action: self.theirs(run, action), locale_prefs.language_of(self.app.config))
        run.held, held = said if output else run.held, bool(output)
        try:
            output = output or tools.call(run, said['call'], said['name'], said['arguments'])
        except Exception as error:  # noqa: BLE001 - a gate that breaks allows nothing
            broke = type(error).__name__
            LOG.error('engine call failed error=%s', broke)
            output = '{"error": "The Machine could not check this step, so it was not done."}'
        if run.held is not said:
            checks.after(run, said['name'], said['arguments'], output)
        took = int((time.monotonic() - begun) * 1000)
        self.counted(run, lambda db: model_use.called(db, run.job, self.now().isoformat(), 'held' if held else said['name'], took, broke))
        run.turns.called(said['name'], said['arguments'], time.monotonic() - begun, bool(broke), getattr(output, 'slow', ''))
        run.outputs[said['call']] = output
        run.handed = run.handed or hand_over.went(said['name'], output)
        if run.handed:
            run.held = None  # a save a check held back is in its notes, not on the to-do
        end = run.handed or finish.ends(run.kind, said['arguments'], output)
        if self.used_up(run):  # what it saved stays; the rest is for a next run
            end = True
        run.waits = run.waits if (waits := finish.waits(said['arguments'], output)) is None else waits
        run.blocked = finish.action(said['arguments']) == 'preparation_blocked' if end else run.blocked
        image = getattr(output, 'image', None)  # with a tool's words (documents.Seen): only their number is kept
        if self.stopped_by_owner(run):
            return  # an answer would be one more question to the model
        if steering.READ_FIRST in output:
            self.steer(run)  # so it is there before this answer
        self.engine_of(run).send({'type': 'result', 'run': run.job, 'call': said['call'], 'output': output, **({'images': [documents.url(image)]} if image else {}), **({} if end is None else {'end': end})})

    def counted(self, run, write):
        """A count of the run's. A database that is busy loses the count, never the run."""
        try:
            with self.app.store.connect() as db:
                write(db)
        except sqlite3.Error as error:
            LOG.warning('engine run not counted job=%s error=%s', run.job, type(error).__name__)

    @staticmethod
    def used(run):
        """The tokens of this run so far, in and out, as its provider counts them."""
        return sum((a['usage'].get('input') or 0) + (a['usage'].get('output') or 0) for a in run.asked if a.get('usage'))

    def used_up(self, run):
        return bool(run.kind.tokens) and self.used(run) >= run.kind.tokens[1]

    def theirs(self, run, action):
        """The texts of the to-do's messages a draft may answer: an email's only when it goes to someone on them, as another person may have another
        language. None when the owner's notes set a language: that goes above theirs."""
        if self.app.notes_set_language() is not False:
            return []
        with self.app.store.connect() as db:
            row = db.execute('SELECT suggestion_id FROM preparations WHERE job_id=?', (run.job,)).fetchone()
        to = [address for _, address in mail_senders.addresses(action.get('to'))]
        return [m['body'] for m in (self.app.to_do_messages(row[0]) if row else ()) if not to or any(a in m['who'] for a in to)]

    @staticmethod
    def save_held(run):
        """A result checks.py held back, when the run ended without saving another: the owner gets it as it was."""
        if run.held and not run.stopped:
            try:
                tools.call(run, run.held['call'] + '-held', run.held['name'], run.held['arguments'])
            except Exception as error:  # noqa: BLE001 - the run ends either way
                LOG.error('engine held save failed error=%s', type(error).__name__)

    def act(self, name, args):
        """An action as an agent's call gets it: Slack members by name, never their ids (machine/web/handler.py)."""
        if name == 'signin_code':  # no action: nothing outside the app may ask for one (machine/app/live_reads.py)
            return self.app.signin_code(args['job_id'], args['host'])
        return self.app.store.slack_named_out(self.app.action(name, args))

    def said(self, run, done):
        """What the run said and used, for The Machine's own record (run_record.said), as the plugin reports it."""
        used = [a['usage'] for a in run.asked if a.get('usage')]  # of both engines, for a run that went on in a second one
        provider, model = (run.way.provider, run.way.model) if run.way else (None, None)
        model = next((a['model'] for a in reversed(run.asked) if a.get('usage') and a.get('model')), model)  # the claude program went to another one itself
        tokens = [sum(u.get(k) or 0 for u in used) if used else done.get(of) for k, of in (('input', 'tokens_in'), ('output', 'tokens_out'))]
        if run.kind.name != 'preparation':  # nobody reads its words; of a review OpenClaw's own files say which model it was (run_stamp.models)
            with self.app.store.connect() as db:
                run_record.report(db, run.job, self.now().isoformat(), provider, model, *tokens)
            return
        self.app.action('preparation_run_said', {'job_id': run.job, 'provider': provider, 'model': model, 'tokens_in': tokens[0], 'tokens_out': tokens[1],
                                                 'text': [{'text': done['text']}] if done.get('text') else []})

    def status(self, request):
        job = request['job_id']
        run = self.found(job)
        if run is None:  # the app ended in the middle of a step that may have been done
            with self.app.store.connect() as db:
                if (row := runtime_items.run(db, job)) and row['status'] is None:
                    runtime_items.mark(db, job, status='lost')  # told once, so `assistant busy` no longer counts it
            return {'run_id': job, 'status': 'lost', 'error': 'runtime_lost', 'error_phase': 'runtime'}
        if run.done is None or not run.over.is_set():
            return {'run_id': job, 'status': 'pending'}
        status = run.done['status']
        if status == 'aborted' and run.kind.name != 'preparation':
            status = 'timed_out'  # as helpers/preparation-run.mjs: a review is stopped for its time only, and its tries count that
        failed = {'timed_out': 'runtime_timeout', 'aborted': 'runtime_aborted', 'lost': 'runtime_lost', 'error': run.done.get('error') or 'runtime_error'}.get(status)
        why = WHY.get(failed)
        if why == 'auth_failed' and run.way and run.way.api == 'chatgpt' and own_chatgpt.status(self.app.config).get('signed_in'):
            why = 'provider_error'  # the sign-in is there, only its new token isn't yet: it waits, as for a service that is away
        return {'run_id': job, 'status': status, **({'error': failed, 'error_phase': 'model' if status == 'error' else 'runtime'} if failed else {}),
                # as OpenClaw's receipt: the owner's sign-in or the AI service, not a bug and none of the to-do's own tries
                **({'reason': why} if why else {}), **({'retry_at': run.done['retry_at']} if run.done.get('retry_at') else {}),
                **({'fallback_left': True} if failed == 'usage_limited' and more_there(self.app.config, run.background) else {})}

    def halt(self, job):
        """The owner's Stop, at once: its steps do nothing more from here on, and its model is asked nothing more. stop() then settles it."""
        if (run := self.runs.get(job)) and run.done is None:
            run.stopped = True
            self.engine_of(run).send({'type': 'stop', 'run': job})

    def stopped_by_owner(self, run):
        """Whether Stop is down for this run, also when nobody told it yet: it ends here then."""
        if run.kind.name != 'preparation' or run.stopped:
            return run.stopped
        with self.app.store.connect() as db:
            stopped = steering.stopped(db, run.job)
        if stopped:
            self.halt(run.job)
        return stopped

    def stop(self, request):
        run = self.runs.get(request['job_id'])
        with self.app.store.connect() as db:
            if run is None and not (runtime_items.run(db, request['job_id']) or {}).get('status'):
                runtime_items.mark(db, request['job_id'], status='aborted')  # and it isn't taken up again
        if run is not None and run.done is None:
            run.stopped = True
            self.engine_of(run).send({'type': 'stop', 'run': request['job_id']})
        if run is not None:
            run.over.wait(5)
        return self.status(request)
