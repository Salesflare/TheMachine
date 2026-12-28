"""The Machine's own to-dos, a Store mixin: changes an update set aside (machine/setup/parked_fixes.py) and problems in the
computer's own logs (machine/system_logs.py), a changed bridge the nightly update could not put in
(machine/bridge_wait.py) and a backup that keeps failing (machine/backup_watch.py). Each goes through machine_card, which
writes it; one about something that is over closes itself (close_by_itself). Do it on one from the logs runs only its one safe fix (machine_fix), never an AI run. Redo it on a fix an update set aside (parked_redo)
starts the usual self-fix run from that commit, merged only through the usual Merge fix checks."""
import datetime as dt
import hashlib
import json

from machine.sources import ms_graph
from machine.setup import parked_fixes
from machine import backup_watch, bridge_wait
from machine import system_logs
from machine.learning import alert_rules
from machine import update_watch
from machine.sources.gateway import reply_evidence, telegram_request_key
from timeutil import now
from machine import table_names, todo_states
from machine.store import decision_rows, row_sides, todo_moves

# A sign-in from before a newer feature (machine/app/reconnect_asks.py): its to-do's signal, one per account and ask
RECONNECT_KIND = 'machine.reconnect_ask'
# A changed bridge the nightly update could not put in (machine/bridge_wait.py): an update's note like a set-aside fix,
# shown and sourced the same way (no Redo it: its signal names no commit), told apart by its source_id
BRIDGE_KIND, BRIDGE_SOURCE = 'machine.parked_fix', 'bridge-wait:'
# The nightly update failed or the Machine is behind (machine/update_watch.py): an update's note too, one per stretch,
# keyed by when it was last current
UPDATE_KIND, UPDATE_SOURCE = 'machine.parked_fix', 'update:'
# The built-in backup made nothing for days (machine/backup_watch.py): the same kind of note, one per stretch
BACKUP_KIND, BACKUP_SOURCE = 'machine.parked_fix', 'backup:'
# LinkedIn sequences that stopped by themselves (machine/app/sequence_stops.py): one per reason and account
SEQUENCE_KIND = 'machine.sequence_stop'
RECONNECT_SOURCES = {'microsoft': 'outlook'}  # a sign-in's source under + Add, which a self-hosted Machine's Reconnect redoes


def sequence_cards(db):
    """The open to-dos about LinkedIn sequences that stopped: [{id, title, body, status, renamed, why, account}]."""
    out = []
    for r in db.execute("SELECT s.id,s.title,s.body,s.status,s.title_source,e.metadata,e.account_id FROM suggestions s JOIN events e "
                        "ON e.id=json_extract(s.event_ids,'$[0]') "
                        f"WHERE s.origin='machine' AND e.kind=? AND s.status IN {todo_states.sql(todo_states.OPEN)}", (SEQUENCE_KIND,)).fetchall():
        out.append({'id': r['id'], 'title': r['title'], 'body': r['body'], 'status': r['status'], 'renamed': r['title_source'] == 'user',
                    'why': json.loads(r['metadata'] or '{}').get('why'), 'account': r['account_id']})
    return out


def reconnect_source(account, ask):
    return f'reconnect:{ask}:{account}'


def reconnect_lead(db, suggestion_id):
    """{provider, email, account, source} of an open reconnect to-do, which its Reconnect opens the sign-in of, else
    None. A hosted Machine's dashboard opens `provider`'s sign-in under + Add; a self-hosted one (no account page) signs
    in its `source` again, the way its Connections card's Reconnect does."""
    row = db.execute("SELECT e.metadata,e.account_id FROM suggestions s JOIN events e ON e.id=json_extract(s.event_ids,'$[0]') "
                     "WHERE s.id=? AND s.origin='machine' AND e.kind=?", (suggestion_id, RECONNECT_KIND)).fetchone()
    try:
        meta = json.loads(row['metadata'] or '{}') if row else {}
    except ValueError:
        return None
    if not isinstance(meta, dict) or not meta.get('provider'):
        return None
    return {'provider': meta['provider'], 'email': meta.get('email') or '', 'account': row['account_id'] or '',
            'source': RECONNECT_SOURCES.get(meta['provider'], meta['provider'])}


def reconnect_reword(db, suggestion_id, title, body):
    """An open reconnect to-do's words, made again to fit what reconnecting brings now (reconnect_asks.reword)."""
    db.execute(f"UPDATE suggestions SET title=?,body=? WHERE id=? AND status IN {todo_states.sql(todo_states.NOT_STARTED)}", (title[:90], body[:699], suggestion_id))


def clash_now(db, suggestion_id, body, starts_at, ours):
    """An open calendar clash to-do says when its overlap begins now, and closes by itself when its event begins now. Only
    while its text is still ours(text): never over words of the owner's or of a run."""
    row = db.execute(f"SELECT body,expires_at FROM suggestions WHERE id=? AND status IN {todo_states.sql(todo_states.OPEN)}", (suggestion_id,)).fetchone()
    if row and row['body'] != body and ours(row['body'] or ''):
        db.execute('UPDATE suggestions SET body=? WHERE id=?', (body, suggestion_id))
    if row and row['expires_at'] and row['expires_at'] != starts_at:
        db.execute('UPDATE suggestions SET expires_at=? WHERE id=? AND expired_at IS NULL', (starts_at, suggestion_id))


def reconnected(db, account, ask, at):
    """The account's reconnect to-do, if open, closes itself as done: its sign-in has what it asked for now."""
    for row in db.execute("SELECT s.id FROM suggestions s JOIN events e ON e.id=json_extract(s.event_ids,'$[0]') WHERE e.kind=? "
                          f"AND e.source_id=? AND s.status IN {todo_states.sql(todo_states.NOT_STARTED)}", (RECONNECT_KIND, reconnect_source(account, ask))).fetchall():
        db.execute("UPDATE suggestions SET completed_from='pending',snoozed_until=NULL,resume_status=NULL,early=0 WHERE id=?", (row[0],))
        todo_moves.transition(db, row[0], todo_states.COMPLETED, 'reconnected', at=at)
        decision_rows.write(db, 'reconnected:' + row[0], row[0], 'complete', 'Reconnected: the sign-in has it now.', 'assistant', at, who=decision_rows.BY_RULE, ignore=True)
        db.execute("UPDATE deliveries SET status='cancelled',reminder=0,updated_at=? WHERE suggestion_id=? AND message_id IS NULL", (at, row[0]))


def close_by_itself(db, suggestion_id, why, at):
    """An open to-do of The Machine's own closes itself as done: what it was about is over. `why` is its decision's
    note; anything not sent yet is not sent, and a sent message is marked for an edit."""
    db.execute("UPDATE suggestions SET completed_from='pending',snoozed_until=NULL,resume_status=NULL,early=0 WHERE id=?", (suggestion_id,))
    todo_moves.transition(db, suggestion_id, todo_states.COMPLETED, 'over', at=at)
    decision_rows.write(db, 'over:' + suggestion_id, suggestion_id, 'complete', why, 'assistant', at, who=decision_rows.BY_RULE, ignore=True)
    db.execute("UPDATE deliveries SET status='cancelled',reminder=0,updated_at=? WHERE suggestion_id=? AND message_id IS NULL", (at, suggestion_id))
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))


def make_own(db, suggestion_id):
    """A to-do The Machine made for itself: no thread to read, nothing to plan."""
    db.execute("UPDATE suggestions SET origin='machine' WHERE id=?", (suggestion_id,))


def reword_gone(db, suggestion_ids, title):
    """What these were about was removed, so their title no longer says it."""
    db.executemany('UPDATE suggestions SET title=? WHERE id=?', [(title, s) for s in suggestion_ids])


def machine_fix_finding(db, suggestion_id):
    """The finding of an open to-do from the computer's logs whose safe fix Do it may run, else None."""
    row = db.execute("SELECT e.metadata FROM suggestions s JOIN events e ON e.id=json_extract(s.event_ids,'$[0]') "
                     "WHERE s.id=? AND s.origin='machine' AND e.kind='machine.system_log'", (suggestion_id,)).fetchone()
    finding = json.loads(row['metadata'] or '{}') if row else {}
    return finding if finding.get('fix') else None


_OPEN_SYSTEM_LOGS = (
    " FROM suggestions s JOIN events e ON e.id=json_extract(s.event_ids,'$[0]') "
    f"WHERE s.origin='machine' AND e.kind='machine.system_log' AND s.status IN {todo_states.sql(todo_states.NOT_STARTED)}"
)


def _unit_log_metadata(row):
    try:
        meta = json.loads(row['metadata'] or '{}')
    except ValueError:
        return {}
    return meta if isinstance(meta, dict) and meta.get('unit') else {}


def parked_redo(db, suggestion_id):
    """The set-aside fix ({commit, subject}) a to-do of an update's is about, which Redo it makes again, else None."""
    row = db.execute("SELECT e.metadata FROM suggestions s JOIN events e ON e.id=json_extract(s.event_ids,'$[0]') "
                     "WHERE s.id=? AND s.origin='machine' AND e.kind='machine.parked_fix'", (suggestion_id,)).fetchone()
    try:
        return parked_fixes.redoable(json.loads(row['metadata'] or '{}')) if row else None
    except (ValueError, TypeError, AttributeError):
        return None


def machine_signal(db, account_id, kind, source_id, stamp, title, signal, metadata, digest=None, at=None):
    """An already reviewed source for one or more Machine to-dos, written once."""
    return db.execute('INSERT OR IGNORE INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,'
                        'version,analyzed_version,ingested_at,side,side_by) VALUES(?,?,?,?,?,?,?,0,?,1,1,?,?,?)',
                        (account_id, source_id, kind, at or stamp, title, signal, json.dumps(metadata),
                         hashlib.sha256((digest or source_id).encode()).hexdigest(), stamp, *row_sides.event(db, account_id)))


class MachineCardsStore:
    def machine_card(self, account_id, kind, source_id, title, body, signal, metadata, digest=None, at=None, quiet=False, area=None):
        """A to-do of The Machine's own (an update's note, a problem in the computer's logs) with its signal, once per
        source_id: the signal is already read, so no review makes a second one. `quiet`: on the dashboard only, never
        pushed or in a digest. `area`: 'work' or 'personal' when it belongs to one (a goal's question). Whether it is new."""
        stamp = now()
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            cursor = machine_signal(db, account_id, kind, source_id, stamp, title, signal, metadata, digest, at)
            if not cursor.rowcount:
                return False
            card = self.suggest(source_id, title[:90], body[:699], [cursor.lastrowid], when='now', owner_step=True, _db=db,
                                work=area == 'work', personal=area == 'personal')
            make_own(db, card['id'])
            if quiet:
                db.execute("UPDATE deliveries SET status='cancelled',reminder=0,updated_at=? WHERE suggestion_id=? AND message_id IS NULL",
                           (stamp, card['id']))
        return True

    def parked_fix_cards(self, account_id, items):
        """A to-do for each change an update set aside (parked_fixes.pending), once. Returns how many are new."""
        return sum(self.machine_card(account_id, 'machine.parked_fix', 'parked:' + item['sha'], *parked_fixes.card(item),
                                     {'commit': item['sha'], 'subject': item['subject'], 'changes': item['changes']}, item['sha'])
                   for item in items)

    def system_log_cards(self, account_id, findings, quiet=system_logs.QUIET, per_day=system_logs.PER_DAY):
        """A to-do for each problem in the computer's own logs (system_logs.detect), quietly: the same problem at most
        once in `quiet`, never while its to-do is still open and never again once the owner said Not needed, and at
        most `per_day` new ones a day. One the owner said they want no to-do for (machine/learning/alert_rules.py) makes none,
        and leaves nothing behind: the same unit staying down later still gets its to-do. Returns how many are new."""
        made = 0
        stamp = now()
        since = (dt.datetime.fromisoformat(stamp) - quiet).isoformat()
        day = (dt.datetime.fromisoformat(stamp) - dt.timedelta(days=1)).isoformat()
        with self.connect() as db:
            today = db.execute("SELECT count(*) FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND kind='machine.system_log' "
                               "AND source_id>='syslog:' AND source_id<'syslog;' AND ingested_at>=?", (table_names.accounts(db), day)).fetchone()[0]
        for finding in findings:
            if today + made >= per_day:
                break
            key = 'syslog:' + finding['key']
            with self.connect() as db:
                seen = db.execute("SELECT 1 FROM events e WHERE e.account_id IN (SELECT value FROM json_each(?)) AND e.kind='machine.system_log' "
                                  "AND e.source_id>=? AND e.source_id<? AND (e.ingested_at>=? "
                                  f"OR EXISTS(SELECT 1 FROM ref_suggestion_events i JOIN suggestions s ON s.id=i.suggestion_id WHERE i.ref=e.id AND s.status IN {todo_states.sql(todo_states.PENDING, todo_states.SNOOZED, todo_states.REJECTED)}))",
                                  (table_names.accounts(db), key + ':', key + ';', since)).fetchone()
                said = not seen and alert_rules.covers(db, finding)
            if seen or said:
                continue
            title, body, signal = system_logs.card(finding)
            metadata = {k: finding.get(k) for k in ('kind', 'name', 'unit', 'program', 'count', 'signal', 'piece', 'pid', 'steady')}
            metadata.update(transport='journald', coverage='Problems in this computer’s own logs; never log text.')
            if not system_logs.fix_command(finding):
                metadata.pop('fix', None)  # no safe fix here (its command is missing): no Do it
            else:
                metadata['fix'] = finding['fix']
            made += self.machine_card(account_id, 'machine.system_log', f'{key}:{stamp[:10]}', title, body, signal, metadata,
                                      at=finding.get('last_at'))
        return made

    def system_log_recovery_units(self):
        """Units with an open repeated-failure to-do, even after their failures age out of the journal window."""
        with self.connect() as db:
            return {meta['unit'] for row in db.execute('SELECT e.metadata' + _OPEN_SYSTEM_LOGS)
                    if (meta := _unit_log_metadata(row)).get('kind') == 'repeated_failures'}

    def settle_gateway_reply_cards(self, config, account_id):
        """A later confirmed reply closes only the to-do for that message, not one with independent evidence."""
        if not config.get('telegram_owner'):
            return
        with self.connect() as db:
            rows = db.execute(f"""
                SELECT s.id AS card_id,s.dedupe_key,e.id,e.kind,e.metadata,e.deleted FROM suggestions s
                JOIN ref_suggestion_events r ON r.suggestion_id=s.id JOIN events e ON e.id=r.ref
                WHERE s.dedupe_key GLOB 'gateway:telegram:*' AND s.origin IS NOT 'owner'
                AND s.status IN {todo_states.sql(todo_states.NOT_STARTED)}
                AND NOT EXISTS (SELECT 1 FROM ref_suggestion_events other JOIN events extra ON extra.id=other.ref
                    WHERE other.suggestion_id=s.id AND (extra.kind<>'gateway.alert' OR extra.account_id<>?))
                """, (account_id,)).fetchall()
            answered = {eid: {telegram_request_key(config, r['message_id']) for r in requests}
                        for eid, requests in reply_evidence(config, rows, delivered=True).items()}
            closed = {row['card_id'] for row in rows if row['dedupe_key'] in answered.get(row['id'], ())}
            if not closed:
                return
            db.execute('BEGIN IMMEDIATE')
            stamp = now()
            for sid in sorted(closed):
                current = db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()
                if current and current['status'] in todo_states.NOT_STARTED:
                    close_by_itself(db, sid, 'The Telegram reply was delivered.', stamp)

    def settle_system_log_cards(self, failed, running=None, succeeded=None):
        """An open to-do about a unit that is down (system_logs.FAILED_NOW) closes itself once systemd no longer lists
        that unit as failed: it ran well again or was reset. `failed`: the units failed now (system_logs.scan); None
        when systemd could not be asked, and then nothing closes. One about a unit's past failures (system_logs.RECOVERS)
        closes once that unit has run its steady time since its last failure (`running`: {unit: up since}), or a
        scheduled job's later run finished successfully (`succeeded`: {unit: when}). Neither closes while the owner
        is in its chat (a run of it going, or one that moved within system_logs.HEALTHY). Returns the closed ids."""
        if failed is None:
            return []
        running = running or {}
        succeeded = succeeded or {}
        stamp, closed = now(), []
        recent = (dt.datetime.fromisoformat(stamp) - system_logs.HEALTHY).isoformat()
        with self.connect() as db:
            for row in db.execute("SELECT s.id,e.metadata,e.occurred_at,EXISTS(SELECT 1 FROM preparations p WHERE p.suggestion_id=s.id AND "
                                  "(p.status IN ('queued','starting','running','blocked') OR p.updated_at>=?)) AS chatting"
                                  + _OPEN_SYSTEM_LOGS,
                                  (recent,)).fetchall():
                meta = _unit_log_metadata(row)
                if not meta:
                    continue
                kind, unit = meta.get('kind'), meta['unit']
                if kind in system_logs.FAILED_NOW and unit not in failed:
                    reason = 'It is no longer down: systemd no longer lists it as failed.'
                elif kind in system_logs.RECOVERS and not row['chatting']:
                    if (kind == 'repeated_failures' and unit not in failed and unit in succeeded
                            and succeeded[unit] > dt.datetime.fromisoformat(row['occurred_at'])):
                        reason = 'Its latest scheduled run finished successfully.'
                    elif self._ran_steady(meta, row['occurred_at'], running, stamp):
                        reason = 'Running fine again.'
                    else:
                        continue
                else:
                    continue
                close_by_itself(db, row['id'], reason, stamp)
                closed.append(row['id'])
        return closed

    @staticmethod
    def _ran_steady(meta, last_at, running, stamp):
        """Whether the unit has been up since the second of its last failure or later and has run its steady time
        (the finding's own, else system_logs.HEALTHY) since."""
        since = running.get(meta['unit'])
        try:
            last = dt.datetime.fromisoformat(last_at).replace(microsecond=0)
            need = dt.timedelta(seconds=int(meta.get('steady') or system_logs.HEALTHY.total_seconds()))
        except (TypeError, ValueError):
            return False
        return since is not None and since >= last and dt.datetime.fromisoformat(stamp) - since >= need

    def bridge_wait_card(self, account_id, data):
        """The owner's one to-do about a changed bridge the nightly update could not put into OpenClaw on
        bridge_wait.TRIES quiet nights (machine/bridge_wait.py), once per stretch of waiting; it closes itself once the
        bridge is in (nothing waits in the data folder `data` any more). Returns whether one was made now."""
        state = bridge_wait.due(data)
        if state:
            return self.machine_card(account_id, BRIDGE_KIND, BRIDGE_SOURCE + (state['since'] or 'unknown'), *bridge_wait.card(state),
                                     {'attempts': state['attempts'], 'since': state['since']})
        if not bridge_wait.waiting(data):
            stamp = now()
            with self.connect() as db:
                for row in db.execute("SELECT s.id FROM suggestions s JOIN events e ON e.id=json_extract(s.event_ids,'$[0]') "
                                      f"WHERE s.origin='machine' AND e.kind=? AND substr(e.source_id,1,?)=? AND s.status IN {todo_states.sql(todo_states.OPEN_UNPREPARED)}",
                                      (BRIDGE_KIND, len(BRIDGE_SOURCE), BRIDGE_SOURCE)).fetchall():
                    close_by_itself(db, row['id'], 'The nightly update finished it.', stamp)
        return False

    def _close_notes(self, kind, source, why):
        """Close every open note of The Machine's own whose source_id starts with `source`, saying why."""
        stamp = now()
        with self.connect() as db:
            for (sid,) in db.execute(
                    "SELECT s.id FROM suggestions s JOIN events e ON e.id=json_extract(s.event_ids,'$[0]') "
                    f"WHERE s.origin='machine' AND e.kind=? AND substr(e.source_id,1,?)=? AND s.status IN {todo_states.sql(todo_states.OPEN_UNPREPARED)}",
                    (kind, len(source), source)).fetchall():
                close_by_itself(db, sid, why, stamp)

    def backup_card(self, account_id, found):
        """The owner's one to-do when the built-in backup keeps failing (machine/backup_watch.py check: `found`), once per stretch
        without a snapshot. The next snapshot closes it, or turning the backup off. Returns whether one was made now."""
        status = (found or {}).get('status')
        why = {'current': 'A backup was made.', 'off': 'The backup is turned off.'}.get(status)
        if why:
            self._close_notes(BACKUP_KIND, BACKUP_SOURCE, why)
        if status != 'needs':
            return False
        return self.machine_card(account_id, BACKUP_KIND, BACKUP_SOURCE + found['key'], *backup_watch.card(found), {'error': found['error']})

    def update_watch_card(self, account_id, found):
        """The owner's one to-do when the nightly update failed or the Machine is behind (machine/update_watch.py check:
        `found`), once per stretch without a current update. It closes itself only when a run went in ('current') or the
        update was turned off ('off'); a night that tells nothing (None) leaves it open. Returns whether one was made now."""
        status = (found or {}).get('status')
        why = {'current': 'The nightly update is in.', 'off': 'The nightly update is turned off.'}.get(status)
        if why:
            self._close_notes(UPDATE_KIND, UPDATE_SOURCE, why)
        if status != 'needs':
            return False
        return self.machine_card(account_id, UPDATE_KIND, UPDATE_SOURCE + found['key'], *update_watch.card(found),
                                 {k: found[k] for k in ('failed', 'behind', 'step', 'why')})

    def machine_fix_finding(self, db, suggestion_id):
        return machine_fix_finding(db, suggestion_id)

    def machine_fix_views(self, db, cards):
        """machine_log on each to-do from the computer's logs, so it keeps Not needed (cards.controls, the dashboard),
        machine_fix on each such open one with a safe fix: the command Do it runs, so it offers Do it, and parked_redo on
        each open one about a fix an update set aside, so it offers Redo it."""
        ids = [c['id'] for c in cards if c.get('origin') == 'machine']
        for n in range(0, len(ids), 500):
            chunk = ids[n:n + 500]
            logs = {r[0] for r in db.execute("SELECT s.id FROM suggestions s JOIN events e ON e.id=json_extract(s.event_ids,'$[0]') "
                                             f"WHERE e.kind='machine.system_log' AND s.id IN ({','.join('?' * len(chunk))})", chunk)}
            for card in cards:
                if card['id'] in logs:
                    card['machine_log'] = True
        stops = {c['id']: {'sequences': c['why'], 'account': c['account']} for c in sequence_cards(db)} if ids else {}
        for card in cards:
            if card.get('origin') == 'machine' and card.get('status') in todo_states.WAITING_ON_OWNER:
                finding = self.machine_fix_finding(db, card['id'])
                argv = system_logs.fix_command(finding) if finding else None
                if argv and (card['status'] == 'pending' or json.loads(card.get('outcome') or '{}').get('state') == 'answered'):
                    card['machine_fix'] = ' '.join(argv)
            # a fix an update set aside, still open: Redo it starts the usual self-fix run (cards.controls says when).
            # 'redo' while nothing runs on it (pending, or a result that only answered): the dashboard offers Redo it then
            if card.get('origin') == 'machine' and card.get('status') in todo_states.OPEN_NOT_SNOOZED \
                    and not card.get('machine_log') and parked_redo(db, card['id']):
                card['parked_redo'] = 'redo' if card['status'] == 'pending' or json.loads(card.get('outcome') or '{}').get('state') == 'answered' else True
            # a sign-in from before a newer feature, still open: Reconnect leads (reconnect_asks.py), Not needed closes it for good
            if card.get('origin') == 'machine' and card.get('status') in todo_states.NOT_STARTED:
                if card['id'] in stops:  # its button: Resume, or LinkedIn's sign-in first (todos-cards.js)
                    card['reconnect'] = stops[card['id']]
                    continue
                lead = reconnect_lead(db, card['id'])
                if lead:
                    # personal: an Outlook.com account, which has no admin: its sign-in step shows no admin's approval link
                    accounts = getattr(self, 'accounts', None) or (getattr(self, 'config', None) or {}).get('accounts') or []
                    account = next((a for a in accounts if isinstance(a, dict) and a.get('id') == lead['account']), None)
                    card['reconnect'] = {**lead, 'personal': bool(account and lead['provider'] == 'microsoft' and ms_graph.personal(account))}

    def machine_fix(self, job):
        """Do it on a to-do from the computer's logs (its preparation starting from the owner's Do it): runs its one
        safe fix (system_logs.run_fix) and saves how it went as the to-do's result, in its chat. A run that didn't work
        leaves Do it there to try again. False for every other preparation, a chat message on it among them."""
        with self.connect() as db:
            finding = self.machine_fix_finding(db, job['suggestion_id'])
            asked = db.execute('SELECT choice FROM decisions WHERE id=?', (job.get('decision_id'),)).fetchone()
        if not finding or not asked or asked['choice'] != 'accept':
            return False
        ok, text = system_logs.run_fix(finding)
        with self.connect() as db:
            db.execute("UPDATE preparation_runs SET status='machine_fix',finished_at=? WHERE job_id=?", (now(), job['job_id']))  # no AI run
            row = db.execute('SELECT body,outcome FROM suggestions WHERE id=?', (job['suggestion_id'],)).fetchone()
        try:  # the to-do keeps its text; how each run went is its reply in the chat (card_chat_service)
            ran = (json.loads(row['outcome'] or '{}') or {}).get('fix_results', [])[-4:] + [{'job_id': job['job_id'], 'text': text}]
            self.prepare(job['suggestion_id'], row['body'], job_id=job['job_id'],
                         outcome={'state': 'done' if ok else 'answered', 'fix_results': ran})
        except ValueError:  # closed or snoozed meanwhile: its result has no place, and the fix never runs a second time
            with self.connect() as db:
                db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE job_id=?", (now(), job['job_id']))
        return True
