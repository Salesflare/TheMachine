"""Siri on the iPhone app (mobile/ios, App Shortcuts): what each shortcut asks the owner's Machine, under the owner's
own sign-in (the app's keychain copy, the same as the notification buttons), and the words Siri says back.

Nothing here has its own logic for what it reads or does. Ask (siri_ask) is the connector's tools in a loop, as The
Machine in Slack has them (machine/owner_tools.py). A new to-do is the dashboard's New to-do (new_card), with
its words kept as the owner's own and marked as said to Siri. Reads are the connected AIs' tools (machine/app/ai_access.py:
list_todos, search_graph then get_graph_record, list_promises) with a connection that sees every area, and the
words they mark as other people's are unmarked for speaking only (ai_access.unmarked). Snooze and Mark done are the
app's own `decide`, with a `siri-` decision id (decision_rows: surface siri).

Sending is Talk's path (talk.py), for every draft Talk may send (email, Slack, WhatsApp and the other chats, docs):
siri_draft pins the to-do's only draft and hands out a one-time confirmation id, kept here on the Machine with the
to-do, the draft's revision and digest and the time. It gives who it goes to (and Cc, Bcc), the subject, the whole text
and the attachments' names; the app shows and speaks them and asks Siri's own confirmation. siri_send takes that id
once, within Talk's ASK_SECONDS, while the draft is still exactly as handed out, and approves it with the id as its
approval id: a replay, even after Undo, is the same approval (confirm_action: a duplicate) and never sends again. A
changed or expired one is refused, and the app asks again with the draft as it is now. The yes goes the normal
confirm_action way with source 'voice' and Talk's Undo hold; the basis (action_basis.siri), the decision row (surface
siri) and the showing (proposals: draft_on_siri, from the handout kept here) say it came from Siri. The app's shortcut
needs the phone unlocked.

The Android app's assistant functions (mobile/android, AppFunctions: MachineFunctions.kt; Gemini as a rule) ask the
same actions with 'via': 'android'. The library doesn't tell the app which assistant called, so that is all it
claims: confirmation ids start with android-, and the new to-do, the basis and the decision surface say the Android
assistant. No showing is kept: the app hands the draft to a model, which proves no reader. The id handed out decides
which, never the send's own args. The app marks what these answers carry from other people before a model reads it."""
import re
import threading
import time
import uuid

from machine import ai_access
import i18n
from machine import action_basis, owner_tools
from machine.actions import SIRI_ACTIONS
from machine.kinds import SENDS
from machine.store import action_effects, decision_rows, proposals
from machine.owner_error import OwnerError
from machine import talk_live

OWNER = {'id': 'siri', 'name': 'Siri', 'area': 'both', 'messages': False}  # the owner's own reads: every area, no messages
SAID = 5          # items Siri reads out of a list
ITEM_CHARS = 90   # each item, cut at a word
TODO_ID = re.compile(r'[a-f0-9]{16}')
CONFIRM_ID = re.compile(r'(?:siri|android)-[a-f0-9]{32}')
KEPT = 50         # confirmation ids handed out and kept at once (the oldest go first)
LOCK = threading.Lock()


def app_name(action):
    """The app a draft goes out in, as machine/kinds.py names it (a name, never translated)."""
    return (SENDS.get(action.get('kind')) or {}).get('name') or ''


def asked(action, name):
    """Siri's confirm question for one draft, in the owner's language, whole."""
    kind = action.get('kind')
    if kind == 'doc_reply':
        return i18n.t('Post this reply in the doc?')
    if kind == 'doc_write':
        return i18n.t('Create this doc?') if action.get('op') == 'create' else i18n.t('Save these changes?')
    if kind == 'email':
        return i18n.t('Send this email to {}?', name)
    return i18n.t('Send this {} message to {}?', app_name(action), name) if app_name(action) else i18n.t('Send this message to {}?', name)


def how(action):
    """How it goes, in the owner's language: by email, in the doc, or on the app it goes out in."""
    kind = action.get('kind')
    if kind == 'email':
        return i18n.t('by email')
    if kind in ('doc_reply', 'doc_write'):
        return i18n.t('in the doc')
    return i18n.t('on {}', app_name(action)) if app_name(action) else ''


def spoken(text, limit=ITEM_CHARS):
    """One plain line for Siri: the untrusted marks off, spacing evened, cut at a word."""
    words = ' '.join(ai_access.unmarked(text).split())
    if len(words) <= limit:
        return words
    cut = words[:limit - 1].rsplit(' ', 1)[0]
    return cut.rstrip(' ,;:.-') + '…'


def assistant(args):
    """Which phone assistant asks: 'android' from the Android app's assistant, else Siri (older apps send no via)."""
    return action_basis.ANDROID if args.get('via') == action_basis.ANDROID else action_basis.SIRI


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
        return self.ai_tool(OWNER, tool, args)[0]

    def siri_ask(self, args):
        """Ask The Machine anything, as a connected AI is asked: the connector's tools in a loop on the owner's lighter
        model (machine/owner_tools.py, as The Machine in Slack), answered in a few spoken sentences. A send is never
        made here: Siri's own Send (siri_draft, siri_send) asks its confirmation."""
        text = ' '.join(str(args.get('text') or '').split())[:4000]
        if not text:
            raise OwnerError(i18n.t('Say what you want to know'))
        surface = 'android' if assistant(args) == action_basis.ANDROID else 'siri'
        found = owner_tools.ask(self, surface, text, self.bot_turn, before=[str(b) for b in args.get('before') or [] if isinstance(b, str)][-3:]
                                if isinstance(args.get('before'), list) else ())
        if found.get('answer'):
            return {'say': found['answer']}
        return {'say': found.get('message') or i18n.t('I couldn’t look that up just now. Try again in a minute.'), 'error': True}

    def siri_add(self, args):
        """Add a to-do: the owner's own words, as New to-do takes them."""
        text = ' '.join(str(args.get('text') or '').split())
        if not text:
            raise OwnerError(i18n.t('Say what needs doing'))
        saved = self.new_card({'text': text, 'via': assistant(args)})
        return {'id': saved['id'], 'title': saved['title'], 'say': i18n.t('Added: {}', spoken(saved['title']))}

    def siri_todos(self, args):
        """Open to-dos for Siri to pick from (Snooze, Mark done, Send), newest first; with drafts only those with a
        draft ready to send. query narrows by words in the title, ids to the ones Siri picked before."""
        found = self.siri_tool('list_todos', {'status': 'open', 'limit': 50})['todos']
        words = ' '.join(str(args.get('query') or '').lower().split())
        ids = {str(x) for x in args.get('ids') or [] if TODO_ID.fullmatch(str(x))} if isinstance(args.get('ids'), list) else None
        out = [{'id': t['id'], 'title': spoken(t['title'], 120)} for t in found]
        if words:
            out = [t for t in out if words in t['title'].lower()]
        if ids is not None:
            out = [t for t in out if t['id'] in ids]
        if args.get('drafts') is True:   # any draft Talk may send (talk_drafts), not only an email
            out = [t for t in out if len(self.talk_drafts(t['id'])) == 1]
        return {'todos': [{'id': t['id'], 'title': t['title']} for t in out[:25]]}

    def siri_person(self, args):
        """What's open with a person or organization: the strongest Graph match's open to-dos and promises."""
        name = ' '.join(str(args.get('name') or '').split())[:120]
        if len(name) < 2:
            raise OwnerError(i18n.t('Say who it is about.'))
        got = self.siri_tool('search_graph', {'query': name, 'limit': 1})
        found = got['found']
        if several := got.get('with_label'):  # what several people are to the owner: never one of them
            return {'say': i18n.t('More than one person fits “{}”: {}. Ask again with the name.', spoken(name, 60), listed([spoken(r['name'], 60) for r in several]))}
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

    def siri_handouts(self):
        """The confirmation ids handed out by siri_draft on this Machine: id -> to-do, revision, digest, time, used."""
        return self.__dict__.setdefault('siri_asked', {})

    def siri_draft(self, args):
        """The draft Siri asks to send: the to-do's only ready one, with a one-time confirmation id kept here for its
        revision and digest, and who it goes to, Cc and Bcc, the subject, the whole text and the attachments' names, to
        show and say before Siri's confirmation."""
        sid = str(args.get('id') or '')
        if not TODO_ID.fullmatch(sid):
            raise OwnerError(i18n.t('That to-do is gone.'))
        drafts = self.talk_drafts(sid)
        if len(drafts) > 1:
            return {'status': 'several', 'say': i18n.t('This to-do has more than one draft. Pick one in The Machine.')}
        if not drafts:
            return {'status': 'none', 'say': i18n.t('This to-do has no draft ready to send.')}
        action = drafts[0]
        if action.get('part') and assistant(args) != action_basis.SIRI:  # only Siri shows and says all of it before its question
            return {'status': 'several', 'say': i18n.t('Open this message in The Machine to read and send it.')}
        everyone, name = self.talk_who(action)
        draft = self.talk_spoken(action, everyone)
        text = str(action.get('body') or action.get('message') or '') if action['kind'] != 'doc_write' else draft['text']  # at any length
        by = how(action)
        cc, bcc = ([str(x) for x in action.get(k) or [] if str(x).strip()] for k in ('cc', 'bcc'))
        files = [str(a.get('name') or a.get('filename') or '') for a in action.get('attachments') or [] if isinstance(a, dict)]
        files = [f for f in files if f]
        question = asked(action, name)
        via = assistant(args)
        confirm, at = via + '-' + uuid.uuid4().hex, time.time()
        with LOCK:
            kept = self.siri_handouts()
            for old in [k for k, v in kept.items() if at - v['at'] > talk_live.ASK_SECONDS * 2]:
                kept.pop(old)
            while len(kept) >= KEPT:
                kept.pop(next(iter(kept)))
            kept[confirm] = {'sid': sid, 'revision': action['revision'], 'digest': talk_live.digest(action), 'at': at, 'used': False,
                             'via': via}
        said = lambda who: ', '.join(who) if len(who) < 7 else i18n.t('{} and {} more', ', '.join(who[:5]), len(who) - 5)  # noqa: E731
        parts = [i18n.t('To {}.', said(everyone) + (' ' + by if by else ''))]
        parts += [i18n.t('Cc: {}.', said(cc))] if cc else []
        parts += [i18n.t('Bcc: {}.', said(bcc))] if bcc else []
        parts += [i18n.t('Subject: {}.', draft['subject'])] if draft.get('subject') else []
        with self.store.connect() as db:
            note = action_effects.reply_note(db, sid, action)
        if note:
            parts.insert(0, note['earlier_reply']['warning'] + '.')
            note['earlier_reply']['link'] = self.ai_link(note['earlier_reply']['id'])
        parts += [text]
        parts += [i18n.t('Attachments: {}', ', '.join(files)) + '.'] if files else []
        return {**note, 'status': 'ready', 'id': sid, 'confirm': confirm, 'to': everyone, 'cc': cc, 'bcc': bcc, 'how': by,
                'subject': draft.get('subject') or '', 'text': text, 'attachments': files[:20], 'question': question,
                'say': ' '.join(parts + [question])}

    def siri_send(self, args):
        """Siri's confirmation came: the draft handed out with this confirmation id goes, once, held for Undo, when it
        is still as it was and the id is fresh. Its id is the approval: a replay is a duplicate, never a second send."""
        sid, confirm = str(args.get('id') or ''), str(args.get('confirm') or '')
        if not TODO_ID.fullmatch(sid):
            raise OwnerError(i18n.t('That to-do is gone.'))
        again = {'status': 'changed', 'say': i18n.t('The draft changed. Here is the new one.')}
        with LOCK:
            handed = self.siri_handouts().get(confirm) if CONFIRM_ID.fullmatch(confirm) else None
            if not handed or handed['sid'] != sid:
                return again
            if handed['used']:
                return {'status': 'duplicate', 'say': i18n.t('That one was already answered.')}
            if time.time() - handed['at'] > talk_live.ASK_SECONDS:
                return again
            action = self.talk_draft(sid, handed['revision'])
            if not action or talk_live.digest(action) != handed['digest']:
                return again
            handed['used'] = True
        via = handed.get('via') or action_basis.SIRI   # who it was handed to, never what this call says
        with self.store.connect() as db:
            shown = proposals.presented(db, sid, handed['revision'])
            if via == action_basis.SIRI:   # shown and said in full by Siri before the confirmation: kept as such
                talk_live.saw(db, sid, handed['revision'], handed['digest'], int(handed['at'] * 1000), shown, 'draft_on_siri')
        try:
            with decision_rows.tapped({'suggestion_id': sid, 'rev': shown or None}, surface=via):
                done = self.store.confirm_action(sid, handed['revision'], confirm, 'voice', hold=talk_live.UNDO_SECONDS,
                                                 basis=action_basis.siri(confirm, via))
        except ValueError as error:   # an OwnerError, or Can do things turned off: the reason, never asked again
            return {'status': 'refused', 'say': str(error)}
        if done.get('duplicate'):
            return {'status': 'duplicate', 'say': i18n.t('That one was already answered.')}
        return {'status': 'queued', 'approval_id': confirm, 'undo_seconds': talk_live.UNDO_SECONDS,
                'say': i18n.t('Sending in {} seconds. Undo is in its chat in The Machine.', talk_live.UNDO_SECONDS)}
