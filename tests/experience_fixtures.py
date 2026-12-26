"""The fixture corpus for the experience reader (machine/export/experience_inspector.py): one made-up situation per entry of
FIXTURES, built through the store's own writers on a pinned clock, with the chain and the gaps a reading must give.

A new case is one `@fixture(...)` function here; tests/test_experience.py runs every entry. Later steps that fill a
gap change the expected gaps of the cases it touches, in this file only. Everything is invented: no real person,
company or message. Text written after a case's cutoff carries LATER, so a leak is one word to look for."""
import json
import tempfile
from pathlib import Path

import test_ux  # noqa: F401  (puts the app on the path)
import machine.main as machine_main
import next_actions
from machine.runs import run_record
from machine import talk_live
from machine import timeutil
from machine import work_removal
from machine.store import action_outcomes, first_pass, proposals
from pinned import pinned

START = '2026-10-05T08:00:00+00:00'
LATER = 'LATER'
OWN = {'id': 'own', 'email': 'owner@home.example', 'service': 'gmail', 'transport': 'gog', 'boundary': 'personal:me'}
TEAM = {'id': 'team', 'email': 'owner@team.example', 'service': 'gmail', 'transport': 'gog', 'boundary': 'work:Team'}
FIXTURES = []


class Fixture:
    def __init__(self, name, build, chain, gaps, found=True):
        self.name, self.build, self.chain, self.found = name, build, chain, found
        self.gaps = {tuple(g.split()) for g in gaps}


def fixture(chain=None, gaps=(), found=True):
    """Register a case. chain: {step: [what, ...]} in order, steps left out are empty. gaps: 'step what kind' each.
    found False: the to-do must not be found at all."""
    def register(build):
        FIXTURES.append(Fixture(build.__name__, build, chain or {}, gaps, found))
        return build
    return register


def mail(source_id, at, body, sender='Robin Vale <robin@client.example>', account='own', thread='a1', title='Quote for the pilot', **meta):
    return {'account_id': account, 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': at, 'title': title, 'body': body,
            'deleted': False, 'metadata': {'from': sender, 'thread_id': thread, 'labels': ['INBOX'], **meta}}


class Transport:
    def preflight(self, action): return None
    def send(self, action, job): return {'message_id': 'sent-' + job['id']}
    def reconcile(self, action, job): return {}


class World:
    """One empty Machine in a temporary folder, on a pinned clock that only moves when a case moves it."""

    def __init__(self, folder, pin):
        self.folder, self.pin = Path(folder), pin
        self.path = self.folder / 'events.sqlite'
        self.config = {'database': str(self.path), 'accounts': [dict(OWN), dict(TEAM)]}
        self.store = machine_main.Store(self.path)
        self.as_of = None

    def app(self):
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, self.config
        return app

    def tick(self, **delta):
        self.pin.move(**(delta or {'minutes': 10}))
        return timeutil.now()

    def cut(self):
        """Everything a case writes after this call is after its cutoff."""
        self.as_of = timeutil.now()
        self.tick()

    def sql(self, statement, *args):
        with self.store.connect() as db:
            return db.execute(statement, args).fetchall()

    def arrive(self, *events):
        self.store.commit_page(events[0]['account_id'], {}, list(events))
        return [self.sql('SELECT id FROM events WHERE account_id=? AND source_id=?', e['account_id'], e['source_id'])[0][0] for e in events]

    def todo(self, key, title, body, events):
        return self.store.suggest(key, title, body, events)['id']

    def draft(self, sid, body, **extra):
        """A run's result with one reply draft; returns the draft's revision."""
        self.store.decide(sid, 'accept', '', 'accept-' + sid, 'dashboard')
        self.tick()
        action = {'kind': 'email', 'label': 'Send reply', 'account_id': 'own', 'to': ['robin@client.example'], 'thread_id': 'a1',
                  'in_reply_to': '<m1@client.example>', 'references': '<m1@client.example>', 'subject': 'Re: Quote for the pilot', 'body': body, **extra}
        self.app().action('prepare', {'suggestion_id': sid, 'body': 'Drafted a reply. Nothing has been sent.', 'outcome': 'needs_you',
                                      'needs': 'approve the send', 'next_action': action})
        return next_actions.visible_actions(self.sql('SELECT next_action FROM suggestions WHERE id=?', sid)[0][0])[0]['revision']

    def send(self, sid, revision, approval='approval-1'):
        self.app().action('confirm_action', {'suggestion_id': sid, 'revision': revision, 'approval_id': approval}, owner_dashboard=True)
        self.tick(minutes=1)
        self.app().action_step(Transport())
        # sending and sent fall on one pinned moment, so the job-state trigger takes SQLite's own clock, which no pin
        # moves: put those states back on the case's clock
        self.sql("UPDATE action_states SET at=? WHERE at>?", timeutil.now(), timeutil.now())


def world(build):
    """Build one case in a fresh World; yields (world, to-do id). The folder goes when the caller is done."""
    folder = tempfile.TemporaryDirectory()
    with pinned(START) as pin:
        found = World(folder.name, pin)
        todo = build(found)
        found.read_at = timeutil.now()  # a case is read at the moment it ends
    found.keep = folder
    return found, todo


# ------------------------------------------------------------------ the cases

@fixture(chain={'seen': ['evidence', 'evidence'], 'proposed': ['todo', 'proposal.revision', 'run', 'proposal.revision', 'draft', 'proposal.revision', 'draft',
                                                                'proposal.revision'], 'shown': ['draft.shown'],
                'decided': ['decision', 'todo.moved', 'todo.moved', 'draft.edit', 'decision', 'decision', 'todo.moved'], 'executed': ['action'],
                'outcome': ['todo.closed', 'message_after_send'], 'learned': ['signal']},
         gaps=['proposed proposal.unattributed unknown', 'proposed proposal.model_and_prompt never_recorded',
               'proposed proposal.model_exchange openclaw_only', 'proposed proposal.options_left_out never_recorded',
               'shown todo.opened never_recorded', 'decided decision.what_was_on_screen never_recorded', 'proposed run.memory_read unknown',
               'outcome reply.link not_yet', 'learned change.from_signal never_recorded'])
def proposal_edit_send_reply(w):
    """The Machine drafts a reply, the owner sees it, rewrites it and sends it, and an answer comes back."""
    first, = w.arrive(mail('m1', START, 'Could you send the quote for the pilot this week?'))
    sid = w.todo('quote', 'Send Robin the pilot quote', 'Robin asked for the quote.', [first])
    w.tick()
    revision = w.draft(sid, 'Hi Robin,\n\nThe quote is attached.\n\nOwner')
    w.sql("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,finished_at,saved_at) VALUES('run-1',?,'session-1','done',?,?,?)",
          sid, '2026-10-05T08:15:00+00:00', timeutil.now(), timeutil.now())
    w.sql("INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at,finished_at) VALUES('run-1','call-1','search','{\"query\":\"pilot quote\"}','2 messages',?,?)",
          '2026-10-05T08:16:00+00:00', '2026-10-05T08:16:01+00:00')
    w.tick()
    with w.store.connect() as db:
        talk_live.saw(db, sid, revision, 'digest-of-the-text', int(timeutil.clock().timestamp() * 1000))
    w.tick()
    edited = w.store.revise_draft(sid, revision, 'dashboard', body='Hi Robin,\n\nHere is the quote, valid until Friday.\n\nOwner')['revision']
    edit, = w.sql('SELECT id FROM draft_edits WHERE suggestion_id=?', sid)
    w.sql("INSERT INTO learning_signals(kind,ref,at,status,updated_at) VALUES('edit',?,?,'new',?)", edit[0], timeutil.now(), timeutil.now())
    w.tick()
    w.send(sid, edited)
    w.tick(hours=3)
    answer, = w.arrive(mail('m2', timeutil.now(), 'Thanks, signing it today.'))
    w.sql('UPDATE suggestions SET event_ids=? WHERE id=?', json.dumps([first, answer]), sid)
    return sid


@fixture(chain={'seen': ['evidence', 'first_pass'], 'proposed': ['todo', 'proposal.revision'], 'decided': ['decision', 'todo.moved'], 'outcome': ['todo.closed']},
         gaps=['proposed proposal.model_and_prompt never_recorded', 'proposed proposal.model_exchange openclaw_only',
               'proposed proposal.options_left_out never_recorded', 'proposed draft unknown', 'shown todo.opened never_recorded',
               'decided decision.what_was_on_screen never_recorded', 'learned learned unknown'])
def dismissal(w):
    """The owner dismisses a to-do with a word on why."""
    first, = w.arrive(mail('m1', START, 'Our newsletter: ten ways to grow.', sender='News <news@vendor.example>'))
    sid = w.todo('newsletter', 'Read the vendor newsletter', 'A newsletter came in.', [first])
    with w.store.connect() as db:  # the first pass sorted it and sent it on to the review (its table is made on first use)
        first_pass.ensure(db)
        db.execute("INSERT INTO first_pass(event_id,version,verdict,what,by,at) VALUES(?,1,'review','newsletter','rules',?)", (first, timeutil.now()))
    w.tick()
    w.store.decide(sid, 'reject', 'Never show me newsletters', 'reject-1', 'dashboard')
    return sid


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo', 'proposal.revision']},
         gaps=['proposed proposal.model_and_prompt never_recorded', 'proposed proposal.model_exchange openclaw_only',
               'proposed proposal.options_left_out never_recorded', 'proposed draft unknown', 'shown todo.opened never_recorded',
               'decided decision not_yet', 'outcome outcome not_yet', 'learned learned unknown'])
def nothing_proposed(w):
    """A to-do with no draft or step on it, still open and untouched."""
    first, = w.arrive(mail('m1', START, 'The lease renews in March. No action needed yet.'))
    return w.todo('lease', 'Lease renews in March', 'Heads-up only.', [first])


@fixture(chain={'seen': ['evidence', 'evidence'], 'proposed': ['todo', 'proposal.revision', 'proposal.revision', 'draft'],
                'decided': ['decision', 'todo.moved', 'todo.moved'], 'executed': ['outside.action'], 'outcome': ['result.state']},
         gaps=['proposed proposal.model_and_prompt never_recorded',
               'proposed proposal.model_exchange openclaw_only', 'proposed proposal.options_left_out never_recorded', 'shown draft.shown unknown',
               'shown todo.opened never_recorded', 'decided decision.what_was_on_screen never_recorded', 'outcome outcome not_yet',
               'learned learned unknown'])
def action_outside(w):
    """A draft waits, and the owner answers from their own mail program instead."""
    first, = w.arrive(mail('m1', START, 'Could you send the quote for the pilot this week?'))
    sid = w.todo('quote', 'Send Robin the pilot quote', 'Robin asked for the quote.', [first])
    w.tick()
    revision = w.draft(sid, 'Hi Robin,\n\nThe quote is attached.\n\nOwner')
    w.tick(hours=1)
    own, = w.arrive(mail('m2', timeutil.now(), 'Robin, I will call you about the quote tomorrow.', sender='Owner <owner@home.example>', labels=['SENT']))
    w.sql('UPDATE suggestions SET event_ids=? WHERE id=?', json.dumps([first, own]), sid)
    w.tick()
    w.sql("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_subject,before_body,after_subject,after_body,source,created_at) "
          "VALUES('outside-1',?,?,?,'email','Re: Quote for the pilot','Hi Robin,\n\nThe quote is attached.\n\nOwner','Quote for the pilot',"
          "'Robin, I will call you about the quote tomorrow.','elsewhere',?)", sid, revision, f'elsewhere:{own}', timeutil.now())
    return sid


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo', 'proposal.revision'], 'decided': ['decision', 'todo.moved', 'talk.line', 'talk.line'],
                'learned': ['fact']},
         gaps=['proposed proposal.model_and_prompt never_recorded', 'proposed proposal.model_exchange openclaw_only',
               'proposed proposal.options_left_out never_recorded', 'proposed draft unknown', 'shown todo.opened never_recorded',
               'decided decision.what_was_on_screen never_recorded', 'decided conversation.machine_side openclaw_only', 'outcome outcome not_yet'])
def conversation_only_learning(w):
    """Nothing is sent or closed: the owner says something in the to-do's chat and a fact is kept from it."""
    first, = w.arrive(mail('m1', START, 'Shall we meet at your office or ours?'))
    sid = w.todo('meet', 'Pick a place to meet Robin', 'Robin asks where to meet.', [first])
    w.tick()
    w.store.decide(sid, 'other', 'I always meet clients at their office', 'note-1', 'dashboard')
    w.tick(minutes=1)
    w.store.remember_fact('You meet clients at their office.', 'note-1', quote='I always meet clients at their office')
    at = int(timeutil.clock().timestamp() * 1000)
    w.sql("INSERT INTO talk_lines(suggestion_id,talk_id,role,text,at) VALUES(?,'talk-1','user','Where do I usually meet them?',?)", sid, at)
    w.sql("INSERT INTO talk_lines(suggestion_id,talk_id,role,text,at) VALUES(?,'talk-1','assistant','At their office.',?)", sid, at + 1000)
    return sid


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo', 'proposal.revision'], 'decided': ['decision', 'todo.moved', 'decision'],
                'learned': ['fact', 'fact.reworded']},
         gaps=['proposed proposal.model_and_prompt never_recorded', 'proposed proposal.model_exchange openclaw_only',
               'proposed proposal.options_left_out never_recorded', 'proposed draft unknown', 'shown todo.opened never_recorded',
               'decided decision.what_was_on_screen never_recorded', 'decided conversation.machine_side openclaw_only', 'outcome outcome not_yet',
               'learned fact redacted', 'seen coverage.since_last_read not_yet'])
def corrected_fact(w):
    """Two facts are kept from the owner's notes; they reword one and remove the other."""
    first, = w.arrive(mail('m1', START, 'Is Tuesday fine for the review?'))
    sid = w.todo('review', 'Answer Robin about Tuesday', 'Robin proposes Tuesday.', [first])
    w.tick()
    w.store.decide(sid, 'other', 'Tuesdays are for deep work', 'note-1', 'dashboard')
    kept = w.store.remember_fact('You keep Tuesdays free for deep work.', 'note-1', quote='Tuesdays are for deep work')
    w.tick()
    w.store.decide(sid, 'other', 'Robin is my landlord', 'note-2', 'dashboard')
    gone = w.store.remember_fact('REMOVED Robin is your landlord.', 'note-2', quote='Robin is my landlord')
    w.tick(days=1)
    w.store.edit_fact(kept['id'], 'You keep Tuesday mornings free for deep work.')
    w.store.forget_fact(gone['id'])
    return sid


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo', 'proposal.revision']},
         gaps=['proposed proposal.model_and_prompt never_recorded', 'proposed proposal.model_exchange openclaw_only',
               'proposed proposal.options_left_out never_recorded', 'shown todo.opened never_recorded', 'decided decision unknown',
               'decided todo.status never_recorded', 'outcome outcome unknown', 'outcome result.state overwritten', 'learned learned unknown'])
def overwritten_evidence(w):
    """A message changes after its to-do was made. Read as of before the change, it reads as it did then: the earlier
    reading (event_versions) and the to-do's revision that rested on it (the proposal log)."""
    first, = w.arrive(mail('m1', START, 'The meeting is at ten.'))
    sid = w.todo('meeting', 'Meeting at ten', 'Robin moved nothing yet.', [first])
    w.tick()
    w.cut()
    w.arrive(mail('m1', START, f'{LATER} The meeting is at two, not ten.'))
    return sid


@fixture(chain={'proposed': ['todo']},
         gaps=['seen evidence.list overwritten', 'seen evidence.reading overwritten', 'proposed todo.text overwritten',
               'proposed proposal.model_and_prompt never_recorded', 'proposed proposal.model_exchange openclaw_only',
               'proposed proposal.options_left_out never_recorded', 'shown todo.opened never_recorded', 'decided decision unknown',
               'decided todo.status never_recorded', 'outcome outcome unknown', 'outcome result.state overwritten', 'learned learned unknown'])
def overwritten_evidence_unkept(w):
    """The same, on a Machine that keeps no earlier readings and no proposal log: how it read then is not there."""
    w.store.config = {**w.store.config, 'keep_versions': False, 'keep_proposals': False}  # its own: Store.config is the class's
    return overwritten_evidence(w)


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo', 'proposal.revision'], 'decided': ['decision', 'todo.moved']},
         gaps=['seen evidence.message redacted', 'proposed proposal.revision redacted', 'proposed proposal.model_and_prompt never_recorded',
               'proposed proposal.model_exchange openclaw_only', 'proposed proposal.options_left_out never_recorded', 'proposed draft unknown',
               'shown todo.opened never_recorded', 'decided decision.what_was_on_screen never_recorded', 'outcome outcome not_yet',
               'learned learned unknown', 'seen coverage.since_last_read not_yet'])
def work_fleet_removal(w):
    """A to-do built from the owner's own mail and a company's. The company removes them: its message is gone, the rest stays."""
    own, = w.arrive(mail('m1', START, 'Dinner on Friday?'))
    work, = w.arrive(mail('w1', START, 'REMOVED The board pack is confidential.', account='team', thread='b2'))
    sid = w.todo('friday', 'Friday: dinner and the board pack', 'Two things for Friday.', [own, work])
    w.sql("INSERT INTO analyses(id,started_at,finished_at,items,status) VALUES('review-1',?,?,?,'done')", START, START,
          json.dumps([{'id': own}, {'id': work}]))
    w.tick()
    w.store.decide(sid, 'accept', '', 'accept-1', 'dashboard')
    w.tick(days=1)
    w.config['accounts'] = [dict(OWN)]  # a removal takes the accounts out of the configuration, then what they brought in
    work_removal.purge(w.config, ['team'], store=w.store)
    return sid


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo', 'proposal.revision', 'run'], 'decided': ['decision', 'todo.moved'], 'outcome': ['todo.closed']},
         gaps=['proposed proposal.model_and_prompt never_recorded', 'proposed proposal.model_exchange openclaw_only',
               'proposed proposal.options_left_out never_recorded', 'proposed draft unknown', 'shown todo.opened never_recorded',
               'decided decision.what_was_on_screen never_recorded', 'proposed run.tool_calls expired', 'proposed run.memory_read expired',
               'learned learned unknown'])
def expired_run(w):
    """A run did the work, the to-do was closed, and months later the timer has deleted what the run did."""
    first, = w.arrive(mail('m1', START, 'Can you check the invoice total?'))
    sid = w.todo('invoice', 'Check the invoice total', 'Robin asks to check a total.', [first])
    w.tick()
    w.sql("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,finished_at) VALUES('run-1',?,'session-1','done',?,?)",
          sid, timeutil.now(), timeutil.now())
    w.tick()
    w.store.decide(sid, 'complete', '', 'complete-1', 'dashboard')
    w.tick(days=120)
    w.config['keep_experience'] = False  # the timers run; with it on (the default) nothing expires and the reason is unknown
    return sid


@fixture(chain={'seen': ['evidence', 'evidence'], 'proposed': ['todo', 'proposal.revision']},
         gaps=['seen coverage.pause never_recorded', 'proposed proposal.model_and_prompt never_recorded',
               'proposed proposal.model_exchange openclaw_only', 'proposed proposal.options_left_out never_recorded', 'proposed draft unknown',
               'shown todo.opened never_recorded', 'decided decision not_yet', 'outcome outcome not_yet', 'learned learned unknown'])
def connection_off_for_a_week(w):
    """The owner's mail was not read for a week: a message before and one after, and the week between them shows."""
    first, = w.arrive(mail('m1', START, 'Can we talk about the pilot?'))
    w.tick(days=7)
    second, = w.arrive(mail('m2', timeutil.now(), 'Following up on the pilot.'))
    return w.todo('pilot', 'Answer Robin about the pilot', 'Robin asked twice.', [first, second])


@fixture(found=False)
def work_fleet_removal_whole_todo(w):
    """A to-do built only from the company's mail goes with it, and nothing kept about it elsewhere is read."""
    work, = w.arrive(mail('w1', START, 'REMOVED The reorganization starts Monday.', account='team', thread='b2'))
    sid = w.todo('reorg', 'REMOVED Prepare for the reorganization', 'REMOVED body', [work])
    w.sql("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('run-1',?,'session-1','done',?)", sid, START)
    w.sql("INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES('run-1','c1','search','REMOVED','REMOVED',?)", START)
    w.tick(days=1)
    w.config['accounts'] = [dict(OWN)]
    work_removal.purge(w.config, ['team'], store=w.store)
    return sid


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo', 'proposal.revision']},
         gaps=['seen evidence.text redacted', 'seen evidence.list redacted', 'proposed todo.text redacted', 'proposed proposal.revision redacted',
               'proposed proposal.model_and_prompt never_recorded', 'proposed proposal.model_exchange openclaw_only',
               'proposed proposal.options_left_out never_recorded', 'shown todo.opened never_recorded',
               'decided decision unknown', 'decided todo.status never_recorded', 'outcome outcome unknown', 'outcome result.state overwritten',
               'learned learned unknown'])
def deleted_at_source(w):
    """The message behind a to-do is deleted at its source afterward. Read as of before that, it was there, its text is not."""
    first, = w.arrive(mail('m1', START, 'REMOVED The offer ends on Friday.'))
    sid = w.todo('offer', 'Offer ends Friday', 'Robin wrote about an offer.', [first])
    w.tick()
    w.cut()
    w.store.commit_page('own', {}, [w.store.tombstone('own', 'm1')])
    return sid


def one_conversation_two_todos(w):
    """Not a corpus case: a situation read from a message. One conversation brings two to-dos, and a last message the
    review made no to-do of, with its reason. Returns the first message's id."""
    first, = w.arrive(mail('m1', START, 'Could you send the quote for the pilot?'))
    w.todo('quote', 'Send Robin the pilot quote', 'Robin asked for the quote.', [first])
    w.tick()
    second, = w.arrive(mail('m2', timeutil.now(), 'And the contract too, please.'))
    w.todo('contract', 'Send Robin the contract', 'Robin asked for the contract.', [second])
    w.tick()
    third, = w.arrive(mail('m3', timeutil.now(), 'Thanks, have a good weekend.'))
    with w.store.connect() as db:
        proposals.no_todo(db, 'review-1', [{'id': third, 'version': 1}], no_todo=[{'event_id': third, 'why': 'A thank-you needs no to-do.'}])
    w.tick()
    w.arrive(mail('x1', timeutil.now(), 'Another conversation entirely.', thread='z9', title='Unrelated'))
    return first


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo', 'proposal.revision', 'run', 'run.start', 'run.reply'], 'decided': ['chat.owner']},
         gaps=['proposed proposal.options_left_out never_recorded', 'proposed draft unknown', 'shown todo.opened never_recorded',
               'decided decision not_yet', 'outcome outcome not_yet', 'learned learned unknown'])
def run_with_its_own_record(w):
    """A run kept in The Machine's own record (machine/runs/run_record.py): the model the runner reported, the message it was given,
    its start, a word of the owner in the chat, and its reply."""
    first, = w.arrive(mail('m1', START, 'Which plan fits a team of five?'))
    sid = w.todo('plan', 'Answer Robin about the plan', 'Robin asks which plan fits.', [first])
    w.tick()
    at = timeutil.now()
    with w.store.connect() as db:
        fx_run = 'run-own-1'
        run_record.ensure(db)
        run_record.open_run(db, fx_run, 'preparation', at, code_version='v-test', suggestion_id=sid)
        run_record.open_attempt(db, fx_run, at, reported={'provider': 'made-up', 'model': 'model-ran'})
        run_record.add_input(db, fx_run, 'event', first, at, 1, 'todo', first, sid)
        run_record.add_turn(db, fx_run, 'start', 'Look at the to-do and the message it rests on.', at, 'start', suggestion_id=sid)
    w.tick(minutes=1)
    with w.store.connect() as db:
        run_record.add_turn(db, fx_run, 'owner', 'Keep it short, please.', timeutil.now(), 'owner-1', source='chat', suggestion_id=sid)
    w.tick(minutes=1)
    with w.store.connect() as db:
        run_record.add_turn(db, fx_run, 'reply', 'The team plan fits five people.', timeutil.now(), 'reply-1', source='result', suggestion_id=sid)
        run_record.finish(db, fx_run, 'ok', timeutil.now())
    return sid


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo', 'proposal.revision', 'proposal.revision', 'draft', 'proposal.revision'],
                'decided': ['decision', 'todo.moved', 'todo.moved', 'decision', 'decision', 'todo.moved'], 'executed': ['action'],
                'outcome': ['todo.closed', 'reply']},
         gaps=['proposed proposal.unattributed unknown', 'proposed proposal.model_and_prompt never_recorded', 'proposed proposal.model_exchange openclaw_only',
               'proposed proposal.options_left_out never_recorded', 'shown draft.shown unknown', 'shown todo.opened never_recorded',
               'decided decision.what_was_on_screen never_recorded', 'learned learned unknown'])
def reply_joined_to_the_send(w):
    """A draft goes out as written and an answer comes back in its thread. The reply pass (action_outcomes.replies)
    joins the answer to the send: the reply is a recorded result, not a later message that happens to be there."""
    first, = w.arrive(mail('m1', START, 'Could you send the quote for the pilot this week?'))
    sid = w.todo('quote', 'Send Robin the pilot quote', 'Robin asked for the quote.', [first])
    w.tick()
    revision = w.draft(sid, 'Hi Robin,\n\nThe quote is attached.\n\nOwner')
    w.tick()
    w.send(sid, revision)
    with w.store.connect() as db:
        action_outcomes.replies(db)  # the pass starts reading from here
    w.tick(hours=2)
    w.arrive(mail('m2', timeutil.now(), 'Thanks, signing it today.'))
    with w.store.connect() as db:
        action_outcomes.replies(db, ['owner@home.example'])
    return sid
