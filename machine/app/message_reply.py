"""Reply in a conversation opened from a to-do, the Inbox, a timeline, a Graph page, or Search: a reply window
right there, in the send dialog every draft uses (dashboard/events-reply-window.js). A mixin of
assistant.App (APP_MIXINS).

message_reply says where the reply goes (machine/reply_target.py: its kind of send, who, the subject and From of an
email reply in its thread), and with draft:true also writes a draft in one small turn (machine/prompts/message_reply.py)
that the owner edits in the window; nothing is kept from that turn. message_reply_send takes exactly what the window
shows: the draft is checked as every draft is (CardActionsApp.draft_checked: thread, chat, Slack thread, WhatsApp
quote), then kept on a record of its own, as New email keeps its email (Store.owner_card, accepted so no review or run
reads it, with the message as its evidence) and returned for the dashboard to send that exact revision with
confirm_action, the one way a draft goes out. Its outbox, Activity line and outcome are a sent draft's. Nothing is
sent here. The record is done once the send went through; a linked to-do counts the send separately.

Files the window uploaded (machine/chat_files.py, under its own draft key) go with a reply whose send path carries them
(machine/kinds.py SENDS files: a WhatsApp reply one, the words its caption; an email up to five); the draft keeps them as
any draft's attachments. Forward (forward:true, an email only) is a new email to
whoever the window names, without the reply's thread headers, the email under the words as Gmail forwards it
(mail_quotes.quote_tail) and exactly the attachments the window still shows (keep), read live (share_files)."""
import contextlib
import datetime
import email.utils
import json
import os
import secrets
import shutil

from machine import chat_files
from machine.sources import chat_groups
from machine.todos import check_now
from machine.people import departures, follow_ups
from machine.help import chat as help_chat
import i18n
from machine.sources import mail_attachments
from machine import mail_senders
import next_actions
from machine import own_addresses
from machine.sending import signatures
from machine.sending import slack_send
import timeutil
from machine import model_reply, owner_name, reply_target, todo_states
from machine.app import inbox
from machine.app.conversation import readable as conversation_readable
from machine.kinds import SENDS
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.prompts import bias, message_reply as reply_prompt
from machine.sources.slack import slack_named
from machine import locale_prefs
from machine.store import inbox_threads, message_view, send_later, sent_echo
from machine.store.voices import EVENT_CHANNELS, voice_lines
from machine.text import shown_body
from models import has_model
from machine.sources.reading import credential

BEFORE, AFTER = 8, 4   # messages around the one answered that the draft's turn reads
TIMEOUT = 45           # seconds the draft's turn may take


def mail_addresses(found):
    """The addresses an email's reply goes to (its To and Cc as the reply window has them)."""
    return [a for p in (*found['people']['to'], *found['people']['cc']) for _, a in mail_senders.addresses(p)]


def mail_group(found, names):
    """An email to several people named as a group chat is: their first names, one per address (the head's "Mila,
    Theo, Ann" when it has no subject, never one of them alone, and its "3 people")."""
    firsts = {}
    for p in (*found['people']['to'], *found['people']['cc']):
        for name, a in mail_senders.addresses(p):
            firsts.setdefault(a, message_view.address_label(name, a, names).split()[0])
    return list(firsts.values())


def said(view):
    """What a message said, as people read it (shown_body: never the review's quoted-history marker), at most 20,000
    characters, and whether that is less than all of it (the stored copy or the view was cut, or this cap)."""
    text, cut = shown_body(view.get('body'))
    return text[:20000], bool(cut or view.get('clipped') or len(text) > 20000)


def quoted(view, own):
    """The message answered, for the reply's quote (machine/mail_quotes.py quote_tail): "On Tue, Dec 8, 2026 at 14:00, Sam Lee
    <sam@x.example> wrote:" in the owner's time, and what it said. own: the owner's address, for a follow-up on their own."""
    when = datetime.datetime.fromisoformat(str(view['occurred_at']).replace('Z', '+00:00'))
    when = (when if when.tzinfo else when.replace(tzinfo=datetime.timezone.utc)).astimezone(timeutil.local_tz())
    who = ' '.join(str(view.get('from') or '').split())[:300]
    who = own if view.get('reply') == 'follow_up' or not who else who
    return {'wrote': i18n.t('On {}, {} wrote:', locale_prefs.at_text(when, year=True), who)[:400], 'text': said(view)[0]}


def forwarded(view, own):
    """A forward's quote (mail_quotes.quote_tail), as Gmail forwards: the line, the email's From (own: the owner's
    address, for their own email, which the view calls You), Date, Subject and To, then what it said. The window shows
    this same quote (message_reply forward:true) and sends it."""
    when = datetime.datetime.fromisoformat(str(view['occurred_at']).replace('Z', '+00:00'))
    when = (when if when.tzinfo else when.replace(tzinfo=datetime.timezone.utc)).astimezone(timeutil.local_tz())
    who = ' '.join(str(view.get('from') or '').split())[:300]
    who = own if view.get('reply') == 'follow_up' or who in ('', 'You') else who
    head = [i18n.t('From: {}', who),
            i18n.t('Date: {}', locale_prefs.at_text(when, year=True)),
            i18n.t('Subject: {}', ' '.join(str(view.get('title') or '').split())[:300]),
            i18n.t('To: {}', ' '.join(', '.join(mail_senders.recipients(view.get('to'))).split())[:300])]
    return {'wrote': '---------- ' + i18n.t('Forwarded message') + ' ---------', 'text': said(view)[0],
            'forward': [x[:1000] for x in head if not x.endswith(': ')]}


@contextlib.contextmanager
def readable(config, files):
    """[(name, bytes)] as readable files in the private folder runs read from (mail_attachments.open_root), only for
    the draft's check, which takes its own copy (next_actions.store_attachments): their paths, gone after."""
    if not files:
        yield []
        return
    base = mail_attachments.open_root(config, create=True)
    if not base:
        raise OwnerError(i18n.t('Couldn’t attach the files on this computer'))
    folder = base / ('reply-' + secrets.token_hex(8))
    folder.mkdir(mode=0o700)
    try:
        paths, names = [], set()
        for name, data in files:
            name, n = chat_files.plain_name(name) or 'attachment', 1
            stem, ext = os.path.splitext(name)
            while name.lower() in names:  # two files of the same name keep both
                n += 1
                name = f'{stem} ({n}){ext}'
            names.add(name.lower())
            fd = os.open(folder / name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, 'O_NOFOLLOW', 0), 0o600)
            with os.fdopen(fd, 'wb') as out:
                out.write(data)
            paths.append(str(folder / name))
        yield paths
    finally:
        shutil.rmtree(folder, ignore_errors=True)


class MessageReplyApp:
    ACTIONS = {'cancel_send': 'cancel_send_action',
               'message_reply': 'message_reply_action', 'message_reply_send': 'message_reply_send_action', 'message_info': 'message_info_action',
               'message_person': 'message_person_action', 'message_reply_status': 'message_reply_status_action',
               'message_react': 'message_react_action', 'message_mentions': 'message_mentions_action'}

    def mention_names(self, account_id, chat_id):
        """The names of a WhatsApp group's members an "@" in the box can tag (chat_groups.mentionable); their numbers
        stay here, for the send (whatsapp_send.mention_wire)."""
        with self.store.connect() as db:
            return [p['name'] for p in chat_groups.mentionable(db, self.config, account_id, chat_id)]

    def message_mentions_action(self, name, args, owner_dashboard=False):
        """{'names'} for a to-do's WhatsApp draft to a group, as the reply window has them (mention_names)."""
        if not owner_dashboard:
            raise OwnerError(i18n.t('Only the owner replies, from the dashboard'))
        account = next((a for a in self.config.get('accounts', []) if a.get('id') == args.get('account_id') and a.get('service') == 'whatsapp'), None)
        if not account or not isinstance(args.get('chat_id'), str):
            return {'names': []}
        return {'names': self.mention_names(account['id'], args['chat_id'])}

    def message_react_action(self, name, args, owner_dashboard=False):
        from machine import reaction_send
        return reaction_send.send(self, args, owner_dashboard)

    def cancel_send_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError(i18n.t('Only the owner replies, from the dashboard'))
        with self.store.connect() as db:
            return send_later.cancel_job(db, str(args.get('job_id') or '')[:64], str(args.get('approval_id') or '')[:200], timeutil.now())

    def message_person_action(self, name, args, owner_dashboard=False):
        """Find an existing one-to-one Inbox conversation for a person in a message."""
        if not owner_dashboard:
            raise OwnerError(i18n.t('Only the owner replies, from the dashboard'))
        from machine.sources import browser_history
        key = str(args.get('key') or '')[:320]
        if not key or not inbox.on(self.config):
            return {}
        readable = set(browser_history.readable(self.config['accounts']))
        own = self.owner_emails()
        with self.store.connect() as db:
            row = db.execute('SELECT kind,account_id FROM events WHERE id=? AND deleted=0', (int(args['event']),)).fetchone()
            if not row or row['account_id'] not in readable:
                return {}
            return inbox.direct_person(db, row, key, own)

    def message_reply_status_action(self, name, args, owner_dashboard=False):
        """Where a reply the window sent is ({'state': 'sending' | 'sent' | 'not_sent', 'at', 'error'}): its bubble's
        Sending…, then its time, or Not sent · Retry (dashboard/events-reply-sent.js)."""
        if not owner_dashboard:
            raise OwnerError(i18n.t('Only the owner replies, from the dashboard'))
        with self.store.connect() as db:
            result = sent_echo.status(db, str(args.get('suggestion_id') or '')[:64], self.config.get('accounts', []),
                                      self.store.owner_user_ids, args.get('event'))
        if (eid := result.pop('event_id', None)) and (items := conversation_readable(self.store.event_views([eid]))):
            result['message'] = items[0]
            result['synced'] = not items[0].get('send_local')
        return result

    def inbox_slack_target(self, args):
        """Only the owner dashboard calls this. Resolve both the conversation and the optional thread from evidence."""
        if args.get('inbox') is not True:
            return None
        event_id = int(args['event'])
        with self.store.connect() as db:
            row = db.execute('SELECT account_id,kind,metadata FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone()
            found = row and reply_target.slack_channel(row['kind'], row['account_id'], json.loads(row['metadata']), self.config['accounts'])
            if not found:
                return None
            if args.get('thread_event'):  # 0 or none: the conversation itself
                event_id = int(args['thread_event'])
                ts, _ = self.slack_thread_of(db, event_id, found['account_id'], found['channel_id'])
                found['thread_ts'] = ts
        return event_id, found

    def slack_thread_of(self, db, event_id, account_id, channel_id):
        """(ts, whether the message is a reply in it) of the thread a stored message of this conversation is in, or starts."""
        row = db.execute("SELECT metadata FROM events WHERE id=? AND account_id=? AND kind='slack.message' AND deleted=0",
                         (event_id, account_id)).fetchone()
        meta = json.loads(row['metadata']) if row else {}
        ts = str(meta.get('thread_ts') or meta.get('message_ts') or '')
        if not channel_id or meta.get('channel_id') != channel_id or not reply_target.SLACK_TS.fullmatch(ts):
            raise OwnerError(i18n.t('This message can’t be answered from here'))
        return ts, ts != str(meta.get('message_ts') or '')

    def slack_dm_thread(self, event_id, args, thread):
        """Where a reply from the window goes in a Slack direct message: the thread of `thread_event`, the conversation
        itself when that is 0, and without one (a page from before it said so) the thread the message is a reply in. So
        what came after the message never moves it, unlike a to-do's draft (next_actions.slack_thread). thread: that
        rule's answer, which a channel keeps."""
        with self.store.connect() as db:
            row = db.execute('SELECT account_id,metadata FROM events WHERE id=?', (event_id,)).fetchone()
            meta = json.loads(row['metadata'])
            channel = str(meta.get('channel_id') or '')
            if meta.get('conversation_type') != 'dm' and not channel.startswith('D'):
                return thread
            asked = args.get('thread_event')
            if asked == 0:
                return None
            ts, reply = self.slack_thread_of(db, event_id if asked is None else int(asked), row['account_id'], channel)
        return {'channel_id': channel, 'ts': ts, 'dm': True} if reply or asked is not None else None

    def slack_reply_echo(self, found, ids):
        """The owner sees their own approved send until the exact Slack receipt appears in this account's signals."""
        posts = {}
        with self.store.connect() as db:
            for sid in ids[:20]:
                row = db.execute('SELECT id,approval_id,status,payload,message_id,error FROM action_jobs WHERE suggestion_id=? ORDER BY created_at DESC LIMIT 1',
                                 (str(sid),)).fetchone()
                if not row:
                    continue
                action = json.loads(row['payload'])
                if any(action.get(k) != found[k] for k in ('kind', 'account_id', 'channel_id')):
                    continue
                post = posts[sid] = {'status': row['status'], **send_later.cancel_option(row, action['kind'])}
                if send_later.owner_cancelled(db, row):
                    post['owner_cancelled'] = True
                if row['error']:
                    post['error'] = row['error']
                if row['status'] == 'sent' and str(row['message_id']).startswith('slack:' + found['channel_id'] + ':'):
                    event = db.execute("SELECT id,deleted FROM events WHERE account_id=? AND kind='slack.message' AND source_id=?",
                                       (found['account_id'], row['message_id'][6:])).fetchone()
                    post['synced'] = bool(event)
                    if not event:
                        event = db.execute("SELECT id,deleted FROM events WHERE account_id=? AND source_id=?",
                                           (found['account_id'], sent_echo.source_id('slack.message', {}, row['message_id'], ''))).fetchone()
                    if event:
                        if not event['deleted']:
                            post['message'] = next(iter(self.store.event_views([event['id']])), None)
        return {'echo': posts}

    def slack_reply_access(self, found):
        try:
            next_actions.SlackTransport(self.config, credential).channel_access(found)
        except slack_send.SlackReadOnly as error:
            return str(error)
        except (OSError, RuntimeError, ValueError, KeyError):
            return i18n.t(slack_send.SLACK_CANNOT_POST)
        return ''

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
            # every address of the owner's (each alias a mailbox sends as, each one found as theirs), never in To or Cc
            own = own_addresses.yours(db, self.config) | {a for found in own_addresses.senders(db, self.config).values() for a in found}
        found = view and view.get('reply') and row and reply_target.target(
            row['kind'], row['account_id'], json.loads(row['metadata'] or '{}'), row['title'], view['reply'] == 'follow_up',
            self.config.get('accounts', []), own)
        if not found:
            raise OwnerError(i18n.t('This message can’t be answered from here'))
        return event_id, {**view, 'account_id': row['account_id'], 'kind_of': row['kind']}, found

    def message_reply_action(self, name, args, owner_dashboard=False):
        """The window: {'kind', 'to' (who it's with; a group's or channel's own name), 'subject' and 'from' for an email
        (with its From choices and signatures: message_reply_from), 'pic' with one person or a group's own picture};
        with draft:true also 'body', a draft to edit."""
        if not owner_dashboard:
            raise OwnerError(i18n.t('Only the owner replies, from the dashboard'))
        if args.get('named') is True:
            return {'alone': self.message_reply_alone(int(args['event']))}
        if slack := self.inbox_slack_target(args):
            event_id, found = slack
            if isinstance(args.get('echo'), list):
                return self.slack_reply_echo(found, args['echo'])
            return {'kind': 'slack', 'slack_channel': True, 'group': True,
                    'to': self.message_group_title(event_id) or i18n.t('Slack channel'),
                    'why': self.slack_reply_access(found), 'broadcast': slack_send.SLACK_BROADCAST,
                    **self.message_reply_activity(event_id)}
        event_id, view, found = self.message_reply_target(args)
        out = {'kind': found['kind'], 'to': found['name'], 'follow_up': view['reply'] == 'follow_up',
               **(self.message_reply_activity(event_id) if not args.get('draft') else {}),
               **({'subject': found['subject'], 'from': found['from'], 'people': found['people']} if found['kind'] == 'email' else {})}
        if person := view.get('conversation_person'):
            out['person'] = {**person, 'kind': view['kind_of']}
        names = {}
        if found['kind'] == 'email':
            addresses = mail_addresses(found)
            with self.store.connect() as db:
                nodes = message_view.address_people(db, addresses)
                names = message_view.address_names(db, addresses, people=nodes)
                at = db.execute('SELECT occurred_at FROM events WHERE id=?', (event_id,)).fetchone()[0]
                if left := {a: x for a, x in departures.left(db, addresses).items() if x['said_on'] >= at[:10]}:  # since this message
                    out['left'] = left
            out['to'] = message_view.named(out['to'], names)
        # the head shows who it's with as a chat app does: their photo ('pic') and Graph person ('node'); a group, a
        # channel or an email to several people shows the group ('group': true, an email's its people's first names), never
        # one member's; an email's people each with theirs ('nodes', by address)
        if self.message_group(event_id, found):
            out['group'] = mail_group(found, names) if found['kind'] == 'email' else True
            # titled by the conversation's own name, as its Inbox row is ("#channel"), never by who wrote this message
            if found['kind'] != 'email':
                out['to'] = self.message_group_title(event_id) or self.message_reply_who(event_id, out['follow_up'])
            pic = found['kind'] != 'email' and self.message_group_pic(event_id)
            if pic:  # the group's own picture, from its source (machine/sources/chat_groups.py); never a member's
                out['pic'] = pic
            if found['kind'] == 'whatsapp' and (names := self.mention_names(found['account_id'], found['chat_id'])):
                out['mention'] = names  # "@" in the box lists them (events-mention-picker.js)
        else:
            out.update(self.message_reply_person(event_id))
            if found['kind'] != 'email':  # who it's with, as its Inbox row names them (inbox.who_with); an email's is its To
                out['to'] = self.message_reply_who(event_id, out['follow_up'])
        if found['kind'] != 'email' and out['to']:  # the draft is to the one the window names
            found = {**found, 'name': out['to']}
        if found['kind'] == 'email':
            if nodes:
                out['nodes'] = nodes
            out['senders'], out['signatures'] = self.message_reply_from(found)
            out['me'] = self.message_reply_me(out['senders'])
        if args.get('draft') is True:
            out['body'] = self.message_reply_draft(event_id, view, found)
        if args.get('forward') is True and found['kind'] == 'email':  # Forward: the email as it goes (shown as sent) and its files
            out.update(quote=forwarded(view, found['from']), clipped=said(view)[1],
                       files=[{'id': str(a['id']), 'name': a['name'], 'size': a.get('size') or 0} for a in self.share_files(event_id) or []])
        return out

    def message_reply_alone(self, event_id):
        """Whether no other conversation of this message's kind goes by its name (dashboard/todos-send.js replyOld): asked
        only for a reply the browser still keeps under a name, from before it kept them by conversation."""
        with self.store.connect() as db:
            thread = ','.join(inbox_threads.THREAD_SQL[k] for k in check_now.THREAD_FIELDS['chat'])
            ids = [r[0] for r in db.execute(f'SELECT MAX(id) FROM events WHERE deleted=0 AND kind=(SELECT kind FROM events WHERE id=?) '
                                            f'GROUP BY account_id,COALESCE({thread},id)', (event_id,))]
        views = [v for n in range(0, len(ids), 200) for v in self.store.event_views(ids[n:n + 200])]
        name = next((v.get('chat') for v in self.store.event_views([event_id])), None)
        return bool(name) and sum(v.get('chat') == name for v in views) == 1

    def message_reply_activity(self, event_id):
        """Approved sends are visible while pending and beyond the first page around an older source."""
        with self.store.connect() as db:
            row = db.execute('SELECT id,kind,account_id,metadata FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone()
            key = inbox_threads.conversation_id(row)
            activity = sent_echo.recent_replies(db, row, self.config['accounts'], self.store.owner_user_ids)
        ids = [a['event'] for a in activity if 'event' in a]
        recent = [a for a in activity if 'sid' in a] + (conversation_readable(self.store.event_views(ids)) if ids else [])
        return {'reply_thread': key, **({'recent': recent} if recent else {})}

    def message_info_action(self, name, args, owner_dashboard=False):
        """Conversation info, from the reply window's head or ⋮ (or the message viewer's ⋮): its people, organizations,
        projects and to-dos, as the Graph links the conversation around this message (message_view.conversation_info).
        A group's also lists the members its source does, and 'head': {'pic'} with its own picture when one is kept.
        CRM mail shows its contact and everyone else on the message, even when it can't be answered here."""
        if not owner_dashboard:
            raise OwnerError(i18n.t('Only the owner replies, from the dashboard'))
        try:
            event_id, _, found = self.message_reply_target(args)
        except OwnerError:
            event_id, found = int(args['event']), {'kind': None}
            with self.store.connect() as db:
                if not db.execute('SELECT 1 FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone():
                    raise
        around = self.store.message_context(None, event=event_id) or {}
        anchor = self.store.event_views([event_id])
        head = anchor[0].get('conversation_person') if anchor else None
        views = [*(around.get('before') or ()), *anchor, *(around.get('after') or ())]
        ids = [event_id, *(m['event_id'] for m in views if isinstance(m.get('event_id'), int))]
        group = found['kind'] != 'email' and self.message_group(event_id, {'kind': None})
        with self.store.connect() as db:
            info = {**message_view.conversation_info(db, ids), **message_view.conversation_files(db, views)}
            if group:  # a group's people: everyone seen writing in it and the members its source lists, never one member alone
                at = self.message_group_at(db, event_id)
                listed = chat_groups.members(db, *at, owner=chat_groups.owner_check(self.config, db)) if at else []
                info = message_view.with_orgs(db, message_view.with_members(db, info, views, listed))
                pic = at and chat_groups.pic(db, *at)
                return {**info, 'head': {**(info.get('head') or {}), 'pic': pic}} if pic else info
            if head:  # reply targets omit original recipients on Salesflare mail
                mail = message_view.salesflare_participants(db, event_id, self.owner_emails())
            elif found['kind'] != 'email':
                return message_view.with_orgs(db, self.message_info_head(db, event_id, message_view.with_head_person(db, info, event_id)))
            else:  # other email keeps the To and Cc that the reply window has
                mail = {}
                for p in (*found['people']['to'], *found['people']['cc']):
                    for name, address in mail_senders.addresses(p):
                        mail.setdefault(address, name)
            nodes = message_view.address_people(db, list(mail))
            names = message_view.address_names(db, mail, people=nodes)
        known = {p['id']: p for p in info.get('people', ())}
        people = []
        for address, name in mail.items():
            node = nodes.get(address, {})
            person = known.get(node.get('node'))
            shown = (names.get(address) if person else None) or message_view.address_label(name, address, names)
            link = {'id': node['node'], **({'pic': node['pic']} if 'pic' in node else {})} if node else {}
            people.append({**(person or link), 'name': shown, 'addr': address})
        info = {**info, 'people': people} if people else {k: v for k, v in info.items() if k != 'people'}
        if head:
            info['head'] = head
        elif len(mail) == 1:  # with one person: their address under their name at the top
            info['head'] = {'line': next(iter(mail))}
        with self.store.connect() as db:
            info = message_view.with_orgs(db, info)
        if head and 'people' in info:
            # The header already links to this person, but their organization still belongs in the pane.
            node = head.get('node')
            info['people'] = [p for p in info['people'] if p['addr'] != head['line'] and not (node and p.get('id') == node)]
        return info

    def message_info_head(self, db, event_id, info):
        """Conversation info with the line under the name at its top ('head': {'line'}), for a chat with one person: their
        number or address (message_view.head_line), left out when none is known."""
        row = db.execute('SELECT kind,metadata FROM events WHERE id=?', (event_id,)).fetchone()
        person = message_view.event_people(db, [event_id]).get(event_id)
        line = row and message_view.head_line(db, row['kind'], json.loads(row['metadata'] or '{}'), person and person['node'])
        return {**info, 'head': {'line': line}} if line else info

    def message_group(self, event_id, found):
        """Whether a message is with more than one person: a group or channel (message_view.in_group), or an email whose
        reply goes to several."""
        if found['kind'] == 'email':
            return len(set(mail_addresses(found))) > 1
        with self.store.connect() as db:
            row = db.execute('SELECT kind,metadata FROM events WHERE id=?', (event_id,)).fetchone()
        return bool(row) and message_view.in_group(row['kind'], json.loads(row['metadata'] or '{}'))

    def message_group_at(self, db, event_id):
        """(account id, chat id) of the group or channel a chat message is in, as chat_groups keeps it, else None."""
        row = db.execute('SELECT account_id,kind,metadata FROM events WHERE id=?', (event_id,)).fetchone()
        m = json.loads(row['metadata'] or '{}') if row else {}
        chat = m.get('channel_id') if row and row['kind'] == 'slack.message' else m.get('chat_id')
        return (row['account_id'], str(chat)) if row and chat and message_view.in_group(row['kind'], m) else None

    def message_group_title(self, event_id):
        """A group's or channel's own name, the one its Inbox row has (inbox.conversation_title), '' when it has none."""
        with self.store.connect() as db:
            row = db.execute('SELECT account_id,kind,title,metadata FROM events WHERE id=?', (event_id,)).fetchone()
            if not row:
                return ''
            shown = slack_named(db, [dict(row)])[0]
            meta = shown['metadata'] if isinstance(shown['metadata'], dict) else json.loads(shown['metadata'] or '{}')
            return inbox.conversation_title(db, shown, meta, getattr(self.store, 'owner_user_ids', ()) or (),
                                            [self.config.get('owner_name')])

    def message_group_pic(self, event_id):
        """The group's own picture (chat_groups.pic: api/person-photo?p=<key>), None when its source gave none."""
        with self.store.connect() as db:
            at = self.message_group_at(db, event_id)
            return chat_groups.pic(db, *at) if at else None

    def message_reply_who(self, event_id, mine):
        """Who a chat with one person is with, by the same answer as its Inbox row (inbox.who_with), the message read
        as the row reads it (slack_named). mine: the owner's own (Follow up)."""
        with self.store.connect() as db:
            row = dict(db.execute('SELECT id,account_id,kind,title,occurred_at,metadata FROM events WHERE id=?', (event_id,)).fetchone())
            shown = slack_named(db, [{**row, 'body': ''}])[0]
            meta = shown['metadata'] if isinstance(shown['metadata'], dict) else json.loads(shown['metadata'] or '{}')
            return inbox.who_with(db, row, meta, mine)

    def message_reply_from(self, found):
        """An email reply's From choices, as Gmail offers them: the mailbox it goes from first, then its aliases (the
        ones Gmail confirms it sends as, own_addresses.senders), then each other mailbox the owner sends from with its
        own ([{'account_id', 'from'}]); and each mailbox's signature as text ({account_id: text}, machine/sending/signatures.py), the one
        Send adds, so the window shows it under the words."""
        boxes = sorted(self.compose_mailboxes(), key=lambda a: a['id'] != found['account_id'])
        with self.store.connect() as db:
            senders = own_addresses.senders(db, self.config)
        choices, seen = [], set()
        if not any(a['id'] == found['account_id'] for a in boxes):  # its own mailbox, even where a new email can't go from it
            choices, seen = [{'account_id': found['account_id'], 'from': found['from']}], {found['from'].lower()}
        for a in boxes:
            for sender in [a['email'], *(x for x in senders.get(a['id']) or () if a.get('service', 'gmail') == 'gmail')]:
                if sender and sender.lower() not in seen:
                    seen.add(sender.lower())
                    choices.append({'account_id': a['id'], 'from': sender})
        said = {a['id']: signatures.text((signatures.get(self.config, a['id']) or {}).get('html'))[:600] for a in boxes}
        return choices, {k: v for k, v in said.items() if v}

    def message_reply_me(self, senders):
        """{'name', 'pic'} of the owner for their own messages and the compose: their photo when the Graph has one of
        them at an address they send from (address_people), and their name for the initials else."""
        with self.store.connect() as db:
            people = message_view.address_people(db, [s['from'].lower() for s in senders])
            name = owner_name.full_name(self.config, db)
        pic = next((p['pic'] for p in people.values() if 'pic' in p), '')
        return {'name': name, **({'pic': pic} if pic else {})}

    def message_reply_person(self, event_id):
        """{'node', 'pic'} of the one person a message is with, as their Graph page has them (message_view.event_people),
        else {}."""
        with self.store.connect() as db:
            return message_view.event_people(db, [event_id]).get(event_id, {})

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
            turn = lambda text: model_service.run(self.config, text, model, thinking, timeout=TIMEOUT, purpose='message_reply', asked=True)  # noqa: E731
        meal = self.meal_lines(None, '', '', [event_id], reply=True)  # what they can't eat, when this answers whoever arranges it (machine/learning/meal_needs.py)
        text = reply_prompt.prompt(owner_name.told(self.config), channel, found['name'], messages, view['reply'] == 'follow_up',
                                   '\n\n'.join(filter(None, (meal, voice))), bias.plain_writing(model), i18n.prompt_rule())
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
        if slack := self.inbox_slack_target(args):
            event_id, found = slack
            if why := self.slack_reply_access(found):
                raise OwnerError(why)
            name = self.message_group_title(event_id) or i18n.t('Slack channel')
            account = found['account_id']
            action = next_actions.slack_channel_draft({**found, 'to_name': name}, str(args.get('body') or '').strip())
            title = i18n.t('Reply in a thread in {}', name) if found.get('thread_ts') else i18n.t('Post in {}', name)
            return self.keep_reply(event_id, account, title, action, args if found.get('thread_ts') else None)
        event_id, view, found = self.message_reply_target(args)
        forward = args.get('forward') is True
        if forward and found['kind'] != 'email':
            raise OwnerError(i18n.t('Only an email can be forwarded'))
        body = str(args.get('body') or '').strip()
        uploads, originals = self.message_reply_files(args, event_id, found, forward)
        if not body and not forward and not (uploads and found['kind'] == 'whatsapp'):  # an email reply has words (validate)
            raise OwnerError(i18n.t('Write the message first.'))
        # a forward is a new email: none of the reply's thread headers, its own recipients
        draft = {**({k: found[k] for k in ('kind', 'account_id')} if forward else reply_target.fields(found)), 'body': body}
        if found['kind'] == 'email':
            draft['subject'] = ' '.join(str(args.get('subject') or '').split())
            if not draft['subject']:
                raise OwnerError(i18n.t('Add a subject first.'))
            # the recipients as the window shows them (Reply or Reply all, chips added or taken out), each an address
            for field in ('to', 'cc', 'bcc'):
                if isinstance(args.get(field), list):
                    draft[field] = list(dict.fromkeys(a for _, a in mail_senders.addresses([str(x) for x in args[field]])))
            if not draft.get('to'):
                raise OwnerError(i18n.t('Add who it goes to first.'))
            # From another of the owner's mailboxes, picked in the window (message_reply_from): the reply goes from it,
            # still in the thread by its headers
            pick = str(args.get('account_id') or '')
            if pick and pick != draft['account_id']:
                if not any(a['id'] == pick for a in self.compose_mailboxes()):
                    raise OwnerError(i18n.t('Pick a mailbox to send it from.'))
                draft['account_id'] = pick
            draft['quote'] = forwarded(view, found['from']) if forward else quoted(view, found['from'])
        # checked before anything is kept, with the message as the record's evidence and the mailbox it goes from; the
        # files as readable copies in the private folder for just that (next_actions.store_attachments keeps its own)
        accounts = list(dict.fromkeys([view['account_id'], draft['account_id']]))
        with readable(self.config, [*originals, *((n, d) for _, n, d in uploads)]) as paths:
            if paths:
                draft['attachments'] = paths
            # The conversation's event locates the chat; it isn't a message the owner picked to quote.
            _, action, _ = self.draft_checked({'event_ids': json.dumps([event_id]), 'account_ids': json.dumps(accounts)},
                                              {'suggestion_id': '', 'next_action': draft}, use_reply_spots=draft['kind'] == 'slack')
        if action['kind'] == 'slack':
            thread = self.slack_dm_thread(event_id, args, action.pop('thread', None))
            action.update({'thread': thread} if thread else {})
        if uploads:  # the draft keeps its own copy now
            with self.store.connect() as db:
                for file_id, _, _ in uploads:
                    chat_files.remove(db, self.config, 'new:' + str(args['draft']), file_id)
        mine = view['reply'] == 'follow_up'
        raw = str(found['name'] or '').split(',')[0]
        who = ' '.join((email.utils.parseaddr(raw)[0] or raw).split())[:80]
        title = i18n.t('Forward this email') if forward else (i18n.t('Follow up with {}', who) if mine else i18n.t('Reply to {}', who)) if who else (
            i18n.t('Follow up on this message') if mine else i18n.t('Reply to this message'))
        # Editing To/Cc must not turn a message to somebody else into a nudge or an answer.
        addressed = {a.lower() for a in found.get('to', ())} & {a.lower() for k in ('to', 'cc') for a in action.get(k, ())}
        return self.keep_reply(event_id, view['account_id'], title, action, args if not forward and (found['kind'] != 'email' or addressed) else None)

    def keep_reply(self, event_id, account, title, action, args):
        action = {**action, 'reply_event': event_id}
        if args is not None:
            with self.store.connect() as db:
                requested = args.get('reply_todo')
                anchor = db.execute('SELECT id,kind,account_id,metadata FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone()
                if requested is None:
                    linked = follow_ups.waiting_todo(db, event_id, unique=True)
                    if not linked and anchor:
                        matches = inbox_threads.linked(db, anchor, todo_states.OPEN, slack_thread=action.get('thread_ts'))
                        if len(matches) == 1:
                            linked = matches[0]['id']
                elif isinstance(requested, str) and 0 < len(requested) <= 64:
                    linked = requested if anchor and inbox_threads.linked(db, anchor, todo_states.OPEN, requested,
                                                                           slack_thread=action.get('thread_ts')) else None
                else:
                    linked = None
            if linked:
                action['reply_todo'] = linked
        action = next_actions.revise(action)  # bind the saved link to this revision along with the message and files
        card = self.store.owner_card(title, account, work=self.is_work([account]), attach=[event_id], accepted=True)
        self.store.prepare(card['id'], i18n.t('A reply you wrote.'), next_action=action, outcome={'state': 'needs_you', 'needs': 'send the reply'})
        return {'suggestion_id': card['id'], 'revision': action['revision'], 'from_options': action.get('from_options') or []}

    def message_reply_files(self, args, event_id, found, forward):
        """What the reply carries: (the window's uploads as [(id, name, bytes)], machine/chat_files.py under the window's own draft
        key; a forward's email attachments as [(name, bytes)], read live: exactly those the window still shows, `keep`)."""
        uploads = []
        if args.get('files'):
            most = SENDS[found['kind']]['files']  # what its send path carries (a channel without: its window shows no paperclip)
            if not most:
                raise OwnerError(i18n.t('Files go by WhatsApp, Intercom or email only'))
            if not isinstance(args['files'], list) or 1 < most < len(args['files']):  # WhatsApp's one: its draft check says so
                raise OwnerError(i18n.t('A message can carry up to {} files.', most))
            with self.store.connect() as db:
                uploads = chat_files.waiting(db, self.config, 'new:' + str(args.get('draft')), args['files'])
        if not forward:
            return uploads, []
        keep = args.get('keep')
        if not isinstance(keep, list) or not all(isinstance(x, str) for x in keep):
            raise OwnerError(i18n.t('Wait for the files to upload.'))
        listed = {str(a['id']): a for a in self.share_files(event_id) or []}
        if set(keep) - set(listed):
            raise OwnerError(i18n.t('The email’s files changed. Press Forward again.'))
        originals = []
        for a in (listed[x] for x in dict.fromkeys(keep)):
            data = self.share_files(event_id, a['id'])
            if not data:
                raise OwnerError(i18n.t('Couldn’t read {} from the email. Try again.', a['name']))
            originals.append((a['name'], data))
        return uploads, originals
