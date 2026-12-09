"""Reply on a message opened outside its to-do (the message viewer from a timeline, a Graph page or Search, an Inbox
row): a reply window right there, in the send dialog every draft uses (dashboard/events-reply-window.js). A mixin of
assistant.App (APP_MIXINS).

message_reply says where the reply goes (machine/reply_target.py: its kind of send, who, the subject and From of an
email reply in its thread), and with draft:true also writes a draft in one small turn (machine/prompts/message_reply.py)
that the owner edits in the window; nothing is kept from that turn. message_reply_send takes exactly what the window
shows: the draft is checked as every draft is (CardActionsApp.draft_checked: thread, chat, Slack thread, WhatsApp
quote), then kept on a record of its own, as New email keeps its email (Store.owner_card, accepted so no review or run
reads it, with the message as its evidence) and returned for the dashboard to send that exact revision with
confirm_action, the one way a draft goes out. Its outbox, Activity line and outcome are a sent draft's. Nothing is
sent here, and no to-do waits: the record is done once the send went through."""
import datetime
import email.utils
import json
import sqlite3

import graph
import help_chat
import i18n
import mail_senders
import timeutil
from machine import model_reply, owner_name, reply_target
from machine.kinds import SENDS
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.prompts import bias, message_reply as reply_prompt
from machine.sources.slack import slack_named
from machine.store.voices import EVENT_CHANNELS, voice_lines
from models import has_model

BEFORE, AFTER = 8, 4   # messages around the one answered that the draft's turn reads
TIMEOUT = 45           # seconds the draft's turn may take


def quoted(view, own):
    """The message answered, for the reply's quote (machine/mail_quotes.py quote_tail): "On Tue, Dec 8, 2026 at 14:00, Sam Lee
    <sam@x.example> wrote:" in the owner's time, and what it said. own: the owner's address, for a follow-up on their own."""
    when = datetime.datetime.fromisoformat(str(view['occurred_at']).replace('Z', '+00:00'))
    when = (when if when.tzinfo else when.replace(tzinfo=datetime.timezone.utc)).astimezone(timeutil.local_tz())
    who = ' '.join(str(view.get('from') or '').split())[:300]
    who = own if view.get('reply') == 'follow_up' or not who else who
    stamp = f"{when:%a}, {when:%b} {when.day}, {when.year} at {when:%H:%M}"
    return {'wrote': i18n.t('On {}, {} wrote:', stamp, who)[:400], 'text': str(view.get('body') or '')[:20000]}


class MessageReplyApp:
    ACTIONS = {'message_reply': 'message_reply_action', 'message_reply_send': 'message_reply_send_action'}

    def message_reply_target(self, args):
        """(event id, its view, its reply target) for a message Reply is offered on (Store.event_views), else OwnerError."""
        try:
            event_id = int(args.get('event'))
        except (TypeError, ValueError):
            raise ValueError('event is a message id') from None
        view = next(iter(self.store.event_views([event_id])), None)
        with self.store.connect() as db:  # the message as the viewer had it (slack_named), so both find the same target
            row = db.execute('SELECT account_id,kind,title,metadata FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone()
            row = row and slack_named(db, [dict(row)])[0]
        found = view and view.get('reply') and row and reply_target.target(
            row['kind'], row['account_id'], json.loads(row['metadata'] or '{}'), row['title'], view['reply'] == 'follow_up',
            self.config.get('accounts', []))
        if not found:
            raise OwnerError(i18n.t('This message can’t be answered from here'))
        return event_id, {**view, 'account_id': row['account_id'], 'kind_of': row['kind']}, found

    def message_reply_action(self, name, args, owner_dashboard=False):
        """The window: {'kind', 'to', 'subject' and 'from' for an email, 'pic' for a chat}; with draft:true also 'body', a
        draft to edit."""
        if not owner_dashboard:
            raise OwnerError(i18n.t('Only the owner replies, from the dashboard'))
        event_id, view, found = self.message_reply_target(args)
        out = {'kind': found['kind'], 'to': found['name'], 'follow_up': view['reply'] == 'follow_up',
               **({'subject': found['subject'], 'from': found['from'], 'people': found['people']} if found['kind'] == 'email' else {})}
        pic = found['kind'] != 'email' and self.message_reply_photo(event_id)
        if pic:  # a chat's head shows who it's with as a chat app does: their photo
            out['pic'] = pic
        if args.get('draft') is True:
            out['body'] = self.message_reply_draft(event_id, view, found)
        return out

    def message_reply_photo(self, event_id):
        """The photo of the one person a chat message is with, as their Graph page shows it (a photo saved on this Machine,
        api/person-photo), else '': a group, someone the Graph doesn't know yet, or no photo."""
        try:
            with self.store.connect() as db:
                rows = db.execute("SELECT DISTINCT n.id,n.info FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id "
                                  "WHERE g.event_id=? AND g.probable=0 AND n.kind='person'", (event_id,)).fetchall()
        except sqlite3.OperationalError:  # no Graph built yet
            return ''
        if len(rows) != 1:
            return ''
        try:
            photo = str(((json.loads(rows[0]['info'] or '{}') or {}).get('profile') or {}).get('photo') or '')
        except (ValueError, AttributeError):
            return ''
        return photo if graph.PICTURE.fullmatch(photo) else ''

    def message_reply_draft(self, event_id, view, found):
        """Draft it for me: one turn on the lighter model background work uses (search_ask_model), over the message and
        the conversation around it, how the owner writes on that channel and the plain-writing line. Its text only."""
        stand_in = getattr(self, 'ask_model', None)  # a stand-in in the sandbox and tests: (config, prompt)
        if not stand_in and not has_model(self.config, wait=False):
            raise OwnerError(i18n.t('No AI is set up to draft it. Write it yourself.'))
        around = self.store.message_context(None, event=event_id) or {}
        messages = [*(around.get('before') or [])[-BEFORE:], view, *(around.get('after') or [])[:AFTER]]
        channel = EVENT_CHANNELS.get(view['kind_of']) or SENDS[found['kind']]['name']
        voices = [v for v in self.store.voices() if v['channel'] in (channel, 'All')]
        voice = ('How the owner writes, per channel; follow each line as written:\n' + '\n'.join(
            f"- {v['channel']}:{voice_lines(v['text'])}" for v in voices)) if voices else ''
        if stand_in:
            turn, model = (lambda text: stand_in(self.config, text)), None
        else:
            import model_service
            model, thinking = self.search_ask_model()
            turn = lambda text: model_service.run(self.config, text, model, thinking, timeout=TIMEOUT)  # noqa: E731
        text = reply_prompt.prompt(owner_name.full_name(self.config), channel, found['name'], messages, view['reply'] == 'follow_up',
                                   voice, bias.plain_writing(model), i18n.prompt_rule())
        try:
            return model_reply.ask(turn, text, reply_prompt.parse)
        except (help_chat.Unavailable, model_reply.Unreadable) as error:
            LOG.info('message reply draft not written error=%s', type(error).__name__)
            raise OwnerError(i18n.t('Couldn’t draft it just now. Write it yourself or try again.')) from None

    def message_reply_send_action(self, name, args, owner_dashboard=False):
        """Send in the window: the reply as typed, checked and kept as a ready draft on its record. Nothing is sent here:
        the dashboard confirms exactly this revision (confirm_action). {'suggestion_id', 'revision'}."""
        if not owner_dashboard:
            raise OwnerError(i18n.t('Only the owner replies, from the dashboard'))
        event_id, view, found = self.message_reply_target(args)
        body = str(args.get('body') or '').strip()
        if not body:
            raise OwnerError(i18n.t('Write the message first.'))
        draft = {**reply_target.fields(found), 'body': body}
        if found['kind'] == 'email':
            draft['subject'] = ' '.join(str(args.get('subject') or '').split())
            if not draft['subject']:
                raise OwnerError(i18n.t('Add a subject first.'))
            # the recipients as the window shows them (Reply or Reply all, chips added or taken out), each an address
            for field in ('to', 'cc', 'bcc'):
                if isinstance(args.get(field), list):
                    draft[field] = list(dict.fromkeys(a for _, a in mail_senders.addresses([str(x) for x in args[field][:20]])))
            if not draft['to']:
                raise OwnerError(i18n.t('Add who it goes to first.'))
            draft['quote'] = quoted(view, found['from'])
        # checked before anything is kept, with the message as the record's evidence and the mailbox it goes from
        accounts = list(dict.fromkeys([view['account_id'], draft['account_id']]))
        _, action, _ = self.draft_checked({'event_ids': json.dumps([event_id]), 'account_ids': json.dumps(accounts)},
                                          {'suggestion_id': '', 'next_action': draft})
        mine = view['reply'] == 'follow_up'
        raw = str(found['name'] or '').split(',')[0]
        who = ' '.join((email.utils.parseaddr(raw)[0] or raw).split())[:80]
        title = (i18n.t('Follow up with {}', who) if mine else i18n.t('Reply to {}', who)) if who else (
            i18n.t('Follow up on this message') if mine else i18n.t('Reply to this message'))
        card = self.store.owner_card(title, view['account_id'], work=self.is_work([view['account_id']]), attach=[event_id], accepted=True)
        self.store.prepare(card['id'], i18n.t('A reply you wrote.'), next_action=action, outcome={'state': 'needs_you', 'needs': 'send the reply'})
        return {'suggestion_id': card['id'], 'revision': action['revision'], 'from_options': action.get('from_options') or []}
