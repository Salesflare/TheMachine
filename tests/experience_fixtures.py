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
import talk_live
import timeutil
import work_removal
from machine.store import first_pass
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

@fixture(chain={'seen': ['evidence', 'evidence'], 'proposed': ['todo', 'run', 'draft', 'draft'], 'shown': ['draft.shown'],
                'decided': ['decision', 'todo.moved', 'todo.moved', 'draft.edit', 'decision', 'decision', 'todo.moved'], 'executed': ['action'],
                'outcome': ['todo.closed', 'message_after_send'], 'learned': ['signal']},
         gaps=['proposed todo.earlier_text overwritten', 'proposed proposal.model_and_prompt never_recorded',
               'proposed proposal.model_exchange openclaw_only', 'proposed proposal.options_left_out never_recorded',
               'shown todo.opened never_recorded', 'decided decision.what_was_on_screen never_recorded', 'proposed run.memory_read unknown',
               'outcome reply.link never_recorded', 'learned change.from_signal never_recorded'])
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


@fixture(chain={'seen': ['evidence', 'first_pass'], 'proposed': ['todo'], 'decided': ['decision', 'todo.moved'], 'outcome': ['todo.closed']},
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


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo']},
         gaps=['proposed proposal.model_and_prompt never_recorded', 'proposed proposal.model_exchange openclaw_only',
               'proposed proposal.options_left_out never_recorded', 'proposed draft unknown', 'shown todo.opened never_recorded',
               'decided decision not_yet', 'outcome outcome not_yet', 'learned learned unknown'])
def nothing_proposed(w):
    """A to-do with no draft or step on it, still open and untouched."""
    first, = w.arrive(mail('m1', START, 'The lease renews in March. No action needed yet.'))
    return w.todo('lease', 'Lease renews in March', 'Heads-up only.', [first])


@fixture(chain={'seen': ['evidence', 'evidence'], 'proposed': ['todo', 'draft'], 'decided': ['decision', 'todo.moved', 'todo.moved'],
                'executed': ['outside.action'], 'outcome': ['result.state']},
         gaps=['proposed todo.earlier_text overwritten', 'proposed proposal.model_and_prompt never_recorded',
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


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo'], 'decided': ['decision', 'todo.moved', 'talk.line', 'talk.line'], 'learned': ['fact']},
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


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo'], 'decided': ['decision', 'todo.moved', 'decision'], 'learned': ['fact']},
         gaps=['proposed proposal.model_and_prompt never_recorded', 'proposed proposal.model_exchange openclaw_only',
               'proposed proposal.options_left_out never_recorded', 'proposed draft unknown', 'shown todo.opened never_recorded',
               'decided decision.what_was_on_screen never_recorded', 'decided conversation.machine_side openclaw_only', 'outcome outcome not_yet',
               'learned fact.earlier_wording unknown', 'learned fact redacted', 'seen coverage.since_last_read not_yet'])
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


@fixture(chain={'proposed': ['todo']},
         gaps=['seen evidence.list overwritten', 'seen evidence.reading overwritten', 'proposed todo.text overwritten',
               'proposed proposal.model_and_prompt never_recorded', 'proposed proposal.model_exchange openclaw_only',
               'proposed proposal.options_left_out never_recorded', 'shown todo.opened never_recorded', 'decided decision unknown',
               'decided todo.status never_recorded', 'outcome outcome unknown', 'outcome result.state overwritten', 'learned learned unknown'])
def overwritten_evidence(w):
    """A message changes after its to-do was made. Read as of before the change, how it read then is not there."""
    first, = w.arrive(mail('m1', START, 'The meeting is at ten.'))
    sid = w.todo('meeting', 'Meeting at ten', 'Robin moved nothing yet.', [first])
    w.tick()
    w.cut()
    w.arrive(mail('m1', START, f'{LATER} The meeting is at two, not ten.'))
    return sid


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo'], 'decided': ['decision', 'todo.moved']},
         gaps=['seen evidence.message redacted', 'proposed proposal.model_and_prompt never_recorded',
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


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo', 'run'], 'decided': ['decision', 'todo.moved'], 'outcome': ['todo.closed']},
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


@fixture(chain={'seen': ['evidence', 'evidence'], 'proposed': ['todo']},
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


@fixture(chain={'seen': ['evidence'], 'proposed': ['todo']},
         gaps=['seen evidence.text redacted', 'seen evidence.list overwritten', 'proposed todo.text overwritten',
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
