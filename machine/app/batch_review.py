"""A signal review as batched, structured single-shot calls instead of an agent turn: how every review run goes that
fits (batch_fits), with no setting (review_worker batch was one until 2026-12; an old config.json that still has it
changes nothing). A mixin of assistant.App (APP_MIXINS); App.review_step calls batch_review in place of the Gateway's runner.

An agent turn carries a long agent prompt and pages through the batch with tool calls, each one a round trip that
resends the whole conversation. Here the service claims the batch itself (begin_analysis, every analysis_page, the
review's light status, the rest of clipped bodies), asks the model once per BATCH_SIGNALS messages with a lean prompt
(machine/prompts/batch_review.py) for one JSON answer, and applies it through the very actions an agent turn calls:
suggest, looks_handled, promise (a refund too), remember_fact, handoff_on_it, graph (a role a message shows) and
finish_analysis, each under the run's stamp (run_stamp.bound), so dedupe, the newer-message and automated-mail checks,
Work or Personal, Work Fleet sharing, the proposal log and the run record stay the one place they are. What a check
told back goes to the model in at most FOLLOW_UPS short calls more, with the newer messages it names. An answer entry
in the wrong shape is told back too, never a reason to fail the run, apart from moves and team entries (MalformedAnswer:
the finish would mark their messages reviewed without them); a team verdict shared_graph.judge can't take is left out
(the thread stays the owner's). A to-do still refused before its save when the follow-ups end defers its
messages, never the batch's others; a failed save is held back by finish_analysis without a deferral. Signals the
claim's first page left out for its size (claim_reply.fit left_out) are read with events and reviewed in the run.

Only a run with nothing that needs lookups goes this way (batch_fits): boards to sort or suggest, a board's look
through the history, project organizations to check, roles to find for people on open to-dos (the rest wait for the
roles run, App.roles_backlog_step), unnamed work, possibly slipped mail and drafts to learn from go to the agent turn
as before. A claim only an agent turn can take, seen when it is read before any call (a body too long to read whole
here, context that leaves too little room for messages: HandOver), goes to an agent turn in the same run, no failure.
In a first look a body too long gets a call of its own here instead, with its start and end (batch_shorten).
Once an agent turn ended ok without finishing it (review_loop.UNFINISHED), a body too long goes to no agent turn again:
the claim is reviewed here, that message in the same short way (review_loop.py).
Anything that fails here (no model, an answer that can't be read twice, a
finish still refused, any other error, the setup's included) ends the run with an error, its type in the error
reports (a finish still refused, NotFinished, works as meant: logged only): its claim goes back, unreviewed, and the
next run is an agent turn, which resumes it. Only when the AI gave no answer at all is the next run batched once more. So does a batched run
lost when the service stopped mid-run (batched_run). Once an agent turn ended (App.review_step), runs are batched again. Bounded: one claim per run (at
most 120 messages), at most MAX_CHUNKS calls of messages, each with at most FOLLOW_UPS more, each asked once more when
unreadable (model_reply.ask); no call, re-asks and follow-ups included, starts after the run's deadline
(review_worker timeout_seconds less FINISH_RESERVE), and each call's timeout is what is left of it. Messages past
either bound are released (finish_analysis _released_ids): unreviewed, with no deferral counted, so the next run
takes them in their place. A call of messages that ran out of its time (TooSlow: the Gateway's wait, about two
minutes, or the run's deadline) goes again as two halves, each its own call (batch_part), not the whole run failed and
handed to a slower agent turn: a model's answer time follows its output, and on a reasoning model that output now and
then runs to many times its usual size (2026-12-12: a first look's 40 messages took 16k output tokens where 20 took
1.9k; one call in about 900 that size on Included AI went past 8k), so a smaller call is the likely way through. A
single message that ran out of time ends the run as before; a follow-up that did ends its round, as one past the deadline.
A first look's batched run that failed is never handed to an agent turn (an agent turn on a first look's claim ran
past 12 minutes on 2026-12-12, its context growing to 105k tokens a call): its next run is batched again, with half the
messages per call for each first-look failure in a row (FIRST_LOOK_SHRINK, down to one), until a run ends ok. The first
look's own tries (FIRST_LOOK_TRIES) bound how often that is.

What the calls used goes on the run's record as an agent turn's does (run_record.report: provider, model, tokens in
and out on run_attempts), from what the model service says each answered call used (model_service.counted): an agent
turn's come from its session, and these calls have none OpenClaw keeps. A call through the CLI says nothing."""
import json
import logging
import re
import sqlite3
import time

from machine import error_feed
from machine.graph import core as graph
from machine.help import chat as help_chat
from machine.learning import loop as learning_loop, memory_use
from machine.meetings import chat_plans
import model_service
from machine.runs import note_history
from machine.runs import run_record
from machine.runs import run_stamp
from machine.shared_graph import core as shared_graph
from machine import feature_flags, model_reply
from machine.app import plan_later, plan_look, plan_todos, review_loop, review_status
from machine.app.settled import without_settled
from machine.faults import fault_frames
from machine.store import review_saves
from machine.prompts.batch_review import CLAIM_PARTS, MEETING_RULE, batch_prompt, follow_up, instructions
from machine.store.facts import read_private
from machine.store.review import REVIEW_SESSION_PREFIX, NotFinished
from machine.text import encoded, no_you
from models import background_model
import timeutil
from timeutil import now

LOG = logging.getLogger('personal-assistant')

BATCH_SIGNALS = 40   # messages per call, as the first pass (machine/store/first_pass.py BATCH)
BATCH_CHARS = 90000  # and characters of messages per call
FOLLOW_UPS = 2       # calls more for what the service told back, per batch
CLIPPED_CHARS = 30000  # the rest of clipped bodies read for a claim, at most
CALL_TIMEOUT = 300
SHOWN_START, SHOWN_END = 10000, 5000  # of a body longer than that: its start and end, in a call of its own (within MIN_ROOM)
MAX_CHUNKS = 6       # calls of messages per run (120 messages are 3 by count; long ones split into more by characters)
RUN_TIMEOUT = 1500   # review_worker timeout_seconds when unset
FINISH_RESERVE = 60  # seconds of the run kept for finish_analysis after the last call
# Characters of one call's prompt, everything included (USER.md, status, context, a follow-up's lines): the model
# runner takes at most 200,000 (MAX_PROMPT, model-run-service.mjs); the rest is for the re-ask's line (model_reply.AGAIN)
PROMPT_CHARS = 195000
MIN_ROOM = 20000     # characters left for messages, at least, or the run goes to the agent turn
BATCH_FAILS = 2      # batched runs in a row that failed on one claim: that claim goes to agent turns until it is done
clock = time.monotonic


class HandOver(ValueError):
    """The claim, read before any call, is one only an agent turn can take (a body too long to read whole here, or
    context that leaves too little room for messages): the agent turn takes it in the same run (App.review_step), so
    the run is no failure. Its one argument is a fixed reason of this code."""


class TimeUp(ValueError):
    """The run's deadline came before a call could start."""


class TooLong(ValueError):
    """A call's prompt would pass PROMPT_CHARS: the run ends with an error and the next one is an agent turn."""


class TooSlow(ValueError):
    """A call ran out of its time with no answer (the model was still writing it): batch_part asks its messages again in
    two halves; a single message, or the finish's retry, ends the run with an error as any other failed call."""


# What only an agent turn can do (it looks things up with graph and events): a run with any of these goes there
AGENT_PARTS = ('sorting', 'fitting', 'backfill', 'boards', 'orgs', 'roles', 'unnamed', 'slipped', 'next_steps')
# Keys of a to-do the answer may give, passed to suggest as they are (the agent's own suggest args)
TODO_KEYS = ('event_ids', 'card_id', 'title', 'body', 'personal', 'due', 'when', 'urgent', 'importance', 'shape', 'prepare_ahead', 'owner_step', 'waiting_on',
             'project', 'org', 'done_when', 'done_check', 'bill', 'asks', 'expires_at', 'expires_what', 'mail_asks', 'reopen', 'separate',
             'based_on', 'family_with', 'handoff_to', 'newer_checked', 'company', 'skill_hint', 'meet', 'awaiting_event_id', 'gateway_message_id')
SLOW_PARTS = ('preferences', 'facts', 'promises', 'batch_facts', 'sources', 'notes', 'handoffs')  # batch_prompt's from the run's parts
HANDLED_KEYS = ('suggestion_id', 'reason', 'event_ids', 'paid', 'plan_changed', 'owner_quote')  # and next, waiting_on (batch_apply)
PROJECT_NAME = 60  # characters, graph.project_id's most
# A move's (stages) fields that are text: one of another type is an answer the finish can't be trusted with (Answers.add)
STAGE_TEXT = ('project', 'board', 'stage', 'reason', 'next', 'org', 'condition', 'proof', 'url', 'separate_reason')
PROMISE_KEYS = ('id', 'direction', 'event_id', 'who', 'what', 'due', 'owner_step', 'personal', 'company', 'status', 'reason', 'event_ids', 'refund', 'owner_quote', 'work')
FACT_KEYS = ('id', 'text', 'decision_id', 'quote', 'kind', 'about', 'private', 'replaces', 'until', 'ended', 'reason', 'event_ids', 'edit_id', 'alerts')

ID_KEYS = ('suggestion_id', 'card_id', 'event_id', 'id', 'decision_id', 'edit_id', 'ask_id')  # one id each: text or a number


def id_refusal(name, args):
    """Why an entry can't be applied for want of a usable id, in words the model can act on, or None: an answer that
    left the to-do out, or gave a list for an id, ended the whole run (2026-12-22)."""
    for key in ID_KEYS:
        if key in args and not isinstance(args[key], (str, int)):
            return f'{key} is one id, as text or a number, not a list or an object'
    if name == 'looks_handled' and not args.get('suggestion_id'):
        return 'suggestion_id is missing: the id of the open to-do that is handled. With no open to-do for it, leave this entry out'
    return None


def batch_fits(parts, offered=(), owner=''):
    """Whether a review run can go as batched calls: none of the blocks only an agent turn can answer was built for it,
    no drafts or notes to learn from were offered (they go with the agent turn, which records them as offered), and the
    prompt without its messages (the owner's USER.md included) leaves at least MIN_ROOM for them."""
    if any(parts.get(key) for key in AGENT_PARTS) or offered:
        return False
    fixed = batch_prompt(['work'], [], {}, {}, owner=owner, **{k: parts.get(k) or '' for k in SLOW_PARTS})
    return len(fixed) + MIN_ROOM <= PROMPT_CHARS


def part_sizes(views, status, claim, context):
    """How many characters each part of a claim's prompt has, for the log: which one grew shows without reading any of it.
    After them how many done to-dos its status dropped and open ones it shortened to fit, when it did."""
    sizes = {'instructions': len(instructions(context['handled_next'], context['plans'])), **{k: len(v) for k, v in context.items() if isinstance(v, str)},
             'status': len(encoded(status)), **{k: len(encoded(claim[k])) for k in CLAIM_PARTS if claim.get(k)}, 'messages': len(encoded(views)), **review_status.left(status)}
    return ' '.join(f'{k}={n}' for k, n in sizes.items() if n)


def message_room(accounts, status, claim, context):
    """Characters left for messages in every call of a claim: the limit less the prompt without them, less what a call
    adds with them besides their own text (the meeting rule when one is a meeting's record, the count's digits; chunks
    counts each one's comma). Packed to the last character, a call with a meeting's record once passed the limit."""
    extra = len('\n\n' + MEETING_RULE) + len(str(BATCH_SIGNALS))
    return PROMPT_CHARS - len(batch_prompt(accounts, [], status, claim, **context)) - extra


def chunks(views, size=BATCH_SIGNALS, chars=BATCH_CHARS):
    """The claim's messages in calls of at most size messages and at most chars characters as the batch's list shows
    them (each with its comma), in the claim's order; one longer than chars goes alone (batch_round refuses it)."""
    out, current, used = [], [], 0
    for view in views:
        length = len(encoded(view)) + 1
        if current and (len(current) >= size or used + length > chars):
            out.append(current)
            current, used = [], 0
        current.append(view)
        used += length
    return out + ([current] if current else [])


def ids_in(value):
    """The message ids in an answer's list (numbers, or digits as text)."""
    return [int(i) for i in value if str(i).isdigit()] if isinstance(value, list) else []


def picked(item, keys):
    return {k: item[k] for k in keys if k in item and item[k] is not None} if isinstance(item, dict) else {}


def shaped(answer, key):
    """(the objects in an answer's list, what was not one): a key in another shape (one object, text) or an entry that
    is no object is never applied and never a reason to fail the run; batch_apply tells it back."""
    value = answer.get(key)
    if value is None or value == [] or value == {} or value == '':
        return [], []
    if not isinstance(value, list):
        return [], [value]
    return [e for e in value if isinstance(e, dict)], [e for e in value if not isinstance(e, dict)]


def entries(answer, key):
    """The objects in an answer's list (shaped), the rest left out."""
    return shaped(answer, key)[0]


def project_name(name):
    """A project's name as graph.project_id takes it: a longer one ends at its last whole word that fits. One such name refused the
    whole finish, twice, and with it the run (December 2026, a Dutch review)."""
    name = ' '.join(name.split())
    if len(name) <= PROJECT_NAME or name.startswith('project:'):
        return name
    LOG.info('batch review shortened field=project')
    return name[:PROJECT_NAME + 1].rpartition(' ')[0].rstrip(' ,;:-') or name[:PROJECT_NAME]


def message_ids(item):
    """The message ids an answer entry names (event_ids, event_id), whatever its shape."""
    if not isinstance(item, dict):
        return set()
    return set(ids_in(item.get('event_ids'))) | ({int(item['event_id'])} if str(item.get('event_id') or '').isdigit() else set())


def unspoken(answer, batch):
    """The messages of the batch the answer says nothing about."""
    return batch - set().union(*(message_ids(item) for value in answer.values() if isinstance(value, list) for item in value))


def explained(answer):
    """The message ids the answer gives a no_todo with a why for (as Answers.add keeps them)."""
    return {int(e['event_id']) for e in entries(answer, 'no_todo') if str(e.get('event_id') or '').isdigit() and str(e.get('why') or '').strip()}


def batched_run(db, run_id):
    """Whether a run went as batched calls: its record names the batched instructions (BatchReviewApp.batch_review).
    A batched run that ends lost (the service stopped mid-run) failed as a batched one: the next run is an agent turn."""
    try:
        return bool(db.execute("SELECT 1 FROM run_inputs WHERE run_id=? AND kind='instructions' AND ref='review.batch_instructions' LIMIT 1",
                               (str(run_id),)).fetchone())
    except sqlite3.Error:
        return False


def batch_spent(db, run_id, used, at):
    """After the run ended: what its calls used on its record, as run_stamp.models puts an agent turn's (run_record.report:
    the first model fills the open attempt, another one is a fallback attempt), summed per model in the order they
    answered. Never raises."""
    totals = {}
    for call in used:
        key = (call.get('provider'), call.get('model'))
        got = totals.setdefault(key, [0, 0])
        got[0] += call.get('input') or 0
        got[1] += call.get('output') or 0
    try:
        for (provider, model), (tokens_in, tokens_out) in totals.items():
            run_record.report(db, run_id, at, provider, model, tokens_in, tokens_out)
    except sqlite3.Error as error:
        LOG.error('batch review error=%s at=tokens', type(error).__name__)


def failed_at(error):
    """Where a failed run's error was raised, as frames of The Machine's own code (fault_frames: file, line, function,
    never values): (the innermost one, the deepest one in this file: the run's step that called it). None for one
    that isn't there."""
    try:
        frames = fault_frames(error.__traceback__, keep=None)
    except Exception:  # noqa: BLE001 (reporting a failure must never cause one)
        return None, None
    here = [f for f in frames if f['file'] == 'machine/app/batch_review.py']
    return (frames[-1] if frames else None), (here[-1] if here else None)


def place(frame):
    return f"{frame['file']}:{frame['line']}:{frame['function']}" if frame else '-'


class MalformedAnswer(ValueError):
    """An answer whose moves (stages) or team entries are in a shape finish_analysis can't be trusted with: the run
    fails (batch_failed) and the next run, an agent turn, reviews its claim, instead of a finish that would mark those
    messages reviewed without them."""


def message_id(value):
    """A message id as an answer may give it: a number, or ASCII digits as text (str.isdigit() also passes "\u00b9")."""
    return (isinstance(value, int) and not isinstance(value, bool) and value >= 0) or (
        isinstance(value, str) and re.fullmatch(r'[0-9]{1,18}', value) is not None)


def malformed(answer):
    """What is wrong with the answer's moves (stages) or team entries, as fixed words of this code ('stages' when the
    value is no list, 'stages.entry' for an entry that is no object, 'stages.event_id' for one with no message id,
    'stages.<field>' for a text field that isn't text); None when they are fine. Empty means none, in any shape
    (shaped): [], {}, "" carry no move to lose."""
    for key, text in (('stages', STAGE_TEXT), ('team', ('share', 'line', 'group'))):
        value = answer.get(key)
        if value is None or value == [] or value == {} or value == '':
            continue
        if not isinstance(value, list):
            return key
        for e in value:
            if not isinstance(e, dict):
                return f'{key}.entry'
            if not message_id(e.get('event_id')):
                return f'{key}.event_id'
            wrong = [k for k in text if e.get(k) is not None and not isinstance(e[k], str)]
            if wrong:
                return f'{key}.{wrong[0]}'
    return None


class Answers:
    """What a run's answers say for finish_analysis, gathered over its calls: later answers add to earlier ones."""

    def __init__(self, used=None):
        self.used = [] if used is None else used  # what each answered call used (model_service.counted)
        self.no_todo, self.replies, self.stages, self.team, self.defer, self.summary = {}, {}, [], {}, set(), []
        self.projects, self.read = {}, {}
        self.made = {}  # {to-do id: its title}, saved by this run's answers so far: its later calls' status is from before them
        self.released = set()  # never asked (the run's cap or deadline): unreviewed, with no deferral counted

    def add(self, answer, batch):
        wrong = malformed(answer)
        if wrong:  # before anything is left out: fixed words only (key and field), never the answer's text
            raise MalformedAnswer(wrong)
        for key, into in (('no_todo', self.no_todo), ('replies', self.replies)):
            for entry in entries(answer, key):
                if str(entry.get('event_id') or '').isdigit() and int(entry['event_id']) in batch and str(entry.get('why') or '').strip():
                    into[int(entry['event_id'])] = {'event_id': int(entry['event_id']), 'why': str(entry['why'])}
        for entry in entries(answer, 'team'):
            # a verdict shared_graph.judge can't take is no verdict: that thread stays the owner's until a review judges it
            if str(entry.get('event_id') or '').isdigit() and int(entry['event_id']) in batch and entry.get('share') in shared_graph.VERDICTS:
                self.team[int(entry['event_id'])] = {**entry, 'event_id': int(entry['event_id'])}
        self.stages += [{**s, **({'project': project_name(s['project'])} if s.get('project') else {})} for s in entries(answer, 'stages') if str(s.get('event_id') or '').isdigit() and int(s['event_id']) in batch]
        if isinstance(answer.get('projects'), dict):
            for name, ids in answer['projects'].items():
                if isinstance(name, str) and name.strip():
                    self.projects.setdefault(project_name(name), []).extend(i for i in ids_in(ids) if i in batch)
        if isinstance(answer.get('read'), dict):
            for group, ids in answer['read'].items():
                if isinstance(group, str):
                    self.read.setdefault(group, []).extend(i for i in ids_in(ids) if i in batch)
        self.defer |= {i for i in ids_in(answer.get('defer')) if i in batch}
        if isinstance(answer.get('summary'), str) and answer['summary'].strip():
            self.summary.append(' '.join(answer['summary'].split())[:300])

    def finish(self, analysis_id, ids, host):
        projects = {n: sorted(set(v)) for n, v in self.projects.items() if v}
        released = sorted(set(ids) & self.released - self.defer)
        return {'analysis_id': analysis_id, 'summary': ' '.join(self.summary)[:4000] or 'Reviewed.',
                'reviewed_ids': [i for i in ids if i not in self.defer and i not in self.released],
                '_released_ids': released,  # also when empty: it says this run can't be asked anything back (Store.second_look)
                'no_todo': list(self.no_todo.values()), **({'replies': list(self.replies.values())} if self.replies else {}),
                **({'projects': projects} if projects else {}), **({'stages': self.stages} if self.stages else {}),
                **({'team': list(self.team.values())} if self.team else {}), **({'read': self.read} if self.read else {}), **host}


class BatchReviewApp:
    ACTIONS = {}  # no actions: App.review_step runs it

    def batch_review_on(self):
        """Batched, unless the last batched run failed: then agent turns, the first of which resumes its claim, until
        one makes progress on a claim (review_end); and while a claim failed BATCH_FAILS batched runs in a row, until
        it is done. Nothing is marked reviewed by this: the claim stays the agent turns' to finish."""
        return not self.__dict__.get('_batch_agent_next') and all(
            n < BATCH_FAILS for n in self.__dict__.get('_batch_fails', {}).values())

    def batch_review_model(self, request):
        """(model ref, thinking) for the calls: a first look's fallback (App.first_look_model), the fallback that carries
        work at the main model's limit, else the background model; (None, None): the main model."""
        if request.get('provider') and request.get('model'):
            return f"{request['provider']}/{request['model']}", None
        over = self.limit_fallback() if hasattr(self, 'limit_fallback') else None
        swap = tuple(over.split('/', 1)) if over else background_model(self.config)
        return ('/'.join(swap) if swap else None), None

    def batch_ask(self, prompt, model, deadline=None, used=None):
        """One call's JSON answer (a dict); asked once more when it can't be read (model_reply.ask). No call, the
        second one included, starts after the deadline (TimeUp), and none may run past it. What each call used, the
        unreadable one too, goes into `used`. A call that failed for want of time (help_chat.too_long, or one that took
        all the time it had: the helper's "can't reach" after the Gateway's wait says the same) raises TooSlow."""
        given = self.__dict__.get('batch_turn')

        def turn(text):
            left = CALL_TIMEOUT if deadline is None else deadline - clock()
            if left < 1:
                raise TimeUp  # never shown: batch_round releases the batch or stops its follow-ups
            timeout, start = min(CALL_TIMEOUT, int(left)), clock()
            try:
                if given:
                    return given(text)
                return model_service.run(self.config, text, model[0], model[1], timeout=timeout, usage=used, purpose='batch_review')
            except help_chat.Unavailable as error:
                if error.reason == 'late' or clock() - start >= model_service.gateway_wait(timeout):
                    raise TooSlow('call') from error
                raise
        return model_reply.ask(turn, prompt, model_reply.read)

    def batch_review(self, run, request, memory_rows, parts, extras=''):
        """The run's review as batched calls: a receipt like the Gateway runner's final one ({'status': 'ok'}, or
        {'status': 'error', 'error', 'error_phase'}), or None when its claim, read before any call or record, is one
        only an agent turn takes (HandOver): review_step then starts that agent turn in the same run, which resumes the
        claim. Never raises: whatever else fails, its setup included, ends the run with an error, its claim goes back
        and the next run is an agent turn (batch_failed). With batching always on, an error that escaped would leave
        the run starting and its claim running, and the next run batched again. memory_rows: what it reads of what was
        learned (Recalled.rows)."""
        run_id, session = run['run_id'], REVIEW_SESSION_PREFIX + run['run_id']
        sent, used = None, []  # what the calls used, also those of a run that failed after them
        self.__dict__.pop('_batch_claim', None)
        self.__dict__.pop('_batch_first_look', None)
        try:
            model = self.batch_review_model(request)
            self._batch_plans = self.batch_plans(model[0])  # one answer for the whole run
            try:
                read = self.batch_read(run_id, session, parts, extras)
            except HandOver as why:  # nothing recorded yet: the run is the agent turn's from its start
                self.__dict__.pop('_batch_claim', None)
                self._batch_handed = why.args[0]  # for its report (review_loop.WHY)
                LOG.info('batch review handed over to an agent turn in this run reason=%s', why.args[0])
                return None
            started = now()
            sent = {**request, 'kind': 'review', 'action': 'start', **(dict(zip(('provider', 'model'), model[0].split('/', 1))) if model[0] else {})}
            self.background_started()
            memory_use.record(self.store, 'review', memory_rows, run_id)  # what this run read of what was learned
            with self.store.connect() as db:
                run_record.capture(db, self.config, sent, {'status': 'admitted'}, self.store.code_version, started)
                run_stamp.given(db, run_id, [('review.batch_instructions', instructions(self.handled_next_on(), self._batch_plans))], started)
                note_history.given(db, run_id, 'review', started, self.config)  # which USER.md it reads, as an agent review's run
            receipt = self.batch_review_claim(run_id, session, model, read, used)
        except Exception as error:  # noqa: BLE001 (any failure, a bug included, hands the claim to an agent turn)
            if getattr(error, 'reason', None) == 'plan_limit':  # an agent turn would use the same plan: the claim waits for it
                self.__dict__.pop('_batch_claim', None)
                self.__dict__.pop('_batch_first_look', None)
                receipt = {'status': 'error', 'error': 'usage_limited', 'error_phase': 'runtime'}
            else:
                receipt = self.batch_failed(error)
        try:
            if sent is not None:
                with self.store.connect() as db:
                    run_record.capture(db, self.config, sent, receipt, self.store.code_version, now())
                    batch_spent(db, run_id, used, now())
        except Exception as error:  # noqa: BLE001 (the record failing must not leave the run starting)
            receipt = self.batch_failed(error)
        if receipt.get('status') == 'ok':  # its claim finished batched: no failures in a row left on it
            self.__dict__.get('_batch_fails', {}).pop(self.__dict__.pop('_batch_claim', None), None)
            self.__dict__.pop('_batch_shrink', None)
            self.__dict__.pop('_batch_no_answer', None)
        return receipt

    def batch_failed(self, error):
        """A batched run that failed: its error's type and where it was raised (failed_at) to the log and the error
        reports, the next run an agent turn (which resumes the claim), and the error receipt review_step ends the run
        with. Never the error's message or arguments: they can carry a message's text or the model's answer. A first
        look's run stays batched: its next run asks half as many messages per call (batch_size)."""
        first_look, unanswered = self.__dict__.pop('_batch_first_look', False), False
        if first_look:
            self._batch_shrink = self.__dict__.get('_batch_shrink', 0) + 1
        elif isinstance(error, help_chat.Unavailable) and error.reason is None and not self.__dict__.get('_batch_no_answer'):
            # The AI gave no answer at all (too busy, down): nothing says that the batch is at fault, and an agent turn costs many times as much.
            # The next run is batched once more; a second one in a row is an agent turn, for an AI that only refuses this way of asking
            self._batch_no_answer = unanswered = True
        else:
            self._batch_agent_next = True  # first: nothing below may keep the next run from being an agent turn
        ended = getattr(error, 'reason', None) == 'signed_out' or self.plan_waits()  # the owner's sign-in, not the batch and not a bug: the check says it next
        claim = self.__dict__.pop('_batch_claim', None)
        if claim and not first_look and not ended and not unanswered:  # its claim's batched failures in a row (batch_review_on)
            fails = self.__dict__.setdefault('_batch_fails', {})
            fails[claim] = fails.get(claim, 0) + 1
        try:
            if isinstance(error, NotFinished):  # a finish still refused after its told-back round: handed over as meant
                LOG.info('batch review handed over: finish still refused')
                return {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime'}
            # a malformed answer names what was wrong (malformed: fixed words of this code), so its cause can be found
            kind = type(error).__name__ + (f'.{error.args[0]}' if isinstance(error, MalformedAnswer) and error.args else '')
            inner, step = failed_at(error)
            LOG.warning('batch review error=%s at=%s step=%s', kind, place(inner), place(step))
            if ended:
                return {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime', 'reason': 'auth_failed'}
            inner = inner or {'file': 'machine/app/batch_review.py', 'function': 'batch_review', 'line': None}
            # the run's step that called it is in the signature (the kind): fixed names of this code, never values
            kind = 'BatchReview.' + kind + ('.' + step['function'] if step else '')
            with self.store.connect() as db:
                error_feed.record(db, 'review', kind if error_feed.KIND.fullmatch(kind) else 'BatchReview.Error',
                                  'batched run failed, next run is ' + ('batched again' if unanswered else 'an agent turn'), inner['file'], inner['function'],
                                  inner['line'], self.store.code_version)
        except Exception as feed_error:  # noqa: BLE001 (the report is best effort; the receipt still ends the run)
            try:
                LOG.warning('batch review error report failed error=%s', type(feed_error).__name__)
            except Exception:  # noqa: BLE001 (a log that fails too: the receipt still ends the run)
                pass
        return {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime'}

    def batch_read(self, run_id, session, parts, extras):
        """The run's claim, read whole as the calls will show it, before any call: a dict for batch_review_claim, None
        when there is nothing to claim (or another review's claim runs). Raises HandOver when only an agent turn can
        take it."""
        host = {'_review_session': session, '_review_run': run_id}
        accounts = self.review_accounts()
        claim = self.action('begin_analysis', {'account_ids': accounts, 'limit': 120, **host})
        if claim.get('busy') or not claim.get('analysis_id'):
            return None
        self._batch_claim = claim['analysis_id']  # whose failure batch_failed counts
        views = list(claim.get('events') or ())
        for page in range(1, int(claim.get('pages') or 1)):
            offset = 0
            while offset is not None:
                got = self.action('analysis_page', {'analysis_id': claim['analysis_id'], 'page': page, 'row_offset': offset})
                views += got.get('events') or []
                offset = got.get('next_row_offset')
        views += self.batch_left_out(claim, accounts, {v.get('id') for v in views})
        unread, never = self.batch_whole_bodies(views, accounts)
        first_look = self._batch_first_look = bool(self.store.first_look_run(run_id))
        if never and claim.get('last_error') != review_loop.UNFINISHED and not first_look:
            raise HandOver('body_unread')  # a body too long to read whole here: only an agent turn reads it
        # In a first look, or once an agent turn ended without finishing this claim, a long body never holds the others up
        # (2026-12-23: the agent turn took four minutes over 40 signals and finished none): it gets a call of its own with
        # its start and end. One that can't be read at all is deferred
        never, long = set(never), []
        for view in views:
            if view.get('id') in never and self.batch_shorten(view, accounts):
                long.append(view['id'])
        unread, never = unread - set(long), never - set(long)
        if long or never:
            LOG.info('batch review long bodies shortened=%s deferred=%s', len(long), len(never))
        if long and first_look:
            self.note_look_reason('too_long')
        status = self.action('status', {'_review_session': session})
        context = dict(handled_next=self.handled_next_on(), plans=self.__dict__.get('_batch_plans') or (), preferences=parts.get('preferences') or '', facts=parts.get('facts') or '', promises=parts.get('promises') or '',
                       batch_facts=parts.get('batch_facts') or '', sources=parts.get('sources') or '', notes=parts.get('notes') or '',
                       handoffs=parts.get('handoffs') or '', teammates=extras, first_look=first_look, owner=self.batch_owner_md(),
                       unread=() if first_look or not views else self.batch_unread_facts(), look_back=self.look_back_ids())
        room = message_room(accounts, status, claim, context)
        if room < MIN_ROOM:
            raise HandOver('no_room')  # too little room for messages
        LOG.info('batch review parts signals=%s chars %s', len(views), part_sizes(views, status, claim, context))
        return dict(host=host, accounts=accounts, claim=claim, views=views, unread=unread, status=status, context=context, room=room,
                    never=never, long=long)

    def batch_review_claim(self, run_id, session, model, read, used=None):
        if read is None:
            return {'status': 'ok'}  # nothing to claim, or another review's claim runs: as an agent turn ends then
        host, accounts, claim, views, unread, status, context, room = (read[k] for k in (
            'host', 'accounts', 'claim', 'views', 'unread', 'status', 'context', 'room'))
        timeout = int((self.config.get('review_worker') or {}).get('timeout_seconds') or RUN_TIMEOUT)
        deadline = clock() + max(60, timeout - FINISH_RESERVE)  # each call ends by it; the finish fits after it
        answers = Answers(used)
        answers.released |= unread  # not read whole for want of room: never judged on part of it, the next run takes it
        # one that couldn't be read at all: deferred, so it is set aside after
        # SET_ASIDE_AFTER until it changes, never claimed run after run (review_loop.py)
        answers.defer |= set(read.get('never') or ())
        ids = [v['id'] for v in views if isinstance(v.get('id'), int)]
        views = [v for v in views if v.get('id') not in unread]
        long = set(read.get('long') or ())  # each in a call of its own, after the others
        calls = chunks([v for v in views if v.get('id') not in long], size=self.batch_size(), chars=min(BATCH_CHARS, room))
        for n, part in enumerate(calls + [[v] for v in views if v.get('id') in long]):
            if n >= MAX_CHUNKS or clock() >= deadline:  # past a bound: released for the next run, in their place
                answers.released |= {v['id'] for v in part if isinstance(v.get('id'), int)}
                continue
            self.batch_part(part, model, answers, run_id, session, accounts, (status, claim, context), deadline)
            context = {**context, 'unread': ()}  # asked once
        context = {**context, 'unread': ()}
        self.batch_saved_boards(answers)
        args = answers.finish(claim['analysis_id'], ids, host)
        try:
            done = self.action('finish_analysis', args)
        except ValueError as refusal:  # a board reply or a waiting to-do left as it was: told back once
            if clock() >= deadline:
                raise
            named = {int(i) for i in re.findall(r'\b(\d+)\b', str(refusal)) if int(i) in set(ids)}
            told = [str(refusal)]  # its lines go with the messages: their room is smaller by them
            part = chunks([v for v in views if v.get('id') in named] or views, chars=min(BATCH_CHARS, room - len(follow_up(told))))[0]
            prompt = batch_prompt(accounts, part, status, claim, **context)
            self.batch_round(prompt, model, set(ids), answers, run_id, session, accounts, told=told, deadline=deadline)
            self.batch_saved_boards(answers)
            done = self.action('finish_analysis', answers.finish(claim['analysis_id'], ids, host))
        LOG.info('batch review signals=%s deferred=%s not_saved=%s', len(ids), len(answers.defer), len(done.get('not_saved') or ()))
        return {'status': 'ok'}

    def batch_unread_facts(self):
        """Facts nobody read yet for whether they are about private life, for this run's first call, at most once a day and
        only when no learning pass took them (learning_loop.private_ask): a Machine with nothing to learn from has no pass."""
        with self.store.connect() as db:
            found = learning_loop.private_ask(db, timeutil.clock(), learning_loop.PRIVATE_REVIEW_HOURS)
        self._batch_unread = {f['id']: f['text'] for f in found}
        return found

    def batch_saved_boards(self, answers):
        """A move onto a board the owner doesn't have is left out: there is nothing to move. A Trello or Shortcut message
        names that tool's own board, and one such move refused the whole finish, twice, and with it the run."""
        if not answers.stages:
            return
        with self.store.connect() as db:
            saved = {r[0].casefold() for r in db.execute('SELECT name FROM boards')}
        kept = [s for s in answers.stages if not s.get('board') or ' '.join(str(s['board']).split()).casefold() in saved]
        if len(kept) < len(answers.stages):
            LOG.info('batch review moves on no saved board left out=%s', len(answers.stages) - len(kept))
            answers.stages = kept

    def batch_owner_md(self):
        """USER.md, read once per run as an agent review's turn reads it (who the owner is, what matters, what to leave
        alone, their standing rules); '' when it is missing or unreadable."""
        try:
            return self.user_md().read_text(errors='replace')
        except OSError:
            return ''

    def batch_size(self):
        """Messages per call: BATCH_SIGNALS, halved for each first-look batched run in a row that failed (down to one)."""
        return max(1, BATCH_SIGNALS >> min(self.__dict__.get('_batch_shrink', 0), 6))

    def batch_part(self, part, model, answers, run_id, session, accounts, shown, deadline):
        """One call of messages (batch_round); when it ran out of time (TooSlow) its messages go again as two halves,
        each its own call and split again the same way, while the run's deadline allows (a half that can't start then
        is released, as any call past it). shown: (status, claim, context) for batch_prompt."""
        status, claim, context = shown
        batch = {v['id'] for v in part if isinstance(v.get('id'), int)}
        prompt = batch_prompt(accounts, part, status, claim, made=answers.made, plan_offers=self.batch_plan_offers(batch), **context)
        if len(prompt) > PROMPT_CHARS:  # the messages were measured without them
            prompt = batch_prompt(accounts, part, status, claim, **context)
        try:
            self.batch_round(prompt, model, batch, answers, run_id, session, accounts, deadline=deadline)
        except TooSlow:
            if len(part) < 2:
                raise
            LOG.info('batch review call ran out of time, asked again in halves signals=%s', len(part))
            if self.__dict__.get('_batch_first_look'):
                self.note_look_reason('cut')
            half = (len(part) + 1) // 2
            for piece in (part[:half], part[half:]):
                self.batch_part(piece, model, answers, run_id, session, accounts, shown, deadline)

    def batch_round(self, prompt, model, batch, answers, run_id, session, accounts, told=None, deadline=None):
        """One call and its answer applied, then at most FOLLOW_UPS calls more for what the service told back, while
        the run's deadline allows."""
        rounds, newer, unsaved = 0, [], set()
        if len(prompt + (follow_up(told) if told else '')) > PROMPT_CHARS:  # one message too long for any call
            raise TooLong(f'chars={len(prompt)}')
        try:
            answer = self.batch_ask(prompt + follow_up(told) if told else prompt, model, deadline, answers.used)
        except TimeUp:
            if told:  # the finish's retry: it ends the run, the claim goes back
                raise
            answers.released |= batch  # never asked: released for the next run, in their place
            return []
        while True:
            answer = without_settled(self, answer)  # a new to-do that says nothing is left is a no_todo line
            answers.add(answer, batch)
            told, newer, refused, saved = self.batch_apply(answer, batch, run_id, session, answers.made)
            unsaved = (unsaved | refused) - saved - explained(answer)
            if not told or rounds >= FOLLOW_UPS:
                break
            rounds += 1
            shown = self.batch_events(accounts, newer) if newer else []
            batch |= {v['id'] for v in shown if isinstance(v.get('id'), int)} & set(newer)
            again = prompt + '\n\nYour answer: ' + encoded(answer) + follow_up(told) + (
                '\n\nThe newer messages it names: ' + encoded(shown) if shown else '')
            if len(again) > PROMPT_CHARS:  # as when time is up: what was applied stays, what was told back is left
                break
            try:
                answer = self.batch_ask(again, model, deadline, answers.used)
            except (TimeUp, TooSlow):  # what was applied stays; what was told back is left as the service left it
                break
        # a to-do still refused when the follow-ups end: its messages wait for a later review (deferred), never reviewed
        # without the to-do the answer meant for them; the batch's other messages are not held up by it
        answers.defer |= unsaved & batch
        return told

    def batch_apply(self, answer, batch, run_id, session, made=None):
        """An answer through the review's own actions, under the run's stamp: (what was told back, the newer message ids
        a to-do must be checked against first, the message ids of what was refused before a save, those settled: a to-do
        saved, or its save failed).
        A to-do whose save itself failed is not in refused: finish_analysis holds it back (review_saves.take) without a
        deferral. An entry in the wrong shape is told back, and the messages it names count as refused. made: gets the
        to-dos saved, by id, for the run's next calls."""
        told, newer, refused, saved_ids, updated = [], [], set(), set(), set()  # updated: the open to-dos its to-do entries changed
        stamp = {'_session': session, '_run': run_id}
        if self.__dict__.get('_batch_plans'):
            with self.store.connect() as db:
                answer = plan_later.apart(db, answer)
        for key in ('todos', 'handled', 'promises', 'facts', 'handoffs_taken', 'roles'):
            for item in shaped(answer, key)[1]:
                told.append(f'{key}: not applied, {key} is a list of objects as in the shape above, and this was not one: {encoded(item)[:300]}')
                refused |= message_ids(item)

        def call(name, args, what):
            refusal = id_refusal(name, args)
            if refusal:
                told.append(f'{what}: {refusal}')
                return None
            try:
                with run_stamp.bound(dict(stamp)):
                    return self.action(name, args)
            except ValueError as error:  # OwnerError too: a refusal says why in words
                told.append(f'{what}: {error}')
                return None

        def note_made(saved, args):
            """A to-do this answer saved, for the run's later calls (Answers.made)."""
            if made is not None and isinstance(saved, dict) and saved.get('id'):
                made[str(saved['id'])] = str(saved.get('title') or args.get('title') or '')[:90]

        def fell_back(args):
            """A new promise of the owner's the store refused (one stated for them in a meeting or in notes, not in a
            message they sent): their step as a to-do instead, unless the answer already gave its message one, so the
            message is never marked reviewed with the promise lost."""
            what, event_id, who = str(args.get('what') or '').strip(), args.get('event_id'), str(args.get('who') or '').strip()
            if args.get('id') or args.get('direction') != 'mine' or not what or not str(event_id).isdigit() or int(event_id) in saved_ids:
                return
            from machine.sources.coding_chats import private_evidence
            with self.store.connect() as db:
                if private_evidence(db, [int(event_id)]):
                    return  # a private coding session never falls back to an inferred to-do
            todo = {'event_ids': [int(event_id)], 'title': what[:90],
                    'body': f'Promised{" to " + who if who else ""} in this conversation: {what}.'[:300]}
            if args.get('due'):
                todo['due'] = args['due']
            refusal = told.pop() if told else None
            saved = call('suggest', todo, f'to-do for the promise "{what[:90]}"')
            if saved is not None:
                saved_ids.add(int(event_id))  # settled: nothing to tell back about it
                note_made(saved, todo)
            elif refusal:  # both told back, the promise's refusal first
                told.insert(max(len(told) - 1, 0), refusal)
        taken = {}  # {id: title} of the to-dos this answer saved: another entry about the same message is another ask, never new words for it
        for todo in entries(answer, 'todos'):
            args = picked(todo, TODO_KEYS)
            args['_taken'] = dict(taken)
            if isinstance(args.get('project'), str):
                args['project'] = project_name(args['project'])
            args['event_ids'] = [i for i in ids_in(args.get('event_ids'))]
            if 'newer_checked' in args:
                args['newer_checked'] = ids_in(args['newer_checked'])
            since = now()
            saved = call('suggest', args, f"to-do \"{str(args.get('title') or '')[:90]}\" (event_ids {args['event_ids']})")
            if saved is None:
                with self.store.connect() as db:
                    failed = review_saves.failed_since(db, args['event_ids'], since)
                refused.update(set(args['event_ids']) - failed)
                if not batch & set(args['event_ids']):  # it names no message of this batch: it can be about any the answer is silent on
                    refused.update(unspoken(answer, batch))
                saved_ids.update(failed)  # settled: the store holds them back
            else:
                saved_ids.update(args['event_ids'])
                updated.add(str(args.get('card_id')))
                if isinstance(saved, dict) and saved.get('id'):
                    taken[str(saved['id'])] = str(args.get('title') or '')
                note_made(saved, args)
            if saved is None and not args.get('card_id') and args['event_ids']:  # what came after its evidence, by the save's own check
                newer += [x['id'] for x in self.newer_unchecked(args['event_ids'], args.get('newer_checked'))]
        says_next = self.handled_next_on()
        for entry in entries(answer, 'handled'):
            args = picked(entry, HANDLED_KEYS)
            args['event_ids'] = ids_in(args.get('event_ids'))
            what = f"handled {args.get('suggestion_id')}"
            turn = 'nobody' if args.get('paid') is True or args.get('plan_changed') is True or not says_next else entry.get('next')
            if turn == 'owner' or turn == 'other' and str(args.get('suggestion_id')) in updated:
                continue  # part of it is still the owner's: it stays open; or this answer's to-do entry already says it waits
            if turn == 'other' and not id_refusal('looks_handled', args):
                waits = self.waits_instead(args, entry.get('waiting_on'))
                if waits:
                    call('suggest', waits, what)
                else:
                    told.append(f'{what}: next is other, so say waiting_on: that step and who, like "Sam to send the signed form"')
                continue
            call('looks_handled', args, what)
        for entry in entries(answer, 'promises'):
            args = picked(entry, PROMISE_KEYS)
            if 'event_ids' in args:
                args['event_ids'] = ids_in(args['event_ids'])
            kept = call('promise', args, f"promise {args.get('id') or args.get('what')}")
            if kept is None:
                fell_back(args)
        for entry in entries(answer, 'facts'):
            args = picked(entry, FACT_KEYS)
            if 'event_ids' in args:
                args['event_ids'] = ids_in(args['event_ids'])
            call('remember_fact', args, f"fact {args.get('id') or args.get('decision_id')}")
        asked, said = self.__dict__.get('_batch_unread') or {}, answer.get('private') if isinstance(answer.get('private'), dict) else {}
        said = {int(i): v for i, v in said.items() if str(i).isdigit() and int(i) in asked and isinstance(v, bool)}
        if said:
            with self.store.connect() as db:
                read_private(db, said, asked)
        for entry in entries(answer, 'handoffs_taken'):
            call('handoff_on_it', picked(entry, ('ask_id', 'event_id')), f"handoff {entry.get('ask_id')}")
        for entry in entries(answer, 'roles'):  # who someone is to the owner, as a message of the batch shows it
            if not str(entry.get('event_id') or '').isdigit() or int(entry['event_id']) not in batch:
                continue
            node = self.batch_role_node(int(entry['event_id']), entry.get('who'))
            if node and str(entry.get('role') or '').strip():
                call('graph', {'node_id': node, 'role': str(entry['role']).strip(), 'event_id': int(entry['event_id']),
                               'quote': str(entry.get('quote') or ''), '_review_session': session}, f"role for {entry.get('who') or entry['event_id']}")
        if self.__dict__.get('_batch_plans') and ((plans := entries(answer, 'plans')) or entries(answer, 'plan_news')):
            try:  # beside the review, never a reason to fail it or to hold a message back
                if self._batch_plans == chat_plans.LOOSE:
                    plan_look.later(self, plans, batch)
                else:
                    plan_later.keep(self, entries(answer, 'plan_news'), batch)
                    plan_todos.keep(self, plans, batch, settled=plan_later.settled)
            except (ValueError, TypeError, KeyError, sqlite3.Error) as error:
                LOG.warning('chat plans error=%s', type(error).__name__)
        return told, sorted(set(newer) - batch), refused - saved_ids, saved_ids

    def batch_plan_offers(self, batch):
        """What a call says of the plans its chats have on offer already (plan_later.block); '' without any."""
        plans = self.__dict__.get('_batch_plans')
        try:
            return plan_later.block(self, batch, names=plans == chat_plans.LOOSE) if plans else ''
        except (ValueError, TypeError, KeyError, sqlite3.Error) as error:
            LOG.warning('chat plans offers error=%s', type(error).__name__)
            return ''

    def batch_plans(self, model=None):
        """The field and rule for what the owner agreed to do on a day, behind the flag chat_plans, on a model that passed (plan_todos.on);
        on Included AI only the chats that may hold one (plan_look.py)."""
        return (chat_plans.FIELD, chat_plans.RULE) if plan_todos.on(self, model) else chat_plans.LOOSE if plan_look.on(self, model) else ()

    def handled_next_on(self):
        """Whether a handled entry says who is next (flag review_handled_next, on unless config says false)."""
        return feature_flags.on(self.config, 'review_handled_next')

    def waits_instead(self, handled, waiting_on):
        """A handled entry whose next step is someone else's, as the suggest that puts that to-do under Waiting on others
        (Store.wait_on_others): its own title, and what was done as its words. None without a step to wait for."""
        waiting_on, reason = (' '.join(v.split()) if isinstance(v, str) else '' for v in (waiting_on, handled.get('reason')))
        if not 3 <= len(waiting_on) <= 200:
            return None
        with self.store.connect() as db:
            card = db.execute('SELECT title,body FROM suggestions WHERE id=?', (str(handled['suggestion_id']),)).fetchone()
        reason = no_you(re.sub(r'^looks handled:\s*', '', reason, flags=re.I))
        return {'card_id': handled['suggestion_id'], 'event_ids': handled['event_ids'], 'waiting_on': waiting_on,
                'title': card['title'][:90] if card else waiting_on[:90], 'body': (reason[:1].upper() + reason[1:] or (card['body'] if card else waiting_on))[:700]}

    def batch_role_node(self, event_id, who=None):
        """The Graph node a role is for: who (an address or graph identifier the message names), else the message's
        sender; None when the Graph has no person or organization for it."""
        try:
            with self.store.connect() as db:
                if who:
                    ident = str(who).strip()
                    ident = ident if graph.PERSON_ID.fullmatch(ident) or ':' in ident else 'email:' + ident.lower()
                else:
                    row = db.execute('SELECT kind,metadata FROM events WHERE id=?', (event_id,)).fetchone()
                    if not row:
                        return None
                    meta = row['metadata'] if isinstance(row['metadata'], dict) else json.loads(row['metadata'] or '{}')
                    ident, _ = graph.event_parties(row['kind'], meta, graph.Owner(self.config, db))
                node = graph.resolve(db, ident) if ident else None
        except (sqlite3.Error, ValueError, TypeError):
            return None
        return node['id'] if node and node['kind'] in ('person', 'org') else None

    def batch_left_out(self, claim, accounts, have):
        """The signals a claim's first page left out for its size (claim_reply.fit: "signals [ids] of this page"),
        read with events as an agent turn does, so this run reviews them too."""
        found = re.search(r'signals \[([\d, ]*)\] of this page', str(claim.get('left_out') or ''))
        wanted = [int(i) for i in re.findall(r'\d+', found.group(1))] if found else []
        wanted, out = [i for i in wanted if i not in have], []
        while wanted:
            asked, wanted = wanted[:20], wanted[20:]
            try:
                got = self.action('events', {'account_ids': accounts, 'event_ids': asked, '_review_read': True})
            except ValueError:
                continue
            shown = [v for v in got.get('events') or () if v.get('id') in asked]
            out += shown
            if shown:  # the rest of what was asked, when one reply couldn't hold it; one not read stays unreviewed
                wanted = [i for i in asked if i not in {v['id'] for v in shown} and i in (got.get('remaining_event_ids') or ())] + wanted
        return out

    def batch_events(self, accounts, ids):
        """The messages a check named (what came after a to-do's evidence), as the events action shows them."""
        try:
            return self.action('events', {'account_ids': accounts, 'event_ids': list(ids)[:20], '_review_read': True}).get('events') or []
        except ValueError:
            return []

    def batch_shorten(self, view, accounts):
        """A body too long for a call, as its start and its end (SHOWN_START, SHOWN_END) with a note of what is left out
        between them, in the view itself. False when it couldn't be read."""
        total, parts = int(view.get('body_chars') or 0), []
        if total <= SHOWN_START + SHOWN_END:
            return False
        for offset, end in ((0, SHOWN_START), (total - SHOWN_END, total)):
            text = ''
            while offset + len(text) < end:
                try:
                    found = self.action('events', {'account_ids': accounts, 'event_ids': [view['id']], 'body_offset': offset + len(text), '_review_read': True}).get('events') or []
                except ValueError:
                    return False
                piece = found[0].get('body') if found and isinstance(found[0].get('body'), str) else ''
                if not piece:
                    return False
                text += piece
            parts.append(text[:end - offset])
        view.update(body='\n[…]\n'.join(parts), shortened=f'Too long to show whole: this is its start and its end, {total - SHOWN_START - SHOWN_END} characters between them ([…]) '
                    'are left out. Judge what is here, and say in a to-do from it that only part of the message was read.')
        for key in ('body_clipped', 'body_chars', 'body_offset', 'body_next_offset', 'body_matched'):
            view.pop(key, None)
        return True

    def batch_whole_bodies(self, views, accounts):
        """The rest of clipped bodies, read with events page by page (body_offset) as an agent turn does, within
        CLIPPED_CHARS for the claim: (the ids of those still not read whole for want of room, the ids of those that can't
        be read whole here at all: longer than CLIPPED_CHARS, or a read failed)."""
        room, unread, never = CLIPPED_CHARS, set(), set()
        for view in views:
            if not view.get('body_clipped') or not isinstance(view.get('id'), int):
                continue
            body, offset, whole, start, bad = '', 0, False, room, False
            while room > 0:
                try:
                    found = self.action('events', {'account_ids': accounts, 'event_ids': [view['id']], 'body_offset': offset, '_review_read': True}).get('events') or []
                except ValueError:
                    bad = True
                    break
                piece = found[0].get('body') if found and isinstance(found[0].get('body'), str) else ''
                if not piece or len(piece) > room:
                    bad = not piece
                    break
                body, room = body + piece, room - len(piece)
                more = found[0].get('body_next_offset') if found[0].get('body_clipped') else None
                if more is None:
                    whole = True
                    break
                if more != offset + len(piece):
                    bad = True
                    break
                offset = more
            if whole:
                view.update(body=body, body_clipped=False)
                for key in ('body_offset', 'body_next_offset', 'body_matched'):
                    view.pop(key, None)
            else:
                room = start  # what it read of it is not shown: the room goes to the next
                unread.add(view['id'])
                if bad or int(view.get('body_chars') or 0) > CLIPPED_CHARS:
                    never.add(view['id'])
        return unread, never
