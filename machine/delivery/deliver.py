"""Delivering to-dos: deliver and deliver_one (the message for each new or changed to-do, edited in place), the
uncertain sends it settles (reconcile_uncertain), and the Fleet's pushes. Moved out of assistant.py as is."""
import datetime as dt
import json
import sqlite3
import subprocess
import uuid

from machine.agents import jobs as agent_jobs
from machine.fleet import core as fleet
import i18n
import next_actions
from machine.cards import card, card_draft, controls, delivery_time
from machine.dashboard_link import dashboard_link
from machine.config import LOG
from machine.delivery.push import first_result, hand_says, hold_mail, push_notify, push_reach, push_send, reply_waits, result_lead, shown_as_reminder
from machine.delivery import first_todo, hand, telegram_bot
from machine.delivery.telegram import DeliveryNotSent, telegram
from machine.owner_error import OwnerError
from machine.text import code_text, encoded
from machine.store import ahead_hold, telegram_said
from machine.store.first_look import note_first_todo_told
from machine.telegram_cache import read_cache
from machine import feature_flags, notify
from machine.todos import still_needed
from timeutil import in_hours, is_work_day, local_tz, now
from machine import todo_kinds, todo_states
import timeutil


def refresh_card(db, suggestion_id):
    """Edit the copy already delivered to Telegram; don't queue a new notification."""
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))


def fleet_push(store, config, rows, sender=None):
    """Phone notification for Fleet questions waiting for the owner: who asks and what, nothing of the owner's."""
    subscriptions, phones = push_reach(store, config)
    if not subscriptions and not phones:
        return []
    return push_send(store, config, subscriptions, fleet.push_payload(rows, dashboard_link(config)), 'fleet=' + rows[0]['id'], sender, kind='result', wake='fleet')


def fleet_notice_push(store, config, view, sender=None):
    """Phone notification for a Fleet notice (a seat request, someone joined or left, a server started)."""
    subscriptions, phones = push_reach(store, config)
    if not subscriptions and not phones:
        return []
    return push_send(store, config, subscriptions, fleet.notice_push(view, dashboard_link(config)), 'fleet=' + view['id'], sender, kind='result', wake='fleet')


def cached_card_ids(config, suggestion_id, since):
    """Bot cards for this suggestion in the owner chat, from OpenClaw's own Telegram cache."""
    callback = f'assistant:{suggestion_id}:'
    found = []
    with read_cache(config, timeout=2) as native:
        for value, in native.execute("SELECT value_json FROM plugin_state_entries WHERE plugin_id='telegram' "
                                     "AND namespace='telegram.message-cache' AND (instr(value_json,?)>0 OR instr(value_json,?)>0 OR instr(value_json,?)>0 OR instr(value_json,?)>0)",
                                     (callback,'#card='+suggestion_id,'#chat='+suggestion_id,'#result='+suggestion_id)):  # #chat=, #result= in notices sent before
            message = json.loads(value).get('sourceMessage', {})
            if (str(message.get('chat', {}).get('id')) == config.get('telegram_owner') and message.get('from', {}).get('is_bot')
                    and message.get('message_id') and (message.get('date') or 0) >= since):
                found.append(int(message['message_id']))
    return found


# Sent by us without OpenClaw, and no answer: its cache has nothing of it, so never proof that it didn't arrive. Not sent again
UNKNOWN_DIRECT = 'direct_outcome_unknown'


def reconcile_uncertain(store, config, grace_minutes=30):
    """An unknown send outcome (e.g. Telegram network trouble outlasting the helper's
    timeout) must not silence a card forever. Confirm it from the cached bot message
    carrying this suggestion's buttons; if none appears within the grace period, the
    send did not happen, so queue it again."""
    current = timeutil.clock()
    known = (lambda i: f'web-{i}') if telegram_bot.own(config) else str  # another bot's number, from before The Machine had its own
    with store.connect() as db:
        rows = db.execute("SELECT suggestion_id,updated_at,send_kind,message_id,notification_message_id,previous_message_ids "
                          "FROM deliveries WHERE status='uncertain' AND coalesce(error,'')!=? AND updated_at<?",
                          (UNKNOWN_DIRECT, (current - dt.timedelta(minutes=2)).isoformat(),)).fetchall()
    for row in rows:
        attempted = dt.datetime.fromisoformat(row['updated_at'])
        notice=row['send_kind']=='notice'
        try:
            excluded={str(row['message_id']),str(row['notification_message_id']), *map(str,json.loads(row['previous_message_ids']))}
            ids = [i for i in cached_card_ids(config, row['suggestion_id'], (attempted - dt.timedelta(minutes=5)).timestamp())
                   if str(i) not in excluded]
        except (sqlite3.Error, OSError, ValueError):
            continue  # cache unavailable: keep holding rather than risk a duplicate
        if not ids and current - attempted < dt.timedelta(minutes=grace_minutes):
            continue
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            latest = db.execute("SELECT s.status FROM deliveries d JOIN suggestions s ON s.id=d.suggestion_id "
                                "WHERE d.suggestion_id=? AND d.status='uncertain' AND d.updated_at=?",
                                (row['suggestion_id'], row['updated_at'])).fetchone()
            if not latest:
                continue
            if ids:
                if notice:
                    db.execute("UPDATE deliveries SET status='sent',notification_message_id=?,error=NULL,reminder=0,updated_at=? WHERE suggestion_id=? AND status='uncertain'",
                               (known(max(ids)),now(),row['suggestion_id']))
                    notify.reached(db, row['suggestion_id'], 'telegram')
                    LOG.info('delivery suggestion=%s reconciled=notice_sent',row['suggestion_id'])
                    continue
                previous = json.loads(row['previous_message_ids'])
                if row['message_id'] and row['message_id'] not in previous:
                    previous.append(row['message_id'])
                db.execute("UPDATE deliveries SET status='sent',message_id=?,previous_message_ids=?,error=NULL,needs_edit=1,updated_at=? "
                           "WHERE suggestion_id=? AND status='uncertain'", (known(max(ids)), encoded(previous), now(), row['suggestion_id']))
                notify.reached(db, row['suggestion_id'], 'telegram')
                LOG.info('delivery suggestion=%s reconciled=sent', row['suggestion_id'])
            else:
                if latest['status'] in todo_states.OPEN_NOT_SNOOZED:
                    # Not in the chat: it was never delivered. An earlier card exists, so this is a reminder. Its push
                    # went: the error stays, so it is known as a retry (deliver_one).
                    db.execute("UPDATE deliveries SET status='queued',reminder=?,error=CASE WHEN pushed_at IS NULL THEN NULL ELSE error END,updated_at=? WHERE suggestion_id=? AND status='uncertain'",
                               (1 if row['message_id'] else 0, now(), row['suggestion_id']))
                    LOG.info('delivery suggestion=%s reconciled=requeued', row['suggestion_id'])
                else:
                    db.execute("UPDATE deliveries SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status='uncertain'",
                               (now(), row['suggestion_id']))


# An owner step this close before a ping (written instructions, then their receipt) means that ping answered them: seen
PING_ANSWERED = dt.timedelta(minutes=5)


def unseen_ping(db, row):
    """A newer result for a to-do whose last notification the owner hasn't seen yet: no dashboard touched since it went
    (notify.last_seen), and no step of theirs on it since (or just before it, so the ping answered that step). Such a
    result updates the to-do in place, silently; it notifies again only once they saw the earlier one. A snooze
    coming back always notifies: that is what it was for."""
    if not row.get('message_id') or not row.get('last_notified_at') or not (
            row.get('status') == 'prepared' or row.get('preparation_status') == 'blocked'):
        return False
    try:
        pinged = dt.datetime.fromisoformat(row['last_notified_at'])
    except (TypeError, ValueError):
        return False
    if pinged.tzinfo is None:
        pinged = pinged.replace(tzinfo=dt.timezone.utc)
    if notify.last_seen() >= pinged.timestamp():
        return False
    touches = still_needed.NOT_TOUCHES
    return not db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND created_at>=? AND (choice='snooze' OR source NOT IN (SELECT value FROM json_each(?))) LIMIT 1",
                          (row['id'], (pinged - PING_ANSWERED).isoformat(), json.dumps(touches))).fetchone()


def deliver(store, config, talking=lambda: False):
    # Owner approved grouped delivery. Bounded batches avoid a notification flood.
    for _ in range(max(1, min(10, int(config.get('delivery_batch_size', 5))))):
        if not deliver_one(store, config, edit_cards=(_ == 0), talking=talking):
            break


def why_now(row, today):
    """What makes a to-do's notification unable to wait (notify.calm_reason), or '' when it can wait for the dashboard
    and the morning summary: 'urgent', 'due' (due by `today`, the owner's local ISO date), 'signin' (its run needs the
    owner to sign in), 'reply' (a reply someone waits for is drafted and ready to send) or 'reminder' (a snooze or a
    wait coming back at the time it was set for)."""
    if row.get('urgent'):
        return 'urgent'
    if row.get('due') and str(row['due'])[:10] <= today:
        return 'due'
    if (row.get('preparation_browser') or {}).get('signin_url'):
        return 'signin'
    if notify.kind_of(row) == 'reminder':
        return 'reminder'
    return 'reply' if reply_waits(row) else ''


FEEDBACK_COLUMN ="(SELECT feedback FROM decisions f WHERE f.suggestion_id=s.id AND f.feedback!='' AND NOT EXISTS (SELECT 1 FROM decision_annotations a WHERE a.decision_id=f.id) ORDER BY f.rowid DESC LIMIT 1) requested_feedback"


# A to-do as its buttons read it (machine/cards.controls): its run's state and the owner's last note on it
CARD_COLUMNS = ('p.status preparation_status,p.reason preparation_reason,p.error preparation_error,p.provider_wait preparation_provider_wait,p.questions preparation_questions,'
                '(SELECT choice FROM decisions WHERE id=p.decision_id) preparation_cause,' + FEEDBACK_COLUMN)
EDIT_ROWS = ('SELECT s.*,d.message_id,d.edit_failures,'+CARD_COLUMNS+' FROM suggestions s '
             'JOIN deliveries d ON s.id=d.suggestion_id LEFT JOIN preparations p ON s.id=p.suggestion_id '
             'WHERE d.needs_edit=1 AND d.message_id IS NOT NULL')
QUEUED = (" FROM deliveries d JOIN suggestions s ON s.id=d.suggestion_id WHERE d.status='queued' "
          "AND (d.error IS NULL OR d.updated_at<?) AND ((s.status='pending' AND s.handled_hint IS NULL) "
          f"OR (d.reminder=1 AND s.status IN {todo_states.sql(todo_states.TAKEN_ON)} AND s.handled_hint IS NULL "
          "AND coalesce(json_extract(s.outcome,'$.state'),'') NOT IN ('already_done','waiting'))) "
          "AND ((d.reminder=1 AND s.early=0) OR s.deliver_after IS NULL OR s.deliver_after<=?) "
          "AND (? IS NULL OR d.suggestion_id IN (SELECT value FROM json_each(?)))")
BUT_HANDS = ' AND d.suggestion_id IS NOT ?'  # he may still raise his hand for this one (hand.waiting)
INTERRUPTED = "WHERE status='sending' AND updated_at<?"
CLAIM_ROW = ('SELECT s.*,d.reminder,d.message_id,d.previous_message_ids,d.last_notified_at,d.pushed_at,d.error delivery_error,'
             'd.needs_edit,d.edit_failures,' + CARD_COLUMNS +
             ' FROM deliveries d JOIN suggestions s ON s.id=d.suggestion_id LEFT JOIN preparations p ON p.suggestion_id=s.id '
             'WHERE d.suggestion_id=?')
# The same for to-dos by id (a json list as its one parameter), for a connected AI's card (machine.app.ai_access.ai_apps_meta)
CARD_ROWS = ('SELECT s.*,'+CARD_COLUMNS+' FROM suggestions s LEFT JOIN preparations p ON s.id=p.suggestion_id '
             'WHERE s.id IN (SELECT value FROM json_each(?))')


def shown_rows(db, query):
    """query with its preparation status as the to-do shows it: not Stuck while a job handed off after it works on it
    (agent_jobs.shown_preparation), the same on Telegram as on the card."""
    return query.replace('p.status preparation_status', agent_jobs.shown_preparation(db, card='s.id') + ' preparation_status', 1)


def keep_shown(db, config, row, message_id, receipt=None):
    """Telegram took this text for that message: the draft it shows in full ('' for none), for refuse_unseen. Nothing for a
    receipt of our own (telegram_request, with Telegram off): that message still shows what it did."""
    if str((receipt or {}).get('messageId') or '').startswith('web-'):
        return
    shown = card_draft(row) if dashboard_link(config) else None
    kept = json.loads(db.execute('SELECT shown_drafts FROM deliveries WHERE suggestion_id=?', (row['id'],)).fetchone()[0])
    kept[str(message_id)] = shown['action']['revision'] if shown and shown['full'] else ''
    db.execute('UPDATE deliveries SET shown_drafts=? WHERE suggestion_id=?', (encoded(kept), row['id']))


def refuse_unseen(db, suggestion_id, revision, message_id):
    """Stop a Send tapped under a Telegram message whose text shows another draft than the one it would send. A step The
    Machine prepares itself (Prepare next step) sends nothing."""
    sent = db.execute('SELECT d.message_id,d.shown_drafts,d.needs_edit,s.next_action FROM deliveries d JOIN suggestions s ON s.id=d.suggestion_id WHERE d.suggestion_id=?', (suggestion_id,)).fetchone()
    if sent and (next_actions.selected(sent['next_action'], revision) or {}).get('kind') == 'prepare':
        return
    kept = json.loads(sent['shown_drafts']) if sent else {}
    # A message from before this was kept shows the draft as it is now only when no edit is waiting
    if not sent or (kept[message_id] != revision if message_id in kept else message_id != str(sent['message_id']) or sent['needs_edit']):
        raise OwnerError('This message showed an earlier version of the draft. Read the draft in the updated message or in The Machine, then send it there.')


def deliver_mail(store, config, row, status, telegram_id, silenced):
    """The email for a to-do's notification, held before its push goes (hold_mail), or left out: its Telegram message
    arrived (telegram_id; one that arrived without a buzz because a dashboard was open, `silenced`, doesn't count:
    nobody may be at it). A Telegram message that failed (status) holds one too, once."""
    if status == 'sent' and telegram_id and not telegram_id.startswith('web-') and not silenced:
        with store.connect() as db:
            notify.reached(db, row['id'], 'telegram')
        return
    work = any(a['id'] in json.loads(row.get('account_ids') or '[]') and str(a.get('boundary') or '').startswith('work:') for a in config.get('accounts', []))
    ready = (row['_result_notice'] or first_result(row)) and row['status'] == 'prepared'
    lead = row.get('_lead', 'Ready')
    title = code_text(row['title'])
    title = (i18n.t(lead + ': {}', title) if lead else title) if ready else i18n.t('Reminder: {}', title) if shown_as_reminder(row) and not row['_result_notice'] else title
    hold_mail(store, config, notify.kind_of(row), title, 'suggestion:' + row['id'], work, why=row['_why'], once=status != 'sent' or bool(row['_pushed']))


def delivery_disposition(db, row, config, edit_cards):
    """Whether this notification updates quietly, waits for work hours or an edit, or can go now."""
    if row['reminder'] and (unseen_ping(db, row) or ahead_hold.quiet(db, row)):
        return 'quiet', None
    if not row['reminder'] or (not row['message_id'] and row.get('early')):
        work = row.get('area') != 'personal' and any(
            a['id'] in json.loads(row['account_ids']) and a.get('boundary', '').startswith('work:') for a in config.get('accounts', []))
        held = delivery_time('now', work=work, urgent=bool(row.get('urgent')))
        if held:
            return 'held', held
    notice = (row['reminder'] and row['message_id'] and (row['status'] == 'prepared' or row.get('preparation_status') == 'blocked')
              and config.get('dashboard_host'))
    if notice and edit_cards and row['needs_edit'] and (row['edit_failures'] or 0) < 3:
        return 'edit', None
    return ('notice' if notice else 'card'), None


def edit_card(store, config, row):
    """One to-do's message brought up to date: its text and its buttons together."""
    root = dashboard_link(config)
    try:
        with store.connect() as db:
            row.update(store.suggestion_result(row,db))
        receipt=telegram(config,row,'edit',row['message_id'])
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            keep_shown(db, config, row, row['message_id'], receipt)
            # Clear only if the card still renders the same: a concurrent change to
            # preparation status/reason or snooze time must get its own edit.
            current = db.execute(shown_rows(db, EDIT_ROWS) + ' AND s.id=?', (row['id'],)).fetchone()
            current=dict(current) if current else None
            if current:current.update(store.suggestion_result(current,db))
            same = current and card(current) == card(row) and controls(current, root) == controls(row, root) and current['requested_feedback']==row['requested_feedback']
            # Changed meanwhile, or an edit for a tap went between (redraw): once more
            db.execute('UPDATE deliveries SET needs_edit=?,edit_failures=0,edit_retry_at=NULL,updated_at=? WHERE suggestion_id=?',
                       (0 if same else 1, now(), row['id']))
    except (subprocess.TimeoutExpired,ValueError):
        # e.g. the owner deleted the message. Back off (1 min doubling to 6 h)
        # instead of spawning node every 10 seconds forever.
        failures = row.get('edit_failures', 0) + 1
        retry = timeutil.clock() + dt.timedelta(minutes=min(2 ** (failures - 1), 360))
        with store.connect() as db:
            db.execute('UPDATE deliveries SET edit_failures=?,edit_retry_at=? WHERE suggestion_id=?',
                       (failures, retry.isoformat(), row['id']))


def redraw(store, config, suggestion_id):
    """edit_card at once, for a tap on that message."""
    with store.connect() as db:
        db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?', (suggestion_id,))
        row = db.execute(shown_rows(db, EDIT_ROWS) + ' AND s.id=?', (suggestion_id,)).fetchone()
    if row:
        edit_card(store, config, dict(row))


MOVED = 40  # to-dos, at most, whose message in the bot of before gets a link: the newest
THEIRS = "message_id GLOB '[0-9]*' AND (? IS NULL OR suggestion_id IN (SELECT value FROM json_each(?)))"
WORTH_A_LINK = (f'UPDATE deliveries SET needs_edit=1 WHERE {THEIRS} AND (updated_at>=? OR suggestion_id IN '
                f'(SELECT id FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN)}))')
THEIR_ROWS = EDIT_ROWS + " AND d.message_id GLOB '[0-9]*' AND (? IS NULL OR d.suggestion_id IN (SELECT value FROM json_each(?))) ORDER BY d.updated_at DESC LIMIT ?"
LET_GO = f"UPDATE deliveries SET message_id='web-'||message_id,notification_message_id=NULL,previous_message_ids='[]',needs_edit=0 WHERE {THEIRS}"


def bot_changed(db, since, only=None):
    """To-dos come from another bot from now on: the messages of the one before are no longer theirs. Returns the rows (as EDIT_ROWS) of
    those whose message there is worth a link. only: these to-dos (ids), and no others."""
    these = None if only is None else json.dumps([str(i) for i in only])
    db.execute(WORTH_A_LINK, (these, these, since))
    rows = [dict(r) for r in db.execute(shown_rows(db, THEIR_ROWS), (these, these, MOVED))]
    db.execute(LET_GO, (these, these))
    return rows


def link_only(store, config, row):
    """That message in the bot of before (config has telegram_bot.BEFORE), with a link in place of its buttons."""
    with store.connect() as db:
        row.update(store.suggestion_result(row, db))
    telegram(config, row, 'edit', row['message_id'])


def raise_hand(db, config, row, local, told_there, talking):
    """hand.before for this to-do's notification. Work the owner asked for may also raise a hand when it could have waited for the
    morning summary (calm_reason's 'later'): every other reason to stay quiet still counts."""
    day, calm = local.date().isoformat(), row['_calm'] == 'later'
    asked = calm and hand.asked(db, row['id']) and not notify.calm_reason(db, 'asked', is_work_day(local), day)
    goes = (not row['_calm'] or asked) and not (row['_quiet'] or row['_silent'] or row['_push_silent'] or row['_pushed'] or told_there) \
        and not notify.active() and 'desktop' in notify.push_to(db, notify.kind_of(row))
    return hand.before(db, row, goes=goes, calm=calm, said=goes and hand_says(db, config, row), day=day, talking=talking)


def deliver_one(store, config, edit_cards=True, talking=lambda: False):
    # talking: whether the owner is in a talk (hand.before)
    # One existing OpenClaw bot, never a second getUpdates consumer.
    root = dashboard_link(config)
    store.wake_snoozed()
    if edit_cards:
        reconcile_uncertain(store, config)
    with store.connect() as db:
        edits = [dict(r) for r in db.execute(shown_rows(db, EDIT_ROWS) + ' AND (d.edit_retry_at IS NULL OR d.edit_retry_at<=?)', (now(),))] if edit_cards else []
    for row in edits:
        if telegram_bot.resting():
            break  # the bot can't be reached just now: the rest goes with a later round, and the other notifications go on
        edit_card(store, config, row)
    with store.connect() as db:
        asked = telegram_said.asked_for(db)
    only = None if in_hours(timeutil.clock(local_tz())) else json.dumps(asked)
    if only == '[]':
        return  # quiet outside the owner's hours (work_hours.start–end), but for what they just asked for in the bot
    with store.connect() as db:
        seen = db.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0]
        awaiting = [store.awaiting_due(db, delegated) for delegated in (False, True)]
    if any(awaiting):
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            store.settle_awaiting(db, awaiting)
    with store.connect() as db:
        interrupted_at = (timeutil.clock() - dt.timedelta(minutes=3)).isoformat()
        interrupted = [r[0] for r in db.execute('SELECT suggestion_id FROM deliveries ' + INTERRUPTED, (interrupted_at,))]
        hands = feature_flags.on(config, hand.FLAG) and feature_flags.on(config, 'main_chat')
        eligible = ((timeutil.clock() - dt.timedelta(minutes=1)).isoformat(), now(), only, only, hand.waiting(db) if hands else None)
        picked = db.execute('SELECT d.suggestion_id' + QUEUED + BUT_HANDS + ' ORDER BY d.reminder DESC,s.created_at LIMIT 1', eligible).fetchone()
        if picked and edit_cards and config.get('dashboard_host') and db.execute(
                'SELECT 1 FROM deliveries WHERE suggestion_id=? AND reminder=1 AND message_id IS NOT NULL '
                'AND needs_edit=1 AND coalesce(edit_failures,0)<3', (picked[0],)).fetchone():
            candidate = db.execute(shown_rows(db, CLAIM_ROW), (picked[0],)).fetchone()
            if candidate is None or delivery_disposition(db, dict(candidate), config, edit_cards)[0] == 'edit':
                picked = None
        if not interrupted and not picked:
            return
        db.execute('BEGIN IMMEDIATE')
        # A crash/timeout after sending may have delivered. Never blindly resend.
        for sid in interrupted:
            db.execute("UPDATE deliveries SET status='uncertain',error=CASE WHEN error=? THEN error ELSE 'interrupted_delivery' END " + INTERRUPTED + ' AND suggestion_id=?',
                       (UNKNOWN_DIRECT, interrupted_at, sid))
        if not picked:
            return
        sid = picked[0]
        # The unary + keeps SQLite from choosing the status index over the selected delivery's key.
        if not db.execute('SELECT 1' + QUEUED.replace("d.status='queued'", "+d.status='queued'", 1) + BUT_HANDS +
                          ' AND d.suggestion_id=?', (*eligible, sid)).fetchone():
            return  # canceled, snoozed, or claimed while we waited for the lock
        # The reply it waits for may have come in since the look above: no nudge then
        answered = [store.awaiting_due(db, delegated, sid, after=seen) for delegated in (False, True)]
        if any(answered):
            store.settle_awaiting(db, answered)
            return
        row = dict(db.execute(shown_rows(db, CLAIM_ROW), (sid,)).fetchone())
        # Its push went already, with a Telegram message that failed: queued with that error it is tried again, and only
        # Telegram is. A new notification about the to-do clears the error.
        row['_pushed'] = row['pushed_at'] if row['delivery_error'] else None
        row['_first'] = not row['message_id']  # never delivered before: its notification is no reminder (push.first_result)
        disposition, held = delivery_disposition(db, row, config, edit_cards)
        if disposition == 'quiet':
            # A rerun's newer result while the earlier notification is still unseen, or a draft that waited (ahead_hold.py):
            # the card is edited, no new ping
            db.execute("UPDATE deliveries SET status='sent',reminder=0,error=NULL,needs_edit=1,updated_at=? WHERE suggestion_id=?", (now(), row['id']))
            LOG.info('delivery suggestion=%s quiet=unseen', row['id'])
            return True
        # Enforce at delivery too: the last work day's queued work may catch up on a day off.
        # Owner-selected snoozes/preparations are reminders and keep their timing. A to-do The Machine prepared by
        # itself (early) before its first delivery is no reminder: like any new to-do it waits for a work day, unless
        # urgent (its send time already holds, the query above).
        if disposition == 'held':
            db.execute('UPDATE suggestions SET deliver_after=? WHERE id=?',(held,row['id']))
            return
        # Keep one full card: a Ready notice waits for the edit, or for three failed edits.
        if disposition == 'edit':
            return
        row.update(store.suggestion_result(row,db))
        row['_result_notice'] = disposition == 'notice'
        row['_lead']=result_lead(db,row)  # "Ready" only when something waits for the owner's review
        # A batch (morning digest, several snoozes coming back at 09:00) buzzes once: only
        # the first card in a three-minute window notifies, the rest arrive silently.
        # An automated follow-up (machine/people/follow_ups.py: drafted on The Machine's own schedule) never pings: no buzz, no push, no
        # email. Its draft waits quietly in the list and the morning digest for the owner's Send. It doesn't count as
        # a ping either, so it never silences a real one.
        # A quiet kind's to-do (todo_kinds.py: a routine template's cleanup, the Daily digest, Subscriptions and trials) is
        # quiet the same way: it waits in the list and the morning summary.
        row['_quiet']=bool(db.execute("SELECT 1 FROM follow_up_cards WHERE suggestion_id=? AND state='open'",(row['id'],)).fetchone()) or \
            todo_kinds.quiet(db,row['id'])
        window=(row['id'],(dt.datetime.fromisoformat(now())-dt.timedelta(minutes=3)).isoformat())
        row['_silent']=row['_quiet'] or bool(db.execute("SELECT 1 FROM deliveries WHERE suggestion_id!=? AND last_notified_at>? "
            "AND NOT EXISTS (SELECT 1 FROM follow_up_cards f WHERE f.suggestion_id=deliveries.suggestion_id AND f.state='open') LIMIT 1",window).fetchone())
        # The phone buzzed for one whose Telegram message failed: this one's push is silent, its Telegram message isn't
        row['_push_silent']=row['_silent'] or bool(db.execute('SELECT 1 FROM deliveries WHERE suggestion_id!=? AND pushed_at>?',window).fetchone())
        # Calm (notify.calm_reason): only what can't wait buzzes. The rest arrives quietly (the dashboard, a silent
        # Telegram card) and waits for the morning summary: no push, no waiting email. A quiet one is no ping: it
        # doesn't stamp last_notified_at, so it never silences a real one nor counts as an unseen ping.
        local=timeutil.clock(local_tz())
        row['_why']=why_now(row,local.date().isoformat()) or ('' if row['_quiet'] else first_todo.why(db,row))
        row['_calm']=notify.calm_reason(db,row['_why'],is_work_day(local),local.date().isoformat())
        raised = hands and raise_hand(db, config, row, local, row['id'] in asked, talking)
        if raised == 'wait':
            return True
        if raised:  # instead of the notification: nothing else buzzes, and it counts as one
            row.update(_hand=True, _why=row['_why'] or 'asked', _calm='', _silent=True)
            notify.count_push(db, local.date().isoformat())
        if row['_calm']:
            row['_silent']=True
        elif row['_why']=='first':
            row['_silent']=row['_push_silent']=True  # shown, without a sound
            note_first_todo_told(db)
        db.execute("UPDATE deliveries SET status='sending',error=?,send_kind=?,pushed_at=?,updated_at=? WHERE suggestion_id=?",  # error: how it goes out, if it is cut off here and the way changes
                   (UNKNOWN_DIRECT if telegram_bot.direct(config) else None, 'notice' if row['_result_notice'] else 'card',row['_pushed'],now(), row['id']))
    status, message_id, error, silenced = 'uncertain', None, None, False
    try:
        with store.connect() as db:
            current = db.execute('SELECT status,snoozed_until FROM suggestions WHERE id=?',(row['id'],)).fetchone()
            if current['status'] != row['status'] or current['snoozed_until']:
                db.execute("UPDATE deliveries SET status='cancelled',reminder=0 WHERE suggestion_id=? AND status='sending'",(row['id'],))
                return
        with store.connect() as db:
            on_telegram = row['id'] in asked or notify.allowed(db, notify.kind_of(row), 'telegram')
        if notify.active():
            row['_silent'] = row['_push_silent'] = silenced = True  # the owner is at the dashboard: Telegram arrives without a buzz, and no push goes
        # Off for this kind in Settings, Notifications: a local receipt, as when Telegram is off (the dashboard has it).
        receipt = telegram(config,row,'send') if on_telegram else {'messageId': 'web-' + uuid.uuid4().hex[:12]}
        message_id = receipt.get('messageId') or receipt.get('message_id')
        if message_id:
            status = 'sent'
        else:
            error = 'missing_delivery_receipt'
    except DeliveryNotSent as failure:
        status, error = 'queued', str(failure)
    except (subprocess.TimeoutExpired, ValueError):
        error = UNKNOWN_DIRECT if telegram_bot.direct(config) else 'delivery_outcome_unknown'
    told_there = status == 'sent' and row['id'] in asked and feature_flags.on(config, 'main_chat')  # asked for in Telegram, and it is there: once is enough
    push = not row['_quiet'] and not row['_calm'] and not row['_pushed'] and not told_there and not row.get('_hand')
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        # Kept before the push goes, with the failure it belongs to: however often Telegram is tried, it goes once
        pushed = None if status == 'sent' else now() if row.get('_hand') or push and notify.allowed(db, notify.kind_of(row), 'push') else row['_pushed']
        db.execute('UPDATE deliveries SET pushed_at=? WHERE suggestion_id=?', (pushed, row['id']))
        if row['_result_notice']:
            current=db.execute(shown_rows(db, EDIT_ROWS).replace('WHERE d.needs_edit=1 AND','WHERE')+' AND s.id=?',(row['id'],)).fetchone()
            newer_result=bool(current and (current['body']!=row['body'] or current['preparation_reason']!=row['preparation_reason']
                              or current['requested_feedback']!=row['requested_feedback'])
                              and (current['status']=='prepared' or current['preparation_status']=='blocked'))
            db.execute('''UPDATE deliveries SET status=?,notification_message_id=coalesce(?,notification_message_id),error=?,
                updated_at=?,last_notified_at=CASE WHEN ? THEN ? ELSE last_notified_at END,reminder=? WHERE suggestion_id=?''',
                ('queued' if status=='sent' and newer_result else status,str(message_id) if message_id else None,error,
                 now(),status=='sent' and not row['_calm'],now(),1 if newer_result else 0 if status=='sent' else row['reminder'],row['id']))
        else:
            previous = json.loads(row['previous_message_ids'])
            if message_id and row['message_id'] and row['message_id'] not in previous:
                previous.append(row['message_id'])
            db.execute('UPDATE deliveries SET status=?,message_id=?,previous_message_ids=?,error=?,updated_at=?,last_notified_at=CASE WHEN ? THEN ? ELSE last_notified_at END,reminder=? WHERE suggestion_id=?',
                       (status,str(message_id) if message_id else row['message_id'],encoded(previous),error,now(),status != 'queued' and not row['_calm'],now(),row['reminder'] if status == 'queued' else 0,row['id']))
            if message_id:
                keep_shown(db, config, row, message_id, receipt)
                # A decision made while this send was in flight could not mark the (not yet
                # known) message for editing; the fresh card would keep stale buttons.
                sent = db.execute(shown_rows(db, EDIT_ROWS).replace('WHERE d.needs_edit=1 AND', 'WHERE') + ' AND s.id=?', (row['id'],)).fetchone()
                sent=dict(sent) if sent else None
                if sent:sent.update(store.suggestion_result(sent,db))
                if sent and (card(sent) != card(row) or controls(sent, root) != controls(row, root) or sent['requested_feedback']!=row['requested_feedback']):
                    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?', (row['id'],))
                if sent and row['status']=='instructions' and sent['status'] in (todo_states.INSTRUCTIONS, todo_states.PREPARED) and (
                        sent['status']=='prepared' or sent['requested_feedback']!=row['requested_feedback']):
                    # The result/new request arrived during its receipt send. Keep
                    # its distinct notification intent instead of losing it here.
                    db.execute("UPDATE deliveries SET status='queued',reminder=1,error=NULL WHERE suggestion_id=?",(row['id'],))
    # Optional phone delivery must never delay committing a known Telegram receipt, nor wait for one: a Telegram message
    # that failed, or whose outcome isn't known, leaves the push as it is. A batch buzzes once (_silent), but every card
    # of it reaches the phone, as it reaches Telegram.
    if not row['_quiet'] and not row['_calm']:
        try:
            if not row.get('_hand') or row['_why'] in notify.ON_A_COMPUTER:
                deliver_mail(store, config, row, status, str(message_id or ''), silenced or bool(row.get('_hand')))
        except Exception as failure:LOG.warning('mail hold error=%s', type(failure).__name__)
        try:
            if push:push_notify(store, config, {**row, '_silent': row['_push_silent']})
        except Exception as failure:LOG.warning('push error=%s', type(failure).__name__)
    quiet = ' quiet=' + row['_calm'] if row['_calm'] else ''  # why no push or email went (notify.calm_reason)
    if row['_result_notice']:
        LOG.info('delivery suggestion=%s notice=1 status=%s error=%s%s',row['id'],status,error,quiet)
    else:
        LOG.info('delivery suggestion=%s reminder=%d status=%s error=%s%s', row['id'], row['reminder'] or 0, status, error, quiet)
    return status == 'sent'
