"""Archive a mail conversation in its own mailbox, and put it back: Gmail with gmail.modify, Outlook with Mail.ReadWrite.
Two functions, archive and restore, on a Box (box): whoever calls says when a conversation may go (`may`) and keeps what
moves before it does (`keep`). Neither decides anything about to-dos: machine/store/archive_on_done.py does.

- Only the messages that were read and are in the inbox move, one by one: one that comes in meanwhile stays there.
- After a move with an unknown result, the caller passes what it kept (`before`): only a message that is still in the inbox
  and that nobody touched since (its `mark`, the mailbox's own version of it) is moved then. One that was put back, or that
  can't be told, stays, and archive says PUT_BACK.
- An error is raised as it is: some of the messages may have moved. The caller calls again later, or restores.

IMAP mailboxes are never written to."""
import collections

from machine.sending.outlook_snooze import OutlookSnooze, outlook
from machine.sources import ms_graph

# mark: the mailbox's version of the message, another one after any change ('' when it gives none). at: a number that sorts by time. put_away: archived, not in the inbox, the trash, spam or a folder of the owner's.
# star: starred, or flagged in Outlook.
Message = collections.namedtuple('Message', 'id at inbox put_away sent draft unread gone mark star', defaults=(False,))

ARCHIVED, NOT_IN_INBOX, STOPPED, PUT_BACK, RESTORED = 'archived', 'not_in_inbox', 'stopped', 'put_back', 'restored'


def can_move(account):
    """Whether conversations of this kind of account can be archived at all, once its sign-in allows it (Box.allowed)."""
    return (account.get('service') or 'gmail') in ('gmail', 'outlook')


def box(mover, account_id):
    """The mailbox of an account. mover: next_actions.ThreadSnooze, which holds the sign-ins."""
    account = mover.account(account_id)
    return (OutlookBox if outlook(account) else GmailBox)(mover, account)


def archive(mailbox, thread_id, may, keep, before=None):
    """Move a conversation out of the inbox. may(messages): why it has to stay, or None, asked with what the mailbox holds now.
    keep(marks): keeps {id: mark} of the messages about to move, and False when it is off after all. before: what keep got in
    an earlier try with an unknown result. Returns ARCHIVED, NOT_IN_INBOX, STOPPED, PUT_BACK or may's answer."""
    messages = mailbox.messages(thread_id)
    if why := may(messages):
        return why
    here = {m.id: m.mark for m in messages if m.inbox}
    if not here:
        return NOT_IN_INBOX
    if not keep(here):
        return STOPPED
    if before is not None and any(not mark or before.get(i) != mark for i, mark in here.items()):
        return PUT_BACK
    for message_id in here:
        mailbox.put_away(message_id)
    return ARCHIVED


def restore(mailbox, thread_id, ids):
    """Bring back the messages archive moved (ids). One the owner moved or deleted since stays where it is."""
    for message in mailbox.messages(thread_id):
        if message.id in ids and message.put_away:
            mailbox.bring_back(message.id)
    return RESTORED


class GmailBox:
    def __init__(self, mover, account):
        self.mover, self.account = mover, account

    def allowed(self):
        return self.mover.allowed(self.account)

    def messages(self, thread_id):
        out = []
        for m in self.mover.thread(self.account, thread_id).get('messages', []):
            labels = set(m.get('labelIds') or ())
            gone = bool(labels & {'TRASH', 'SPAM'})
            out.append(Message(m['id'], int(m.get('internalDate') or 0), 'INBOX' in labels, not gone and 'INBOX' not in labels,
                               'SENT' in labels, 'DRAFT' in labels, 'UNREAD' in labels, gone, str(m.get('historyId') or ''), 'STARRED' in labels))
        return out

    def _labels(self, message_id, body):
        self.mover.write(self.account, 'gmail.users.messages.modify', {'userId': 'me', 'id': message_id}, body)

    def put_away(self, message_id):
        self._labels(message_id, {'removeLabelIds': ['INBOX']})

    def bring_back(self, message_id):
        self._labels(message_id, {'addLabelIds': ['INBOX']})


class OutlookBox:
    def __init__(self, mover, account):
        self.graph, self.account = OutlookSnooze(mover.config, mover.credential), account

    def allowed(self):
        return self.graph.allowed(self.account)

    def messages(self, thread_id):
        config, credential = self.graph.config, self.graph.credential
        known = ms_graph.folders(config, credential, self.account)
        archive_id = self.graph.call(self.account, 'folders.get', {'id': 'archive', '$select': 'id'})['id']
        out = []
        for m in ms_graph.conversation_messages(config, credential, self.account, thread_id, fields='isRead,isDraft,changeKey,flag'):
            folder, at = m.get('parentFolderId'), m.get('receivedDateTime')
            out.append(Message(m['id'], ms_graph._stamp(at).timestamp() if at else 0, folder == known.get('inbox'), folder == archive_id,
                               folder == known.get('sentitems'), bool(m.get('isDraft')), not m.get('isRead'),
                               folder in (known.get('deleteditems'), known.get('junkemail')), str(m.get('changeKey') or ''),
                               (m.get('flag') or {}).get('flagStatus') == 'flagged'))
        return out

    def _move(self, message_id, folder):
        self.graph.call(self.account, 'messages.move', {'id': message_id}, {'destinationId': folder}, write=True)

    def put_away(self, message_id):
        self._move(message_id, 'archive')

    def bring_back(self, message_id):
        self._move(message_id, 'inbox')
