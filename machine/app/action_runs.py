"""Approved actions carried out in the background: the delivery and action workers, an action's step, a merged fix's
effects and its Undo, and stopping runs that live on after they were canceled, replaced or finished. Moved out of
assistant.App as is. A mixin of assistant.App (APP_MIXINS)."""
from contextlib import contextmanager
import datetime as dt
from functools import cached_property
import json
import sqlite3
import threading
import time
import uuid

from machine.runs import activity_log
from machine import ai_access
from machine.agents import jobs as agent_jobs
from machine.sending import calendar_writes
from machine.sending import doc_writes
from machine.people import follow_ups
import i18n
from machine.sending import drive_writes
from machine.sending import linear_writes
from machine.cards import ACTION_WORKING, deadline_of, hide_until, PREPARATION_WORKING, wait_return
from machine.app import ai_send, ai_signin, sequence_stops, silent_stops, source_stopped
from machine.config import LOG
from machine.delivery.deliver import deliver
from machine.delivery.push import app_clear_step
from machine.faults import loop_failed, restart_with_mirrors
from machine.kinds import SEND
from machine.sources import whatsapp_delivery
from machine.sources.connectors import docs_transport, docs_write_transport, drive_transport, intercom_transport, linear_transport, teams_transport
from machine.store.decisions import cancel_ai_sends, cancel_queued_send, note_first, NOTHING_SENT, settle_sent
from machine.store.first_look import VERIFIED_KINDS
from machine.store.machine_cards import parked_redo
from machine.store import action_effects, decision_rows, send_later, sent_echo, todo_moves
from machine.text import encoded
from machine.timing import StepCpu, rounds
import next_actions
from machine.routines import finding_steps
from machine.setup import parked_fixes
from machine.runs import preparation_state
from machine.sending import imessage_send
from machine.sending import intercom_send
from machine.sending import signal_send
from machine.sending import unclear_send
from machine.sources.reading import credential, gog_read, mailbox_name
from timeutil import now
from machine import action_basis, services, todo_states
from machine.sending.whatsapp_send import SEND_TIMEOUT as WHATSAPP_SEND_TIMEOUT


# A run that saved its result or blocker usually still writes its last reply: it gets this long to end by itself
# before it is stopped, so its record says how it ended (ok) instead of a stop's lost/aborted.
PREPARATION_SETTLE_SECONDS = 120
PREPARATION_SETTLE_REPLACED_SECONDS = 30  # something new already waits for its session
REPLY_RETRY_SECONDS = 1
ACTION_RETRY_SECONDS = 120
NOT_SENT_LIMIT = dt.timedelta(hours=1)  # how long a send that isn't taken is tried again before it asks
WHATSAPP_RETRY_SECONDS = 5  # a held store can become available quickly; don't spawn wacli on every idle tick
BROWSER_SENDS = ('linkedin', 'x')
SEND_LANES = tuple(kind for kind in SEND if kind not in BROWSER_SENDS)


def immediate_reply(job):
    """The queue lane for a send the owner just approved. Sends through the same browser stay in order.
    Scheduled and automated sends and voice's Undo window stay with the regular worker."""
    if job['scheduled'] or job['source'] not in ('dashboard', 'telegram', 'assistant'):
        return None
    action=json.loads(job['payload'])
    kind = action['kind']
    if kind in BROWSER_SENDS:
        return True
    return kind if kind in SEND_LANES else None


def conversation(job):
    """Where a LinkedIn or X message goes: messages into one place keep their order."""
    action = json.loads(job['payload'])
    return action['kind'], action.get('account_id'), action.get('conversation_id') or action.get('profile') or action.get('reply_to')


def elapsed_ms(start):
    return round((time.monotonic() - start) * 1000)


def not_taken_line(config, action, refused=()):
    """Why a send stopped that wasn't taken for NOT_SENT_LIMIT."""
    kind = action['kind']
    if refused:
        return i18n.t('Your mail server isn’t taking mail for {} right now. Nothing was sent; tap Send again later.', ', '.join(refused))
    if kind in BROWSER_SENDS:
        return i18n.t('Your Machine’s browser stayed busy. Nothing was sent; tap Send again.')
    if kind in ('linear', 'doc_write', 'doc_reply', 'drive'):
        return i18n.t('It isn’t taking changes right now. Nothing was changed; try again later.')
    name = mailbox_name(config, action) if kind == 'email' else services.SERVICES[kind]['name']
    if name == 'Your mail server':
        return i18n.t('The mail server isn’t taking it right now. Nothing was sent; tap Send again later.')
    return i18n.t('{} isn’t taking it right now. Nothing was sent; tap Send again later.', name)


def queue_thread_snooze(db, action, job):
    """After a reply went out its thread leaves the inbox for a while, never past the to-do's deadline (hide_until)."""
    if not (action.get('snooze_days') and action.get('thread_id')):
        return
    row = db.execute('SELECT due,due_at FROM suggestions WHERE id=?', (job['suggestion_id'],)).fetchone()
    until = hide_until(action['snooze_days'], *(deadline_of(row, action) if row else ()))
    if until:
        db.execute("INSERT OR IGNORE INTO thread_snoozes(job_id,account_id,thread_id,until,status,created_at,updated_at) VALUES(?,?,?,?,'queued',?,?)",
                   (job['id'],action['account_id'],action['thread_id'],until,now(),now()))


def queue_delegate_wait(db, action, job, result):
    """A task handed to someone: once the message is sent, the card waits for their answer. It
    closes when they reply (settle_awaiting) and comes back after wait_days if not, sooner for its deadline (wait_return)."""
    if not action.get('delegate'):
        return
    row = db.execute('SELECT status,due,due_at FROM suggestions WHERE id=?', (job['suggestion_id'],)).fetchone()
    if not row or row['status'] != 'prepared':
        return
    if action['kind'] == 'slack':
        if not result.get('channel_id') or not result.get('user_id'):
            return
        watch = {'kind': 'slack.message', 'channel_id': result['channel_id'], 'user_id': result['user_id']}
    else:
        watch = {'kind': 'gmail.message', 'from': action['to'][0].lower(), 'thread_id': action.get('thread_id'), 'reply_to': job.get('rfc_message_id') or ''}
    watch.update(account_id=action['account_id'], since=now(), delegated=True, name=action.get('to_name') or action['to'][0])
    db.execute("UPDATE suggestions SET awaiting=?,snoozed_until=?,resume_status='prepared',undo_until=NULL WHERE id=?",
               (encoded(watch), wait_return(action['wait_days'], row['due'], row['due_at']), job['suggestion_id']))
    todo_moves.transition(db, job['suggestion_id'], todo_states.SNOOZED, 'sent_wait_reply')


def settle_doc_write(store, db, suggestion_id, job_id, action, url=None):
    """A doc made or changed after the owner's OK. With last:true the doc was the whole to-do: done, like a send.
    Otherwise something is left after it (a reply with its link, sharing it): the to-do stays open and carries on with
    that step (then, or what is left), drafted again for the owner's OK, never sent by itself (2026-10-30)."""
    made_now = doc_writes.made_by_itself(db.execute('SELECT approval_id FROM action_jobs WHERE id=?', (job_id,)).fetchone())
    if action.get('last') is True:
        if made_now:  # made while it was prepared (Store.make_new_docs): it stays open with the doc's link for the owner to look at
            return False
        return settle_sent(store, db, suggestion_id, job_id, next_actions.label(action), doc_writes.done(action))
    row = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    waited = preparation_state.waits_on(db, suggestion_id) == job_id  # what comes after it is queued already (after_doc.goes_on)
    if not row or row['status'] != ('accepted' if waited else 'prepared'):
        return False
    finished = {r[0] for r in db.execute("SELECT revision FROM action_jobs WHERE suggestion_id=? AND status IN ('sent','done')", (suggestion_id,))}
    if any(a['kind'] in next_actions.APPROVE_KINDS + next_actions.FINISH_KINDS and a['revision'] not in finished
           for a in next_actions.visible_actions(row['next_action'])):
        return False
    note = doc_writes.done(action)
    step = (f"{note}{' (' + url + ')' if url else ''}. Now: {action.get('then') or 'what is left of this to-do after the doc'}. "
            'Draft it for the owner to approve, never send it; save outcome done only when nothing is left.')
    body = NOTHING_SENT.sub('', row['body'] or '').strip() or row['body']
    stamp = now()
    decision_rows.write(db, 'sent:' + job_id, suggestion_id, 'update', note[:200], 'assistant', stamp, who=decision_rows.BY_RULE)
    decision_rows.write(db, 'after:' + job_id, suggestion_id, 'continue', step[:2000], 'assistant', stamp, who=decision_rows.BY_RULE)
    db.execute('UPDATE suggestions SET body=?,outcome=NULL,early=0,undo_until=NULL WHERE id=?', (body, suggestion_id))
    todo_moves.transition(db, suggestion_id, todo_states.ACCEPTED, 'doc_then_next', at=stamp)
    store.queue_preparation(db, suggestion_id, 'after:' + job_id)
    if waited and hasattr(db, 'queued_run'):
        db.queued_run = True  # it can start now
    return True


def active_work(db):
    """Work a restart or an update would cut off: agent jobs that run, sends under way, confirmed steps being worked on
    and preparations that started. Paused steps, blocked or queued preparations and finished work are not in it, nor a
    preparation that ended its turn and only waits for Slack: it carries on from the database."""
    found = {}
    for name, sql, args in (
            ('agent_jobs', 'SELECT id,suggestion_id,status FROM agent_jobs WHERE status IN (%s)', agent_jobs.ACTIVE),
            ('action_jobs', 'SELECT id,suggestion_id,status FROM action_jobs WHERE status IN (%s)', ACTION_WORKING),
            ('preparations', 'SELECT p.job_id id,p.suggestion_id,p.status FROM preparations p WHERE p.status IN (%s) AND NOT ' + preparation_state.RESTING, PREPARATION_WORKING)):
        try:
            rows = db.execute(sql % ','.join('?' for _ in args), args).fetchall()
        except sqlite3.OperationalError:  # a table this install doesn't have yet
            rows = []
        found[name] = [dict(zip(('id', 'suggestion_id', 'status'), tuple(r))) for r in rows]
    found['agent_jobs'] = agent_jobs.working(db, found['agent_jobs'])  # nor jobs whose worker is gone
    return found


class ActionRunsApp:
    ACTIONS = {}  # its actions are still App.action's own branches

    def in_talk(self):
        """Whether the owner is in a talk, on any device."""
        talk = getattr(self, '_talk', None)  # None: no talk since the start
        return bool(talk) and any(not talk.gone(found) for found in list(talk.open.values()))

    def delivery_worker(self):
        for _ in rounds(self.stop, 10):
            try:
                self.wear_wake_step()
            except Exception as error:  # the watch's robot never holds up a notification
                loop_failed(LOG, 'watch wakeup', error)
            try:
                if not self.config.get('delivery_enabled', False):
                    self.store.wake_snoozed()  # Later and scheduled checks also work without notifications.
                    continue
                self.feedback_prompt_step()
                deliver(self.store, self.config, self.in_talk)
                self.notify_step()
                ai_signin.step(self)  # a model sign-in that needs the owner: told once (phone, Telegram, email)
                source_stopped.step(self)  # a source only the owner can start again: told once, and once more after 3 days
                sequence_stops.step(self)  # LinkedIn sequences that stopped by themselves: the same, from their to-do
                silent_stops.step(self)  # reads that are off for days, a learned skill that went off, a phone or Mac not heard from
                self.digest_step()
                self.evening_step()
                app_clear_step(self.store, self.config)  # notifications on phones for what no longer waits
            except Exception as error:
                loop_failed(LOG, 'delivery', error)

    def action_step(self,transport=None,*,replies=None):
        started = time.monotonic()
        with self.store.connect() as db:
            if not replies:
                db.execute('BEGIN IMMEDIATE')
                cancel_ai_sends(db, ai_access.stamp())
                for candidate in db.execute("SELECT j.id,j.revision,j.suggestion_id,s.status,s.next_action FROM action_jobs j JOIN suggestions s ON s.id=j.suggestion_id WHERE j.status IN ('queued','blocked')").fetchall():
                    if not send_later.may_go(db,candidate['suggestion_id'],candidate['status'],candidate['id']) or not next_actions.selected(candidate['next_action'],candidate['revision']):
                        db.execute("UPDATE action_jobs SET status='cancelled',updated_at=? WHERE id=?",(now(),candidate['id']))
            job=None
            stamp = now()
            if replies:
                where = "j.status='queued' AND j.source IN ('dashboard','telegram','assistant')"
                args = ()
            else:
                where = "j.status IN ('queued','sending','uncertain') AND (j.retry_at IS NULL OR j.retry_at<=?)"
                args = (stamp,)
            candidates=db.execute("SELECT j.*, EXISTS(SELECT 1 FROM scheduled_sends s WHERE s.job_id=j.id AND s.approval_id=j.approval_id) scheduled "
                                  "FROM action_jobs j WHERE " + where + " ORDER BY j.created_at,j.rowid", args).fetchall()
            waiting, behind = False, set()  # behind: conversations whose earlier message is held, in the shared browser's lane
            for found in candidates:
                if replies is not None and found['status']=='queued':
                    lane = immediate_reply(found)
                    if lane != (replies or None):
                        continue
                if replies and found['retry_at'] and found['retry_at']>stamp:
                    if replies is True:  # a busy browser must not let the second reply pass the first
                        return 'waiting'
                    waiting = True
                    continue
                talk = conversation(found) if replies is True else None
                if talk in behind:
                    waiting = True
                    continue
                # Automated follow-ups in a row: the next from the same account waits its gap (follow_ups.SEND_GAP); another account's goes
                # A paused board or project: Send without asking and sends queued before the pause wait (follow_ups.paused_send)
                # Only on work days: Send without asking queued for a day off waits for the next work day (follow_ups.off_day_send)
                held=(follow_ups.held_until(db,found['id'],stamp) or follow_ups.paused_send(db,found['id'],stamp) or follow_ups.off_day_send(db,found['id'],stamp,self.follow_up_work(db))) if found['status']=='queued' else None
                if held:
                    if replies is True:behind.add(talk)  # looked at again each time: here a retry_at only ever means a busy browser
                    else:db.execute("UPDATE action_jobs SET retry_at=? WHERE id=? AND status='queued'",(held,found['id']))
                    waiting = True
                    continue
                job=found;break
            if not job:return 'waiting' if replies and waiting else None
            job=dict(job);action=json.loads(job['payload'])
        transport=transport or next_actions.ActionTransport(next_actions.EmailTransport(self.config,credential,gog_read),next_actions.LinkedInTransport(self.config),next_actions.SlackTransport(self.config,credential),next_actions.XTransport(self.config),next_actions.MergeTransport(self.config,restart_with_mirrors),self.whatsapp_transport(),intercom_transport(self.config),calendar_writes.CalendarTransport(self.config,credential,gog_read),docs_transport(self.config),next_actions.TelegramTransport(self.config),docs_write_transport(self.config),signal_send.SignalTransport(self.config),linear_transport(self.config),teams_transport(self.config),imessage_send.ImessageTransport(self.config),drive_transport(self.config))
        if job['status'] in ('sending','uncertain'):
            # Read outside a transaction. Positive Sent-mail identity recovers an
            # interrupted send; no-match/ambiguity never permits resending.
            try:result=transport.reconcile(action,job)
            except Exception:result={}
            if result.get('not_sent'):  # a restart cut off its wait, and its mirror never started it
                return self.not_taken(action, job, job['scheduled'], ACTION_RETRY_SECONDS, {'lock_wait_ms': 0})
            with self.store.connect() as db:
                if result.get('message_id'):
                    if db.execute("UPDATE action_jobs SET status='sent',message_id=?,error=NULL,updated_at=? WHERE id=? AND status IN ('sending','uncertain')",(result['message_id'],now(),job['id'])).rowcount and action['kind'] in VERIFIED_KINDS:
                        note_first(db,'first_verified_action',action['kind'])  # the provider confirmed it (first_cards_report)
                    action_effects.executed(db,job['id'],result)  # its receipt and effect key, as found
                    send_later.found_sent(db,job,now())
                    queue_thread_snooze(db,action,job);queue_delegate_wait(db,action,job,result);self.handoff_mail.sent(db,action,job,result)
                    if action['kind']=='doc_write':settle_doc_write(self.store,db,job['suggestion_id'],job['id'],action,result.get('url'))
                    elif action['kind']!='merge':settle_sent(self.store,db,job['suggestion_id'],job['id'],next_actions.label(action),calendar_writes.done(action) if action['kind']=='calendar' else doc_writes.done(action) if action['kind']=='doc_write' else linear_writes.done(action) if action['kind']=='linear' else drive_writes.done(action) if action['kind']=='drive' else None)
                    if action['kind']=='merge' and result.get('commit'):db.execute('INSERT OR IGNORE INTO merge_effects VALUES(?,?,?,?,?)',(job['id'],'merge',encoded(result),'pending',now()))
                    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(job['suggestion_id'],))
                elif result.get('rejected') and action['kind']=='doc_write':  # an Obsidian note changed before the app wrote it (obsidian_writes.outcome)
                    db.execute("UPDATE action_jobs SET status='failed',error=?,updated_at=?,retry_at=NULL WHERE id=? AND status IN ('sending','uncertain')",(doc_writes.failed(action,result['rejected']),now(),job['id']))
                    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(job['suggestion_id'],))
                else:
                    # Keep checking Sent mail, every five minutes for a day, then hourly.
                    wait=dt.timedelta(minutes=5 if dt.datetime.fromisoformat(job['created_at'])>dt.datetime.fromisoformat(now())-dt.timedelta(days=1) else 60)
                    # What was found stays: a later read that says nothing never takes back that it arrived, or what was off (its receipt in message_id)
                    db.execute("UPDATE action_jobs SET status='uncertain',error=CASE WHEN message_id IS NULL OR ?1 IS NOT NULL THEN ?2 ELSE error END,message_id=COALESCE(?1,message_id),retry_at=?3 WHERE id=?4 AND status IN ('sending','uncertain')",(result.get('found'),result.get('unclear') or ('I couldn’t confirm whether the fix was merged. I’m checking the code; I won’t merge it again.' if action['kind']=='merge' else linear_writes.UNCLEAR if action['kind']=='linear' else drive_writes.UNCLEAR if action['kind']=='drive' else doc_writes.unclear(action) if action['kind']=='doc_write' else 'I couldn’t confirm the calendar change. I’m checking the calendar; I won’t make it twice.' if action['kind']=='calendar' else 'I couldn’t confirm whether this X '+('reply' if action.get('reply_to') else 'message')+' was sent. I’m checking X; I won’t send it again.' if action['kind']=='x' else 'I couldn’t confirm whether this WhatsApp message was sent. I’m checking the chat; I won’t send it again.' if action['kind']=='whatsapp' else 'I couldn’t confirm whether this Telegram message was sent. I’m checking the chat; I won’t send it again.' if action['kind']=='telegram' else 'I couldn’t confirm whether this Signal message was sent. I’m checking the chat; I won’t send it again.' if action['kind']=='signal' else 'I couldn’t confirm whether this iMessage was sent. I won’t send it again.' if action['kind']=='imessage' else 'I couldn’t confirm whether this Teams message was sent. I’m checking the chat; I won’t send it again.' if action['kind']=='teams' else 'I couldn’t confirm whether this Intercom reply was sent. I’m checking the conversation; I won’t send it again.' if action['kind']=='intercom' else 'I couldn’t confirm whether this doc reply was posted. I’m checking the comment; I won’t post it again.' if action['kind']=='doc_reply' else 'I couldn’t confirm whether this '+('LinkedIn' if action['kind']=='linkedin' else 'Slack')+' message was sent. I’m checking the conversation; I won’t send it again.' if action['kind'] in ('linkedin','slack') else 'I couldn’t confirm whether this email was sent. I’m checking Sent mail; I won’t send it again.'),(dt.datetime.fromisoformat(now())+wait).isoformat(),job['id']))
            if result.get('message_id') and action['kind']=='merge':
                self.merge_effect(job,action,result,'merge',transport.pick(action) if hasattr(transport,'pick') else transport)
            if result.get('message_id'):self.sent_echo(action,job,result,transport)
            return
        timing = dict(preflight_ms=0, lock_wait_ms=0, send_ms=0, mirror_wait_ms=0)
        status = 'error'
        queue_ms = max(0, round((dt.datetime.fromisoformat(now()) - dt.datetime.fromisoformat(job['created_at'])).total_seconds()*1000)
                       - elapsed_ms(started))
        try:
            status = self.dispatch_action(transport, action, job, replies, timing)
            return status
        finally:
            if action['kind'] in SEND:
                LOG.info('chat send job=%s kind=%s queue_ms=%d preflight_ms=%d lock_wait_ms=%d send_ms=%d mirror_wait_ms=%d total_ms=%d outcome=%s',
                         job['id'], action['kind'], queue_ms, timing['preflight_ms'], timing['lock_wait_ms'], timing['send_ms'],
                         timing['mirror_wait_ms'], queue_ms + elapsed_ms(started), status)

    def whatsapp_transport(self):
        # Both lanes verify the same linked store. Keep successful auth checks across jobs, for this App only.
        if not hasattr(self, '_whatsapp_transport'):
            self._whatsapp_transport = next_actions.WhatsAppTransport(self.config, self.store)
        return self._whatsapp_transport

    def not_taken(self, action, job, scheduled, delay, timing, refused=()):
        """Nothing went, and it may go shortly: tried again after `delay`. Once it wasn't taken for NOT_SENT_LIMIT it stops, says
        so on the to-do and the owner hears of it once; their next Send starts over (its payload is new: no not_taken_since)."""
        with self.store.connect() as db:
            lock_wait = time.monotonic()
            db.execute('BEGIN IMMEDIATE')
            timing['lock_wait_ms'] += elapsed_ms(lock_wait)
            stamp = now()
            at = dt.datetime.fromisoformat(stamp)
            since = action.get('not_taken_since') or stamp
            mine = "WHERE id=? AND approval_id=? AND status IN ('queued','sending')"
            if at - dt.datetime.fromisoformat(since) < NOT_SENT_LIMIT:
                db.execute("UPDATE action_jobs SET status='queued',retry_at=?,updated_at=?,payload=? " + mine,
                           ((at + dt.timedelta(seconds=delay)).isoformat(), stamp, encoded({**action, 'not_taken_since': since}), job['id'], job['approval_id']))
                return 'waiting'
            reason = not_taken_line(self.config, action, refused)
            if db.execute("UPDATE action_jobs SET status='blocked',error=?,updated_at=?,retry_at=NULL " + mine,
                          (reason, stamp, job['id'], job['approval_id'])).rowcount:
                activity_log.note_block(db, job['id'], reason, stamp)
                if scheduled:
                    send_later.held(db, job['id'], stamp)
                else:
                    send_later.notice(db, job['suggestion_id'])
        return 'blocked'

    def dispatch_action(self, transport, action, job, replies, timing):
        scheduled=self.send_later_due(job)  # Send later: not over an hour after its time, and not before its conversation was read now
        if scheduled=='asked':return 'held'
        # The bundled LinkedIn reply command checks the exact approved thread and signed-in mailbox before its one write.
        # X checks its account switch and recipient in the same visit. Custom readers keep the original CLI contract.
        # Any send the owner just approved in the dashboard into a conversation goes this way: a reply window's and a
        # to-do's draft alike (the to-do's conversation_id is one of its own messages', next_actions.validate). A new
        # message to a profile and an X public reply keep preview then send.
        fast=transport.reply_sender(action) if (replies is True and job['source']=='dashboard' and hasattr(transport,'reply_sender')
                                                and action.get('conversation_id')) else None
        preflight = time.monotonic()
        approved = action_basis.ai_send(job['source'], job['approval_id'])
        pin = None
        try:
            unclear_send.look(transport, action, job, next_actions.LinkedInBusy)
            if approved:
                mail = transport.pick(action) if isinstance(transport, next_actions.ActionTransport) else transport
                mail.preflight(action, strict_signature=True)
                signature = mail.signature(action, mail.account(action), strict=True) if action.get('signature') else ''
                pin = ai_send.draft_pin(action) + ':' + ai_access.digest(signature)
            elif not fast:
                transport.preflight(action)
        except next_actions.LinkedInBusy:
            timing['preflight_ms'] = elapsed_ms(preflight)
            # The shared browser is in use: wait, nothing was sent and the approval stands.
            return self.not_taken(action, job, scheduled, REPLY_RETRY_SECONDS if replies is True else ACTION_RETRY_SECONDS, timing)
        except intercom_send.AlreadyThere as there:
            # The owner's new try of an unconfirmed send found the earlier one in the conversation: that is its receipt.
            # Nothing goes again, and the next step settles it as any found send (reconcile).
            with self.store.connect() as db:
                db.execute("UPDATE action_jobs SET status='uncertain',error=?,message_id=?,retry_at=NULL,updated_at=? WHERE id=? AND approval_id=? AND status='queued'",(str(there),there.found,now(),job['id'],job['approval_id']))
                db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(job['suggestion_id'],))
            return 'uncertain'
        except unclear_send.MayBeThere:  # nothing goes yet: the to-do says it may be there, and the checks go on meanwhile
            with self.store.connect() as db:
                stamp=now()
                if db.execute("UPDATE action_jobs SET status='uncertain',error=?,payload=?,retry_at=?,updated_at=? WHERE id=? AND approval_id=? AND status='queued'",
                              (unclear_send.MAYBE,encoded({**action,'asked_again':True}),(dt.datetime.fromisoformat(stamp)+dt.timedelta(minutes=5)).isoformat(),stamp,job['id'],job['approval_id'])).rowcount:
                    send_later.failed(db,job['id'],stamp)
                    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(job['suggestion_id'],))
            return 'uncertain'
        except Exception as error:
            timing['preflight_ms'] = elapsed_ms(preflight)
            if scheduled and not isinstance(error,ValueError):
                with self.store.connect() as db:send_later.wait_unread(db,scheduled,now())
                return 'waiting'
            reason=str(error) if isinstance(error,ValueError) else 'The fix could not be checked. Nothing was merged.' if action['kind']=='merge' else 'The doc could not be checked. Nothing was changed.' if action['kind']=='doc_write' else 'Linear could not be checked. Nothing was changed.' if action['kind']=='linear' else drive_writes.UNREACHED if action['kind']=='drive' else 'The calendar could not be checked. Nothing was changed.' if action['kind']=='calendar' else ({'linkedin':'LinkedIn','slack':'Slack','x':'X','whatsapp':'WhatsApp','telegram':'Telegram','signal':'Signal','imessage':'Messages','intercom':'Intercom','teams':'Teams','doc_reply':'The doc'}.get(action['kind'],mailbox_name(self.config,action))+' could not be checked. Nothing was sent.')
            if approved:
                reason += ' ' + ai_send.REVIEW
            with self.store.connect() as db:
                stamp=now()
                if db.execute("UPDATE action_jobs SET status='blocked',error=?,updated_at=? WHERE id=? AND approval_id=? AND status='queued'",(reason,stamp,job['id'],job['approval_id'])).rowcount:
                    activity_log.note_block(db,job['id'],reason,stamp)  # Activity keeps the block as history (machine/runs/activity_log.py)
                    send_later.held(db,job['id'],stamp)
                    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(job['suggestion_id'],))
            return 'blocked'
        else:
            timing['preflight_ms'] = elapsed_ms(preflight)
        if scheduled and not self.send_later_recheck(scheduled):return 'held'
        # The thread read again right before it goes: anything new since the draft holds it (machine/people/follow_ups.py). A follow-up
        # reads it fresh too; any other reply the owner approved checks what was collected (reply_since)
        recheck=self.follow_up_recheck(job,action)
        with self.store.connect() as db:
            lock_wait = time.monotonic()
            db.execute('BEGIN IMMEDIATE')
            timing['lock_wait_ms'] = elapsed_ms(lock_wait)
            current=db.execute("SELECT j.status,s.status suggestion_status,s.next_action,s.account_ids,s.area FROM action_jobs j JOIN suggestions s ON s.id=j.suggestion_id WHERE j.id=? AND j.approval_id=?",(job['id'],job['approval_id'])).fetchone()
            if not current or current['status']!='queued':return 'skipped'
            latest = next_actions.selected(current['next_action'], job['revision'])
            if not send_later.may_go(db,job['suggestion_id'],current['suggestion_status'],job['id']) or not latest:
                db.execute("UPDATE action_jobs SET status='cancelled' WHERE id=?",(job['id'],));return 'skipped'
            if approved:
                connection = db.execute('SELECT * FROM ai_connections WHERE id=?', (job['source'][3:],)).fetchone()
                if not ai_access.send_granted(dict(connection) if connection else None) or connection['area'] not in ai_send.allowed_areas(self, current, action):
                    cancel_queued_send(db, job, now())
                    return 'skipped'
                if pin != (action_basis.read(job['basis']) or {}).get('pin') or ai_send.draft_pin(latest) != ai_send.draft_pin(action):
                    db.execute("UPDATE action_jobs SET status='blocked',error=?,updated_at=? WHERE id=?",
                               (ai_send.CHANGED + ' ' + ai_send.REVIEW, now(), job['id']))
                    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?', (job['suggestion_id'],))
                    return 'blocked'
            if scheduled and not self.send_later_admit(db,job):return 'held'
            if recheck and recheck[0]=='bounced':
                follow_ups.hold_bounced(db,job,current['next_action'],recheck[1],now())
                send_later.held(db,job['id'],now())
                follow_ups.settle(db,now(),self.follow_up_mine())  # no working address: the draft stops ("Email bounced")
                db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(job['suggestion_id'],))
                return 'held'
            if recheck and recheck[0]:
                follow_ups.hold(db,job['id'],job['suggestion_id'],recheck[0],recheck[1],now())
                send_later.held(db,job['id'],now())
                follow_ups.settle(db,now(),self.follow_up_mine())  # a reply ends the round; the owner's own send counts as this one
                db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(job['suggestion_id'],))
                return 'held'
            if recheck:follow_ups.unhold(db,job['id'])
            # Commit admission before the one write. Later cancellation cannot recall
            # an admitted message, and restart/repeated clicks only reconcile it.
            if action['kind'] in ('whatsapp', 'intercom'):
                action.setdefault('proof', {})[action['kind'] + '_dispatched_at'] = now()
            held=follow_ups.held_until(db,job['id'],now())
            if held:
                if replies is not True:db.execute('UPDATE action_jobs SET retry_at=? WHERE id=?',(held,job['id']))
                return 'waiting'
            # X may still be restoring the account when the other worker checks for interrupted sends.
            recovery_delay=90
            if action['kind']=='x':
                recovery_delay=next_actions.XTransport.TIMEOUT+30
            elif action['kind']=='whatsapp':
                recovery_delay=WHATSAPP_SEND_TIMEOUT+30
            elif action['kind']=='intercom' and action.get('attachments'):
                recovery_delay=next_actions.IntercomTransport.FILE_WAIT+30
            elif action['kind']=='email' and action.get('attachments'):
                recovery_delay=next_actions.EmailTransport.FILE_WAIT+30
            elif action['kind']=='signal':
                recovery_delay=signal_send.SignalTransport.WAIT+30
            elif action['kind']=='imessage':
                recovery_delay=imessage_send.ImessageTransport.WAIT+30
            elif action['kind']=='telegram':
                recovery_delay=next_actions.TelegramTransport.WAIT+30
            elif action['kind']=='drive':
                recovery_delay=drive_writes.DriveTransport.WAIT+30
            db.execute("UPDATE action_jobs SET status='sending',updated_at=?,retry_at=? WHERE id=?",(now(),(dt.datetime.fromisoformat(now())+dt.timedelta(seconds=recovery_delay)).isoformat(),job['id']))
            follow_ups.going_out(db,job['id'],now())  # claimed with the send: the next follow-up from this account waits, also after a restart
            if action.get('proof'):db.execute('UPDATE action_jobs SET payload=? WHERE id=?',(encoded(action),job['id']))
        @contextmanager
        def mirror_wait():
            began = time.monotonic()
            try:
                yield
            finally:
                timing['mirror_wait_ms'] = elapsed_ms(began)

        def keep_id(message_id):  # the Message-ID it goes out with, on the job before it goes: reconcile looks for that one
            with self.store.connect() as db:
                db.execute('UPDATE action_jobs SET rfc_message_id=? WHERE id=?',(message_id,job['id']))

        dispatched=time.monotonic()
        try:
            if fast:
                result = fast(action, job)
            elif isinstance(transport, next_actions.ActionTransport):
                result = transport.send(action, job, mirror_wait=mirror_wait(), keep_id=keep_id)
            else:
                result = transport.send(action, job)
        except Exception:result={}
        finally:timing['send_ms'] = elapsed_ms(dispatched) - timing['mirror_wait_ms']
        if approved and result.get('not_sent'):
            with self.store.connect() as db:
                reason = 'Nothing was sent. ' + ai_send.REVIEW
                db.execute("UPDATE action_jobs SET status='blocked',error=?,updated_at=?,retry_at=NULL WHERE id=?",
                           (reason, now(), job['id']))
                activity_log.note_block(db, job['id'], reason, now())
                db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?', (job['suggestion_id'],))
            return 'blocked'
        if result.get('not_sent'):
            delay = WHATSAPP_RETRY_SECONDS if action['kind'] == 'whatsapp' else REPLY_RETRY_SECONDS if replies is True else ACTION_RETRY_SECONDS
            return self.not_taken(action, job, scheduled, delay, timing, result.get('refused') or ())
        with self.store.connect() as db:
            lock_wait = time.monotonic()
            db.execute('BEGIN IMMEDIATE')
            timing['lock_wait_ms'] += elapsed_ms(lock_wait)
            status='sent' if result.get('message_id') else 'failed' if result.get('rejected') else 'uncertain'
            what,where={'linkedin':('this LinkedIn message','LinkedIn'),'slack':('this Slack message','Slack'),'x':('this X '+('reply' if action.get('reply_to') else 'message'),'X'),'whatsapp':('this WhatsApp message','WhatsApp'),'telegram':('this Telegram message','Telegram'),'signal':('this Signal message','Signal'),'imessage':('this iMessage','Messages'),'intercom':('this Intercom reply','Intercom'),'teams':('this Teams message','Teams'),'doc_reply':('this doc reply','The doc')}.get(action['kind'],('this email',mailbox_name(self.config,action)))
            error={'sent':None,'failed':f"Last attempt failed: {where} refused {what} (error {result.get('rejected')}). Nothing was sent; change it or try again.",
                   'uncertain':f'I couldn’t confirm whether {what} was sent. I won’t resend it.'}[status]
            if result.get('refused'):  # the addresses an Other email mailbox's server turned down (smtp_mail.deliver)
                error=i18n.t('Last attempt failed: your mail server refused {}. Nothing was sent; change the recipients or try again.',', '.join(result['refused']))
            if action['kind']=='imessage' and status=='failed':
                error=imessage_send.said(result.get('rejected'))
            if action['kind']=='intercom' and status!='sent':  # a file it refused, or a reply there without it
                error=result.get('reason') or result.get('unclear') or error
            if action['kind']=='doc_write':
                error={'sent':None,'failed':doc_writes.failed(action,result.get('rejected'),result.get('reason')),'uncertain':doc_writes.unclear(action)}[status]
            if action['kind']=='linear':
                error={'sent':None,'failed':f"Last attempt failed: Linear refused it (error {result.get('rejected')}). Nothing was changed; try again or change it.",
                       'uncertain':linear_writes.UNCLEAR}[status]
            if action['kind']=='drive':
                error={'sent':None,'failed':drive_writes.failed(action,result.get('rejected'),result.get('reason')),'uncertain':drive_writes.UNCLEAR}[status]
            if action['kind']=='calendar':
                error={'sent':None,'failed':result.get('reason') or f"Last attempt failed: Google Calendar refused it (error {result.get('rejected')}). Nothing was changed; try again or change it.",
                       'uncertain':'I couldn’t confirm the calendar change. I’m checking the calendar; I won’t make it twice.'}[status]
            if action['kind']=='merge':
                error={'sent':' '.join(note for note in ('Pushing it failed; push it yourself.' if result.get('pushed') is False else
                                                           'Kept on this machine, not pushed upstream: push it or open a pull request if you want to share it.' if result.get('held')=='auto' else
                                                           'Not pushed: earlier changes here aren’t upstream yet, so push them together when you’re ready.' if result.get('held')=='unshared' else '',
                                                           '' if result.get('restarted') else 'Restart The Machine to use it.') if note) or None,
                       'failed':'The fix no longer applies to the running code. Nothing was merged; tap Change to redo it.',
                       'uncertain':'I couldn’t confirm whether the fix was merged. I won’t merge it again.'}[status]
            # Only a successful send, not a reconciliation against chat history, supplies the server acknowledgment.
            ack = whatsapp_delivery.ack_key(action['account_id'], result.get('message_id')) if action['kind']=='whatsapp' else None
            db.execute('UPDATE action_jobs SET status=?,message_id=?,error=?,updated_at=?,retry_at=?,rfc_message_id=COALESCE(?,rfc_message_id),whatsapp_ack=? WHERE id=?',
                (status,result.get('message_id') or result.get('found'),error,now(),None if status=='failed' else (dt.datetime.fromisoformat(now())+dt.timedelta(minutes=5)).isoformat(),
                 result.get('rfc_message_id') if status=='sent' else None,ack,job['id']))
            if status=='sent':
                if action['kind'] in VERIFIED_KINDS:note_first(db,'first_verified_action',action['kind'])  # the provider accepted it (first_cards_report)
                action_effects.executed(db,job['id'],result)  # its receipt and effect key, as the provider gave them
                queue_thread_snooze(db,action,job);queue_delegate_wait(db,action,job,result);self.handoff_mail.sent(db,action,job,result)
                if action['kind']=='doc_write':settle_doc_write(self.store,db,job['suggestion_id'],job['id'],action,result.get('url'))
                elif action['kind']!='merge':settle_sent(self.store,db,job['suggestion_id'],job['id'],next_actions.label(action),calendar_writes.done(action) if action['kind']=='calendar' else doc_writes.done(action) if action['kind']=='doc_write' else linear_writes.done(action) if action['kind']=='linear' else drive_writes.done(action) if action['kind']=='drive' else None)
            if status!='sent':send_later.failed(db,job['id'],now())
            if status=='sent' and action['kind']=='merge' and result.get('commit'):db.execute('INSERT OR IGNORE INTO merge_effects VALUES(?,?,?,?,?)',(job['id'],'merge',encoded(result),'pending',now()))
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(job['suggestion_id'],))
        if status=='sent' and action['kind']=='merge':
            self.merge_effect(job,action,result,'merge',transport.pick(action) if hasattr(transport,'pick') else transport)
        if status=='sent':self.sent_echo(action,job,result,transport)
        return status

    def sent_echo(self,action,job,result,transport=None):
        """A message that went out kept as its conversation's own at once (machine/store/sent_echo.py); never in the way of the send."""
        try:sent_echo.keep(self.store,self.config,action,job,result)
        except Exception as error:loop_failed(LOG,'sent message',error)
        if action['kind']=='calendar' and not action.get('google_calendar'):  # one that isn't connected here is nowhere here
            change=transport.pick(action) if hasattr(transport,'pick') else transport
            self.calendar_keep(action['account_id'],str(result['message_id']).removeprefix('calendar:'),action['op']=='delete',change if hasattr(change,'event') else None)
        if action.get('owed_unsure'):self._owed_due=True
        if action.get('reply_todo'):
            self._handled_due=True
            if hasattr(self, 'stop'):
                try:self.handled_step(replies_only=True)
                except Exception as error:loop_failed(LOG,'linked reply check',error)

    def merge_effect(self,job,action,receipt,operation,merge):
        """Durable receipt precedes optional effects; recovery never repeats a Git mutation."""
        if not hasattr(merge,'complete'):return
        with self.store.connect() as db:
            db.execute('INSERT INTO merge_effects VALUES(?,?,?,?,?) ON CONFLICT(action_id,operation) DO NOTHING',
                       (job['id'],operation,encoded(receipt),'pending',now()))
        with self.store.connect() as db:
            saved=db.execute('SELECT receipt,status FROM merge_effects WHERE action_id=? AND operation=?',(job['id'],operation)).fetchone()
        if saved['status']=='done':return
        receipt=json.loads(saved['receipt'])
        result=merge.complete(action,receipt,operation)
        with self.store.connect() as db:
            db.execute("UPDATE merge_effects SET status='done',receipt=?,updated_at=? WHERE action_id=? AND operation=?",(encoded({**receipt,**result}),now(),job['id'],operation))
            redone=parked_redo(db,job['suggestion_id']) if operation=='merge' else None
        if redone:parked_fixes.drop(next_actions.app_dir(self.config),redone['commit'])  # its redo is in: the set-aside fix goes
        # Both the Git outcome and push bookkeeping are durable BEFORE restart is requested.
        result['restarted']=bool(result.get('activation_ready') and merge.restart and merge.restart())
        notes=[]
        if result.get('pushed') is False:notes.append('Pushing it failed; push it yourself.')
        elif result.get('held')=='auto':notes.append('Kept on this machine, not pushed upstream: push it or open a pull request if you want to share it.')
        elif result.get('held')=='unshared':notes.append('Not pushed: earlier changes here aren’t upstream yet, so push them together when you’re ready.')
        if not result.get('restarted'):notes.append('Restart The Machine to use '+('the previous code.' if operation=='undo' else 'it.'))
        with self.store.connect() as db:
            db.execute("UPDATE merge_effects SET receipt=?,updated_at=? WHERE action_id=? AND operation=?",(encoded({**receipt,**result}),now(),job['id'],operation))
            prior=(job.get('error') or 'Merge undone.') if operation=='undo' else None
            if operation=='undo' and result.get('restarted'):prior+=' The Machine restarts on the previous code.'
            db.execute('UPDATE action_jobs SET error=? WHERE id=?',(' '.join(([prior] if prior else [])+notes) or None,job['id']))
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(job['suggestion_id'],))

    def merge_effect_step(self):
        with self.store.connect() as db:
            row=db.execute("SELECT j.*,e.operation,e.receipt FROM merge_effects e JOIN action_jobs j ON j.id=e.action_id WHERE e.status='pending' LIMIT 1").fetchone()
        if row:
            job=dict(row);self.merge_effect(job,json.loads(job['payload']),json.loads(job['receipt']),job['operation'],next_actions.MergeTransport(self.config,restart_with_mirrors))

    @cached_property
    def reply_wakes(self):
        """One event per lane, also for Apps constructed without __init__."""
        return {lane: threading.Event() for lane in (True, *SEND_LANES)}

    def wake_approved_reply(self, suggestion_id, revision, approval_id):
        """After commit, use the same lane as the worker for this exact approval."""
        with self.store.connect() as db:
            job = db.execute("""SELECT j.payload, j.source,
                       EXISTS(SELECT 1 FROM scheduled_sends s WHERE s.job_id=j.id AND s.approval_id=j.approval_id) scheduled
                       FROM action_jobs j WHERE j.suggestion_id=? AND j.revision=? AND j.approval_id=? AND j.status='queued'""",
                             (suggestion_id, revision, approval_id)).fetchone()
        lane = immediate_reply(job) if job else None
        if lane is not None:
            self.reply_wakes[lane].set()

    def wake_replies(self):
        """Wake every lane for shutdown."""
        for wake in self.reply_wakes.values():
            wake.set()

    def reply_worker(self, lane=True):
        """Wake after approval commits, then drain the lane. A slow provider cannot hold up other channels."""
        wake = self.reply_wakes[lane]
        while not self.stop.is_set():
            wake.clear()
            state = None
            try:
                while not self.stop.is_set() and (state := self.action_step(replies=lane)) in ('sent','failed','blocked','uncertain','held','skipped'):
                    pass
            except Exception as error:
                loop_failed(LOG,'approved reply',error)
                state = 'waiting'
            if not self.stop.is_set():
                wake.wait(REPLY_RETRY_SECONDS if state=='waiting' else None)

    def action_worker(self):
        """Sends what the owner approved. Everything that reads and checks runs beside it (follow_worker), so a long
        check never keeps an approved message waiting."""
        for _ in rounds(self.stop, 3):
            try:self.send_later_step()  # before the outbox: what is due joins it, what was answered is taken back
            except Exception as error:loop_failed(LOG,'send later',error)
            try:self.action_step(replies=False)
            except Exception as error:loop_failed(LOG,'approved action',error)
            try:self.undo_step()
            except Exception as error:LOG.error('undo merge error=%s',type(error).__name__)
            try:self.merge_effect_step()
            except Exception as error:LOG.error('merge effects error=%s',type(error).__name__)
            try:self.thread_snooze_step()
            except Exception as error:LOG.error('thread snooze error=%s',type(error).__name__)
            try:self.archive_step()  # the mail of a finished to-do, out of the inbox or back (archive_on_done)
            except Exception as error:LOG.error('mail archive error=%s',type(error).__name__)

    def follow_worker(self):
        """Follows up on promises, to-dos and what was sent, one check after the other. What it approves by a rule goes to the outbox, never out from here."""
        promised = owed = styled = followed = handled = held = 0
        cpu = StepCpu('follow')
        for _ in rounds(self.stop, 3):
            cpu.begin()
            if self.__dict__.get('_owed_due') or time.monotonic() - owed >= 60:
                owed = time.monotonic()
                try:
                    with cpu.step('owed'):self.owed_step()
                except Exception as error:loop_failed(LOG,'owed check',error)
            if time.monotonic() - held >= 10:
                held = time.monotonic()
                try:
                    with cpu.step('held'):self.held_step()  # a run's save held for Slack's reads lands once they are in (handled_check.py)
                except Exception as error:loop_failed(LOG,'held save',error)
            if time.monotonic() - promised >= 60:
                promised = time.monotonic()
                try:
                    with cpu.step('promise'):self.promise_step()
                except Exception as error:loop_failed(LOG,'promise check',error)
            checking = getattr(self, '_handled_thread', None)
            if not (checking and checking.is_alive()) and (self.__dict__.pop('_handled_due', False) or time.monotonic() - handled >= 300):
                try:
                    with cpu.step('handled'):self.handled_step()  # open to-dos newer messages show done already (handled_check.py)
                except Exception as error:LOG.error('handled check error=%s',type(error).__name__)
            if time.monotonic() - handled >= 300:
                handled = time.monotonic()
                try:
                    with cpu.step('done_elsewhere'):self.done_elsewhere_step()  # to-dos marked done in the last day: what the owner did elsewhere (done_elsewhere.py)
                except Exception as error:LOG.error('done elsewhere error=%s',type(error).__name__)
            if time.monotonic() - styled >= 600:
                styled = time.monotonic()
                try:
                    with cpu.step('style'):self.style_step()
                except Exception as error:LOG.error('style learning error=%s',type(error).__name__)
            elif self.__dict__.pop('_look_further_due', False):finding_steps.soon(self)  # older messages just came in, or the Graph knows them now
            elif self.__dict__.get('briefing_first') and self.background_gap():
                try:
                    with cpu.step('briefing'):self.meeting_prep_step()  # a briefing waited for the gap between background turns: it is open
                except Exception as error:
                    self.briefing_first = False
                    LOG.warning('meeting prep step error=%s',type(error).__name__)
            if time.monotonic() - followed >= 300:
                followed = time.monotonic()
                try:
                    with cpu.step('bounce'):self.bounce_step()  # before follow-ups: a bounced address gets none by email
                except Exception as error:LOG.error('bounce check error=%s',type(error).__name__)
                try:
                    with cpu.step('follow_up'):self.follow_up_step()
                except Exception as error:LOG.error('follow-up error=%s',type(error).__name__)

    def undo_step(self,merge=None):
        """Undo merged fixes: the owner's Undo, or a fix merged by itself that misbehaves."""
        for suggestion_id,reason in self.store.misbehaving_merges():
            self.store.undo_merge(suggestion_id,'auto-undo:'+uuid.uuid4().hex,'assistant',reason)
        with self.store.connect() as db:
            job=db.execute("SELECT * FROM action_jobs WHERE status='undoing' ORDER BY updated_at LIMIT 1").fetchone()
        if not job:return
        merge=merge or next_actions.MergeTransport(self.config,restart_with_mirrors)
        try:
            result=merge.revert(json.loads(job['payload']))
            note=job['error'] or 'Merge undone.'
            status='undone'
        except ValueError as error:
            note,status=str(error),'sent'
        with self.store.connect() as db:
            # A failed undo leaves the fix merged and says why; the card keeps its Undo.
            db.execute('UPDATE action_jobs SET status=?,error=? WHERE id=?',(status,note,job['id']))
            if status=='undone' and result.get('commit'):db.execute('INSERT OR IGNORE INTO merge_effects VALUES(?,?,?,?,?)',(job['id'],'undo',encoded(result),'pending',now()))
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(job['suggestion_id'],))
        if status=='undone':self.merge_effect(dict(job),json.loads(job['payload']),result,'undo',merge)
        return status

    def stop_stale_runs(self, runner, limit=5):
        """Canceled, replaced or finished runs live on in their Gateway session until stopped. Stop and
        confirm each exact old run; only work in that same session or card waits for it. One round at a time: the
        Browser view's Stop starts one at once, beside the worker's."""
        with self.__dict__.setdefault('stale_lock', threading.Lock()):
            self._stop_stale_runs(runner, limit)

    def _stop_stale_runs(self, runner, limit):
        with self.store.connect() as db:
            stale=db.execute("""SELECT r.*,p.status prep_status,p.error prep_error,p.reason prep_reason,p.updated_at prep_updated
                FROM preparation_runs r LEFT JOIN preparations p ON p.job_id=r.job_id
                WHERE r.finished_at IS NULL AND (p.job_id IS NULL OR p.status NOT IN ('starting','running'))
                AND (r.retry_at IS NULL OR r.retry_at<=?) ORDER BY r.started_at LIMIT ?""",(now(),limit)).fetchall()
        for run in stale:
            if run['job_id'] in self.prep_in_hand():
                continue  # its start is on its way to the Gateway (prep_starts.py): stopped once that is settled
            # Its own result or blocker is saved (not replaced, canceled or timed out): the run normally ends by itself
            # seconds later. Read how it ended; stop it only when it is still going after PREPARATION_SETTLE_SECONDS.
            # Also one whose preparation was canceled after its blocker was saved (reason kept: settle_ahead before it kept
            # the blocker): that run finished by itself too, so it is never stopped and recorded as lost. And one whose
            # place is taken already (a doc made right after its save, the owner's next message): its row is gone, what
            # it saved is on the run itself (preparation_state.note_saved).
            replaced=run['prep_status'] is None
            saved=bool(run['saved_at']) or run['prep_status'] in ('done','blocked') or run['prep_status']=='cancelled' and bool((run['prep_reason'] or '').strip())
            if saved and run['prep_error'] not in ('completion_unconfirmed','stopped'):  # stopped: the chat's Stop, at once
                outcome=runner({'action':'status','job_id':run['job_id'],'session_job_id':run['session_job_id']})
                if outcome.get('status') in preparation_state.TERMINAL:
                    with self.store.connect() as db:
                        db.execute('UPDATE preparation_runs SET status=?,finished_at=? WHERE job_id=? AND finished_at IS NULL',(outcome['status'],now(),run['job_id']))
                    self.run_timed(run['job_id'],outcome['status'])
                    continue
                settled=dt.datetime.fromisoformat(run['prep_updated'] or run['saved_at'] or run['started_at'])
                if (dt.datetime.fromisoformat(now())-settled).total_seconds()<(PREPARATION_SETTLE_REPLACED_SECONDS if replaced else PREPARATION_SETTLE_SECONDS):
                    with self.store.connect() as db:
                        db.execute('UPDATE preparation_runs SET retry_at=? WHERE job_id=?',((dt.datetime.fromisoformat(now())+dt.timedelta(seconds=5 if replaced else 10)).isoformat(),run['job_id']))
                    continue
            outcome=runner({'action':'stop','job_id':run['job_id'],'session_job_id':run['session_job_id']})
            if outcome.get('status')=='lost':  # nothing was running any more: how it ended, when the Gateway still knows
                ended=runner({'action':'status','job_id':run['job_id'],'session_job_id':run['session_job_id']})
                if ended.get('status') in preparation_state.TERMINAL:
                    outcome=ended
            with self.store.connect() as db:
                if outcome.get('status') not in preparation_state.TERMINAL:
                    db.execute('UPDATE preparation_runs SET retry_at=? WHERE job_id=?',((dt.datetime.fromisoformat(now())+dt.timedelta(minutes=1)).isoformat(),run['job_id']))
                    continue
                db.execute('UPDATE preparation_runs SET status=?,finished_at=? WHERE job_id=?',(outcome['status'],now(),run['job_id']))
                # A run that timed out without confirmation gets its automatic retry once it has really ended, after the
                # backoff, while the to-do has one left (preparation_state.retry_left). Not on a to-do waiting for the
                # owner (a prepared-ahead one settle_ahead sent out): their Try again starts it.
                job=db.execute(f"""SELECT * FROM preparations WHERE job_id=? AND status='blocked' AND error='completion_unconfirmed'
                    AND suggestion_id IN (SELECT id FROM suggestions WHERE status IN {todo_states.sql(todo_states.PREPARING)})""",(run['job_id'],)).fetchone()
                retried=job and preparation_state.retry_left(job) and db.execute("""UPDATE preparations SET job_id=?,status='queued',reason=NULL,details=NULL,
                    retry_at=?,updated_at=?,auto_retries=auto_retries+1,retries_spent=retries_spent+1,started_at=NULL WHERE job_id=? AND status='blocked'""",
                    (uuid.uuid4().hex,(dt.datetime.fromisoformat(now())+dt.timedelta(seconds=preparation_state.retry_delay(job))).isoformat(),now(),run['job_id'])).rowcount
                if retried:
                    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(run['suggestion_id'],))
