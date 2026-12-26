"""Where a reply to one collected message goes, for Reply on a message opened outside its to-do (the message viewer, the
Inbox): the draft's fields without its text, as a to-do's draft has them (next_actions.validate), and who it reaches.
One answer for every place that offers Reply (Store.event_views, machine/app/inbox.py) and for the reply window that
sends it (machine/app/message_reply.py), so Reply shows only where a send fits. Plain code, no table."""
import re

from machine import mail_senders
import next_actions
from machine.shared_accounts import received
from machine.slack_names import SOMEONE_ON_SLACK
from machine.kinds import KINDS

LAYER = 1  # where a reply to a message goes (plain code over a message's metadata and the owner's accounts)

# answer's why, as the Inbox's line under a conversation it opens read-only says it (i18n.t)
WHY = {'send': 'This account can’t send from here', 'channel': 'Replies from here go to one person, not to a group or channel',
       'nobody': 'No one here to reply to'}
PLACES = ('chat_id', 'conversation_id', 'comment_id')  # the metadata key a chat, conversation or doc comment is kept by
SLACK_USER = re.compile(r'[UW][A-Z0-9]{6,20}')
SLACK_CHANNEL = re.compile(r'[CG][A-Z0-9]{6,20}')
SLACK_TS = re.compile(r'\d+\.\d+')


def slack_channel(kind, account_id, m, accounts):
    """An Inbox channel or group DM, pinned to the stored conversation, never to a client-supplied Slack ID."""
    if kind != 'slack.message' or not SLACK_CHANNEL.fullmatch(str(m.get('channel_id') or '')):
        return None
    account = next((a for a in accounts if a.get('id') == account_id and a.get('service') == 'slack'), None)
    if not account or received(account):
        return None
    return {'kind': 'slack', 'account_id': account_id, 'channel_id': m['channel_id']}


def reply_subject(title):
    """The subject a reply in the thread takes: the message's own, with one Re: in front, written "Re:" as Gmail writes
    it (an Outlook "RE:" or "re:" becomes "Re:"; another language's own prefix, "AW:", stays)."""
    title = ' '.join(str(title or '').split())[:240]
    if (found := RE_PREFIX.match(title)):
        return 'Re: ' + title[found.end():].strip()
    return title if next_actions.REPLY_PREFIX.match(title) else ('Re: ' + title if title else 'Re:')


RE_PREFIX = re.compile(r'\s*re\s*:', re.I)


def bare_subject(title):
    """A message the Machine can't thread a reply to (no Message-ID, a CRM's copy): a new email under its subject, without
    Re:, which would read as a reply that answers no email (next_actions.unlinked_reply)."""
    text = ' '.join(str(title or '').split())
    while (found := next_actions.SUBJECT_PREFIX.match(text)):
        text = text[found.end():].strip()
    return text[:240]


def _person(name, address):
    """'Sam Lee <sam@x.example>' as the window shows it (not formataddr's encoded words), quoted when the name has a comma."""
    name = ' '.join(name.replace('"', '').split())
    return f'"{name}" <{address}>' if re.search(r'[,;<>@]', name) else f'{name} <{address}>' if name else address


def _mailbox(account, accounts):
    """The mailbox an email reply goes from: the one the message came in on when it can send, else the owner's usual
    one for that side (next_actions.sending_account: a CRM's copy of an email has no mailbox of its own)."""
    if account and next_actions.mail_account(account) and account.get('email'):
        return account
    return next_actions.sending_account({'accounts': accounts}, [account['id']] if account else [])


def target(kind, account_id, m, title, mine, accounts, own=()):
    """{'kind', 'account_id', ..., 'to': who it reaches, as the window's To line} for a reply to this message, or None
    when nothing here can answer it (answer says why). m: the message's metadata as the dashboard shows it
    (slack_named). mine: the owner wrote it (review.owner_wrote), so the reply follows up with whoever it went to.
    own: the owner's other addresses (their aliases and the ones found as theirs, own_addresses), never put in To or
    Cc beside their mailboxes."""
    return answer(kind, account_id, m, title, mine, accounts, own)[0]


def answer(kind, account_id, m, title, mine, accounts, own=()):
    """(target, '') for a message a reply here can answer, else (None, why): 'send' (its kind has no send,
    machine/kinds.py, or its account can't send), 'channel' (the owner's own post in a Slack channel, a Teams channel
    thread: a reply here goes to a person, never to a whole channel) or 'nobody' (it names no one to answer). The
    Inbox shows why under a conversation it opens read-only."""
    send = (KINDS.get(kind) or {}).get('send')
    account = next((a for a in accounts if a.get('id') == account_id), None)
    if not send or not account:
        return None, 'send'
    if not isinstance(m, dict):
        return None, 'nobody'
    if send == 'email':
        people = mail_senders.recipients(m.get('to') if mine else m.get('reply-to') or m.get('from'))
        found = mail_senders.addresses(people)
        box = _mailbox(account, accounts)
        if not found or not box:
            return None, 'nobody' if not found else 'send'
        mid = str(m.get('message-id') or '').strip()
        threaded = bool(next_actions.MESSAGE_ID.fullmatch(mid))
        refs = [r for r in str(m.get('references') or m.get('in-reply-to') or '').split() if next_actions.MESSAGE_ID.fullmatch(r)]
        # Reply all, as a mail app's: everyone else it went to in Cc, never any of the owner's own addresses (each
        # mailbox, each alias); the window starts on it when the message had a Cc (people.all), and sends the
        # recipients it shows (message_reply_send)
        own = {str(a.get('email') or '').lower() for a in accounts} | {box['email'].lower()} | {str(a).lower() for a in own}
        # a follow-up goes to everyone it went to but the owner (all of them when it only went to the owner); a reply
        # to who wrote it (their Reply-To first)
        to = list(dict.fromkeys(a for _, a in found if a not in own) or dict.fromkeys(a for _, a in found))[:20] if mine else [found[0][1]]
        rest = mail_senders.addresses(m.get('cc')) if mine else [*mail_senders.addresses(m.get('to')), *mail_senders.addresses(m.get('cc'))]
        cc = list(dict.fromkeys(_person(n, a) for n, a in rest if a not in own and a not in to))[:20]
        out = {'kind': 'email', 'account_id': box['id'], 'to': to, 'subject': reply_subject(title) if threaded else bare_subject(title)}
        if threaded:  # in the thread: the next_actions.fill_reply headers, set from the message itself
            out.update(label='Send reply', in_reply_to=mid, references=' '.join([*refs[-1:], mid]))
        return {**out, 'name': ', '.join(people[:len(to)])[:300], 'people': {'to': list(dict.fromkeys(_person(n, a) for n, a in found if a in to)), 'cc': cc,
                                                                    'all': bool(cc) and any(a not in own for _, a in mail_senders.addresses(m.get('cc')))},
                'from': box['email']}, ''
    if send == 'slack':
        if received(account):
            return None, 'send'
        # a reply to who wrote it; a follow-up on the owner's own in a DM to its other person, named as the DM is
        # (both as slack_named shows the message); the owner's own in a channel names no one
        dm = str(m.get('channel_name') or '')
        user = str((m.get('dm_user_id') if mine else m.get('user_id')) or '')
        who = ' '.join((dm[3:] if mine and dm.startswith('DM ') else '' if mine else str(m.get('sender_display') or '')).split())
        if not SLACK_USER.fullmatch(user) or not 2 <= len(who) <= 100 or who == SOMEONE_ON_SLACK:
            return None, 'channel' if mine and not dm.startswith('DM ') else 'nobody'
        return {'kind': 'slack', 'account_id': account['id'], 'user_id': user, 'to_name': who, 'name': who}, ''
    if send == 'x' and KINDS[kind]['view'] == 'card':  # a post that mentions the owner: a reply under it
        post = str(m.get('tweet_id') or '')
        return (None, 'nobody') if mine or not post else ({'kind': 'x', 'account_id': account['id'], 'reply_to': post,
                                                          'name': '@' + str(m['screen_name']) if m.get('screen_name') else ''}, '')
    # in its chat, conversation or comment thread, by the id its source keeps (a Teams channel thread goes as before)
    key = next((k for k in PLACES if m.get(k)), None)
    if not key or m.get('chat_kind') == 'channel':
        return None, 'channel' if key else 'nobody'
    # an Intercom conversation's from is whoever opened it, a teammate when the team did: never who it's with (the
    # window names them as the Inbox row does, message_reply)
    name = (m.get('chat_name') or m.get('contact_name') or m.get('contact_email') or m.get('doc_title')
            or ('' if mine or send == 'intercom' else m.get('sender_display') or m.get('from')))
    return {'kind': send, 'account_id': account['id'], key: str(m[key]), 'name': ' '.join(str(name or '').split())[:200]}, ''


def fields(found):
    """The draft's own fields of a target (what next_actions.validate takes), without what the window shows."""
    return {k: v for k, v in found.items() if k not in ('name', 'from', 'people')}


def named(step):
    """A ready step in a few words for the model: 'email to sam@example.com "Your receipt"', 'finish "Confirm document cleanup"'."""
    who = step.get('to_name') or ', '.join(step.get('to') or ())
    what = step.get('subject') or ('' if who else next_actions.label(step))
    return (step['kind'] + (f' to {who[:80]}' if who else '') + (f' "{what[:60]}"' if what else ''))


def by_name(ready, names):
    """The ready steps a run names (`named`, or a part of it that only one has)."""
    found = []
    for name in names if isinstance(names, list) else [names]:
        said = ' '.join(str(name).lower().split())
        same = [a for a in ready if said and said in ' '.join(named(a).lower().split())]
        if len(same) != 1:
            raise ValueError(f'drop_draft names no single one: "{str(name)[:120]}". Copy the names from: {"; ".join(map(named, ready))}')
        found += same
    return found


def left_out(ready, given):
    """The ready steps a new result leaves out: each step given stands for one ready step at most, the
    one with its subject or place (step_target) first, else one to the same person. Other kinds than messages go by their kind."""
    left = list(ready)
    who = lambda a: {str(t).lower() for t in a.get('to') or ()}
    subject = lambda a: bare_subject(a.get('subject')).lower()
    alike = (lambda a, b: a['kind'] == b['kind'] and (next_actions.step_target(a) == next_actions.step_target(b) or a['kind'] not in next_actions.SEND_KINDS)
             and subject(a) == subject(b), lambda a, b: bool(subject(a)) and subject(a) == subject(b) or bool(who(a) & who(b)))
    for step in given:
        same = next((r for test in alike for r in left if test(step, r)), None)
        if same is not None:
            left.remove(same)
    return left
