"""Where a to-do's reply belongs when that isn't plain from its messages, said in its run's start. A run that drafted an email to the
customer of an Intercom conversation learned only from the refused save that the reply goes there, and saved a second time."""
import json

import next_actions

LINE = ('\n\nThis to-do’s conversation is in Intercom: reply there with {places}, files in attachments:[<paths>]. An email to that customer '
        'is refused, unless the owner clearly asked for another channel (calling the reply an email is not that): then add by_email:true.')


def intercom(db, config, event_ids):
    """The line for the Intercom conversations among these messages that this Machine can reply in; '' without one."""
    accounts = {a['id'] for a in (config or {}).get('accounts') or () if a.get('service') == 'intercom' and next_actions.intercom_replies_on(a)}
    found = {}
    for account, meta in db.execute("SELECT account_id,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) AND kind='intercom.conversation' "
                                    'AND deleted=0 ORDER BY occurred_at', (json.dumps([int(i) for i in event_ids]),)):
        conversation = json.loads(meta).get('conversation_id')
        if account in accounts and conversation:
            found[str(conversation)] = account
    return LINE.format(places=' or '.join(f'{{kind:intercom,account_id:{account},conversation_id:{id},body}}' for id, account in list(found.items())[-3:])) if found else ''
