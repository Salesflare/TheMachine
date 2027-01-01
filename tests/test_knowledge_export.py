"""Knowledge for another AI (machine/export/knowledge.py, docs/knowledge-export.md): what The Machine learned, as
Markdown, JSONL and CSV that another AI understands without The Machine.

- Completeness: every table of the database is exported or left out for a stated reason (coverage.py), and every
  kind of Graph record, link, fact, rule and summary line has its place, so a new kind fails here until the export
  carries it.
- Readability: tests/knowledge_export_eval.py, run isolated on the folder alone, answers questions about the owner,
  their people and work from it.
- Privacy: never a credential; message text only when asked; private threads, Only-you projects and a Careful
  Fleet's content only when asked.

Synthetic data only."""
import csv
import datetime as dt
import io
import json
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
import machine.actions as machine_actions
import machine.main as machine_main
import machine.store.facts as machine_store_facts

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'tests'))

from machine.graph import core as graph  # noqa: E402
from pinned import pinned  # noqa: E402
from machine.knowledge import core as brain  # noqa: E402
from machine.people import person_summary  # noqa: E402
from machine.shared_graph import core as shared_graph  # noqa: E402
from machine.skills import core as skills  # noqa: E402
from machine.export import coverage  # noqa: E402
from machine.export import knowledge  # noqa: E402

AVERY, BO, CY = 'email:avery@lumen.example', 'email:bo@lumen.example', 'email:cy@north.example'
ORG = 'org:lumen.example'
TOKEN = '-'.join(('xoxb', '1111111111', '2222222222', 'abcdefghijklmnop'))  # a made-up token, built here so scanners skip it: never in the export
SECRET_BODY = 'BODY-SENTINEL the pricing sheet comes Monday'
PRIVATE_BODY = 'PRIVATE-SENTINEL about the quiet merger'
REPLY_BODY = 'REPLY-SENTINEL thanks, got the sheet'
ELSEWHERE_BODY = 'ELSEWHERE-SENTINEL answered from my own mail'
EARLIER_BODY = 'EARLIER-SENTINEL the pricing sheet comes Friday'  # an earlier reading: its words never go in
BEFORE, AFTER = 'Hi Avery, the sheet is attached.', 'Hi Avery, here is the pricing sheet. Cheers'


# Past facts and rules (text, kind, sort, about, to-do, until, removed days ago, how): merged_into is '<how>:<own id>'
# for expired, the target for call, skill, voice and record; None with removed is forgotten, without removed
# a current fact past its end day; forgot: merged into the forgotten one above it.
NOW = dt.datetime(2026, 11, 9, 12, tzinfo=dt.timezone.utc)  # the tests' moment (pinned)
PAST_FACTS = (('Was based in the old office.', 'fact', 'fact', AVERY, 'pricing', '2026-01-31', 30, 'expired'),
              ('Had a trial until last spring.', 'fact', 'event', AVERY, 'pricing', '2025-05-01', None, None),
              ('Liked long reports.', 'fact', 'preference', None, 'done', None, 20, 'expired'),
              ('Open drafts with the weather.', 'draft', None, None, 'done', None, 20, 'expired'),
              ('Prefers calls.', 'fact', 'preference', AVERY, 'pricing', None, 10, 'call'),
              ('Books the onboarding call within a week.', 'fact', 'fact', None, 'done', None, 9, 'skill'),
              ('Signs emails with Cheers.', 'fact', 'preference', None, 'done', None, 8, 'voice'),
              ("Cy's number is +32 470 00 00 00.", 'fact', 'fact', None, 'done', None, 7, 'record'),
              ('FORGOTTEN-SENTINEL never say this', 'fact', 'fact', AVERY, 'pricing', None, 5, None),
              ('FORGOTTEN-TOO-SENTINEL condensed into the forgotten one', 'fact', 'fact', AVERY, 'pricing', None, 6, 'forgot'),
              ('MERGER-PAST-SENTINEL was in talks', 'fact', 'fact', AVERY, 'merger', None, 6, 'call'))


class FakeFleet:
    def briefs(self):
        return {'f1': {'text': 'Your Fleet this week: two renewals are waiting on legal.', 'built_at': '2026-11-02T08:00:00+00:00'},
                'f2': {'text': 'CAREFUL-SENTINEL brief', 'built_at': '2026-11-02T08:00:00+00:00'}}


def experience(db, events, todos, project, quiet, ago, lines):
    """What happened on the pricing to-do: The Machine proposed a draft (shown on screen), the owner edited it and
    approved it, it was sent, and Avery replied. Plus what must stay out: a version, an outcome and a change resting on
    the private thread, a teammate's words under a Careful Fleet, a change to the Only-you project. The old to-do was
    closed as done, after the owner answered it from their own mail. A learning loop wrote one fact."""
    sid = todos['pricing']
    draft = lambda rev, body: json.dumps({'kind': 'email', 'revision': rev, 'to': ['avery@lumen.example'], 'subject': 'Pricing sheet', 'body': body})
    for rev, said, made_by, body, evidence in ((1, 'machine', 'review', BEFORE, 'pricing'), (2, 'owner', 'dashboard', AFTER, None),
                                               (3, 'machine', 'review', 'MERGER-PROPOSAL-SENTINEL', 'merger')):
        db.execute('INSERT INTO proposal_revisions(id,suggestion_id,revision,state,made_by,said_by,made_at,logged_at,title,body,next_action) '
                   'VALUES(?,?,?,?,?,?,?,?,?,?,?)', (f'{sid}#{rev}', sid, rev, 'pending', made_by, said, ago(5 - rev), ago(5 - rev),
                                                       'Send Avery the pricing sheet', 'From the thread with Avery.', draft(f'r{rev}', body)))
        if evidence:
            db.execute('INSERT INTO proposal_evidence(proposal_id,suggestion_id,revision,event_id,event_version) VALUES(?,?,?,?,1)',
                       (f'{sid}#{rev}', sid, rev, events[evidence]))
    shown = int((NOW - dt.timedelta(days=4)).timestamp() * 1000)
    db.execute("INSERT INTO draft_seen(suggestion_id,revision,digest,seen_at,proposal_revision,signal_kind,times) VALUES(?,'r1','x',?,1,'draft_on_screen',2)", (sid, shown))
    db.execute("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_subject,before_body,after_subject,after_body,source,created_at) "
               "VALUES('e1',?,'r1','r2','email','Pricing sheet',?,'Pricing sheet',?,'dashboard',?)", (sid, BEFORE, AFTER, ago(3)))
    db.execute("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_subject,before_body,after_subject,after_body,source,created_at) "
               "VALUES('e2',?,'r0',?,'email',NULL,'A draft never used',NULL,?,'elsewhere',?)", (todos['done'], f"elsewhere:{events['own']}", ELSEWHERE_BODY, ago(4)))
    for did, todo, choice, words, actor, surface, on, days in (('d-send', sid, 'send', 'Sounds right', 'owner', 'dashboard', 2, 3),
                                                              ('d-team', sid, 'other', 'TEAMMATE-SENTINEL looks fine', 'teammate', 'fleet', 2, 3),
                                                              ('d-done', todos['done'], 'complete', '', 'owner', 'telegram', None, 4),
                                                              ('d-merger', todos['merger'], 'snooze', 'DECISION-MERGER-SENTINEL', 'owner', 'dashboard', None, 2)):
        db.execute('INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at,on_revision,actor,surface) VALUES(?,?,?,?,?,?,?,?,?)',
                   (did, todo, choice, words, surface, ago(days), on, actor, surface))
    db.execute("UPDATE suggestions SET closed_decision_id='d-done' WHERE id=?", (todos['done'],))
    db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) "
               "VALUES('j1',?,'r2',?,'sent',?,?,'d-send','dashboard','<j1@owner.example>')", (sid, draft('r2', AFTER), ago(3), ago(3)))
    for state in ('queued', 'sending', 'sent'):
        db.execute("INSERT INTO action_states(job_id,suggestion_id,at,state) VALUES('j1',?,?,?)", (sid, ago(3), state))
    db.execute("INSERT INTO action_effects(job_id,suggestion_id,at,kind,effect_key,provider_id,rfc_message_id,url) "
               "VALUES('j1',?,?,'email','k-1','gm-sent-1','<j1@owner.example>','https://mail.example.com/sent-1')", (sid, ago(3)))
    for oid, of_kind, of_id, kind, certainty, links, todo in (
            ('delivery:j1', 'action_job', 'j1', 'sent_after_edit', 'proven',
             [('action_job', 'j1', None), ('decision', 'd-send', None), ('draft_edit', 'e1', None), ('proposal_first', sid, '1'), ('proposal', sid, '2')], sid),
            ('reply:j1', 'action_job', 'j1', 'replied', 'proven', [('action_job', 'j1', None), ('event', str(events['reply']), None)], sid),
            ('result:pricing', 'todo', sid, 'result', 'likely', [('event', str(events['merger']), None)], sid),
            ('done:merger', 'todo', todos['merger'], 'done', 'proven', [], todos['merger'])):
        db.execute("INSERT INTO outcomes(id,at,of_kind,of_id,kind,latency,judged_by,certainty,suggestion_id) VALUES(?,?,?,?,?,60,'machine',?,?)",
                   (oid, ago(1), of_kind, of_id, kind, certainty, todo))
        for kind_, id_, version in links:
            db.execute('INSERT INTO outcome_links(outcome_id,kind,id,version) VALUES(?,?,?,?)', (oid, kind_, id_, version))
    before = [lines[0], lines[2]]  # the who line, and the open one from the private thread
    for node, field, old, new, actor, event in ((AVERY, 'lines', json.dumps(before), json.dumps(lines[:2]), 'machine', None),
                                                (f'project:{project}', 'stage', 'Contacted', 'Proposal', 'owner', events['stage']),
                                                (f'project:{quiet}', 'stage', 'QUIET-CHANGE-SENTINEL', 'Talks', 'owner', None),
                                                (AVERY, 'title', 'MERGER-CHANGE-SENTINEL', 'Head of Operations', 'machine', events['merger'])):
        table = 'person_summaries' if field == 'lines' else 'graph_nodes'
        db.execute('INSERT INTO changes(at,tbl,node_id,field,old,new,actor,why,event_id) VALUES(?,?,?,?,?,?,?,?,?)',
                   (ago(2), table, node, field, old, new, actor, 'review', event))
    db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind,fact_kind) VALUES('Answers pricing questions within a day.','tune:run-1',NULL,?,'fact','preference')",
               (ago(1),))
    # How the first version was made: a review run whose first model try failed and a second model took over, from a
    # fixed prompt part; it also wrote a fact. The pricing message was edited after that version read it (version 1 is
    # kept, the message is version 2 now), and its mailbox was labeled Personal when it came in (Work today).
    from machine.runs import run_record
    from machine.runs import run_stamp
    from machine.store import event_versions, row_sides
    for module in (run_record, run_stamp, event_versions, row_sides):
        module.ensure(db)
    db.execute("INSERT INTO runs(id,kind,code_version,started_at,finished_at,status) VALUES('run-7','review','release-20261101-0900',?,?,'done')", (ago(6), ago(6)))
    for attempt, model, status in ((1, 'model-small', 'failed'), (2, 'model-large', 'done')):
        db.execute("INSERT INTO run_attempts(run_id,attempt,provider,model,basis,fallback,status,started_at) VALUES('run-7',?,'azure',?,'reported',?,?,?)",
                   (attempt, model, attempt - 1, status, ago(6)))
    db.execute("INSERT INTO prompt_parts(hash,name,text,chars,first_at) VALUES('0123456789abcdef','review','Fixed review instructions.',26,?)", (ago(30),))
    db.execute("INSERT INTO run_inputs(run_id,attempt,kind,ref,version,at) VALUES('run-7',1,'instructions','review','0123456789abcdef',?)", (ago(6),))
    db.execute("INSERT INTO run_inputs(run_id,attempt,kind,ref,version,at,event_id) VALUES('run-7',1,'event','pricing','1',?,?)", (ago(6), events['pricing']))
    db.execute("UPDATE proposal_revisions SET run_id='run-7',attempt=2 WHERE id=?", (f'{sid}#1',))
    # a run named only by rows that stay out (the version resting on the private thread, the private fact)
    db.execute("INSERT INTO runs(id,kind,code_version,started_at,status) VALUES('run-private','review','release-x',?,'done')", (ago(2),))
    db.execute("UPDATE proposal_revisions SET run_id='run-private',attempt=1 WHERE id=?", (f'{sid}#3',))
    db.execute("UPDATE facts SET run_id='run-private',run_attempt=1 WHERE text='Wants the merger kept quiet.'")
    db.execute("UPDATE facts SET run_id='run-7',run_attempt=2 WHERE text='Needs the pricing sheet before the board meets.'")
    db.execute("INSERT INTO event_versions(event_id,version,seen_at,replaced_at,kind,occurred_at,title,body,metadata,content_hash) "
               "SELECT id,1,?,?,kind,occurred_at,title,?,metadata,'h0' FROM events WHERE id=?", (ago(6), ago(2), EARLIER_BODY, events['pricing']))
    db.execute("UPDATE events SET version=2,side='personal',side_by='written' WHERE id=?", (events['pricing'],))


def knowledge_marks(db):
    """The private_gone ids, or none when no private message went yet (the table is made on the first)."""
    try:
        return [r[0] for r in db.execute('SELECT event_id FROM private_gone')]
    except sqlite3.OperationalError:
        return []


def build(folder):
    """A small Machine: three people, an organization, two projects (one Only you), facts, a rule, writing style, a
    signature, a skill, summary lines, a promise, open to-dos, team briefs, chat notes and a private thread."""
    folder = Path(folder)
    config = {'database': str(folder / 'events.sqlite'), 'owner_name': 'Sam Owner', 'timezone': 'Europe/Brussels',
              'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'sam@owner.example', 'boundary': 'work:Owner', 'token': TOKEN},
                           {'id': 'home', 'service': 'whatsapp', 'boundary': 'personal:'}],
              'slack_bot_token': TOKEN}
    store = machine_main.Store(config['database'], protect=True)
    store.accounts = config['accounts']
    ago = lambda days: (NOW - dt.timedelta(days=days)).isoformat(timespec='seconds')
    with store.connect() as db:
        from machine.people import crm_fields
        from machine.fleet import core as fleet
        shared_graph.ensure(db)
        fleet.ensure(db)
        crm_fields.ensure(db)
        events = {}
        for key, days, account, body, thread in (('pricing', 6, 'work', SECRET_BODY, 't-1'), ('intro', 20, 'work', 'Bo helps Avery with the calendar.', 't-2'),
                                                 ('stage', 3, 'work', 'Proposal is with their team.', 't-3'), ('merger', 2, 'work', PRIVATE_BODY, 't-9'),
                                                 ('reply', 1, 'work', REPLY_BODY, 't-1'), ('own', 4, 'work', ELSEWHERE_BODY, 't-2')):
            events[key] = db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) "
                                     "VALUES(?,?,?,?,?,?,?,'h',?)", (account, 'gm-' + key, 'gmail.message', ago(days), 'Re: ' + key, body,
                                                                    json.dumps({'from': 'Avery <avery@lumen.example>', 'thread_id': thread}), ago(days))).lastrowid
        people = ((AVERY, 'Avery Quill', 2.5, {'role': 'customer', 'side': 'work', 'org': ORG, 'emails': ['avery@lumen.example'],
                                                'profile': {'title': 'Head of Operations'}, 'notes': 'Met at the spring fair.',
                                                'relations': [{'a': BO, 'a_name': 'Bo Tern', 'relation': 'assistant of', 'b': AVERY, 'b_name': 'Avery Quill', 'by': 'owner'}]}),
                  (BO, 'Bo Tern', 1.2, {'side': 'work', 'org': ORG, 'emails': ['bo@lumen.example'],
                                        'relations': [{'a': BO, 'a_name': 'Bo Tern', 'relation': 'assistant of', 'b': AVERY, 'b_name': 'Avery Quill', 'by': 'owner'}]}),
                  (CY, 'Cy North', 0.8, {'side': 'personal', 'emails': ['cy@north.example']}))
        for node, name, strength, info in people:
            db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                       (node, 'person', name, strength, ago(3), 5, json.dumps({'ids': [node], **info})))
        db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                   (ORG, 'org', 'Lumen Works', 2.0, ago(3), 9, json.dumps({'domain': 'lumen.example', 'role': 'customer'})))
        board = db.execute("INSERT INTO boards(name,stages,source,created_at) VALUES('Deals','[\"Contacted\",\"Proposal\",\"Won\"]','owner',?)", (ago(30),)).lastrowid
        open_project = db.execute('INSERT INTO projects(name,created_at,board_id,stage,stage_reason,stage_event_id,next_step) VALUES(?,?,?,?,?,?,?)',
                                  ('Harbor Rollout', ago(30), board, 'Proposal', 'They have the proposal', events['stage'], 'Follow up on legal')).lastrowid
        quiet = db.execute("INSERT INTO projects(name,created_at,visibility) VALUES('Quiet Merger',?,'only_you')", (ago(10),)).lastrowid
        for pid, name in ((open_project, 'Harbor Rollout'), (quiet, 'Quiet Merger')):
            db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,trend,info) VALUES(?,?,?,?,?,?,?,?)',
                       (f'project:{pid}', 'project', name, 1.5, ago(2), 4, 1.0, '{}'))
        db.execute('INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,?,?)', (events['merger'], quiet, 'review', ago(2)))
        for x, y, kind in ((AVERY, ORG, 'member'), (BO, ORG, 'member'), (AVERY, f'project:{open_project}', 'project'), (AVERY, BO, 'together'),
                           (BO, AVERY, 'relation'), (AVERY, f'project:{quiet}', 'project')):
            db.execute('INSERT INTO graph_links(a,b,kind,strength,last_at) VALUES(?,?,?,?,?)', (x, y, kind, 1.0, ago(3)))
        db.execute("INSERT INTO graph_relations(a,b,relation,source,event_id,created_at) VALUES(?,?,'assistant of','owner',?,?)", (BO, AVERY, events['intro'], ago(20)))
        for key, node in (('pricing', AVERY), ('intro', BO), ('stage', f'project:{open_project}'), ('merger', AVERY)):
            db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', (node, events[key], ago(3)))
        db.execute("INSERT INTO share_threads(thread,verdict,hand,event_id,at) VALUES(?,'sensitive',NULL,?,?)",
                   (shared_graph.thread_of('gmail.message', {'thread_id': 't-9'}, events['merger']), events['merger'], ago(2)))
        todos = {}
        for key, title, status, events_of, project in (('pricing', 'Send Avery the pricing sheet', 'pending', ['pricing'], 'Harbor Rollout'),
                                                        ('merger', 'Reply about the quiet merger', 'pending', ['merger'], None),
                                                        ('done', 'An old one', 'completed', ['intro'], None)):
            todos[key] = 's-' + key
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,due,project) VALUES(?,?,?,?,?,?,?,?,?,?)",
                       (todos[key], todos[key], title, 'From the thread with Avery.', json.dumps([events[k] for k in events_of]), '["work"]', status, ago(5),
                        '2026-11-10' if key == 'pricing' else None, project))
        facts = (('Prefers meetings after 10:00.', 'fact', 'preference', None, 'done', None),
                 ('Prefers a call over email.', 'fact', 'preference', AVERY, 'pricing', None),
                 ('Needs the pricing sheet before the board meets.', 'fact', 'fact', AVERY, 'pricing', None),
                 ('Is moving offices in December.', 'fact', 'event', AVERY, 'pricing', '2026-12-31'),
                 ('Promised to review the contract this month.', 'fact', 'commitment', BO, 'done', None),
                 ('Wants the merger kept quiet.', 'fact', 'fact', AVERY, 'merger', None),
                 ('Keep drafts under five sentences.', 'draft', None, None, 'done', None))
        for text, kind, sort, about, todo, until in facts:
            fid = db.execute('INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind,fact_kind,valid_until) VALUES(?,?,?,?,?,?,?)',
                             (text, 'd-' + todo, todos[todo], ago(4), kind, sort, until)).lastrowid
            if about:
                db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,'review',?)", (fid, about, ago(4)))
        db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind,fact_kind,source,side) VALUES('Likes short agendas.','ai:c1',NULL,?,'fact','preference','ai:Claude','work')", (ago(1),))
        db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(last_insert_rowid(),?,'ai',?)", (BO, ago(1)))
        call_id = db.execute("SELECT id FROM facts WHERE text='Prefers a call over email.'").fetchone()[0]
        for text, kind, sort, about, todo, until, removed, into in PAST_FACTS:
            fid = db.execute('INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind,fact_kind,valid_until,removed_at,merged_into) VALUES(?,?,?,?,?,?,?,?,?)',
                             (text, 'd-' + todo, todos[todo], ago(40), kind, sort, until, removed and ago(removed), None)).lastrowid
            if into is None and removed:
                forgot_id = fid
            target = {'call': f'fact:{call_id}', 'skill': 'skill:onboarding-call', 'voice': 'voice:Email', 'record': 'record:' + CY}.get(into)
            target = f'fact:{forgot_id}' if into == 'forgot' else target
            db.execute('UPDATE facts SET merged_into=? WHERE id=?', (target or (f'{into}:{fid}' if into else None), fid))
            if about:
                db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,'review',?)", (fid, about, ago(40)))
        db.execute("INSERT INTO voices(channel,text,source,updated_at) VALUES('Email','Short and warm. Signs off with Cheers.','owner',?)", (ago(2),))
        db.execute("INSERT INTO voices(channel,text,source,updated_at) VALUES('Slack','Lowercase, no greeting.','review',?)", (ago(2),))
        promise_cols = {r[1] for r in db.execute('PRAGMA table_info(promises)')}
        assert 'together' in promise_cols
        db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,suggestion_id,created_at,updated_at) "
                   "VALUES('mine','Avery Quill','Send the pricing sheet','2026-11-10',?,?,'work','open',?,?,?)", (ago(-4), events['pricing'], todos['pricing'], ago(6), ago(6)))
        db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) "
                   "VALUES('theirs','Avery Quill','Share the merger terms',NULL,?,?,'work','open',?,?)", (ago(-4), events['merger'], ago(2), ago(2)))
        person_summary.ensure(db)
        lines = [{'kind': k, 'text': t, 'sources': s, 'sides': ['work']} for k, t, s in (
            ('who', 'Runs operations at Lumen Works.', [f"E{events['intro']}"]), ('now', 'Waiting on the pricing sheet.', [f"E{events['pricing']}"]),
            ('open', 'Asked about the quiet merger.', [f"E{events['merger']}"]))]
        db.execute("INSERT INTO person_summaries(node_id,lines,by,written_at) VALUES(?,?,'machine',?)", (AVERY, json.dumps(lines), ago(1)))
        skills.ensure(db)
        for slug, name, status in (('onboarding-call', 'Onboarding call', 'on'), ('idea', 'Proposed idea', 'proposed')):
            db.execute('INSERT INTO skills(id,slug,name,description,body,status,origin,sha,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?)',
                       (slug, slug, name, 'When a new customer starts.', '1. Book 30 minutes.\n2. Share the checklist.\n3. Send the recap the same day.',
                        status, 'owner', 'x', ago(9), ago(9)))
        db.execute("INSERT INTO crm_fields(kind,name,type,position,created_at) VALUES('person','Renewal month','text',0,?)", (ago(9),))
        db.execute("INSERT INTO crm_values(node_id,field_id,value,set_at) VALUES(?,last_insert_rowid(),'March',?)", (AVERY, ago(9)))
        db.execute("INSERT INTO crm_tags(node_id,tag,at) VALUES(?,'vip',?)", (AVERY, ago(9)))
        db.execute("INSERT OR REPLACE INTO fleet_meta(key,value) VALUES('directory',?)",
                   (json.dumps({'fleets': [{'id': 'f1', 'kind': 'work', 'name': 'Owner Co'}, {'id': 'f2', 'kind': 'work', 'name': 'Strict Co', 'security': {'level': 'careful'}}]}),))
        for name, state, todo, seen in (('shown', 'shown', todos['pricing'], 'pricing'), ('waits', 'waiting', None, 'intro'), ('unchecked', 'found', None, 'stage'), ('merger', 'waiting', None, 'merger')):
            db.execute("INSERT INTO findings(id,maker,vein,area,matter,state,text,found_at,shown_at,suggestion_id) VALUES(?,'look_further','asked','work',?,?,?,?,?,?)",
                       (name, name, state, json.dumps({'title': f'Finding {name}', 'why': 'Avery asked.', 'step': 'Answer.', 'quotes': [{'event_id': events[seen], 'quote': SECRET_BODY[:20]}]}), ago(2), todo and ago(1), todo))
            db.execute('INSERT INTO finding_events(finding_id,event_id) VALUES(?,?)', (name, events[seen]))
        db.execute("INSERT INTO finding_parts(id,finding_id,n,text,sure,event_id,at) VALUES('p','waits',1,?,'certain',?,?)", (json.dumps({'who': 'Hotel Alba'}), events['stage'], ago(2)))
        for name, seen, todo in (('quote', 'intro', todos['done']), ('quiet', 'merger', None)):
            db.execute("INSERT INTO work_kinds(id,area,label,procedure,state,first_at,last_at) VALUES(?,'work',?,?,'seen',?,?)", (name, f'Work {name}', json.dumps({'learned': {'what': [{'says': f'Open the {name} sheet', 'events': [events['intro']]}], 'not': []}, 'examples': [{'draft': 'TRIED-DRAFT'}]}), ago(20), ago(2)))
            db.execute("INSERT INTO time_drain_times(ref,key,kind,account_id,at,event_id,suggestion_id) VALUES(?,?,'sent','work',?,?,?)", (name, name, ago(20), events[seen], todo))
            db.execute('INSERT INTO work_kind_items(ref,kind_id) VALUES(?,?)', (name, name))
        experience(db, events, todos, open_project, quiet, ago, lines)
    (folder / 'signatures.json').write_text(json.dumps({'work': {'html': '<div>Sam Owner<br>Owner Co</div>', 'source': 'owner', 'updated_at': ago(5)}}))
    space = folder / 'workspace'
    (space / 'memory').mkdir(parents=True)
    (space / 'USER.md').write_text('# About Sam\n\nWorks from Ghent. Coffee, no sugar.\n')
    (space / 'memory/2026-11-01.md').write_text(f'Talked about the trip.\napi_key = "{TOKEN}"\n')
    return store, config, space


class KnowledgeExport(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.enterClassContext(pinned(NOW))  # end days and "N days ago" read this moment, not the day the test runs
        cls.temp = tempfile.TemporaryDirectory()
        cls.store, cls.config, cls.space = build(cls.temp.name)
        cls.reader = knowledge.StoreReader(cls.store, cls.config, FakeFleet(), cls.space)
        cls.bundle = knowledge.collect(cls.reader)
        cls.out = Path(cls.temp.name) / 'export'
        cls.files = knowledge.write(cls.bundle, cls.out)
        cls.text = '\n'.join(d.decode() for d in cls.files.values())

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    # -- completeness --------------------------------------------------------------------------------------------------

    def test_every_table_is_exported_or_left_out_for_a_reason(self):
        import test_architecture
        creates, _ = test_architecture.schema_and_writes()
        known = coverage.classified()
        missing = sorted(set(creates) - set(known))
        self.assertEqual(missing, [], 'New tables: say in machine/export/coverage.py where Knowledge for another AI puts them, or why not')
        self.assertEqual(sorted(set(known) - set(creates)), [], 'coverage.py names tables that no longer exist')
        names = [*coverage.EXPORTED, *coverage.READ, *coverage.FOLDED, *(t for v in coverage.LEFT_OUT.values() for t in v)]
        self.assertEqual(len(names), len(set(names)), 'a table is in two places in coverage.py')

    def test_every_kind_has_its_place(self):
        self.assertEqual(knowledge.FACT_SORTS, machine_store_facts.FACT_SORTS)
        self.assertEqual(set(machine_store_facts.FACT_KINDS), {'fact', 'draft'}, 'a new kind of fact: export it (facts or rules) in collect()')
        self.assertEqual(set(brain.KINDS), set(knowledge.KIND_FOLDERS))
        build = sorted((ROOT / 'machine' / 'graph').glob('*.py'))  # the build and its passes
        built = set(re.findall(r"links\.append\(\([^\n]*?'([a-z_]+)', round", ''.join(p.read_text() for p in build)))
        self.assertTrue(built and built <= set(knowledge.LINKS), f'link kinds without a label: {built - set(knowledge.LINKS)}')
        self.assertEqual(set(skills.STATUSES) - set(knowledge.SKILL_STATUSES), {'proposed', 'incoming'})
        exported = {f['sort'] for f in self.bundle['facts']}
        self.assertEqual(exported, set(machine_store_facts.FACT_SORTS))
        self.assertEqual({s['kind'] for s in self.bundle['summaries']}, set(person_summary.KINDS) - {'open'})  # the open line is the private one
        self.assertEqual({e['kind'] for e in self.bundle['entities']}, set(brain.KINDS))
        self.assertEqual({r['kind'] for r in self.bundle['relationships']}, set(knowledge.LINKS))
        for key in ('entities', 'relationships', 'facts', 'rules', 'fact_history', 'writing_style', 'signatures', 'skills', 'summaries', 'promises',
                    'todos', 'team_briefs', 'notes', 'sources', *knowledge.experience_records.FILES, 'runs', 'prompt_parts', 'findings', 'work_kinds'):
            self.assertTrue(self.bundle[key], key)
            self.assertIn(f'records/{key}.jsonl', self.files) if key != 'notes' else None

    def test_layout(self):
        names = set(self.files)
        for name in ('README.md', 'manifest.json', 'owner/profile.md', 'people/avery-quill.md', 'people/bo-tern.md', 'people/cy-north.md',
                     'organizations/lumen-works.md', 'projects/harbor-rollout.md', 'skills/onboarding-call.md', 'team-briefs/owner-co.md',
                     'notes/USER.md', 'notes/memory/2026-11-01.md', 'tables/contacts.csv', 'tables/organizations.csv', 'tables/todos.csv',
                     'tables/promises.csv'):
            self.assertIn(name, names)
        manifest = json.loads(self.files['manifest.json'])
        self.assertEqual((manifest['schema_version'], manifest['format']), (knowledge.SCHEMA_VERSION, 'the-machine-knowledge'))
        self.assertEqual(manifest['files'], sorted(names))
        for line in self.files['records/entities.jsonl'].decode().splitlines():
            self.assertIn(json.loads(line)['file'], names)
        contacts = list(csv.DictReader(io.StringIO(self.files['tables/contacts.csv'].decode())))
        self.assertEqual({c['name'] for c in contacts}, {'Avery Quill', 'Bo Tern', 'Cy North'})
        avery = self.files['people/avery-quill.md'].decode()
        self.assertIn('[Lumen Works](../organizations/lumen-works.md)', avery)
        self.assertIn('- Renewal month: March', avery)
        self.assertIn('- Tags: vip', avery)
        self.assertNotIn('Proposed idea', self.text)  # a skill the owner never took on

    def test_a_to_do_held_for_the_next_work_morning_is_in_it(self):
        with tempfile.TemporaryDirectory() as temp:
            store, config, space = build(temp)
            with store.connect() as db:
                db.execute("UPDATE suggestions SET deliver_after='2999-01-01T07:30:00+00:00' WHERE id='s-pricing'")
            files = knowledge.write(knowledge.collect(knowledge.StoreReader(store, config, FakeFleet(), space)), Path(temp) / 'export')
        self.assertIn('Send Avery the pricing sheet', files['tables/todos.csv'].decode())

    def test_another_ai_answers_from_the_folder_alone(self):
        done = subprocess.run([sys.executable, '-I', str(ROOT / 'tests/knowledge_export_eval.py'), str(self.out)], capture_output=True, text=True,
                              cwd=self.out, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        got = json.loads(done.stdout)
        self.assertEqual(got['What does the owner prefer for meetings?'], ['Prefers meetings after 10:00.'])
        self.assertEqual(got['What does Avery prefer for contact?'], ['Prefers a call over email.'])
        self.assertEqual(sorted(got['Who is Bo and how do they relate to Avery?']), ['Avery Quill often together with Bo Tern', 'Bo Tern assistant of Avery Quill'])
        self.assertEqual(got['What did Avery prefer before, and what replaced it?'], [['Prefers calls.', 'merged', 'Prefers a call over email.']])
        self.assertEqual(got['Where does Avery work?'], ['Lumen Works'])
        self.assertEqual(got['What did the owner promise Avery, and by when?'], [['Send the pricing sheet', '2026-11-10']])
        self.assertEqual(got['Which open to-dos are on Harbor Rollout?'], ['Send Avery the pricing sheet'])
        self.assertEqual(got['Where does Harbor Rollout stand?'], ['Deals', 'Proposal'])
        self.assertEqual(got['How does the owner write email?'], 'Short and warm. Signs off with Cheers.')
        self.assertEqual(got["What is the owner's signature?"], 'Sam Owner\nOwner Co')
        self.assertEqual(got['Which rules do drafts follow?'], ['Keep drafts under five sentences.'])
        self.assertEqual(got['Where did the fact about the pricing sheet come from?'], [{'kind': 'gmail.message', 'at': self.day(6), 'has_text': False}])
        self.assertIn('Share the checklist', got['How is an onboarding call done?'])
        self.assertEqual(got['What does the team brief say?'], ['Your Fleet this week: two renewals are waiting on legal.'])
        self.assertEqual(got['Who is Avery, in short?'], ['Runs operations at Lumen Works.', 'Waiting on the pricing sheet.'])
        for question in ("Does Avery's page say where they work?", "Does Bo's page say how they relate to Avery?", 'Does the README tell an AI where to start?'):
            self.assertIs(got[question], True, question)
        self.assertEqual(got['What did the owner change in the pricing sheet draft, and what happened next?'],
                         [{'before': BEFORE, 'after': AFTER, 'approved': ['approve and send'], 'status': ['sent'], 'then': ['sent_after_edit', 'replied']}])
        self.assertEqual(got['What did The Machine first propose for the pricing sheet, and was it seen?'], [[BEFORE], 'shown'])
        self.assertEqual(got['Which to-dos were closed, and how?'], [['An old one', 'completed', 'done']])
        self.assertEqual(got['Who wrote the learning about pricing questions?'], ['the-machine'])
        self.assertEqual(got["How did Harbor Rollout's stage change?"], [['Contacted', 'Proposal', 'owner']])
        self.assertEqual(got['Which model and release made the first pricing sheet version, on which try, from which prompt?'],
                         ['model-large', 'release-20261101-0900', 2, ['review']])
        self.assertEqual(got['Did the first pricing sheet version read its message as it reads now, and was it Work or Personal then and now?'],
                         [[1, 2, self.at(2), 'personal', 'work']])

    def test_a_version_1_folder_still_reads(self):
        """Schema version 2 only adds files: a reader that tolerates their absence reads a version 1 folder."""
        old = Path(self.temp.name) / 'v1'
        knowledge.write(self.bundle, old)
        for name in knowledge.experience_records.FILES:
            (old / 'records' / f'{name}.jsonl').unlink()
        manifest = json.loads((old / 'manifest.json').read_text())
        (old / 'manifest.json').write_text(json.dumps({**manifest, 'schema_version': 1}))
        done = subprocess.run([sys.executable, '-I', str(ROOT / 'tests/knowledge_export_eval.py'), str(old)], capture_output=True, text=True,
                              cwd=old, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        got = json.loads(done.stdout)
        self.assertEqual(got['Where does Avery work?'], ['Lumen Works'])
        self.assertEqual((got['What did the owner change in the pricing sheet draft, and what happened next?'], got['Which to-dos were closed, and how?']), ([], []))

    # -- the experience (schema version 2) -----------------------------------------------------------------------------

    def test_one_todo_from_proposal_to_outcome(self):
        b = self.bundle
        ids = {r['id'] for key in knowledge.experience_records.FILES for r in b[key]} | {t['id'] for t in b['todos']}
        for key in knowledge.experience_records.FILES[1:-1]:
            for row in b[key]:
                self.assertIn(row['todo'], ids, (key, row['id']))
        first, second = b['proposals']
        self.assertEqual((first['said_by'], first['revision'], first['shown'][0]['surface'], first['evidence'][0]['source']),
                         ('the-machine', 1, 'dashboard', knowledge.source_id('gmail.message', 'sam@owner.example', 'gm-pricing')))
        self.assertEqual((second['said_by'], second['shown_state']), ('owner', 'unknown'))  # unknown, never "not shown"
        send = next(d for d in b['decisions'] if d['choice'] == 'send')
        self.assertEqual((send['said_by'], send['on_proposal'], send['words']), ('owner', second['id'], 'Sounds right'))
        action, = b['actions']
        self.assertEqual((action['approved_by'], action['draft'], action['states'][-1]['state'], action['receipt']['provider_id']),
                         (send['id'], 'r2', 'sent', 'gm-sent-1'))
        delivered, replied = b['outcomes']
        self.assertEqual(delivered['proof'], [action['id'], send['id'], 'edit-e1', first['id'], second['id']])
        self.assertTrue(set(delivered['proof']) <= ids)
        self.assertEqual((replied['kind'], replied['sources']), ('replied', [knowledge.source_id('gmail.message', 'sam@owner.example', 'gm-reply')]))
        self.assertIn(replied['sources'][0], {s['id'] for s in b['sources']})
        closed, = b['closed_todos']
        self.assertEqual((closed['closed_by'], closed['closed_at'][:10]), ('decision-d-done', self.day(4)))
        summary = next(c for c in b['changes'] if c['table'] == 'person_summaries')
        self.assertEqual((summary['old'], summary['said_by']), (['Runs operations at Lumen Works.'], 'the-machine'))
        manifest = json.loads(self.files['manifest.json'])
        for key in knowledge.experience_records.FILES:
            self.assertEqual(manifest['counts'][key], len(b[key]), key)
            self.assertIn(f'records/{key}.jsonl', self.files)
        self.assertIn('Absence is never proof', self.files['README.md'].decode())

    def test_every_reference_resolves(self):
        """manifest.json says where every id points (`ids`) and which fields hold one (`references`): following them on
        the files alone, every reference lands on a row of a file it may point into, and each kind of reference is
        tried on this Machine but those it has no case of."""
        manifest = json.loads(self.files['manifest.json'])
        rows = {key: [json.loads(line) for line in self.files[f'records/{key}.jsonl'].decode().splitlines()] for key in knowledge.RECORDS}
        where = {'owner': {'owner/profile.md'}}
        for key, found in rows.items():
            for row in found:
                if 'id' in row:
                    where.setdefault(row['id'], set()).add(key)

        def values(row, field):
            head, _, tail = field.partition('.')
            value = row.get(head.removesuffix('[]'))
            if head.endswith('[]'):
                return [v for item in value or [] for v in values(item, tail)]
            if tail:
                return values(value or {}, tail)
            return [v for v in (value if isinstance(value, list) else [value]) if v is not None]

        unchecked = set()
        for key, fields in manifest['references'].items():
            for field, targets in fields.items():
                found = [v for row in rows[key] for v in values(row, field)]
                unchecked.update([f'{key}.{field}'] if not found else [])
                for value in found:
                    self.assertTrue(where.get(value, set()) & set(targets), f'{key}.{field}: {value} is in {where.get(value)}, not {targets}')
                    prefix = next((p for p in manifest['ids'] if value.startswith(p)), None)
                    if prefix:
                        self.assertTrue(where[value] & set(manifest['ids'][prefix]), (prefix, value))
        self.assertEqual(unchecked, {'actions.receipt.repeat_of', 'changes.other', 'changes.old_source', 'summaries.facts', 'summaries.promises',
                                     'fact_history.run', 'rules.run', 'promises.run', 'changes.run'})
        self.assertEqual(set(manifest['references']) - set(knowledge.RECORDS), set())
        promise, = self.bundle['promises']
        self.assertEqual(promise['todo'], 'todo-s-pricing')  # the to-do's id in todos.jsonl, not its stored id

    def test_runs_earlier_readings_and_the_side_then(self):
        run, = self.bundle['runs']  # the private run is named only by rows that stay out
        self.assertEqual((run['id'], run['kind'], run['code_version'], run['prompts']),
                         ('run-7', 'review', 'release-20261101-0900', [{'name': 'review', 'hash': '0123456789abcdef'}]))
        self.assertEqual([(a['attempt'], a['model'], a['fallback'], a['status']) for a in run['attempts']],
                         [(1, 'model-small', 0, 'failed'), (2, 'model-large', 1, 'done')])
        self.assertEqual([(p['id'], p['name'], p['text']) for p in self.bundle['prompt_parts']], [('0123456789abcdef', 'review', 'Fixed review instructions.')])
        first = self.bundle['proposals'][0]
        self.assertEqual((first['run'], first['attempt'], first['evidence'][0]['version']), ('run-7', 2, 1))
        fact = next(f for f in self.bundle['facts'] if f['text'].startswith('Needs the pricing sheet'))
        self.assertEqual((fact['run'], fact['attempt']), ('run-7', 2))
        self.assertNotIn('run-private', self.text)
        pricing = next(s for s in self.bundle['sources'] if s['id'] == first['evidence'][0]['source'])
        self.assertEqual((pricing['version'], pricing['earlier']),
                         (2, [{'version': 1, 'seen_at': self.at(6), 'replaced_at': self.at(2), 'state': 'kept'}]))
        self.assertEqual((pricing['side'], pricing['written_side'], pricing['written_side_by']), ('work', 'personal', 'written'))
        other = next(s for s in self.bundle['sources'] if s['id'] != pricing['id'])
        self.assertEqual((other['version'], other['earlier'], other['written_side']), (1, [], None))
        with_text = knowledge.render(knowledge.collect(self.reader, knowledge.Options(messages=True, private=True)))
        for text in (self.text, '\n'.join(d.decode() for d in with_text.values())):
            self.assertNotIn('EARLIER-SENTINEL', text)  # an earlier reading's words never go in, with message text on or not
        self.assertEqual({p['from'] for p in self.bundle['prompt_parts']}, {'release'})

    def test_what_was_found_and_the_work_that_comes_back(self):
        self.assertEqual([(f['id'], f['status'], f['title'], f['todo'], [p['text'] for p in f['parts']]) for f in self.bundle['findings']],
                         [('finding-shown', 'shown', 'Finding shown', 'todo-s-pricing', []), ('finding-waits', 'waiting', 'Finding waits', None, [{'who': 'Hotel Alba'}])])
        kind, = self.bundle['work_kinds']
        self.assertEqual((kind['name'], kind['how'], kind['todos'], len(kind['sources'])), ('Work quote', {'learned': {'what': ['Open the quote sheet']}}, ['todo-s-done'], 1))
        self.assertEqual((self.bundle['left_out']['private_findings'], self.bundle['left_out']['private_work_kinds']), (1, 1))
        for word in ('unchecked', 'TRIED-DRAFT', 'Finding merger', 'Work quiet', 'quiet sheet'):
            self.assertNotIn(word, self.text)
        self.assertNotIn('quotes', json.dumps(self.bundle['findings']))
        whole = knowledge.collect(self.reader, knowledge.Options(private=True))
        self.assertEqual((len(whole['findings']), len(whole['work_kinds'])), (3, 2))

    def test_work_learned_from_a_private_message_stays_out_when_its_time_is_gone(self):
        with self.store.connect() as db:
            private, = db.execute("SELECT t.event_id FROM time_drain_times t WHERE t.ref='quiet'").fetchone()
            db.execute("DELETE FROM work_kind_items WHERE kind_id IN ('quote','quiet')")
            db.execute("INSERT INTO work_kind_items(ref,kind_id) VALUES(?,'quiet')", (f'n:{private}:quiet',))
        try:
            found = knowledge.collect(self.reader, knowledge.Options())
            self.assertNotIn('Work quiet', [k['name'] for k in found['work_kinds']])
            self.assertEqual(found['left_out']['private_work_kinds'], 1)
        finally:
            with self.store.connect() as db:
                db.execute("DELETE FROM work_kind_items WHERE kind_id='quiet'")
                db.execute("INSERT INTO work_kind_items(ref,kind_id) VALUES('quote','quote'),('quiet','quiet')")

    def test_a_skill_learned_from_a_private_message_stays_out(self):
        with self.store.connect() as db:
            private, = db.execute("SELECT event_id FROM time_drain_times WHERE ref='quiet'").fetchone()
            db.execute("UPDATE skills SET input_event_ids=? WHERE slug='onboarding-call'", (json.dumps([private]),))
        try:
            found = knowledge.collect(self.reader, knowledge.Options())
            self.assertEqual((found['skills'], found['left_out']['private_skills']), ([], 1))
            self.assertEqual(len(knowledge.collect(self.reader, knowledge.Options(private=True))['skills']), 1)
        finally:
            with self.store.connect() as db:
                db.execute("UPDATE skills SET input_event_ids=NULL WHERE slug='onboarding-call'")

    def test_every_id_field_is_in_the_manifest(self):
        """Apart from the references the code lists: every exported field whose name says it holds an id, or whose value
        is the id of an exported row, is a row's own `id`, a field manifest.json `references` lists, or an outside id
        named here (a provider's, not a row of the export)."""
        bundle = knowledge.collect(self.reader, knowledge.Options(messages=True, private=True))
        files = knowledge.render(bundle)
        manifest = json.loads(files['manifest.json'])
        rows = {key: [json.loads(line) for line in files[f'records/{key}.jsonl'].decode().splitlines()] for key in knowledge.RECORDS}
        ids = {r['id'] for found in rows.values() for r in found if isinstance(r.get('id'), str)}
        named = re.compile(r'(^|_)(id|ids|run|runs|todo|todos|of|source|sources|proof|about|hash|record|other|from|to|replaced|organization)$')
        outside = {'sources.provider_id', 'actions.receipt.provider_id', 'actions.receipt.message_id',  # a provider's ids
                   'actions.to', 'proposals.drafts[].to',  # addresses a draft goes to
                   'rules.applies_to', 'signatures.source', 'prompt_parts.from'}  # named like one, but words: drafts, owner, release

        def walk(value, path):
            if isinstance(value, dict):
                for k, v in value.items():
                    yield from walk(v, f'{path}.{k}' if path else k)
            elif isinstance(value, list):
                for v in value:
                    yield from walk(v, path + '[]')
            else:
                yield path, value

        missing = set()
        for key, found in rows.items():
            listed = set(manifest['references'].get(key, {}))
            for row in found:
                for path, value in walk(row, ''):
                    field = path.removesuffix('[]')
                    if field == 'id' or field in listed or value is None:
                        continue
                    if (isinstance(value, str) and value in ids) or named.search(field.rsplit('.', 1)[-1].replace('[]', '')):
                        missing.add(f'{key}.{field}')
        self.assertEqual(missing - outside, set(), 'an id field manifest.json references does not list')
        self.assertTrue(rows['runs'] and rows['proposals'] and rows['outcomes'])  # the scan saw rows that hold ids

    def test_a_run_gone_leaves_no_id_behind(self):
        """With keep_experience off the nightly pass drops old runs; rows that named one keep no dangling id."""
        from machine.runs import run_record
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store, config, space = build(temp.name)
        run_record.nightly(store.connect, NOW + dt.timedelta(days=400), 30)
        bundle = knowledge.collect(knowledge.StoreReader(store, config, FakeFleet(), space), knowledge.Options(messages=True, private=True))
        self.assertEqual((bundle['runs'], bundle['prompt_parts']), ([], []))
        self.assertEqual([r['id'] for key in ('facts', 'rules', 'fact_history', 'promises', 'proposals', 'changes') for r in bundle[key] if r.get('run')], [])
        fact = next(f for f in bundle['facts'] if f['text'].startswith('Needs the pricing sheet'))
        self.assertEqual((fact['run'], fact['attempt']), (None, None))
        first = bundle['proposals'][0]
        self.assertNotIn('run', first)
        self.assertNotIn('attempt', first)
        self.assertNotIn('run-7', '\n'.join(d.decode() for d in knowledge.render(bundle).values()))

    def test_many_runs_read_in_linear_time(self):
        """Each run's tries and prompt parts are grouped once, not scanned per run (8k runs once took minutes). Counted
        in lines run in machine/knowledge/core.py, not seconds: four times the runs is about four times the lines, where a scan per
        run is sixteen."""
        import sys
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store, config, space = build(temp.name)
        reader = knowledge.StoreReader(store, config, FakeFleet(), space)
        source = knowledge.__file__

        def lines(count):
            names = [f'run-{count}-{i}' for i in range(count)]
            with store.connect() as db:
                db.executemany("INSERT INTO runs(id,kind,code_version,started_at,finished_at,status) VALUES(?,'review','r',?,?,'done')",
                               [(n, self.at(1), self.at(1)) for n in names])
                db.executemany("INSERT INTO run_attempts(run_id,attempt,provider,model,basis,fallback,status,started_at) VALUES(?,?,'azure','m','reported',0,'done',?)",
                               [(n, a, self.at(1)) for n in names for a in (1, 2)])
                db.executemany("INSERT INTO run_inputs(run_id,attempt,kind,ref,version,at) VALUES(?,1,'instructions','review','0123456789abcdef',?)",
                               [(n, self.at(1)) for n in names])
            seen = [0]

            def trace(frame, event, arg):
                if frame.f_code.co_filename != source:
                    return None
                if event == 'line':
                    seen[0] += 1
                return trace

            sys.settrace(trace)
            try:
                runs, texts = reader.runs(set(names))
            finally:
                sys.settrace(None)
            self.assertEqual((len(runs), {len(r['attempts']) for r in runs}, {len(r['prompts']) for r in runs}, set(texts)),
                             (count, {2}, {1}, {'0123456789abcdef'}))
            return seen[0]

        small, large = lines(250), lines(1000)
        self.assertLess(large / small, 8, f'reading runs grows faster than the number of runs: {small} lines, then {large}')

    def deleted_at_source(self, *sources):
        """A Machine of its own where these messages (source ids) were deleted at their source, as the sync leaves them:
        the event marked deleted with its words cleared, and a tombstone."""
        from machine.store import event_versions
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store, config, space = build(temp.name)
        with store.connect() as db:
            event_versions.ensure(db)
            for source in sources:
                e = dict(db.execute('SELECT * FROM events WHERE source_id=?', (source,)).fetchone())
                event_versions.tombstone(db, e['id'], e, self.at(1), 'deleted')
                db.execute("UPDATE events SET deleted=1,title='',body='' WHERE id=?", (e['id'],))  # not a version: the fixture's stand-in for the sync
        return store, config, space

    def test_a_message_deleted_at_its_source_is_a_marker_without_content(self):
        store, config, space = self.deleted_at_source('gm-reply', 'gm-own', 'gm-merger')  # the last on a private thread
        reader = knowledge.StoreReader(store, config, FakeFleet(), space)
        for options in (knowledge.Options(), knowledge.Options(messages=True, private=True)):
            bundle = knowledge.collect(reader, options)
            files = knowledge.render(bundle)
            text = '\n'.join(d.decode() for d in files.values())
            reply, own, merger = (knowledge.source_id('gmail.message', 'sam@owner.example', s) for s in ('gm-reply', 'gm-own', 'gm-merger'))
            self.assertEqual(merger in text, options.private)  # private stays out unless asked, marker and all
            markers = {s['id']: s for s in bundle['sources'] if s.get('deleted_at_source')}
            self.assertEqual(markers, {sid: {'id': sid, 'deleted_at_source': True, 'deleted_at': self.at(1)}
                                       for sid in (reply, own, *([merger] if options.private else []))})
            replied = next(o for o in bundle['outcomes'] if o['kind'] == 'replied')
            self.assertEqual(replied['sources'], [reply])  # the outcome still says what it rested on
            elsewhere = next(e for e in bundle['draft_edits'] if e['how'] == 'written_elsewhere')
            self.assertEqual((elsewhere['sources'], elsewhere.get('after')), ([own], None))
            for words in (REPLY_BODY, ELSEWHERE_BODY, 'Re: reply', 'Re: own', 'gm-reply', 'gm-own'):
                self.assertNotIn(words, text, options)
            self.assertNotIn(reply, files['manifest.json'].decode() + files['records/runs.jsonl'].decode())

    def test_no_marker_for_an_excluded_message_or_a_person_deleted_permanently(self):
        from machine.app import graph_actions
        from machine.store import core
        store, config, space = self.deleted_at_source('gm-reply', 'gm-pricing')
        with store.connect() as db:
            core.exclude_sources(db, 'work', ['gm-reply'], reason='owner_excluded')
        bundle = knowledge.collect(knowledge.StoreReader(store, config, FakeFleet(), space), knowledge.Options(messages=True, private=True))
        text = '\n'.join(d.decode() for d in knowledge.render(bundle).values())
        self.assertNotIn(knowledge.source_id('gmail.message', 'sam@owner.example', 'gm-reply'), text)  # excluded: no marker, no id
        self.assertIn(knowledge.source_id('gmail.message', 'sam@owner.example', 'gm-pricing'), text)
        graph_actions.delete_person_everywhere(store, config, AVERY, workspace=space)  # every fixture message is theirs
        with store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM source_deletions').fetchone()[0], 0)
        bundle = knowledge.collect(knowledge.StoreReader(store, config, FakeFleet(), space), knowledge.Options(messages=True, private=True))
        text = '\n'.join(d.decode() for name, d in knowledge.render(bundle).items() if name != 'README.md')  # README explains the field
        self.assertNotIn('deleted_at_source', text)
        self.assertNotIn(knowledge.source_id('gmail.message', 'sam@owner.example', 'gm-pricing'), text)

    @staticmethod
    def at(days):
        return (NOW - dt.timedelta(days=days)).isoformat(timespec='seconds')

    def test_loop_facts_are_said_by_the_machine(self):
        fact = next(f for f in self.bundle['facts'] if 'pricing questions' in f['text'])
        self.assertEqual(fact['said_by'], 'the-machine')
        reader = self.reader

        class Kept(knowledge.StoreReader):
            def facts(self):
                return [{**f, 'kept_at': 'x'} if 'pricing questions' in f['text'] else f for f in reader.facts()]

        kept = knowledge.collect(Kept(self.store, self.config, FakeFleet(), self.space))['facts']
        self.assertEqual(next(f for f in kept if 'pricing questions' in f['text'])['said_by'], 'owner')  # the owner kept it: theirs

    def own_machine(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        return build(temp.name)

    def test_what_rested_on_an_excluded_private_message_stays_out(self):
        """Excluding a message takes its thread's privacy marks with it; private_gone keeps that it was private, so a fact
        and a to-do from it stay out unless private is on."""
        from machine.store import core
        store, config, space = self.own_machine()
        with store.connect() as db:
            core.exclude_sources(db, 'work', ['gm-merger'], reason='owner_excluded')
        reader = knowledge.StoreReader(store, config, FakeFleet(), space)
        text = '\n'.join(d.decode() for d in knowledge.render(knowledge.collect(reader)).values())
        for words in ('Wants the merger kept quiet', 'Reply about the quiet merger', 'MERGER-PAST-SENTINEL', 'MERGER-PROPOSAL-SENTINEL'):
            self.assertNotIn(words, text)
        self.assertIn('Send Avery the pricing sheet', text)  # what rests on messages still here stays
        everything = knowledge.collect(reader, knowledge.Options(private=True))
        self.assertIn('Reply about the quiet merger', [t['title'] for t in everything['todos']])  # the owner's own to-do, when they ask for all
        with store.connect() as db:
            merger = db.execute("SELECT id FROM events WHERE source_id='gm-merger'").fetchone()
            self.assertIsNone(merger)
            self.assertEqual([r[1] for r in db.execute('PRAGMA table_info(private_gone)')], ['event_id', 'at'])  # an id and when, nothing else
            self.assertEqual(db.execute('SELECT COUNT(*) FROM private_gone').fetchone()[0], 1)

    @staticmethod
    def kept(bundle):
        return ({t['title'] for t in bundle['todos']}, {f['text'] for f in bundle['facts']}, {p['what'] for p in bundle['promises']},
                {p['id'] for p in bundle['proposals']})

    def test_an_excluded_ordinary_message_leaves_what_rested_on_it(self):
        """A message that was not private, excluded: the to-do, facts, promise and versions that rested on it stay (a
        version that rested on it has no words, as in the app); only its reference goes."""
        from machine.store import core
        store, config, space = self.own_machine()
        reader = knowledge.StoreReader(store, config, FakeFleet(), space)
        before = self.kept(knowledge.collect(reader))
        with store.connect() as db:
            core.exclude_sources(db, 'work', ['gm-pricing'], reason='owner_excluded')
            self.assertFalse(knowledge_marks(db))  # not private: no mark
            promises = {r[0] for r in db.execute('SELECT what FROM promises')}  # the app takes a promise with its message
        bundle = knowledge.collect(reader)
        self.assertEqual(self.kept(bundle), (*before[:2], before[2] & promises, before[3]))
        self.assertTrue(before[0] and before[1] and before[3])
        pricing = knowledge.source_id('gmail.message', 'sam@owner.example', 'gm-pricing')
        self.assertNotIn(pricing, '\n'.join(d.decode() for d in knowledge.render(bundle).values()))  # its reference goes

    def test_after_delete_permanently_what_the_app_keeps_stays(self):
        """Delete permanently on a person: the to-dos and facts the app keeps (their name taken out) stay in the export;
        only what rested on a private message of theirs stays out."""
        from machine.app import graph_actions
        store, config, space = self.own_machine()
        graph_actions.delete_person_everywhere(store, config, AVERY, workspace=space)
        with store.connect() as db:
            todos = {r[0] for r in db.execute("SELECT title FROM suggestions WHERE status='pending' AND id!='s-merger'")}
            private = len(knowledge_marks(db))
        facts = {f['text'] for f in store.facts() if f.get('kind') in ('fact', 'draft') and 'merger' not in f['text']}
        bundle = knowledge.collect(knowledge.StoreReader(store, config, FakeFleet(), space))
        self.assertTrue(todos and facts)
        self.assertEqual({t['title'] for t in bundle['todos']}, todos)
        self.assertLessEqual(facts, {f['text'] for f in bundle['facts'] + bundle['rules']})
        self.assertEqual(private, 1)  # the private thread's message
        self.assertNotIn('Reply about the quiet merger', [t['title'] for t in bundle['todos']])

    def test_a_proposal_resting_on_a_message_deleted_at_its_source_has_no_words(self):
        """A version written after its message was deleted at the source (a run that read it just before) loses its
        words in the export, as proposals.events_gone does in the app, whatever the options."""
        store, config, space = self.own_machine()
        store.commit_page('work', {}, [store.tombstone('work', 'gm-pricing')])
        with store.connect() as db:
            pricing = db.execute("SELECT id FROM events WHERE source_id='gm-pricing'").fetchone()[0]
            db.execute('INSERT INTO proposal_revisions(id,suggestion_id,revision,state,made_by,said_by,made_at,logged_at,title,body,next_action) '
                       "VALUES('s-pricing#4','s-pricing',4,'pending','review','machine',?,?,'LATE-TITLE-SENTINEL','LATE-BODY-SENTINEL',?)",
                       (NOW.isoformat(timespec='seconds'), NOW.isoformat(timespec='seconds'), json.dumps({'kind': 'email', 'revision': 'r4', 'subject': 'Pricing', 'body': 'LATE-DRAFT-SENTINEL'})))
            db.execute("INSERT INTO proposal_evidence(proposal_id,suggestion_id,revision,event_id,event_version) VALUES('s-pricing#4','s-pricing',4,?,1)", (pricing,))
        reader = knowledge.StoreReader(store, config, FakeFleet(), space)
        for options in (knowledge.Options(), knowledge.Options(messages=True, private=True)):
            bundle = knowledge.collect(reader, options)
            text = '\n'.join(d.decode() for d in knowledge.render(bundle).values())
            self.assertNotIn('LATE-', text, options)
            late = [p for p in bundle['proposals'] if p['id'].endswith('#4')]
            self.assertEqual([(p.get('gap'), p.get('title'), p.get('evidence')) for p in late], [('redacted', None, None)])  # its place and time stay

    def test_message_text_in_the_experience_only_when_asked(self):
        for left in (ELSEWHERE_BODY, 'mail.example.com/sent-1', REPLY_BODY):
            self.assertNotIn(left, self.text)
        elsewhere = next(e for e in self.bundle['draft_edits'] if e['how'] == 'written_elsewhere')
        self.assertEqual((elsewhere['said_by'], elsewhere.get('after')), ('owner', None))
        self.assertIn(AFTER, self.text)  # draft words are not a message: they go in
        texts = knowledge.collect(self.reader, knowledge.Options(messages=True))
        self.assertEqual(next(e for e in texts['draft_edits'] if e['how'] == 'written_elsewhere')['after'], {'text': ELSEWHERE_BODY})
        self.assertEqual((texts['actions'][0]['text'], texts['actions'][0]['receipt']['url']), (AFTER, 'https://mail.example.com/sent-1'))

    @staticmethod
    def day(days):
        return (NOW - dt.timedelta(days=days)).date().isoformat()

    def test_sources_are_stable_ids_with_dates(self):
        again = knowledge.collect(self.reader, now=dt.datetime(2030, 1, 1, tzinfo=dt.timezone.utc))
        self.assertEqual([s['id'] for s in again['sources']], [s['id'] for s in self.bundle['sources']])
        for s in self.bundle['sources']:
            self.assertRegex(s['id'], r'^m-[0-9a-f]{16}$')
            self.assertTrue(s['at'] and s['kind'] and s['provider_id'])
            self.assertNotIn('text', s)
        fact = next(f for f in self.bundle['facts'] if 'pricing sheet' in f['text'])
        self.assertEqual(fact['sources'], [knowledge.source_id('gmail.message', 'sam@owner.example', 'gm-pricing')])
        ai = next(f for f in self.bundle['facts'] if f['text'] == 'Likes short agendas.')
        self.assertEqual(ai['said_by'], 'ai:Claude')
        self.assertIn('Likes short agendas. (said by Claude)', self.files['people/bo-tern.md'].decode())

    def test_fact_history_with_status_dates_source_and_replacement(self):
        past = {f['text']: f for f in self.bundle['fact_history']}
        current = {f['text']: f['id'] for f in self.bundle['facts']}
        self.assertEqual({t: (f['status'], f['replaced_by']) for t, f in past.items()}, {
            'Was based in the old office.': ('ended', None), 'Had a trial until last spring.': ('ended', None),
            'Liked long reports.': ('ended', None), 'Open drafts with the weather.': ('ended', None),
            'Prefers calls.': ('merged', current['Prefers a call over email.']),
            'Books the onboarding call within a week.': ('moved', 'skill-onboarding-call'),
            'Signs emails with Cheers.': ('moved', 'style-email'), "Cy's number is +32 470 00 00 00.": ('moved', CY)})
        self.assertNotIn('FORGOTTEN-', self.text)  # forgotten by the owner, or condensed into one they forgot: never exported
        self.assertEqual(past['Open drafts with the weather.']['id'][:5], 'rule-')
        self.assertEqual((past['Open drafts with the weather.']['kind'], past['Liked long reports.']['kind']), ('rule', 'fact'))
        ended = past['Was based in the old office.']
        self.assertEqual((ended['about'], ended['sort'], ended['valid_until'], ended['ended_at'][:10]), ([AVERY], 'fact', '2026-01-31', self.day(30)))
        self.assertEqual(past['Had a trial until last spring.']['ended_at'], '2025-05-01')  # past its end day, not retired yet
        self.assertEqual(past['Liked long reports.']['ended_at'][:10], self.day(20))
        self.assertNotIn('set_aside_at', past['Liked long reports.'])
        self.assertEqual(past['Prefers calls.']['merged_at'][:10], self.day(10))
        self.assertEqual(past['Prefers calls.']['learned_at'][:10], self.day(40))  # saved
        self.assertEqual(past['Prefers calls.']['sources'], [knowledge.source_id('gmail.message', 'sam@owner.example', 'gm-pricing')])
        self.assertEqual({f['said_by'] for f in past.values()}, {'owner'})
        styles = [json.loads(line) for line in self.files['records/writing_style.jsonl'].decode().splitlines()]
        self.assertIn('style-email', [s['id'] for s in styles])
        manifest = json.loads(self.files['manifest.json'])
        self.assertEqual(manifest['counts']['fact_history'], len(past))
        self.assertIn('records/fact_history.jsonl', manifest['files'])
        self.assertIn('fact_history.jsonl', self.files['README.md'].decode())
        everything = knowledge.collect(self.reader, knowledge.Options(private=True))
        self.assertIn('MERGER-PAST-SENTINEL was in talks', [f['text'] for f in everything['fact_history']])

    def test_fact_history_names_who_saved_it(self):
        reader = self.reader

        class Past(knowledge.StoreReader):
            def fact_history(self):
                rows = reader.fact_history()
                return [{**rows[0], 'source': 'ai:Claude', 'side': 'work'}, {**rows[1], 'condensed': True}, {**rows[2], 'condensed': True, 'kept_at': 'x'}]

        got = knowledge.collect(Past(self.store, self.config, FakeFleet(), self.space))['fact_history']
        self.assertEqual([f['said_by'] for f in got], ['ai:Claude', 'the-machine', 'owner'])

    # -- privacy -------------------------------------------------------------------------------------------------------

    def test_never_a_credential(self):
        self.assertNotIn(TOKEN, self.text)
        self.assertNotIn('xoxb-', self.text)
        self.assertIn(knowledge.REMOVED, self.files['notes/memory/2026-11-01.md'].decode())
        everything = knowledge.write(knowledge.collect(self.reader, knowledge.Options(messages=True, private=True)), Path(self.temp.name) / 'all')
        self.assertNotIn(TOKEN, '\n'.join(d.decode() for d in everything.values()))
        for line in ('password: hunter2hunter2hunter2', 'Authorization: Bearer abcdefghijklmnopqrstuvwxyz123456', 'sk-abcdefghijklmnopqrstuvwx'):
            self.assertNotIn(line.split()[-1], knowledge.scrub('note ' + line))

    def test_message_text_only_when_asked(self):
        self.assertNotIn('BODY-SENTINEL', self.text)
        self.assertNotIn('Re: pricing', self.text)
        with_text = knowledge.render(knowledge.collect(self.reader, knowledge.Options(messages=True)))
        sources = [json.loads(line) for line in with_text['records/sources.jsonl'].decode().splitlines()]
        self.assertIn(SECRET_BODY, [s.get('text') for s in sources])
        self.assertIn('The message text is included.', with_text['README.md'].decode())

    def test_private_and_careful_content_only_when_asked(self):
        experience = ('MERGER-PROPOSAL-SENTINEL', 'TEAMMATE-SENTINEL', 'DECISION-MERGER-SENTINEL', 'QUIET-CHANGE-SENTINEL', 'MERGER-CHANGE-SENTINEL')
        for left in ('Quiet Merger', 'Wants the merger kept quiet.', 'Reply about the quiet merger', 'Share the merger terms', 'Asked about the quiet merger',
                     'CAREFUL-SENTINEL', PRIVATE_BODY, *experience):
            self.assertNotIn(left, self.text)
        self.assertEqual(self.bundle['left_out'], {'private_projects': 1, 'private_facts': 1, 'private_fact_history': 1, 'private_summary_lines': 1,
                                                   'private_promises': 1, 'private_todos': 1, 'private_findings': 1, 'private_work_kinds': 1,
                                                   'careful_team_briefs': 1, 'private_proposals': 1,
                                                   'careful_decision_words': 1, 'private_outcomes': 1, 'private_changes': 1, 'changes_elsewhere': 1})
        self.assertNotIn('todo-s-merger', self.text)  # a private to-do keeps its experience out
        self.assertIn('Private threads, Only-you projects and Careful team content are left out', self.files['README.md'].decode())
        everything = '\n'.join(d.decode() for d in knowledge.render(knowledge.collect(self.reader, knowledge.Options(messages=True, private=True))).values())
        for found in ('Quiet Merger', 'Wants the merger kept quiet.', 'Reply about the quiet merger', 'Share the merger terms', 'CAREFUL-SENTINEL', PRIVATE_BODY,
                      *experience):
            self.assertIn(found, everything)

    # -- files and the dashboard ---------------------------------------------------------------------------------------

    def test_zip_and_encrypted_zip(self):
        data = knowledge.zipped(self.bundle)
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            self.assertIn(f'{knowledge.FOLDER}/README.md', archive.namelist())
            self.assertTrue(all(n.startswith(knowledge.FOLDER + '/') for n in archive.namelist()))
        self.assertEqual(knowledge.zipped(self.bundle), data)  # the same export, the same bytes
        with self.assertRaisesRegex(ValueError, 'at least'):
            knowledge.encrypt(data, 'short')
        sealed = knowledge.encrypt(data, 'a long passphrase')
        self.assertNotIn(b'README', sealed)
        opened = subprocess.run(['openssl', 'enc', '-d', '-aes-256-cbc', '-pbkdf2', '-iter', '600000', '-md', 'sha256', '-pass', 'env:P'],
                                input=sealed, capture_output=True, env={**os.environ, 'P': 'a long passphrase'})
        self.assertEqual(opened.stdout, data)

    def test_dashboard_action_packs_once_for_the_owner(self):
        app = object.__new__(machine_main.App)
        app.store, app.config, app.fleet = self.store, self.config, FakeFleet()
        self.assertIn('knowledge_export', machine_actions.OWNER_ACTIONS)
        self.assertIn('knowledge_export', machine_actions.DASHBOARD_ACTIONS)
        with self.assertRaisesRegex(ValueError, 'dashboard'):
            app.knowledge_export_action('knowledge_export', {}, False)
        with self.assertRaisesRegex(ValueError, 'at least'):
            app.knowledge_export_action('knowledge_export', {'passphrase': 'short'}, True)
        made = app.knowledge_export_action('knowledge_export', {'messages': True}, True)
        self.assertRegex(made['name'], r'^the-machine-knowledge-\d{4}-\d{2}-\d{2}\.zip$')
        self.assertIsNone(app.knowledge_take('wrong'))
        name, data = app.knowledge_take(made['token'])
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            self.assertIn(f'{knowledge.FOLDER}/README.md', archive.namelist())
        made = app.knowledge_export_action('knowledge_export', {'passphrase': 'a long passphrase'}, True)
        name, data = app.knowledge_take(made['token'])
        self.assertTrue(name.endswith('.zip.enc'))
        self.assertEqual(len(data), made['bytes'])
        self.assertIsNone(app.knowledge_take(made['token']))  # once


if __name__ == '__main__':
    unittest.main()
