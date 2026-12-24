"""Confirm an Outlook reply before moving its conversation out of the inbox."""
from machine.sources import ms_graph

SNOOZE_LABEL = 'Snoozed'


def outlook(account):
    return account.get('service') == 'outlook'


def snooze_send_status(status, account_id, accounts):
    """A queued Outlook snooze still has to confirm the accepted reply."""
    if status == 'queued' and any(a['id'] == account_id and outlook(a) for a in accounts):
        return 'confirming'
    return status


class OutlookSnooze:
    """Outlook's own snooze has no API either: the thread's Inbox messages move to a "Snoozed" folder, and back to the
    Inbox when it's time (unread, unless a reply already came in). Message IDs are immutable, so they survive the moves."""

    def __init__(self, config, credential):
        self.config, self.credential = config, credential

    def call(self, account, method, params=None, body=None, write=False):
        try:
            return ms_graph.call(self.config, self.credential, account, method, params, body=body, write=write)
        except ms_graph.GraphError:
            raise RuntimeError(f'{method} failed') from None

    def allowed(self, account):
        try:
            return 'Mail.ReadWrite' in ms_graph.scopes(self.config, self.credential, account)
        except ms_graph.GraphError:
            raise RuntimeError('scopes failed') from None

    def folder(self, account, create=False):
        quoted = SNOOZE_LABEL.replace("'", "''")
        found = self.call(account, 'folders.list', {'$filter': f"displayName eq '{quoted}'", '$select': 'id'}).get('value') or []
        if found:
            return found[0]['id']
        if not create:
            return None
        return self.call(account, 'folders.create', {}, {'displayName': SNOOZE_LABEL, 'isHidden': False}, write=True)['id']

    def messages(self, account, thread_id, folder=None):
        try:
            return ms_graph.conversation_messages(self.config, self.credential, account, thread_id, folder)
        except ms_graph.GraphError:
            raise RuntimeError('outlook_conversation_read_failed') from None

    def snooze(self, account, thread_id, sent_message_id):
        if not self.allowed(account):
            return 'no_permission'
        try:
            known = ms_graph.folders(self.config, self.credential, account)
            cutoff = ms_graph.sent_reply_time(self.config, self.credential, account, sent_message_id, known)
        except ms_graph.GraphError:
            raise RuntimeError('outlook_sent_reply_lookup_failed') from None
        if not cutoff:
            return 'sending'
        messages = self.messages(account, thread_id)
        # Delayed/retried snooze must not hide a reply that already arrived.
        if any(m.get('parentFolderId') != known.get('sentitems') and m.get('receivedDateTime') and ms_graph._stamp(m['receivedDateTime']) >= cutoff
               for m in messages if m.get('id') != sent_message_id):
            return 'returned'
        folder = self.folder(account, create=True)
        for message in messages:
            if message.get('id') != sent_message_id and message.get('parentFolderId') == known.get('inbox'):
                self.call(account, 'messages.move', {'id': message['id']}, {'destinationId': folder}, write=True)
        return 'snoozed'

    def wake(self, account, thread_id):
        folder = self.folder(account)
        if not folder:
            return 'returned'
        snoozed = self.messages(account, thread_id, folder=folder)
        if not snoozed:
            return 'returned'  # The owner already moved it; leave it where it is.
        replied = self.call(account, 'folders.messages', {'id': 'inbox', '$filter': ms_graph.conversation_filter(thread_id),
                                                         '$select': 'id', '$top': 1}).get('value')
        for message in snoozed:
            self.call(account, 'messages.move', {'id': message['id']}, {'destinationId': 'inbox'}, write=True)
        if not replied:  # A reply already brought it back: only move it. Otherwise return it unread.
            newest = max(snoozed, key=lambda m: m.get('receivedDateTime') or '')
            self.call(account, 'messages.update', {'id': newest['id']}, {'isRead': False}, write=True)
        return 'returned'
