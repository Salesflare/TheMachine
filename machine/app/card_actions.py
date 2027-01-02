"""A to-do's own actions on the dashboard (App.action): preparing it, deciding on it, revising its draft, confirming an
approval, refreshing its card, files in its chat, and importing a task link, with the helpers only they use. Moved
out of assistant.App's action as is. A mixin of assistant.App (APP_MIXINS)."""
import datetime as dt
import json
import re
import sqlite3
import uuid

from machine.people import bounces
from machine import chat_files
from machine import reply_target
from machine.search import new_account
from machine.store import todo_context
from machine.sources import chat_groups, other_calendars
from machine.people import crm_fixes
from machine.people import crm_import
from machine.sending import calendar_guests
from machine.sending import doc_writes
from machine.sending import drive_writes
from machine.sending import linear_writes
from machine.fleet import core as fleet
from machine.people import follow_ups
from machine.graph import core as graph
import i18n
from machine.people import lookalike
from machine import mail_senders
from machine.browser import FINAL_STEPS
from machine.cards import asked_snooze_time, owner_snooze_until, said_day, snooze_time, undated_card
from machine.chat import CHAT_FILES_ONLY, unseen_draft
from machine.config import LOG, WORKSPACE
from machine.delivery.deliver import refuse_unseen
from machine import todo_states
from machine.delivery.push import (NOTICE_DECISION, notice_decision_refused, nudge_wait, reminder_channels,
                                   reminder_line, report_done)
from machine.sources.calendar import calendar_write_events, calendar_write_ids
from machine.sources.connectors import CONNECTOR_HELPERS, doc_comments, doc_write_files, load_connector
from machine.sources.signal_chats import owner_signal_chats
from machine.runs import preparation_state
from machine.app import handled_check, main_chat_voice, plan_todos, shop_todos
from machine.app.model_pacing import hold
from machine.sources.telegram import owner_telegram_chats
from machine.sources.whatsapp import owner_whatsapp_chats, reply_spots
from machine.briefings import prep as meeting_prep
from machine import action_basis, hand_back, new_post, todo_kinds
from models import model_ready
import next_actions
from machine.store import after_doc, calendar_steps, decision_rows, done_checks, message_view, outcomes, send_later
from machine.store.action_effects import ready_steps
from machine.store.core import checkpoint as core_checkpoint
from machine.store.facts import suggestion_scope
from machine import own_addresses
from machine.engine import sessions as own_sessions
from machine.todos import recurring
from machine.runs import result_files
from machine.routines import changes as routine_changes
from machine.skills import core as skills
from machine.fleet import task_invites
from machine import journal_scrub, talk_live
from machine.runs import run_record
from timeutil import local_tz, now
from machine.owner_error import OwnerError
from machine.kinds import SEND_NOW


# A final step that goes to someone (a message, an invite, sharing) is a send: the owner sees and approves it on the
# card. Every other step of these kinds can run on the owner's own word (do_now).
SENDING_FINISH = ('Send', 'Reply', 'Post', 'Invite', 'Share')


def group_sizes(config, db, targets):
    """The chats a draft may go to, a group marked as one ('group': True, and 'group_size' with the owner when its
    members are kept, chat_groups.members), so its Send sheet tells a group from a person of the same name."""
    owner = None
    for chats in targets:
        for chat_id, chat in chats.items():
            if not chat.pop('group', False) and not str(chat_id).endswith('@g.us'):
                continue
            owner = owner or chat_groups.owner_check(config, db)
            listed = chat_groups.members(db, chat['account_id'], str(chat_id), owner=owner)
            chat.update(group=True, **({'group_size': len(listed) + 1} if listed else {}))


NEEDS_MAX = 200  # needs is the to-do's status line, not its list
# Says what is wrong with needs, never "say whether the job is finished": a run told that had already said so, and sent
# the same text again until it gave up with nothing saved.
NEEDS_TOO_LONG = ("Not saved: outcome:'{}' is fine, but needs is {} characters and the limit is " + str(NEEDS_MAX) + '. Say it shorter (several missing '
                  'things named together, the list in the body) and save again with the rest unchanged')


def signin_still(kind, site):
    """What Continue says when the Machine's browser still shows a task's sign-in in every tab (fresh_signin)."""
    if kind == 'code':
        return i18n.t('{} still asks for a sign-in code in your Machine’s browser. Enter it there and I’ll carry on by myself.', site)
    if kind == 'passkey':
        return i18n.t('{} still asks for a passkey in your Machine’s browser. Use it there and I’ll carry on by myself.', site)
    return i18n.t('{} still shows its sign-in in your Machine’s browser. Finish it there and I’ll carry on by myself.', site)


NOT_A_PERSON = re.compile(r'(?i)^(?:no-?reply|do-?not-?reply|mailer-daemon|postmaster|notifications?|bounces?)[@+.-]')


def doable_now(action):
    """Whether a next action can run on the owner's own word in the chat (do_now), without a Confirm: an edit to an
    existing doc, or a final step that reaches nobody (no message, no files, not a send, an invite or sharing)."""
    if action.get('part'):
        return False  # a line of a matter: they read it there first (matters.refuse)
    if action.get('kind') == doc_writes.KIND:
        return action.get('op') == 'edit'
    return (action.get('kind') == 'finish' and not any(action.get(k) for k in ('message', 'to_name', 'attachments'))
            and (str(action.get('label') or '').split() or [''])[0] not in SENDING_FINISH)


def owner_turn(db, suggestion_id, job_id):
    """The owner's own message (card chat or Change note) that started this preparation: its decision row
    (feedback, created_at), or None for a run nobody asked for in words (prepared ahead, a bare Do it, a review)."""
    job = db.execute('SELECT decision_id FROM preparations WHERE suggestion_id=? AND job_id=?', (suggestion_id, job_id)).fetchone() if job_id else None
    turn = db.execute("SELECT id,feedback,created_at FROM decisions WHERE id=? AND suggestion_id=? AND source IN ('dashboard','telegram') AND choice='other'",
                      (job['decision_id'], suggestion_id)).fetchone() if job else None
    return turn if turn and str(turn['feedback'] or '').strip() else None


def asked_by_voice(db, turn, job_id):
    """Whether what this run works on was said in Talk: the message that began it, or one that came in while it worked."""
    return any(str(x).startswith(talk_live.BY_TALK) for x in (turn['id'], *run_record.asked(db, job_id)))


def draft_again(ready, args, outcome):
    """The next actions of a save without any, by a run nobody asked for in words (prepared again because a message came in), on a to-do whose
    draft still waits for the owner. The save takes the place of all that was there, so the run says first whether that draft still holds: "check
    the draft" once stood on a to-do that had lost it."""
    if not ready or (outcome or {}).get('state') in ('done', 'already_done') or args.get('drop_draft') is True:
        return None
    if args.get('drop_draft') is not False:
        raise ValueError(f"This to-do still has: {'; '.join(map(reply_target.named, ready))}. This save leaves that out, and the owner would lose it. Save again with drop_draft:false when it "
                         'still holds, with it in next_actions as it should be now when it has to change, or with drop_draft:true when it is no longer needed. body and needs say what is true after that.')
    return {'kind': 'menu', 'actions': ready} if len(ready) > 1 else ready[0]


def draft_stays(ready, args, outcome, action):
    """The next actions of a chat turn's save on a to-do with steps that wait for the owner (ready_steps): those it leaves out
    stay, so an answer, a snooze or a routine never loses one. Gone when the to-do is finished or the run says they no longer
    want it (drop_draft). Where leaving one out can mean either ("skip the doc, just the email", or one forgotten beside a
    rewritten one), the run is asked: neither their "skip it" nor a draft is lost without a word."""
    state = (outcome or {}).get('state')
    given = [a for a in next_actions.actions(action) if a['kind'] in next_actions.WAITING_KINDS]
    ready = reply_target.left_out(ready, given)
    if not ready or state in ('done', 'already_done'):
        return action
    drop, names = args.get('drop_draft'), '; '.join(map(reply_target.named, ready))
    if drop is None and (given or state == 'waiting' or state not in ('answered', 'snoozed') and 'next_actions' in args):
        raise ValueError(f"This to-do still has: {names}. This save leaves that out. Save again with drop_draft:false to keep it, right when their message isn't about it, or "
                         'with drop_draft:true when they said to skip it or did it themselves. reply and body say what is true after that.')
    if drop is True and len(ready) > 1:
        raise ValueError(f'This to-do has: {names}. Save again with drop_draft:[...], the names of those they no longer want, copied from here. The others stay as they are.')
    dropped = ready if drop is True else reply_target.by_name(ready, drop) if drop else []
    return action if len(dropped) == len(ready) else {'kind': 'menu', 'actions': next_actions.actions(action) + [a for a in ready if a not in dropped]}


def confirmed_step(db, suggestion_id, job_id):
    """Whether this run carries out a final step the owner confirmed."""
    return db.execute("SELECT 1 FROM preparations p JOIN action_jobs a ON a.id=p.action_id WHERE p.suggestion_id=? AND p.job_id=? "
                      "AND a.status='local_preparation' AND json_extract(a.payload,'$.kind')='finish'", (suggestion_id, job_id)).fetchone() is not None


def was_asked(args):
    """What the messages of a to-do asked, as the run that did its confirmed step read them (preparation.FINISH_LEFT)."""
    return [{'what': ' '.join(str(a['what']).split())[:200], 'open': a.get('open') is True}
            for a in (args.get('asked') if isinstance(args.get('asked'), list) else ()) if isinstance(a, dict) and a.get('what')][:12]


def wait_fields(args, outcome, turn):
    """A promise to return must agree with the save's structured outcome."""
    state = (outcome or {}).get('state')
    for field, expected in (('recheck', 'snoozed'), ('no_reminder', 'waiting')):
        if field in args and not isinstance(args[field], bool):
            raise ValueError(f'{field} is true or false')
        if args.get(field) and state != expected:
            raise ValueError(f"{field}:true requires outcome:'{expected}'")
    if args.get('wait_until') is not None:
        if state != 'waiting' or args.get('snooze_until') or args.get('no_reminder'):
            raise ValueError("wait_until needs outcome:'waiting', without snooze_until or no_reminder")
        outcome['until'] = asked_snooze_time(args['wait_until'], 'wait_until')
    if state == 'waiting' and args.get('snooze_until'):
        raise ValueError("Use wait_until when waiting on someone; use outcome:'snoozed' to wait for a date")
    if args.get('no_reminder'):
        if not turn:
            raise ValueError('no_reminder needs the owner’s own message asking to wait without a reminder')
        outcome['no_reminder'] = True
    if args.get('recheck'):
        if not args.get('job_id') or args.get('send_now') or args.get('do_now'):
            raise ValueError('recheck schedules this run to check later; leave out send_now and do_now')
        outcome['recheck'] = True


# Keys a run may pass to prepare that it never reads (the tool takes any key): the reply said the due date moved.
NOT_SAVED = {'due': 'the due date', 'due_date': 'the due date', 'due_at': 'the due date', 'deadline': 'the due date',
             'remind_at': 'a reminder', 'reminder': 'a reminder', 'snoozed_until': 'the snooze'}


def what_applied(saved, args):
    """What a saved result changed, in plain words, so the chat's reply says only that (as title_note for a rename):
    applied, what took effect; not_applied, what the run asked for that didn't."""
    applied, missed = [], []
    status, send, ran, doc = saved.get('status'), saved.get('send'), saved.get('done_now'), saved.get('doc_created')
    if status == 'snoozed' and saved.get('snoozed_until'):
        until = dt.datetime.fromisoformat(saved['snoozed_until']).astimezone(local_tz())
        applied.append('snoozed until ' + until.strftime('%a %Y-%m-%d %H:%M') + ' (their time)')
        if args.get('recheck'):
            applied.append('the check runs at that time and the to-do comes back with the result')
    elif saved.get('returns_at'):
        until = dt.datetime.fromisoformat(saved['returns_at']).astimezone(local_tz())
        applied.append('waiting on someone; comes back on a reply or ' + until.strftime('%a %Y-%m-%d %H:%M') + ' (their time)')
    elif args.get('no_reminder') and 'returns_at' in saved:
        applied.append('waiting for their reply without a reminder')
    elif status == 'completed':
        applied.append('the to-do is done and left their list')
    else:
        applied.append('result saved; the to-do stays open')
    if args.get('snooze_until') and status != 'snoozed':
        missed.append("not snoozed: snooze_until counts only with outcome:'snoozed'")
    if isinstance(send, dict):
        (applied if send.get('status') == 'queued' else missed).append('the draft is queued to send' if send.get('status') == 'queued' else 'the draft was not sent')
    if isinstance(ran, dict):
        (applied if ran.get('status') == 'queued' else missed).append('the step runs now' if ran.get('status') == 'queued' else 'the step did not run')
    if doc:
        (missed if doc.startswith('waits') else applied).append('the new doc ' + doc)
    if args.get('finish_state') and args['finish_state'] != 'completed' and status != 'completed':
        missed.append('the final step is not done (' + str(args['finish_state']).replace('_', ' ') + ')')
    for key, what in NOT_SAVED.items():
        if args.get(key) not in (None, '') and what + ' did not change' not in missed:
            missed.append(what + ' did not change')
    return {'applied': applied, **({'not_applied': missed} if missed else {})}


def ask_do_now(turn, steps):
    """The question a chat turn answers before its step waits for a Confirm: the owner's message and the step side by
    side. Whether the message asked for exactly this step is the model's judgment, never a word list."""
    said = ' '.join(str(turn['feedback']).split())[:600]
    listed = '; '.join(next_actions.label(a) + ': ' + ' '.join(next_actions.preview(a).split())[:400] for a in steps)
    return ('Decide first: does the owner’s message ask for exactly this step? Their message: <<<' + said + '>>>. The step you saved '
            'for their Confirm: ' + listed + '. If their message asks for it (a fix, change or cleanup they asked for, even in passing '
            'or as a complaint that it is not done yet), their message is the OK: save again with do_now:true beside next_actions and it runs now, without '
            'a Confirm; the body says it is being done. If the step goes further than they asked (more changes, other people, sharing '
            'or permissions, publishing) or they only asked a question, save again with do_now:false and it waits for their Confirm.')


def reply_to_newest(rows, value):
    """A reply drafted to an older email of the thread answers its newest one (what Reply does in a mail app), so
    the draft and the to-do's source are the message it really answers. rows: the to-do's emails, newest first."""
    known = []
    for row in rows:
        try:
            m = json.loads(row['metadata']) if isinstance(row['metadata'], str) else row['metadata']
        except ValueError:
            continue
        if m.get('message-id') and m.get('thread_id'):
            known.append((m['thread_id'], str(m['message-id']).strip()))
    def fix(item):
        if not isinstance(item, dict) or item.get('kind') != 'email' or not isinstance(item.get('in_reply_to'), str):
            return item
        thread = next((t for t, mid in known if mid == item['in_reply_to'].strip()), None)
        newest = next((mid for t, mid in known if t == thread), None) if thread and item.get('thread_id', thread) == thread else None
        if not newest or newest == item['in_reply_to'].strip():
            return item
        refs = str(item.get('references') or item['in_reply_to']).split()
        return {**item, 'in_reply_to': newest, 'references': ' '.join(refs + ([newest] if newest not in refs else []))}
    if isinstance(value, list):
        return [fix(x) for x in value]
    if isinstance(value, dict) and isinstance(value.get('actions'), list):
        return {**value, 'actions': [fix(x) for x in value['actions']]}
    return fix(value)


def replied_to(rows):
    """{Message-ID: {'to', 'from', 'sent', ...}} for the task's emails, newest first: who each was addressed to (To, then
    Cc) and sent from, and whether the owner sent it. A reply's default From comes from the one it answers
    (next_actions.pick_sender). With the rows' account_id, source_id and title also the mailbox it is in, its message
    and thread there, its subject and In-Reply-To: what threads a reply to it (next_actions.fill_reply, reply_origin)."""
    out = {}
    for row in rows:
        has = row.keys() if hasattr(row, 'keys') else ()
        try:
            m = json.loads(row['metadata']) if isinstance(row['metadata'], str) else row['metadata']
        except ValueError:
            continue
        if not isinstance(m, dict) or not m.get('message-id'):
            continue
        get = lambda field: [a for _, a in mail_senders.addresses(m.get(field))]
        home = {'account_id': row['account_id'] if 'account_id' in has else None, 'id': row['source_id'] if 'source_id' in has else None,
                'thread_id': m.get('thread_id')}
        found = out.setdefault(str(m['message-id']).strip(), {'to': get('to') + get('cc'), 'from': (get('from') or [''])[0],
                                                              'sent': 'SENT' in (m.get('labels') or ()), **home, 'homes': {},
                                                              'subject': row['title'] if 'title' in has else None,
                                                              'in_reply_to': m.get('in-reply-to')})
        if home['account_id']:  # the same email in two of the owner's mailboxes (both addressed): each its own thread
            found['homes'].setdefault(home['account_id'], home)
    return out


def thread_recipients(rows, own):
    """Addresses a reply could go to, from the task's own emails: Reply-To, From, To, Cc (newest first).

    A From that a Reply-To rewrites (Google Groups "via") is skipped. The owner's own and robot addresses
    are left out. These are the only addresses offered when a draft has no verified recipient."""
    own = {a.lower() for a in own}
    seen = []
    for row in rows:
        try:
            metadata = json.loads(row['metadata']) if isinstance(row['metadata'], str) else row['metadata']
        except ValueError:
            continue
        fields = ['reply-to', 'to', 'cc'] if metadata.get('reply-to') else ['from', 'to', 'cc']
        for field in fields:
            for _, address in mail_senders.addresses(metadata.get(field)):
                if (re.fullmatch(r'[^\s<>@,;]+@[^\s<>@,;]+\.[^\s<>@,;]+', address) and len(address) <= 254
                        and address not in own and address not in seen and not NOT_A_PERSON.match(address)):
                    seen.append(address)
    return seen[:6]


class CardActionsApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'task_import': 'task_import_action', 'prepare': 'prepare_action', 'revise_draft': 'revise_draft_action',
               'confirm_action': 'confirm_action_action', 'refresh_card': 'refresh_card_action',
               'chat_upload': 'chat_upload_action', 'chat_file_remove': 'chat_upload_action', 'decide': 'decide_action',
               # CARD_ACTIONS less the repeat ones (RecurringApp)
               **dict.fromkeys(('card_new', 'card_project', 'card_rename', 'card_move', 'card_report_seen', 'card_use_sources',
                                'card_merge'), 'card_owner_action')}

    def task_import_action(self, name, args, owner_dashboard=False):
        # a task link someone sent this owner by email (machine/fleet/task_invites.py)
        if not owner_dashboard:
            raise OwnerError('Add a task link from the dashboard')
        return self.task_import(str(args.get('link') or ''))

    def prepare_action(self, name, args, owner_dashboard=False, *, held=False):
        # The steps of a save that didn't go through are kept until one does, and given back once (hand_back.py).
        # held: the Machine releasing a save it held for Slack's reads (handled_check.Release), never an argument
        unsaved=self.__dict__.setdefault('_unsaved_steps',{})
        if args.get('job_id') and not held:
            with self.store.connect() as db:args={**args,'job_id':preparation_state.saving_run(db,args.get('suggestion_id'),args['job_id'])}
        try:saved=self.save_prepared(name,args,unsaved,held)
        except next_actions.NotHere:
            unsaved.pop(args.get('job_id'),None)  # never asked back (hand_back.lost)
            raise
        except ValueError:
            hand_back.keep(unsaved,args.get('job_id'),args,next_actions.WAITING_KINDS)
            raise
        unsaved.pop(args.get('job_id'),None)
        # the files this result links, as records that outlive the workspace (machine/runs/result_files.py); a held save's once it lands
        if saved.get('status')!='held':self.store.keep_result_files(args.get('suggestion_id'),args.get('job_id'),'saved',self.config,(args.get('body'),args.get('reply')))
        return saved

    def save_prepared(self, name, args, unsaved, held=False):
        with self.store.connect() as db:
            row=db.execute('SELECT account_ids,event_ids,body,done_when FROM suggestions WHERE id=?',(args['suggestion_id'],)).fetchone()
        if not row:raise ValueError('Unknown suggestion')
        self.takeover_saves(args)  # a run that began on Work only, on a to-do that isn't any more
        shop_action = None
        # A run that searched Shop saves only what its search picked (shop_todos.shortlist): never a finish, a
        # purchase or another step of the agent's own, with or without shop_picks
        with self.store.connect() as db:
            if shop_todos.buying_run(db, args.get('job_id')):
                args, shop_action = shop_todos.shortlist(db, args)
                unsaved.pop(args.get('job_id'), None)  # a step it refused here is never asked back (hand_back.lost)
        # reply: the chat's answer to the owner's message; body: the card's status. A chat turn that only answered
        # leaves the status as it was, so the card never shows a chat reply as its body.
        if args.get('reply') is not None and (not isinstance(args['reply'],str) or len(args['reply'])>1000):
            raise ValueError('reply is your short answer to their message, at most 1000 characters')
        if not str(args.get('body') or '').strip():
            if not str(args.get('reply') or '').strip():raise OwnerError('A concrete local preparation is required')
            args={**args,'body':row['body'] or args['reply']}
        # The card's status and title stay true on later days: "tomorrow" is saved as that day (undated_card)
        (body,title),_=undated_card(str(args['body']),args['title'] if isinstance(args.get('title'),str) else None)
        args={**args,'body':body,**({'title':title} if title is not None else {})}
        if args.get('next_action') and args.get('next_actions'):raise ValueError('Use next_action or next_actions, not both')
        if not args.get('finish_state'):  # a payment to another bank account than its sender gave before says so, on the to-do and its step
            try:
                with self.store.connect() as db:said=new_account.line(db,args['suggestion_id'],self.store.own_addresses())
            except (sqlite3.Error,ValueError) as error:  # never a reason to fail the save
                said='';LOG.warning('new bank account line error=%s',type(error).__name__)
            if said:args={**args,'body':new_account.on_top(args['body'],said,5000),**{k:new_account.on_steps(args[k],said) for k in ('next_action','next_actions') if args.get(k)}}
        done_when=outcomes.clean(args['done_when']) if args.get('done_when') is not None else None  # checked before anything is saved
        if args.get(outcomes.MET) not in (None,True,False):raise ValueError(outcomes.MET+' is true or false')
        for key in ('next_action','next_actions'):  # a change that is itself the result this to-do is for (outcomes.result_reached)
            if args.get(key):args={**args,key:outcomes.reaches(args[key],row['done_when'] if done_when is None else done_when)}
        args,action,spots=self.draft_checked(row,args)
        action = shop_action or action
        for item in next_actions.actions(action):
            if item['kind']=='handoff' and not (getattr(self,'fleet',None) and self.fleet.teammate(item)):
                raise OwnerError('Hand off through The Machine only to a teammate in a Work Fleet (their email as listed); use a Slack message or email for anyone else')
        if any(item['kind']=='email_demo' for item in next_actions.actions(action)):
            with self.store.connect() as db:
                evidence=db.execute('SELECT e.kind,e.metadata FROM events e JOIN suggestions s ON s.id=? JOIN json_each(s.event_ids) ids ON ids.value=e.id',(args['suggestion_id'],)).fetchall()
            if not evidence or any(e['kind']!='assistant.test' or json.loads(e['metadata']).get('test') is not True for e in evidence):
                raise OwnerError('Demo previews are only available on explicitly labeled assistant test tasks')
        problems=next_actions.check(action,args['body'],[a.get('email','') for a in self.config['accounts']])
        with self.store.connect() as db:  # a recipient at a lookalike domain (machine/people/lookalike.py): the address on record instead
            problems+=lookalike.problems(next_actions.actions(action),lookalike.for_addresses(db,lookalike.recipients(next_actions.actions(action))))
        problems+=next_actions.reply_context(next_actions.actions(action),spots)
        with self.store.connect() as db:  # a routine's draft, saved ready with nothing that posts or sends it
            draft=db.execute("SELECT e.metadata FROM suggestions s JOIN json_each(s.event_ids) ids JOIN events e ON e.id=ids.value "
                             "WHERE s.id=? AND e.kind='routine.draft'",(args['suggestion_id'],)).fetchone()
        if draft and not args.get('finish_state'):
            problems+=new_post.undelivered([a['kind'] for a in next_actions.actions(action)],args.get('outcome'),args.get('needs'),
                                           json.loads(draft[0] or '{}').get('act'),next_actions.WAITING_KINDS)
        # The to-do names the place the doc goes, never the other one (Google Docs vs Word)
        problems+=doc_writes.wording(next_actions.actions(action),[args.get('body'),args.get('needs'),args.get('title')])
        with self.store.connect() as db:  # a file it says it made, and didn't
            problems+=result_files.unwritten(db,WORKSPACE,args['suggestion_id'],(args.get('body'),args.get('reply')))
            problems+=own_sessions.nothing_done(db,args.get('job_id'))
        if problems and args.get('checked') is not True:
            # The run fixes these itself; checked:true saves anyway when one is deliberate.
            raise OwnerError('Check before saving: '+'; '.join(problems)+'. Fix and save again, or add checked:true if this is intended.')
        outcome=None
        if args.get('outcome') is not None or args.get('job_id'):
            # Every result says plainly whether the job is finished.
            needs=' '.join(str(args.get('needs') or '').split())
            if args.get('outcome')=='done':outcome={'state':'done'}
            elif args.get('outcome')=='needs_you' and len(needs)>=3:
                if len(needs)>NEEDS_MAX:raise ValueError(NEEDS_TOO_LONG.format('needs_you',len(needs)))
                outcome={'state':'needs_you','needs':needs,**({'owner_step':True} if args.get('owner_step') is True else {})}
                # Whether what it made can be used before they answer (machine/cards.py needs_first)
                if isinstance(args.get('needs_first'),bool) and not outcome.get('owner_step'):outcome['needs_first']=args['needs_first']
            elif args.get('outcome')=='already_done' and args.get('follow_up')=='stop':
                # The Machine never ends follow-ups on its own judgment: the draft comes with its advice, the owner decides
                raise ValueError("follow_up:'stop' never goes without a draft: write the follow-up anyway, with follow_up:'stop' and "
                                 "follow_up_why:<why you would stop, a few words>, and outcome:'needs_you'. The owner decides")
            elif args.get('outcome')=='waiting' or args.get('outcome')=='already_done' and args.get('waiting_on'):
                # Done means nothing is left for anyone: with a step still open (a review, a merge, a deploy, someone's
                # reply) it is an open to-do waiting on that step, never "Looks done". Given both, the open step wins.
                waiting=' '.join(str(args.get('waiting_on') or '').split())
                if not 3<=len(waiting)<=200:raise ValueError("outcome:'waiting' needs waiting_on: the step still open and who it waits on, 3 to 200 characters")
                outcome={'state':'waiting','waiting_on':waiting}
            elif args.get('outcome')=='already_done' and len(needs)>=3:
                if len(needs)>NEEDS_MAX:raise ValueError(NEEDS_TOO_LONG.format('already_done',len(needs)))  # dropped, it would read as done
                outcome={'state':'needs_you','needs':needs}  # something is still left for the owner: open, not done
            elif args.get('outcome')=='already_done':
                if any(a['kind']!='open' for a in next_actions.actions(action)):
                    raise ValueError("outcome:'already_done' means there is nothing left to approve: leave next_actions empty")
                outcome={'state':'already_done'}
            elif args.get('outcome')=='answered':outcome={'state':'answered'}
            elif args.get('outcome')=='your_step':
                # Everything is ready up to a final click the owner makes themselves (in the Machine's browser):
                # the card says what that click is and links to the page (View in browser).
                if args.get('step') not in FINAL_STEPS:
                    raise ValueError("outcome:'your_step' needs step: "+', '.join(FINAL_STEPS)+" (the final click left to the owner)")
                outcome={'state':'your_step','step':args['step']}
            elif args.get('outcome')=='snoozed':
                # The owner wants this card itself back later: the card's own snooze, not a separate reminder.
                outcome={'state':'snoozed','until':asked_snooze_time(args.get('snooze_until'))}
            else:raise ValueError("Say whether the job is finished: outcome:'done' (the task itself is complete; nothing left for the owner but to check it), outcome:'answered' (you only answered a question, explained or planned; the task itself is still to do), outcome:'already_done' (it turned out to be done already or no longer needed, nothing left for anyone), outcome:'waiting' with waiting_on (a step still open on someone else's side), outcome:'your_step' with step:<submit, pay, book, sign, confirm, order or apply> (all ready, the owner makes that final click), or outcome:'needs_you' with needs:<what they have to do, e.g. approve the send, sign in, pick an option> (owner_step:true when nothing they tell you settles it, only doing it themselves; needs_first:true only when something is missing from what you made, so it can't be used until they answer, never for their OK to send, check or sign; false when it can go as it is)")
        if outcome and not args.get('finish_state'):
            why=hand_back.lost(unsaved,args.get('job_id'),outcome['state'],[a['kind'] for a in next_actions.actions(action)],next_actions.WAITING_KINDS)
            if why:raise ValueError(why)
        # What it says it needs or waits on stays true on later days too: "tomorrow" is saved as that day
        if outcome:outcome.update({k:undated_card(outcome[k])[0][0] for k in ('needs','waiting_on') if outcome.get(k)})
        if outcome and outcome['state']=='needs_you':
            with self.store.connect() as db:outcome=nudge_wait(db,args['suggestion_id'],args.get('job_id'),outcome,next_actions.actions(action))
        if outcome and args.get('nothing') is True and outcome['state'] in ('done','answered'):outcome['nothing']=True  # no raised hand for it (hand.says)
        if 'do_now' in args and not isinstance(args['do_now'],bool):raise ValueError('do_now is true or false')
        # A step the owner asked for in this message runs on their word (do_now): their instruction is the OK. A new
        # step for their Confirm first gets the question, with their message and the step side by side (ask_do_now).
        with self.store.connect() as db:
            turn=owner_turn(db,args['suggestion_id'],args.get('job_id'))
            before={a.get('revision') for a in next_actions.actions(db.execute('SELECT next_action FROM suggestions WHERE id=?',(args['suggestion_id'],)).fetchone()[0] or 'null')}
            early=db.execute('SELECT early FROM suggestions WHERE id=?',(args['suggestion_id'],)).fetchone()[0]
            finishing=confirmed_step(db,args['suggestion_id'],args.get('job_id'))
            ready=ready_steps(db,args['suggestion_id']) if turn and not early and not finishing and not args.get('send_now') and not args.get('do_now') else []
        wait_fields(args, outcome, turn)
        action = draft_stays(ready, args, outcome, action)
        if not turn and not finishing and not action:
            with self.store.connect() as db:
                action = draft_again(ready_steps(db, args['suggestion_id']), args, outcome)
        if not held:  # it says something was made, and nothing is there (machine/app/words_only.py): back to the run, once
            why=self.words_only(args,outcome,next_actions.actions(action),turn)
            if why:raise ValueError(why)
        doable=[a for a in next_actions.actions(action) if doable_now(a)]
        by_ear=[a for a in doable if a['kind']=='finish'] if turn else []  # a last step on a site is never approved by voice (docs/talk-live.md)
        if by_ear:
            with self.store.connect() as db:by_ear=by_ear if asked_by_voice(db,turn,args.get('job_id')) else []
        if by_ear and args.get('do_now') is True:
            raise ValueError(f'The owner asked for this by voice, and {talk_live.LAST_STEP}. Save again with do_now:false; reply and body say, in one plain sentence, '
                             f'that “{next_actions.label(by_ear[0])}” waits on the screen, in this to-do, for them to press.')
        doable=[a for a in doable if a not in by_ear]
        if 'rename' in args and not isinstance(args['rename'],bool):raise ValueError('rename is true or false')
        if args.get('rename') is True and (early or not turn):  # their own title only on their own word, like the dashboard's Rename
            raise ValueError('rename needs the owner’s own message in this turn asking for that name; leave it out (title alone is the generated title)')
        if args.get('do_now') is True:
            if not doable:raise ValueError('do_now is for a doc edit or a final step that reaches nobody; a message, invite or sharing waits for the owner')
            if early or not turn:raise ValueError('do_now needs the owner’s own message in this turn asking for this step; save without it, for their Confirm')
        elif 'do_now' not in args and turn and not early and [a for a in doable if a.get('revision') not in before]:
            raise ValueError(ask_do_now(turn,[a for a in doable if a.get('revision') not in before]))
        # Carrying out one step never drops the other waiting steps; with one kept it isn't done. After do_now: only its own step runs.
        action,kept=self.store.kept_steps(args['suggestion_id'],args.get('job_id'),action,args.get('do_now') is True)
        if kept and outcome and outcome['state'] in ('done','already_done'):
            outcome=None
        asked=was_asked(args)
        if finishing and (outcome or {}).get('state')=='done' and args.get('finish_state') in (None,'completed') and not isinstance(args.get('asked'),list):
            raise ValueError("Before this closes the to-do: read its messages once more and add asked:[{what,open}] to this save, one for each thing they "
                             "ask of the owner or the owner promised there ([] when it has no messages). With one open, save its next step instead.")
        if (outcome or {}).get('state')=='done' and any(a['open'] for a in asked):
            raise ValueError('Not done yet: asked says this is still open: '+'; '.join(a['what'] for a in asked if a['open'])+'. Save it again with the next '
                             "step for it (a reply for them to send) and outcome:'needs_you', or with open:false when it isn't.")
        if outcome and outcome['state']=='done' and args.get('send_now') is not True and args.get('do_now') is not True and self.store.waiting_steps(args['suggestion_id'],action,args.get('finish_state')):
            # Prepared is not done: a draft, review or final click still waits for the owner.
            raise ValueError("Not done yet: a step in next_actions still waits for the owner (a draft to send, a change to approve, a final click). "
                             "Save outcome:'needs_you' with needs:<what they do, e.g. check the draft and send it>, or outcome:'your_step' for a final click, "
                             'with a body that says what is ready and what is left, never that it is done, sent or applied.')
        with self.store.connect() as db:  # a rewrite from the follow-up review's Change: only its text changes, never sent from here
            why=follow_ups.change_problem(follow_ups.change_of(db,args['suggestion_id'],args.get('job_id')),
                                          [a for a in next_actions.actions(action) if a['kind'] in ('email',)+next_actions.TEXT_KINDS],args.get('send_now') is True)
        if why:raise ValueError(why+'.')
        why=next_actions.unlinked_reply(action)  # never a reply that would go out as a new thread
        if why:raise ValueError(why)
        if args.get('send_now') is True:
            # Only a draft the owner already had in front of them, approved in a later message of theirs. A draft
            # written or changed in this turn is saved and shown first: the owner reads it and taps Send.
            ready=[a for a in next_actions.actions(action) if a['kind'] in SEND_NOW and not a.get('to_options')]
            with self.store.connect() as db:
                why=unseen_draft(db,args['suggestion_id'],ready[0]['revision'],args.get('job_id')) if ready else None
            # Outside a to-do's own run only the owner's own chat sends, right after they wrote there (owner_said): a turn
            # nobody wrote to (a heartbeat, a review) never does.
            if ready and not why and not args.get('job_id') and not (self.owner_said() if hasattr(self,'owner_said') else None):
                why='no message from the owner approves it'
            if ready and not why and turn:
                with self.store.connect() as db:spoken=asked_by_voice(db,turn,args.get('job_id'))
                if spoken:   # the voice model's words, never the owner's own: Talk asks them its own question about this draft
                    if getattr(self,'talk',None):self.talk.want(args['suggestion_id'],ready[0]['revision'])
                    why='the request came through Talk, in the voice’s words. Talk asks the owner itself, and their yes sends it'
            if why:
                raise ValueError('Not sent: '+why+'. The owner sends only a draft they have seen. Save it again without send_now, '
                                 "with outcome:'needs_you' and needs:'check the draft and send it', and a body that says it is ready for them "
                                 '(not that it went out). Do not send it any other way.')
        advice=None
        with self.store.connect() as db:
            following=db.execute("SELECT 1 FROM follow_up_cards WHERE suggestion_id=? AND state='open'",(args['suggestion_id'],)).fetchone()
        if args.get('follow_up')=='stop':
            # An automated follow-up past its minimum that The Machine would stop: the draft is still there, the
            # review says why and leaves it unchecked (follow_ups.advise)
            advice=' '.join(str(args.get('follow_up_why') or '').split())
            if not following:raise ValueError("follow_up:'stop' is only for an automated follow-up")
            if not 3<=len(advice)<=follow_ups.ADVICE_MAX:raise ValueError(f"follow_up:'stop' needs follow_up_why: why you would stop, 3 to {follow_ups.ADVICE_MAX} characters")
            if not any(a['kind'] in ('email',)+next_actions.TEXT_KINDS for a in next_actions.actions(action)):
                raise ValueError("follow_up:'stop' still comes with the draft: write the follow-up, the owner decides")
        if following and (outcome or {}).get('state') not in ('already_done','needs_you') \
                and not any(a['kind'] in ('email',)+next_actions.TEXT_KINDS for a in next_actions.actions(action)):
            # An open automated follow-up is its draft: never left in the review without one and without saying why
            # (follow_ups.rewrite_judged repairs ones saved that way before)
            raise ValueError("An automated follow-up always comes with its draft: write it, whatever you judge or wait on. Only when it "
                             "can't be written (no address or chat for them, unclear who it goes to), save no draft with outcome:'needs_you' "
                             "and needs:<what the owner has to give first, e.g. who it goes to>; when they answered or it's handled, "
                             "outcome:'already_done'")
        if args.get('based_on') is not None:
            with self.store.connect() as db:self.store.based_on_check(db,args['based_on'])
        if args.get('method') is not None:  # a repeating to-do's way of doing it, for the next one (recurring.method_lines)
            method=recurring.clean_method(args['method'])
            with self.store.connect() as db:
                if not recurring.method_series(db,args['suggestion_id']):raise ValueError('method is only for a to-do that repeats; leave it out')
        procedure,procedure_note=self.learned_check(args,outcome,early)  # how a site or workflow is done: a skill for later tasks (machine/skills/learned.py)
        if args.get('routine_change') is not None:  # a lasting change to the to-do's routine, from the owner's note: offered, not saved
            with self.store.connect() as db:routine_change=routine_changes.check(db,args['suggestion_id'],args.get('job_id'),args['routine_change'])
        claim=(turn['feedback'] if turn else None,(outcome or {}).get('state')=='snoozed')  # "I'll check this every week" only when that is saved
        claimed=self.routine_claim_now(args) and self.routine_claim_fix(args,*claim)  # (machine/app/routine_chat.py)
        done_check=done_checks.clean(args.get('done_check')) if done_when else None  # the page that will show it (done_checks.py)
        checking=False
        if not turn and args.get('send_now') is not True and args.get('do_now') is not True and (outcome or {}).get('state')!='already_done':
            first=not held and self.draft_first(args['suggestion_id'],args.get('job_id'))
            # A message or handoff for someone, not asked for in the owner's own message now: their conversations are read
            # first (the save is held meanwhile), and what came after is named once (handled_check.py)
            why=self.handled_gate(args['suggestion_id'],args.get('job_id'),next_actions.actions(action),held=held,first=first)
            if isinstance(why,handled_check.Hold) and first:
                checking=True  # shown now, and checked again once Slack has read them (draft_first.py)
            elif isinstance(why,handled_check.Hold):
                self.store.prepare_check(args['body'])  # what the save would refuse, said now while the run is there
                return self.hold_save(args,next_actions.actions(action),why)
            elif isinstance(why,(handled_check.Done,handled_check.Newer,handled_check.Unjudged)):raise why  # a held save's (held_release)
            elif why:raise ValueError(why)
        if (outcome or {}).get('state') == 'needs_you' and not (outcome.get('needs_first') or outcome.get('owner_step')
                or args.get('send_now') or args.get('do_now') or args.get('finish_state')):
            action = next_actions.with_response_options(action, args.get('response_options'))
        saved=self.store.prepare(args['suggestion_id'], args['body'],args.get('job_id'),action,outcome,args.get('note_kind'),require_note=True,finish_state=args.get('finish_state'),was_asked=asked,title=args.get('title'),send_now=args.get('send_now') is True,rename=args.get('rename') is True,held_seq=held.seq if held else None,done_when=done_when,done_when_met=args.get(outcomes.MET) is True,explanation=args.get('explanation'),
                                 guard=(lambda db:self.lookup_guard(db,args['suggestion_id'],args['_side'])) if args.get('_side') else None)
        if (turn or not early) and not claimed and not saved.get('replayed'):self.routine_claim_later(args,*claim)  # shown now, checked on the side
        if checking and saved.get('status')=='prepared':
            with self.store.connect() as db:preparation_state.show_first(db,args['job_id'],now())
        if done_when is not None and not saved.get('replayed'):
            # The result that counts as done ('' clears it): after the send it waits for that, not done (outcomes.py)
            with self.store.connect() as db:
                outcomes.set_done_when(db,args['suggestion_id'],done_when,'run')
                if done_check:  # only an address its messages or the owner give is kept
                    try:done_checks.set_check(db,args['suggestion_id'],done_check,'run')
                    except ValueError as error:saved={**saved,'done_check':f'Not kept: {error}'}
        if args.get('routine_change') is not None and not saved.get('replayed'):
            with self.store.connect() as db:routine_changes.offer(db,args['suggestion_id'],routine_change)
        if args.get('method') is not None and not saved.get('replayed'):
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                recurring.save_method(db,args['suggestion_id'],method,now())
                skills.drop_task_proposal(db,args['suggestion_id'])  # its way of working is kept here: no Create skill for it as well
            saved={**saved,'method':'saved: the to-do shows it with Edit and Undo, and the next one follows it'}
        if not saved.get('replayed'):  # the skills it opened are logged, and its own procedure waits for the check
            self.learned_used(args['suggestion_id'],args.get('job_id'),args.get('skill_failed'))
            try:procedure_note=self.learned_saved(args['suggestion_id'],procedure,outcome,args.get('job_id')) or procedure_note
            except Exception as error:LOG.error('learned skill save error=%s',type(error).__name__)
            if args.get('procedure') is not None and procedure_note:saved={**saved,'procedure':procedure_note}
        if (outcome or {}).get('state')=='already_done' and not saved.get('replayed') and self.handled_close(args['suggestion_id'],args.get('job_id'),args['body']):
            saved={**saved,'status':'completed','note':'Done already, as those messages show: the to-do closed by itself (Undo for a day).'}
        if saved.get('reported'):  # its confirmed step went through while nobody watched: say so on the phone
            try:report_done(self.store,self.config,args['suggestion_id'])
            except Exception as error:LOG.warning('done report error=%s',type(error).__name__)
        if args.get('based_on') is not None and not saved.get('replayed'):
            with self.store.connect() as db:  # the teammate's input the draft follows: shown on the to-do, with its link
                self.store.mark_based_on(db,args['suggestion_id'],args['based_on'])
        if getattr(self,'fleet',None) and not saved.get('replayed') and 'team_learnings' in args:  # the team learnings it followed: shown on the to-do
            try:self.fleet.learnings_used(args['suggestion_id'],args['team_learnings'])
            except Exception as error:LOG.error('team learnings used error=%s',type(error).__name__)
        if following and not saved.get('replayed'):
            with self.store.connect() as db:
                follow_ups.advise(db,args['suggestion_id'],advice,now())
        if saved.get('status')=='snoozed' and not saved.get('replayed') and not args.get('recheck'):
            saved['note']+=' Tell them how it comes back, in these words: '+reminder_line(reminder_channels(self.store,self.config))

        if args.get('send_now') is True and not saved.get('replayed'):
            with self.store.connect() as db:
                if db.execute('SELECT early FROM suggestions WHERE id=?',(args['suggestion_id'],)).fetchone()[0]:
                    raise OwnerError('Prepared ahead: the draft is saved; the owner sends it themselves')
            # The owner asked for it to be sent: queue the draft exactly as their Send tap would
            # (same sender, signature and attachments), without a second confirmation.
            ready=[a for a in next_actions.actions(action) if a['kind'] in SEND_NOW and not a.get('to_options')]
            if not ready:raise ValueError('send_now needs an email, LinkedIn, Slack or X draft with its recipients filled in')
            approval='assistant:'+uuid.uuid4().hex
            saved['send']=self.store.confirm_action(args['suggestion_id'],ready[0]['revision'],approval,'assistant',basis=self.asked_basis(turn))
            self.wake_approved_reply(args['suggestion_id'],ready[0]['revision'],approval)
        if args.get('do_now') is True and not saved.get('replayed'):
            # The owner asked for this step in their message: it runs now as their Confirm would (2026-11-06: "why am I
            # confirming something I asked"). Sends still wait for their Send on a draft they saw.
            saved['done_now']=self.store.confirm_action(args['suggestion_id'],doable[0]['revision'],'asked:'+uuid.uuid4().hex,'assistant',basis=self.asked_basis(turn))
        if any(a['kind']=='doc_write' and a.get('op')=='create' for a in next_actions.actions(action)) and not saved.get('replayed'):
            # A new private doc in the owner's own Drive: made now, no OK needed (make_new_docs). Sharing it waits.
            made=self.store.make_new_docs(args['suggestion_id'])
            after_doc.goes_on(self.store,args['suggestion_id'],made)
            saved['doc_created']='being made now in the owner’s own Drive, private to them; the to-do shows its link' if made else 'waits for the owner'
        if any(a['kind']=='merge' for a in next_actions.actions(action)) and not saved.get('replayed'):
            # The service decides, never the agent: a small, tested fix to its own error merges by itself.
            why=self.store.auto_merge(args['suggestion_id'],self.config)
            saved['auto_merge']='queued: it merges by itself if the tests pass, the new test fails without the fix and a second check agrees it only fixes a bug' if why is None else 'waits for the owner’s Merge: '+why
        if isinstance(saved, dict) and args.get('skill_hint') and getattr(self, 'skills', None) and not saved.get('replayed'):
            saved['skill_hint'] = self.skills.hint(args['suggestion_id'], args['skill_hint'])  # "There's a skill for this", if it clearly helps
        if isinstance(saved, dict) and not saved.get('replayed'):
            saved.update(what_applied(saved, args))
            self.roles_with_save(args)
        return saved

    def draft_checked(self, row, args, *, use_reply_spots=True):
        """A draft checked as every draft is before it is kept (next_actions.validate), with what the to-do's own
        messages give it: an email reply's thread and recipients, the chats, conversations and doc comments it may go to,
        a Slack thread or chat quote. The reply window takes reply spots only for Slack. row: the to-do's account_ids
        and event_ids. Returns (args with its draft as completed here, the checked action, the reply spots)."""
        with self.store.connect() as db:
            emails=db.execute("SELECT e.metadata,e.account_id,e.source_id,e.title FROM events e JOIN json_each(?) ids ON ids.value=e.id WHERE e.kind='gmail.message' ORDER BY e.occurred_at DESC",(row['event_ids'],)).fetchall()
        options=thread_recipients(emails,[a.get('email','') for a in self.config['accounts']])
        replied=replied_to(emails)
        for key in ('next_actions','next_action'):  # a reply always answers its email, in its thread (next_actions.fill_reply)
            if args.get(key):args={**args,key:self.calendar_steps_stored(reply_to_newest(emails,next_actions.fill_reply(args[key],replied)))}
        args,options=self.takeover_to(args,options)  # work that comes back goes to nobody new (machine/routines/takeover_to.py)
        with self.store.connect() as db:  # never a bounced address as To when the person has a working one (machine/people/bounces.py)
            route=bounces.follow_up_route(db,args.get('suggestion_id')) if args.get('suggestion_id') else None
            for key in ('next_actions','next_action'):
                if args.get(key):
                    steered,options=bounces.steer(db,args[key],options,route=route)
                    args={**args,key:steered}
            if not args.get('next_actions') and not args.get('next_action'):options=bounces.steer(db,None,options)[1]
        with self.store.connect() as db:
            senders=own_addresses.senders(db,self.config)
        with self.store.connect() as db:
            threads={m['conversation_id']:{'account_id':r[0],'name':m.get('chat_name') or 'LinkedIn conversation','group':message_view.in_group('linkedin.message',m)} for r in db.execute(
                "SELECT e.account_id,e.metadata FROM events e JOIN json_each(?) ids ON ids.value=e.id WHERE e.kind='linkedin.message' ORDER BY e.occurred_at",(row['event_ids'],))
                for m in (json.loads(r[1]),) if m.get('conversation_id')}
            x_threads={'mentions':{},'dms':{}}
            for kind,account_id,body,m in ((r[0],r[1],r[2],json.loads(r[3])) for r in db.execute(
                "SELECT e.kind,e.account_id,e.body,e.metadata FROM events e JOIN json_each(?) ids ON ids.value=e.id WHERE e.kind IN ('x.mention','x.dm') ORDER BY e.occurred_at",(row['event_ids'],))):
                if kind=='x.mention' and m.get('tweet_id') and m.get('screen_name'):
                    x_threads['mentions'][m['tweet_id']]={'account_id':account_id,'screen_name':m['screen_name'],'name':str(m.get('from') or '').rsplit(' (@',1)[0],
                                                         'text':re.split(r'\n\n\[(?:Quoting|In reply to)',body or '')[0][:280]}
                elif kind=='x.dm' and m.get('conversation_id'):
                    x_threads['dms'][m['conversation_id']]={'account_id':account_id,'name':m.get('chat_name') or 'X conversation','group':message_view.in_group(kind,m)}
            whatsapp_chats={m['chat_id']:{'account_id':r[0],'name':m.get('chat_name') or 'WhatsApp chat','group':message_view.in_group('whatsapp.message',m)} for r in db.execute(
                "SELECT e.account_id,e.metadata FROM events e JOIN json_each(?) ids ON ids.value=e.id WHERE e.kind='whatsapp.message' ORDER BY e.occurred_at",(row['event_ids'],))
                for m in (json.loads(r[1]),) if m.get('chat_id')}
            telegram_chats={m['chat_id']:{'account_id':r[0],'name':m.get('chat_name') or 'Telegram chat','group':message_view.in_group('telegram.message',m)} for r in db.execute(
                "SELECT e.account_id,e.metadata FROM events e JOIN json_each(?) ids ON ids.value=e.id WHERE e.kind='telegram.message' ORDER BY e.occurred_at",(row['event_ids'],))
                for m in (json.loads(r[1]),) if m.get('chat_id')}
            signal_chats={m['chat_id']:{'account_id':r[0],'name':m.get('chat_name') or 'Signal chat','group':message_view.in_group('signal.message',m)} for r in db.execute(
                "SELECT e.account_id,e.metadata FROM events e JOIN json_each(?) ids ON ids.value=e.id WHERE e.kind='signal.message' ORDER BY e.occurred_at",(row['event_ids'],))
                for m in (json.loads(r[1]),) if m.get('chat_id')}
            imessage_chats={m['chat_id']:{'account_id':r[0],'name':m.get('chat_name') or 'iMessage conversation','group':message_view.in_group('imessage.message',m)} for r in db.execute(
                "SELECT e.account_id,e.metadata FROM events e JOIN json_each(?) ids ON ids.value=e.id WHERE e.kind='imessage.message' ORDER BY e.occurred_at",(row['event_ids'],))
                for m in (json.loads(r[1]),) if m.get('chat_id')}
            # The task's Intercom conversations, with the customer's address: an email to them is checked against
            # replying in Intercom (next_actions.validate). One a handoff carried that this Machine doesn't read
            # (fleet.intercom) can't be replied to here.
            intercom_conversations={m['conversation_id']:{'account_id':r[0] if r[2]=='intercom.conversation' else None,
                                                          'name':message_view.intercom_customer(m) or 'Intercom conversation',
                                                          'contact':str(m.get('contact_email') or '').lower()} for r in db.execute(
                "SELECT e.account_id,e.metadata,e.kind FROM events e JOIN json_each(?) ids ON ids.value=e.id WHERE e.kind IN ('intercom.conversation','fleet.intercom') ORDER BY e.kind='intercom.conversation',e.occurred_at",(row['event_ids'],))
                for m in (json.loads(r[1]),) if m.get('conversation_id')}
            # The task's Teams chats (1:1, group, meeting; never a channel thread), and whether each connection can send
            # yet: one from before ChatMessage.Send says replies need a Reconnect (connectors/teams.py missing_by_scope)
            teams_chats={m['chat_id']:{'account_id':r[0],'name':m.get('chat_name') or 'Teams chat','group':message_view.in_group('teams.message',m),
                                       'can_send':((core_checkpoint(db,r[0]) or {}).get('missing') or {}).get('replies')!='reconnect'} for r in db.execute(
                "SELECT e.account_id,e.metadata FROM events e JOIN json_each(?) ids ON ids.value=e.id WHERE e.kind='teams.message' ORDER BY e.occurred_at",(row['event_ids'],))
                for m in (json.loads(r[1]),) if m.get('chat_id') and m.get('chat_kind')!='channel'}
            docs=doc_comments(self.config,db,row['event_ids'])
            # The owner talks to this person on WhatsApp although the task came in another way: their existing chat.
            whatsapp_chats.update(owner_whatsapp_chats(self.config,db,args.get('next_actions',args.get('next_action')),whatsapp_chats))
            telegram_chats.update(owner_telegram_chats(self.config,db,args.get('next_actions',args.get('next_action')),telegram_chats))
            signal_chats.update(owner_signal_chats(self.config,db,args.get('next_actions',args.get('next_action')),signal_chats))
            group_sizes(self.config,db,[threads,x_threads['dms'],whatsapp_chats,telegram_chats,signal_chats,teams_chats,imessage_chats])
            calendar_events=calendar_write_events(db,calendar_write_ids(args.get('next_actions',args.get('next_action'))),self.owner_emails())
            spots=reply_spots(self.config,db,row['event_ids']) if use_reply_spots else []
            linear_issues=linear_writes.issues_of(db,row['event_ids'])
            doc_files=doc_write_files(db,row['event_ids'],self.config,doc_writes.area(self.config,json.loads(row['account_ids'] or '[]')),args['suggestion_id'])
            pin=db.execute('SELECT area FROM suggestions WHERE id=?',(args['suggestion_id'],)).fetchone()
            try:  # the one area gate of every doc read (DocsApp.doc_area): no single area, no doc read for a draft
                doc_files=self.gated_files(doc_files,self.doc_area({'account_ids':row['account_ids'],'area':pin[0] if pin else None}))
            except OwnerError:
                doc_files={}
        # A doc write: the owner's Docs connections, and each doc an edit names read now, its version pinned (machine/sending/doc_writes.py)
        doc_context=doc_writes.context(self.config,load_connector('docs'),CONNECTOR_HELPERS,doc_files,args.get('next_actions',args.get('next_action')),
                                       doc_writes.area(self.config,json.loads(row['account_ids'] or '[]')),refused=self.doc_refused)
        # A Linear change: the to-do's own issues, and the team's states, people or teams read now (machine/sending/linear_writes.py)
        linear_context=linear_writes.context(self.config,load_connector('linear'),CONNECTOR_HELPERS,linear_issues,args.get('next_actions',args.get('next_action')),
                                             doc_writes.area(self.config,json.loads(row['account_ids'] or '[]')))
        try:area=self.doc_area({'account_ids':row['account_ids'],'area':pin[0] if pin else None})  # its Work or Personal pin first
        except OwnerError:area=False  # in more than one area: no sign-in is this to-do's
        # A change in Drive, or on a calendar that isn't connected: what it names, read from Google now (drive_writes.py, other_calendars.py)
        drive_context=drive_writes.context(self.config,load_connector('docs'),CONNECTOR_HELPERS,args.get('next_actions',args.get('next_action')),area)
        with self.store.connect() as db:  # guests: each one certain, or the owner is asked (machine/sending/calendar_guests.py)
            calendar_events[('guests',)]=calendar_guests.check(db,args.get('suggestion_id') or '',row['event_ids'],args.get('next_actions',args.get('next_action')),calendar_events,self.owner_emails(),talk_live.BY_TALK,
                                                               self.owner_said_words(self.owner_said()) if hasattr(self,'owner_said_words') else '',
                                                               graph.closeness,suggestion_scope(row['account_ids'],self.config.get('accounts',[]),pin[0] if pin else None)=='personal')
        calendar_events={**calendar_events,**other_calendars.for_writes(self.config,args.get('next_actions',args.get('next_action')),area,self.owner_emails())}
        action=next_actions.validate(args.get('next_actions',args.get('next_action')),self.config,json.loads(row['account_ids']),options,threads,x_threads,whatsapp_chats,intercom_conversations,calendar_events,docs,senders,replied,telegram_chats,doc_context,spots,signal_chats,linear_context,teams_chats,imessage_chats,drive_context)
        return args,action,spots

    def revise_draft_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:raise OwnerError('Drafts are edited in the dashboard')
        return self.store.revise_draft(args['suggestion_id'],args['revision'],'dashboard',args.get('subject'),args.get('body'),
                                       alternative=args.get('alternative'),event=args.get('event'))

    def asked_basis(self, turn):
        """What allowed a send_now or do_now (machine/action_basis.py): the owner's message in the to-do's chat, with their
        words; else their last message in their own chat (owner_said: its words are kept nowhere); else None, which
        records "No approval recorded". Record only: it never stops the step."""
        if turn:
            return action_basis.chat(turn['id'], turn['feedback'])
        said = self.owner_said() if hasattr(self, 'owner_said') else None
        return action_basis.chat(said) if said else None

    def confirm_action_action(self, name, args, owner_dashboard=False):
        if owner_dashboard and re.fullmatch(r'[A-Za-z0-9_.:-]{1,200}',str(args.get('approval_id',''))):source='dashboard'
        elif not owner_dashboard and re.fullmatch(r'telegram:[A-Za-z0-9_.:-]{1,200}',str(args.get('approval_id',''))):source='telegram'
        else:raise OwnerError('Sending approval must come from the owner’s controls')
        if args.get('revisions') is not None:  # several calendar changes, all named in the review
            if source!='dashboard':raise OwnerError('Several changes at once are approved in the dashboard')
            return calendar_steps.confirm(self.store,args['suggestion_id'],args['revisions'],args['approval_id'],source)
        later=args.get('later')  # Send later: picked in the dashboard, never by a chat or an app
        if later:
            if source!='dashboard':raise OwnerError('A message is scheduled in the dashboard')
            later=send_later.pick_time(later)
        # Telegram: only the draft the tapped message shows. The review shows the very draft its Send is for. A plugin from before
        # 2026-12-23 doesn't say which message was tapped; without card_send it puts no Send at once under a text of the app's
        check=(lambda db:refuse_unseen(db,args['suggestion_id'],args['revision'],str(args['message_id']))) if source=='telegram' and args.get('message_id') and args.get('review') is not True else None
        if source=='dashboard' and isinstance(args.get('shown'),dict):  # the review of a to-do's line says what it showed (matters.refuse)
            with self.store.connect() as db:todo_kinds.saw(db,args['suggestion_id'],args['revision'],args['shown'])
        result=self.store.confirm_action(args['suggestion_id'],args['revision'],args['approval_id'],source,args.get('recipients'),args.get('sender'),later=later,check=check)
        if later:return send_later.scheduled(result)
        self.wake_approved_reply(args['suggestion_id'],args['revision'],args['approval_id'])
        return result

    def refresh_card_action(self, name, args, owner_dashboard=False):
        with self.store.connect() as db:
            db.execute('UPDATE deliveries SET needs_edit=1,edit_retry_at=NULL WHERE suggestion_id=?',(args['suggestion_id'],))  # a tap: now, also after edits that failed
        return {'queued':True}

    def chat_upload_action(self, name, args, owner_dashboard=False):
        # A New to-do form's files upload before the to-do exists, under the form's own draft key
        sid = 'new:' + str(args['draft']) if args.get('draft') is not None else str(args.get('suggestion_id') or '')
        if not re.fullmatch(r'(?:new:)?[a-f0-9]{16}', sid):
            raise ValueError('Unknown suggestion')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if args.get('private') is True:
                if name == 'chat_file_remove':
                    return todo_context.remove_file(db, sid, args.get('id'))
                return todo_context.owner_file(db, self.config, sid, args.get('name'), args.get('data'))
            if name == 'chat_file_remove':
                return chat_files.remove(db, self.config, sid, args.get('id'))
            chat_files.sweep(db, self.config, now())
            return chat_files.save(db, self.config, sid, args.get('name'), args.get('data'), now())

    def decide_action(self, name, args, owner_dashboard=False, ai=None, check=None, then=None):
        """ai: a connected AI's connection id, for its Do it, Mark done, Snooze or Not needed (machine.app.ai_access.ai_decide). Never from a
        request: App.action passes only the name, the args and whether it is the owner's dashboard. Its row is the AI's
        (source ai:<id>), so nothing reads it as the owner's own tap or words (the learning loop reads only the owner's).
        check, then: run inside the decision's transaction, before and after it (Store.decide)."""
        if ai is not None:
            answer = args.get('choice') == 'other' and check and str(args.get('decision_id')).startswith('ai-answer:')
            if not answer and args.get('choice') not in ('accept', 'complete', 'snooze', 'reject'):
                raise OwnerError('A connected AI can only mark a to-do done, snooze it or mark it not needed')
            owner_dashboard = False
        if args.get('choice') == 'reopen' and not owner_dashboard:
            raise OwnerError('Use the owner dashboard to reopen a completed item')
        # The source is set here, never taken from the request: an agent must not be
        # able to label its own decision as the owner's Telegram click.
        if ai is not None:
            source = decision_rows.AI + str(ai)
        elif owner_dashboard:
            source = 'dashboard'
        elif re.fullmatch(r'(?:telegram|feedback)[:-][A-Za-z0-9_.:-]{1,200}', str(args.get('decision_id', ''))):
            source = 'telegram'  # the bridge's verified callback / owner-only command
        else:
            raise OwnerError('Decisions must come from the owner’s Telegram buttons or dashboard')
        args = {**args, 'source': source}
        if str(args.get('decision_id', '')).startswith(NOTICE_DECISION):
            with self.store.connect() as db:
                # The same press sent again because its answer got lost: counted once already (Store._decide), so never refused now
                again = db.execute('SELECT 1 FROM decisions WHERE id=? AND suggestion_id=? AND choice=?',
                                   (str(args['decision_id']), str(args.get('suggestion_id')), str(args.get('choice')))).fetchone()
                refused = None if again else notice_decision_refused(db, args.get('suggestion_id'), args.get('choice'))
            if refused:
                raise OwnerError(i18n.t(refused))
        if args.get('choice') in ('accept','other','retry'):
            with self.store.connect() as db:
                refused = todo_kinds.refused(db, args.get('suggestion_id'), args['choice'])  # its picks are on the to-do, or it is only for reading
                if refused:
                    raise OwnerError(refused)
                # A briefing has no Do it. Its chat (other) answers or works the note in (meeting_prep.chat_rule), and
                # Try again carries on a chat run that stopped; never one on a pending briefing, which would accept it.
                briefing = db.execute('SELECT dedupe_key,status FROM suggestions WHERE id=?', (args.get('suggestion_id'),)).fetchone()
                if briefing and meeting_prep.is_briefing(briefing[0]) and (args['choice'] == 'accept' or args['choice'] == 'retry' and briefing[1] == 'pending'):
                    raise OwnerError(i18n.t('A briefing is only for reading.'))
        if args.get('choice') == 'other' and not args.get('files') and (settled := plan_todos.picked(self, args.get('suggestion_id'), args.get('feedback'))):
            return settled
        terminal_job=None
        files=args.get('files') if owner_dashboard and args.get('choice')=='other' else None  # added in the chat's composer
        feedback=args.get('feedback', '')
        if isinstance(feedback,str) and len(feedback) > decision_rows.SAID_MAX:
            raise OwnerError(i18n.t('That is too long for one message: 20,000 characters at most. Add it as a file instead.'))
        if files and isinstance(feedback,str) and not feedback.strip():
            feedback=CHAT_FILES_ONLY[len(files)>1]
        if args.get('choice') == 'retry' and hasattr(self, 'fresh_signin') and isinstance(args.get('suggestion_id'), str):
            # Continue on a sign-in: looked at fresh first. Still at the sign-in in every tab: said once, here, rather
            # than a run that reads the same page and says it again (the watcher carries on once it is done).
            seen = self.fresh_signin(args['suggestion_id'])
            if seen and seen['state'] == 'waiting':
                raise OwnerError(signin_still(seen['kind'], seen['site']))
        # In words, "tomorrow" is the next day by the clock, on a weekend, a holiday or after midnight too: only a button, which
        # shows the day it lands on, moves a work to-do to a work day. Siri's and the Android assistant's snooze is "until tomorrow".
        said = args.get('snooze_said') is True or str(args['decision_id']).startswith(('siri-', 'android-'))
        until = owner_snooze_until(args.get('snoozed_until'))
        if args['choice'] == 'snooze' and said and not until and args.get('snooze_option'):
            until = snooze_time(args['snooze_option'], said=True)
        result=self.store.decide(args['suggestion_id'], args['choice'], feedback,
                                 args['decision_id'], source, args.get('snooze_hours', 24),
                                 until, args.get('snooze_option'),terminal_job,not said and self.is_work_suggestion(args['suggestion_id']),
                                 reviewed=str(args.get('reviewed') or '')[:64] or None, files=files, check=check, then=then)
        if args['choice'] == 'snooze' and said and result.get('snoozed_until'):
            result['say'] = i18n.t('Snoozed until {}.', said_day(result['snoozed_until']))
        result = self.after_decision(args, result)
        main_chat_voice.decided(self, args, result)
        return result

    def after_decision(self, args, result):
        if result.get('duplicate') and args['choice'] in ('complete', 'reject') and result.get('status') not in todo_states.CLOSED:
            return result  # the same press again, and the owner reopened the to-do since: nothing of it closes now
        if args['choice'] == 'complete' and getattr(self, 'agents', None):
            self.agents.card_closed(args['suggestion_id'])  # its Claude Code or Codex result did the job
        if args['choice'] == 'complete':
            self.task_pages.card_closed(args['suggestion_id'])  # its task page shows it done (machine/fleet/task_pages.py)
        if args['choice'] in ('complete', 'reject') and getattr(self, 'fleet', None) and not result.get('skipped'):
            try:  # a team brief line on it: Not needed teaches the brief, as its own Not needed does (machine/fleet/brief_todos.py)
                self.fleet.brief_todo_closed(args['suggestion_id'], args['choice'])
            except Exception as error:  # noqa: BLE001 - the decision stands
                LOG.warning('fleet brief todo closed error=%s', type(error).__name__)
        if args['choice'] == 'accept':
            try:self.apply_skill_clusters()
            except Exception as error:LOG.error('skill from notes error=%s',type(error).__name__)
            # A usage limit holds every run until it resets (background_pause): Do it says so at once, not a spinner
            paused=self.background_pause(owner=True) if result.get('status')=='accepted' and hasattr(self,'background_pause') else None
            if paused and (paused.get('limited') and not self.tries_now(paused) or paused.get('window') in ('signin','away')):result['held']=hold(paused)
        if args.get('source')=='telegram':
            # Compatibility fence: the old handler interprets duplicate
            # as "skip extra chat acknowledgment", after editing buttons.
            result.update(decision_saved=not result.get('skipped',False),duplicate=True,card_confirmation_only=True)
        return result

    def task_import(self, link):
        """Add a task someone sent by email (machine/fleet/task_invites.py) as a card, and say who sent it so the owner can connect
        with them on the Network. Works without being on the Network: the link alone opens it."""
        invite_id, key = task_invites.parse_link(link)
        network = getattr(self, 'fleet', None)
        if network:  # signed in, so the Network can count it as added by this Machine
            found = network.relay.call('POST', '/task-invite', {'action': 'claim', 'id': invite_id})
        else:
            found = task_invites.claim(task_invites.network_url(self.config, fleet), invite_id)
        task = task_invites.unseal(str(found.get('sealed') or ''), key)
        who = found.get('from') or {}
        name = ' '.join(str(who.get('name') or task.get('from_name') or 'Someone').split())[:60]
        body = (task.get('summary') or task['title']) + (f"\n\nThey'd like it by {task['due']}." if task.get('due') else '')
        body += f'\n\n{name} sent this by email. Answer them there.'
        card_id = self.fleet_card('task', 'task:' + invite_id, name, task['title'], body, [], due=task.get('due'), via='by email')
        if network:
            try:
                network.relay.call('POST', '/task-invite', {'action': 'added', 'id': invite_id})
            except (ValueError, OSError):
                LOG.warning('task invite local card saved; remote addition receipt unavailable')
        username = who.get('username') if isinstance(who.get('username'), str) and re.fullmatch(r'[a-z0-9][a-z0-9-]{1,28}[a-z0-9]', who['username']) else None
        connected = False
        if network and username:  # a friend already, or in a Work or Family Fleet together: nothing to connect
            ref = network.friends_ref()
            friends = {str(m.get('username') or '').lower() for m in network.teammates(ref)} if ref else set()
            connected = username in friends or network.in_my_fleet(network.fleet_mates(), username)
        return {'card_id': card_id, 'from': {'name': name, 'username': username}, 'can_connect': bool(network and username and not connected)}

    def handoff_email(self, card_id, email, title, summary, keep=None, take=None, name=''):
        """Hand a Work card to someone who is not on The Machine: an ordinary email draft on the card, from the card's
        Gmail or Outlook account, built from what the owner ticked (machine/fleet/handoff_mail.py), for the owner to read and send.
        Nothing about the task leaves this Machine until the owner sends it, or approves a task page for it
        (machine/fleet/task_pages.py), which this offers on the card."""
        made = self.handoff_mail.prepare(card_id, email, name, title, summary, keep, take)
        self.task_pages.offer(made['card_id'], made['task'])
        return {'card_id': made['card_id']}

    def import_check_start(self, kind, text):
        """The owner's model looks at a file being imported (crm_import.ai_evidence: headers, a few values, unclear
        cells), when it can run now: signed in, with room in its limits and no other agent pass going. Else the
        rules' guess stands and {'ai': False, 'why'} says why."""
        if kind not in crm_import.FIELDS:
            raise OwnerError('Import people, organizations or projects')
        if self.config.get('import_check') is False:
            return {'ai': False, 'why': 'off'}
        if model_ready(self.config) is False or not self.model_room():
            return {'ai': False, 'why': 'model'}
        region = crm_fixes.region_of({'country': self.config.get('country'), 'timezone': self.config.get('timezone') or getattr(local_tz(), 'key', '')})
        with self.store.connect() as db:
            evidence = crm_import.ai_evidence(db, kind, text, region, self.currency())
        run_id, started = uuid.uuid4().hex, now()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            db.execute("UPDATE profile_runs SET status='error',error='replaced',finished_at=?,updated_at=? WHERE kind='import' AND status='starting'", (started, started))
            if db.execute("SELECT 1 FROM profile_runs WHERE status IN ('starting','running') AND kind NOT IN ('import','roles_backlog')").fetchone():
                return {'ai': False, 'why': 'busy'}  # an agent pass is going: the import doesn't wait for it (a roles run gives way, profile_step)
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind) VALUES(?,'starting',?,?,?,'import')",
                       (run_id, started, started, journal_scrub.dumps(db, {'kind': kind, 'digest': crm_import.digest(kind, text), 'import': evidence})))
        return {'ai': True, 'run_id': run_id, 'cells': len(evidence['cells'])}

    def import_check_status(self, run_id):
        with self.store.connect() as db:
            row = db.execute("SELECT status,error,draft FROM profile_runs WHERE run_id=? AND kind='import'", (str(run_id or ''),)).fetchone()
        if not row:
            raise ValueError('Unknown import check')
        draft = json.loads(row['draft']) if row['draft'] else {}
        return {'status': row['status'], 'columns': len(draft.get('mapping') or {}), 'fixes': len(draft.get('fixes') or ())}

    def import_check_draft(self, run_id, kind, text):
        """The model's draft for this very file (the same kind and text), else None."""
        if not run_id:
            return None
        with self.store.connect() as db:
            row = db.execute("SELECT evidence,draft FROM profile_runs WHERE run_id=? AND kind='import' AND draft IS NOT NULL", (str(run_id),)).fetchone()
        if not row or json.loads(row['evidence']).get('digest') != crm_import.digest(kind, text):
            return None
        return json.loads(row['draft'])

    def card_owner_action(self, name, args, owner_dashboard=False):
        # a to-do added, renamed, moved or merged by the owner (CARD_ACTIONS)
        if not owner_dashboard:
            raise OwnerError('Cards are added, renamed and merged by the owner, on the dashboard')
        if name == 'card_new':
            made = self.card_new_repeating(args)  # machine/app/recurring.py: Repeats, or a rhythm in the words
            if args.get('talk'):
                main_chat_voice.made(self, made.get('id'))
            return made
        if name == 'card_project':  # the to-do's project, by hand ('' for none): graph.set_card_project
            with self.store.connect() as db:
                return {'id': str(args.get('suggestion_id') or ''), 'project': graph.set_card_project(db, args.get('suggestion_id'), args.get('project'))}
        if name == 'card_rename':
            done = self.store.rename_card(args.get('suggestion_id'), args.get('title'), args.get('reset') is True, args.get('decision_id'))
            main_chat_voice.renamed(self, args.get('suggestion_id'), args.get('decision_id'))
            return done
        if name == 'card_move':  # More, Move to Work (machine/todo_areas.py); undo: the move its toast's Undo takes back
            return self.store.move_card(args.get('suggestion_id'), args.get('area'), args.get('decision_id'), undo=args.get('undo'))
        if name == 'card_report_seen':  # Just done, Got it: the owner saw what their confirmed steps did
            return self.store.report_seen(args.get('ids'))
        if name == 'card_use_sources':  # "Use this email for this to-do": what its stuck run asked for (use_sources)
            return self.store.use_sources(args.get('suggestion_id'), args.get('decision_id'))
        return self.store.merge_answer(args.get('suggestion_id'), args.get('merge') is True, args.get('decision_id'))
