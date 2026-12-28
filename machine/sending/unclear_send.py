"""The owner's own Send again of a LinkedIn or X message nobody could confirm: the conversation is read once more first. The
earlier one is there: that is its receipt and nothing goes again. It can't be seen: not proof that it never went, so the
to-do says it may already be there, once, and the owner's next Send goes."""
import json

from machine.sending.intercom_send import AlreadyThere

KINDS = ('linkedin', 'x')  # sent through the browser: their readers can look for one message by its send id
THERE = 'The earlier try did go out, so I didn’t send it again.'
MAYBE = 'I looked again and can’t tell whether this went out. It may already be there, and sending again could send it twice. Check the conversation first, then send again if it isn’t there.'


class MayBeThere(Exception):
    """The earlier try wasn't seen, and the owner wasn't told yet that it may be there all the same."""


def asked(job):
    """Whether the owner was told so about this try: their next Send goes, without the wait."""
    return bool(json.loads(job['payload'] or '{}').get('asked_again'))


def sent_again(action, earlier, unclear):
    """The message as it goes on the owner's new tap (earlier: the payload of its last try). sure: they were told it may be there."""
    if not unclear and not earlier.get('again'):
        return action
    sure = earlier.get('asked_again') or not unclear and earlier.get('sure')
    return {**action, 'again': True, **({'sure': True} if sure else {})}


def look(transport, action, job, busy):
    """Before a message goes again. busy: the exception for a browser in use, for the caller to wait on."""
    if action['kind'] not in KINDS or not action.get('again'):
        return
    try:
        found = transport.reconcile(action, job).get('message_id')
    except busy:
        raise
    except Exception:  # noqa: BLE001 - signed out, too slow: it can't tell
        found = None
    if found:
        raise AlreadyThere(THERE, found)
    if not action.get('sure'):
        raise MayBeThere()
