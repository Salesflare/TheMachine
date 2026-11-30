"""Siri on the iPhone app (mobile/ios, App Shortcuts): what each shortcut asks the owner's Machine, under the owner's
own sign-in (the app's keychain copy, the same as the notification buttons), and the words Siri says back.

Nothing here has its own logic for what it reads or does. A new to-do is the dashboard's New to-do (new_card), with
its words kept as the owner's own and marked as said to Siri. Reads are the connected AIs' tools (ai_app.py:
list_todos, search_graph then get_graph_record, list_promises) with a connection that sees every area, and the
words they mark as other people's are unmarked for speaking only (ai_access.unmarked). Snooze and Mark done are the
app's own `decide`, with a `siri-` decision id (decision_rows: surface siri).

Sending is Talk's path (talk.py): siri_draft pins the draft's revision and digest and gives its recipient, subject
and whole text; the app shows and speaks them, asks Siri's own confirmation, and siri_send then approves exactly that
draft. A draft that changed in between is refused, and the app asks again with the new one. The yes goes the normal
confirm_action way with source 'voice' and Talk's Undo hold; the basis (action_basis.siri), the decision row (surface
siri) and the showing (proposals: draft_on_siri) say it came from Siri. The app's shortcut needs the phone unlocked."""
import re
import time
import uuid

import ai_access
import i18n
from machine import action_basis
from machine.actions import SIRI_ACTIONS
from machine.store import decision_rows, proposals
from machine.owner_error import OwnerError
import talk_live

OWNER = {'id': 'siri', 'name': 'Siri', 'area': 'both', 'messages': False}  # the owner's own reads: every area, no messages
SAID = 5          # items Siri reads out of a list
ITEM_CHARS = 90   # each item, cut at a word
TODO_ID = re.compile(r'[a-f0-9]{16}')


def spoken(text, limit=ITEM_CHARS):
    """One plain line for Siri: the untrusted marks off, spacing evened, cut at a word."""
    words = ' '.join(ai_access.unmarked(text).split())
    if len(words) <= limit:
        return words
    cut = words[:limit - 1].rsplit(' ', 1)[0]
    return cut.rstrip(' ,;:.-') + '…'


def listed(items):
    return '; '.join(items[:SAID]) + ('.' if items else '')


class SiriApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = dict.fromkeys(SIRI_ACTIONS, 'siri_action')

    def siri_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner uses Siri, from their own phone app')
        args = args if isinstance(args, dict) else {}
        return getattr(self, name)(args)

    def siri_tool(self, tool, args):
        return getattr(self, 'ai_tool_' + tool)(OWNER, args)[0]

    def siri_add(self, args):
        """Add a to-do: the owner's own words, as New to-do takes them."""
        text = ' '.join(str(args.get('text') or '').split())
        if not text:
            raise OwnerError(i18n.t('Say what needs doing'))
        saved = self.new_card({'text': text, 'via': 'siri'})
        return {'id': saved['id'], 'title': saved['title'], 'say': i18n.t('Added: {}', spoken(saved['title']))}

    def siri_todos(self, args):
        """Open to-dos for Siri to pick from (Snooze, Mark done, Send), newest first; with drafts only those with a
        draft ready to send. query narrows by words in the title, ids to the ones Siri picked before."""
        found = self.siri_tool('list_todos', {'status': 'open', 'limit': 50})['todos']
        words = ' '.join(str(args.get('query') or '').lower().split())
        ids = {str(x) for x in args.get('ids') or [] if TODO_ID.fullmatch(str(x))} if isinstance(args.get('ids'), list) else None
        out = [{'id': t['id'], 'title': spoken(t['title'], 120), 'has_draft': bool(t.get('has_draft'))} for t in found]
        if words:
            out = [t for t in out if words in t['title'].lower()]
        if ids is not None:
            out = [t for t in out if t['id'] in ids]
        if args.get('drafts') is True:
            out = [t for t in out if t['has_draft'] and len(self.talk_drafts(t['id'])) == 1]
        return {'todos': out[:25]}

    def siri_person(self, args):
        """What's open with a person or organization: the strongest Graph match's open to-dos and promises."""
        name = ' '.join(str(args.get('name') or '').split())[:120]
        if len(name) < 2:
            raise OwnerError(i18n.t('Say who it is about.'))
        found = self.siri_tool('search_graph', {'query': name, 'limit': 1})['found']
        if not found:
            return {'say': i18n.t('No one called {} in your Graph.', spoken(name, 60))}
        record = self.siri_tool('get_graph_record', {'id': found[0]['id']})
        who = spoken(record['name'], 60)
        todos = [spoken(t['title']) for t in record.get('todos') or []]
        promises = [spoken(p['what']) for p in record.get('promises') or []]
        if not todos and not promises:
            return {'id': record['id'], 'name': who, 'say': i18n.t('Nothing open with {}.', who)}
        parts = [i18n.t('{} open to-dos with {}: {}', record.get('todos_total', len(todos)), who, listed(todos))] if todos else []
        if promises:
            parts.append(i18n.t('{} open promises: {}', record.get('promises_total', len(promises)), listed(promises)))
        return {'id': record['id'], 'name': who, 'todos': todos[:SAID], 'promises': promises[:SAID], 'say': ' '.join(parts)}

    def siri_promises(self, args):
        """What the owner promised and hasn't done yet, soonest due first."""
        found = self.siri_tool('list_promises', {'direction': 'mine', 'limit': 50})
        mine = sorted(found['promises'], key=lambda p: (p.get('due') or '9999', p.get('made_at') or ''))
        if not mine:
            return {'say': i18n.t('No open promises.')}
        items = [spoken(p['what']) + (' (' + i18n.t('due {}', p['due']) + ')' if p.get('due') else '') for p in mine]
        return {'promises': items[:SAID], 'say': i18n.t('{} open promises: {}', found.get('total', len(mine)), listed(items))}

    # ------------------------------------------------------------------ sending, after Siri's own confirmation

    def siri_draft(self, args):
        """The draft Siri asks to send: the to-do's only ready one, pinned by its revision and digest, with who it goes
        to, the subject and the whole text, to show and say before Siri's confirmation."""
        sid = str(args.get('id') or '')
        if not TODO_ID.fullmatch(sid):
            raise OwnerError(i18n.t('That to-do is gone.'))
        drafts = self.talk_drafts(sid)
        if len(drafts) > 1:
            return {'status': 'several', 'say': i18n.t('This to-do has more than one draft. Pick one in The Machine.')}
        if not drafts:
            return {'status': 'none', 'say': i18n.t('This to-do has no draft ready to send.')}
        action = drafts[0]
        everyone, name = self.talk_who(action)
        draft = self.talk_spoken(action, everyone)
        text = str(action.get('body') or action.get('message') or '') if action['kind'] != 'doc_write' else draft['text']  # at any length
        asked = talk_live.question(action, name)
        heard = ', '.join(everyone[:5]) + (' ' + draft['how'] if draft['how'] else '')
        say = i18n.t('To {}.', heard) + (' ' + i18n.t('Subject: {}.', draft['subject']) if draft.get('subject') else '') + ' ' + text + ' ' + asked
        return {'status': 'ready', 'id': sid, 'revision': action['revision'], 'digest': talk_live.digest(action), 'to': everyone[:20],
                'how': draft['how'], 'subject': draft.get('subject') or '', 'text': text, 'question': asked, 'say': say}

    def siri_send(self, args):
        """Siri's confirmation came: exactly the pinned draft goes, held for Undo, when it is still as it was shown."""
        sid, revision, digest = str(args.get('id') or ''), str(args.get('revision') or ''), str(args.get('digest') or '')
        if not TODO_ID.fullmatch(sid) or not revision or not digest:
            raise OwnerError(i18n.t('That to-do is gone.'))
        action = self.talk_draft(sid, revision)
        if not action or talk_live.digest(action) != digest:
            return {'status': 'changed', 'say': i18n.t('The draft changed. Here is the new one.')}
        approval = 'siri-' + uuid.uuid4().hex
        with self.store.connect() as db:   # shown and said in full by Siri before the confirmation: kept as such
            shown = proposals.presented(db, sid, revision)
            talk_live.saw(db, sid, revision, digest, int(time.time() * 1000), shown, 'draft_on_siri')
        try:
            with decision_rows.tapped({'suggestion_id': sid, 'rev': shown or None}, surface='siri'):
                done = self.store.confirm_action(sid, revision, approval, 'voice', hold=talk_live.UNDO_SECONDS, basis=action_basis.siri(approval))
        except OwnerError as error:
            return {'status': 'refused', 'say': str(error)}
        except ValueError:
            return {'status': 'changed', 'say': i18n.t('The draft changed. Here is the new one.')}
        if done.get('duplicate'):
            return {'status': done['status'], 'say': i18n.t('That one is already on its way.')}
        return {'status': 'queued', 'approval_id': approval, 'undo_seconds': talk_live.UNDO_SECONDS,
                'say': i18n.t('Sending in {} seconds. Undo is in its chat in The Machine.', talk_live.UNDO_SECONDS)}
