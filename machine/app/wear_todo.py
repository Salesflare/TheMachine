"""One to-do on the watch (mobile/android/wear, TodoPage.kt): what it is about, what it offers, its chat and its draft.
A mixin of WearApp (machine/app/wear.py), whose wear_action lets only the owner's own phone app in.

Nothing here decides what a to-do offers: its buttons are controls() in machine/cards.py, as Telegram and the to-do in a
connected AI's chat have them, and what the watch has no room for (a pick, a form, a last step on a page) is
'phone': it opens there.

- wear_todo: its text, its lead (do, retry, draft, answer, done or phone, with the words the dashboard's button has), its
  drafts whole, the snooze times, and what is going on: the run's step, or a send with its Undo.
- wear_chat: the to-do's chat (card_chat), short, as text; with the last cursor only what moved.
- wear_act: one press or one message. Only what the to-do offers at that moment, then the dashboard's own decide.
- wear_draft_seen, wear_send, wear_send_undo: the watch showed a whole draft to its end, and only that exact text
  goes, on the owner's own press, held for Undo as a send by voice is. Only a draft Talk may send too (talk_drafts): an
  event, a merge, a form or one with a recipient to pick opens on the phone."""
import hashlib
import json
import re

import i18n
import next_actions
from machine import action_basis, feature_flags, talk_live, todo_kinds, todo_states
from machine.browser import signin_words
from machine.cards import CHAT_STOPPED, answered_only, ask_blocked, ask_question, ask_text, controls, needs_owner, page_draft, snooze_choices
from machine.delivery.deliver import CARD_ROWS, shown_rows
from machine.delivery.push import app_next_step, strip_result_links
from machine.owner_error import OwnerError
from machine.store import decision_rows, proposals, steering
from machine.text import clamp, code_text

TODO_ID = re.compile(r'[a-f0-9]{16}')
DECISION_ID = re.compile(r'(?:chat-)?wear-[A-Za-z0-9-]{4,59}')
ABOUT_CHARS = 4000
DRAFT_CHARS = 4000    # a longer one is for a bigger screen: nobody reads it to its end on a wrist
DRAFTS = 3
CHAT_ITEMS = 24
CHAT_CHARS = 2500
SAY_CHARS = 2000
# With upper sizes: a long text is read in one go (tests/test_long_texts.py)
LINK = re.compile(r'\[([^\[\]]{1,500})\]\([^)\n]{1,2000}\)')
MARKUP = re.compile(r'(?m)^[ \t]{0,20}#{1,6}[ \t]{1,20}|\*\*|__|`')
CHOICES = {'do': 'accept', 'retry': 'retry', 'say': 'other', 'done': 'complete', 'snooze': 'snooze', 'reject': 'reject'}
SIGNAL = 'draft_on_watch'
SEEN_END = re.compile(r'[a-f0-9]{8}')  # behind a chat's cursor: which last words the watch has (wear_chat)


def review_label(label):
    """The words of a draft's button, as the dashboard has them (reviewSend, dashboard/todos-kit.js): Review and send reply."""
    whole, to = re.sub(r'^Send\b', 'Review and send', label), re.fullmatch(r'Send to (.+)', label)
    known = i18n.catalog('de')   # every catalog has the same keys; English keeps none
    return i18n.t(whole) if whole in known else i18n.t('Review and send to {}', to[1]) if to else i18n.t('Review and send')


def prose(text, limit):
    """Plain text for a small screen: no markup, no links to files, its lines kept."""
    text = code_text(strip_result_links(str(text or '')), lambda p: MARKUP.sub('', LINK.sub(r'\1', p)))
    return clamp(re.sub(r'\n{3,}', '\n\n', text).strip(), limit)


def stop_words(row):
    """Why its run stopped and what it needs now, in a sentence or two, and how the robot looks with it: (words, needs or
    sorry). ('', '') while it works, or when it didn't stop."""
    if row.get('preparation_status') != 'blocked' or row['status'] in todo_states.CLOSED_OR_SNOOZED:
        return '', ''
    reason = str(row.get('preparation_reason') or '').strip()
    if row.get('preparation_error') == 'stopped':
        return i18n.t(CHAT_STOPPED), 'needs'
    signin = signin_words(row)
    if signin:  # its button says where
        return signin, 'needs'
    if ask_blocked(row):
        return prose(ask_text(row), 500), 'needs'
    return prose(i18n.t(reason) if reason else i18n.t('I couldn’t finish this. You can try again or change the request.'), 500), 'sorry' if row.get('preparation_error') else 'needs'


def phone_for(row, steps):
    """What the phone is for, for the words on that button (TodoPage.kt) and what it opens there."""
    return ('signin' if (row.get('preparation_browser') or {}).get('sign_in') and row.get('preparation_status') == 'blocked' else
            'connect' if row.get('reconnect') else 'page' if page_draft(row, steps) else
            'skill' if row.get('proposed_skill') or row.get('skill_proposal') else 'file' if row.get('result_files') else '')


class WearTodo:
    def _wear_row(self, todo_id):
        """The to-do as every other view reads it, open or closed."""
        if not TODO_ID.fullmatch(str(todo_id or '')):
            raise OwnerError(i18n.t('That to-do is gone.'))
        with self.store.connect() as db:
            found = db.execute(shown_rows(db, CARD_ROWS), (json.dumps([str(todo_id)]),)).fetchone()
            if not found:
                raise OwnerError(i18n.t('That to-do is gone.'))
            row = dict(found)
            row.update(self.store.suggestion_result(row, db))
            row['needs_owner'] = needs_owner(row, db)
            handed = bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='agent_jobs'").fetchone() and
                          db.execute('SELECT 1 FROM agent_jobs WHERE suggestion_id=? LIMIT 1', (row['id'],)).fetchone())
        return row, handed

    def _wear_offers(self, row, handed, drafts):
        """(its lead: {'kind', 'label'}, the choices its own buttons give now: {choice: label})."""
        labels, writes = {}, False
        for block in (controls(row) or {}).get('blocks') or ():
            for b in block.get('buttons') or ():
                action = b.get('action') or {}
                if action.get('type') != 'url':
                    labels.setdefault(str(action.get('value') or '').rpartition(':')[2], str(b.get('label') or ''))
        steps = row['next_actions'] if row.get('next_actions') is not None else next_actions.visible_actions(row.get('next_action'), for_todo=True)
        what = phone_for(row, steps)
        phone = {'kind': 'phone', 'label': '', **({'what': what} if what else {})}
        # A kind with its own picks, a proposed skill, a page to fill in, a step a coding agent left: looked through on a bigger screen
        special = bool(todo_kinds.close_only(row) or row.get('proposed_skill') or row.get('skill_proposal') or row.get('reconnect') or page_draft(row, steps) or handed)
        if special or not (row['status'] == 'pending' or answered_only(row)):
            labels.pop('accept', None)
        elif labels.get('accept') == i18n.t('Do it'):  # as the dashboard names it: Write reply, Write email
            label = row.get('do_label') or next_actions.do_label(steps)
            labels['accept'], writes = i18n.t(label), label != 'Do it'
        if special or (row.get('preparation_browser') or {}).get('sign_in'):
            labels.pop('retry', None)
        working = row.get('preparation_status') in ('queued', 'starting', 'running', 'working') or row['status'] == 'accepted' and not row.get('preparation_status')
        if row['status'] in todo_states.CLOSED:
            lead = {'kind': 'closed', 'label': ''}
        elif drafts:
            lead = {'kind': 'draft', 'label': review_label(next_actions.label(drafts[0]))}
        elif working:
            lead = {'kind': 'working', 'label': ''}
        elif ask_question(row, steps):
            lead = {'kind': 'answer', 'label': i18n.t('Answer')}
        elif 'retry' in labels:
            lead = {'kind': 'retry', 'label': labels['retry']}
        elif 'accept' in labels and not row.get('owner_step'):
            lead = {'kind': 'do', 'label': labels['accept'], **({'writes': True} if writes else {})}
        elif special or row.get('preparation_status') == 'blocked' or any(a.get('kind') != 'open' for a in steps):
            lead = phone
        elif 'complete' in labels:
            lead = {'kind': 'done', 'label': labels['complete']}
        else:
            lead = phone
        return lead, labels

    def _wear_draft(self, sid, action):
        """One draft whole, as it goes out; 'long' instead of its text when it is for a bigger screen."""
        everyone, _ = self.talk_who(action)
        said = self.talk_spoken(action, everyone)
        people = {k: [str(x) for x in action.get(k) or () if str(x).strip()] for k in ('to', 'cc', 'bcc')}
        also = [x for x, on in ((i18n.t('+ your signature'), action.get('signature')), (i18n.t('+ the email it answers, quoted'), action.get('quote'))) if on]
        long = len(said['text']) > DRAFT_CHARS or sum(map(len, people.values())) > 20
        return {'revision': action['revision'], 'digest': talk_live.digest(action), 'label': i18n.t(next_actions.label(action)),
                'to': people['to'] or everyone, 'cc': people['cc'], 'bcc': people['bcc'], 'subject': str(said.get('subject') or ''),
                'files': [str(f) for f in said.get('files') or ()], 'also': also, 'via': talk_live.CHANNELS.get(action['kind'], ''),
                **({'long': True} if long else {'text': said['text']})}

    def _wear_drafts(self, sid):
        return self.talk_drafts(sid)[:DRAFTS]

    def wear_todo(self, args):
        """The to-do as it is now (this module's own docs)."""
        row, handed = self._wear_row(args.get('id'))
        sid = row['id']
        drafts = self._wear_drafts(sid) if row['status'] == 'prepared' else []
        lead, labels = self._wear_offers(row, handed, drafts)
        out = {'id': sid, 'title': code_text(row.get('title')), 'about': prose(row.get('body'), ABOUT_CHARS), 'lead': lead,
               'drafts': [self._wear_draft(sid, a) for a in drafts],
               'snooze': [{'option': o, 'label': label} for o, label in snooze_choices(self.is_work(row.get('account_ids')))] if 'snooze' in labels else [],
               'done': 'complete' in labels, 'reject': labels.get('reject') or ''}
        if row.get('due'):
            out['due'] = str(row['due'])[:10]
        if lead['kind'] == 'working':
            out['working'] = self._wear_doing(sid) if feature_flags.on(self.config, 'robot_at_work') else {'look': 'think'}
            with self.store.connect() as db:   # what is said now goes into this run (machine/store/steering.py)
                job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
                if job and steering.hears(db, self.config, job['job_id']):
                    out['working'] = {**out['working'], 'add': i18n.t('Add something')}
        if lead['kind'] == 'answer':
            steps = row['next_actions'] if row.get('next_actions') is not None else next_actions.visible_actions(row.get('next_action'), for_todo=True)
            out['question'] = prose(ask_question(row, steps), 500)
        stopped, mood = stop_words(row)
        if stopped and lead['kind'] not in ('working', 'draft', 'closed'):  # in the place of what it is about, which stays with its chat
            out['question'] = stopped
        if out.get('question'):
            out['mood'] = mood or 'needs'
        going = self.talk_send_status(sid)
        if going['state'] in ('waiting', 'sending', 'failed', 'blocked', 'unsure') or going['state'] == 'sent' and row['status'] in todo_states.CLOSED:
            out['sending'] = {'state': going['state'], 'seconds': going.get('seconds_left', 0), 'why': going.get('why', '')}
        return out

    def wear_chat(self, args):
        """The to-do's chat as the dashboard has it, short: who said what, what was done and the run's steps, oldest first.
        cursor: the last answer's; 'unchanged' then means only what goes on now moved. A private note stays on the bigger screens.
        A run that ended without a word gets one as the last line: why it stopped and what it needs, or what is ready (_wear_end)."""
        cursor = args.get('cursor') if isinstance(args.get('cursor'), str) else ''
        inner, _, seen = cursor.rpartition('~')
        if not SEEN_END.fullmatch(seen):
            inner, seen = cursor, ''
        found = self.card_chat(args.get('id'), inner or None)
        end, stopped = ('', False) if found.get('active') or not found.get('session') else self._wear_end(args.get('id'))
        mark = hashlib.sha256(end.encode()).hexdigest()[:8] if end else ''
        if found.get('unchanged') and mark != seen:  # it ended with these words since: the whole chat with them
            found = self.card_chat(args.get('id'), None)
        step = i18n.t(str((found.get('step') or {}).get('title') or '')) or (found.get('status_note') or '' if found.get('active') else '')
        now_ = {'active': bool(found.get('active')), 'cursor': (found.get('cursor') or '') + ('~' + mark if mark and found.get('cursor') else ''),
                'unavailable': bool(found.get('unavailable')), 'live': clamp((found.get('live') or {}).get('text') or '', CHAT_CHARS), 'step': step}
        if found.get('unchanged'):
            return {**now_, 'unchanged': True}
        items = []
        for i in found.get('items') or ():
            kind, text = i.get('kind'), str(i.get('text') or '').strip()
            if i.get('private_context'):
                continue
            if kind == 'steps':
                text = ', '.join(i18n.t(str(s.get('title') or '')) for s in (i.get('steps') or ())[:4] if s.get('title'))
            elif kind == 'event':
                text = i18n.t(text)
            elif kind not in ('source', 'you', 'reply', 'agent', 'asked'):
                continue
            if text:
                items.append({'kind': kind, 'text': prose(text, CHAT_CHARS), 'from': clamp(str(i.get('from') or i.get('name') or ''), 80),
                              'mine': bool(i.get('mine')) or kind == 'you', 'at': i.get('at') or 0})
        last = items[-1] if items else {'kind': '', 'text': '', 'at': 0}
        said = ' '.join(last['text'].split()) if last['kind'] == 'reply' else ''
        if end and not found.get('active') and (' '.join(end.split()) not in said if stopped else last['kind'] in ('you', 'steps')):
            items.append({'kind': 'reply', 'text': end, 'from': '', 'mine': False, 'at': last['at']})
        return {**now_, 'items': items[-CHAT_ITEMS:], 'more': len(items) > CHAT_ITEMS or bool(found.get('more'))}

    def _wear_end(self, todo_id):
        """(the words for how its last run ended, whether it stopped short): what the chat ends with when the run itself said nothing."""
        row, _ = self._wear_row(todo_id)
        stopped, _ = stop_words(row)
        if stopped or row['status'] in todo_states.CLOSED or row.get('preparation_status') != 'done':
            return stopped, bool(stopped)
        if self._wear_drafts(row['id']):
            return i18n.t('Ready to approve. Nothing goes out until you do.'), False
        return prose(row['needs_owner'] or app_next_step(row) or i18n.t('Done'), 500), False

    def wear_act(self, args):
        """One press on the watch: do, retry, say (a message in its chat), done, snooze (option: one of its times) or reject.
        Refused when the to-do doesn't offer it now; the rest is the dashboard's own decide, with the watch as its surface."""
        do, decision = str(args.get('do') or ''), str(args.get('decision_id') or '')
        if do not in CHOICES or not DECISION_ID.fullmatch(decision):
            raise ValueError('do is one of %s, with the watch\'s own decision_id' % ', '.join(CHOICES))
        row, handed = self._wear_row(args.get('id'))
        with self.store.connect() as db:   # asked again after a lost answer: that press counted already
            if db.execute('SELECT 1 FROM decisions WHERE id=? AND suggestion_id=?', (decision, row['id'])).fetchone():
                return {'ok': True}
        choice = CHOICES[do]
        lead, labels = self._wear_offers(row, handed, [])
        if choice in ('accept', 'retry') and choice not in labels or choice != 'other' and choice not in labels:
            raise OwnerError(i18n.t('This to-do changed. Look at it again.'))
        text = ' '.join(str(args.get('text') or '').split()) if choice == 'other' else ''
        if choice == 'other' and (not text or len(text) > SAY_CHARS):
            raise OwnerError(i18n.t('Say it again, a bit shorter.'))
        if choice == 'other' and not decision.startswith('chat-'):
            decision = 'chat-' + decision   # a word in its chat, which goes on in the same conversation
        press = {'suggestion_id': row['id'], 'choice': choice, 'feedback': text, 'decision_id': decision}
        if choice == 'snooze':
            options = [o for o, _ in snooze_choices(self.is_work(row.get('account_ids')))]
            press['snooze_option'] = args.get('option') if args.get('option') in options else 'tomorrow'
        with decision_rows.tapped(press, surface='wear'):
            done = self.action('decide', press, owner_dashboard=True)
        return {'ok': True, **({'held': True} if done.get('held') else {})}

    # ------------------------------------------------------------------ the draft: read to its end, then sent

    def _wear_pinned(self, args):
        """The draft the watch names, while it is still exactly that one; None when it changed or can't go from here."""
        sid = str(args.get('id') or '')
        if not TODO_ID.fullmatch(sid):
            return sid, None
        action = next((a for a in self._wear_drafts(sid) if a['revision'] == str(args.get('revision') or '')), None)
        return sid, action if action and talk_live.digest(action) == args.get('digest') and not self._wear_draft(sid, action).get('long') else None

    def wear_draft_seen(self, args):
        """The watch showed this whole draft, to its last line: kept for this exact text, as the dashboard's own is (draft_seen)."""
        sid, action = self._wear_pinned(args)
        if action:
            self.record_draft_seen(sid, action, SIGNAL)
        return {'ok': bool(action)}

    def wear_send(self, args):
        """Send on the watch, pressed under the draft it showed. Only that exact text, only after it was read there to its
        end, once per press (approval: the watch's own id), and it waits UNDO_SECONDS for Undo."""
        approval = str(args.get('approval') or '')
        if not DECISION_ID.fullmatch(approval):
            raise ValueError('approval is the watch\'s own id for this press')
        sid, action = self._wear_pinned(args)
        with self.store.connect() as db:
            known = db.execute('SELECT 1 FROM action_jobs WHERE approval_id=? AND suggestion_id=?', (approval, sid)).fetchone()
            read = bool(action) and talk_live.seen(db, sid, action['revision'], talk_live.digest(action), SIGNAL)
            shown = proposals.presented(db, sid, action['revision']) if action else None
        if known:
            return {'status': 'queued', 'seconds': talk_live.UNDO_SECONDS}
        if not action:
            return {'status': 'changed'}
        if not read:
            return {'status': 'unread'}
        with decision_rows.tapped({'suggestion_id': sid, 'rev': shown or None}, surface='wear'):
            done = self.store.confirm_action(sid, action['revision'], approval, 'voice', hold=talk_live.UNDO_SECONDS, basis=action_basis.watch(approval))
        return {'status': 'duplicate' if done.get('duplicate') else 'queued', 'seconds': talk_live.UNDO_SECONDS}

    def wear_send_undo(self, args):
        return self.store.undo_voice_send(str(args.get('id') or ''), str(args.get('approval') or ''))
