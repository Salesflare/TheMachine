"""Gmail Inbox moves through the existing ThreadSnooze transport."""

LAYER = 1


class InboxGmail:
    def inbox_move(self, account_id, thread_id, anchor, operation):
        """An Inbox choice applies only to the Gmail conversation the owner saw."""
        account = self.account(account_id)
        if not self.allowed(account):
            return 'no_permission'
        messages = self.thread(account, thread_id).get('messages', [])
        latest = next((m for m in messages if m.get('id') == anchor), None)
        if not latest or any('SENT' not in m.get('labelIds', []) and m.get('id') != anchor
                             and int(m.get('internalDate', 0)) > int(latest.get('internalDate', 0)) for m in messages):
            return 'returned'
        in_inbox = any('INBOX' in m.get('labelIds', []) for m in messages)
        label = self.label(account) if operation in ('snoozed', 'done_after_snooze') else None
        has_label = label and any(label in m.get('labelIds', []) for m in messages)
        if operation == 'snoozed' and has_label and not in_inbox:
            return 'snoozed'
        if not in_inbox and not (operation == 'done_after_snooze' and has_label):
            return 'returned'
        labels = [label] if operation == 'snoozed' else []
        self.write(account, 'gmail.users.threads.modify', {'userId': 'me', 'id': thread_id},
                   {'addLabelIds': labels, 'removeLabelIds': ['INBOX', *([label] if operation == 'done_after_snooze' else [])]})
        return 'snoozed' if labels else 'archived'

    def inbox_restore(self, account_id, thread_id):
        account = self.account(account_id)
        if not self.allowed(account):
            return 'no_permission'
        self.write(account, 'gmail.users.threads.modify', {'userId': 'me', 'id': thread_id}, {'addLabelIds': ['INBOX']})
        return 'restored'
