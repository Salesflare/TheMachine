"""Three lasting things people say about themselves, from the review that reads their message anyway (config kept_details, off
by default): their birthday, their fixed work days, and what they never eat.

The review gives an entry (RULE, `details` in its answer); plain code decides whether it may be kept (checked): the exact
words are in what the sender wrote themselves in that message, which is no list mail, and a birthday has its day. It is
always about the sender. Food is kept as the food alone, private and without the words it came from, since those can
say why (an illness, a religion); a text that names a reason itself is refused. A newer one replaces an older one.
No table yet: whether the entries are right is measured first (evals/people-details)."""
import re

from machine.text import own_part, quoted_in

LABELS = ('birthday', 'work_days', 'food')
PRIVATE = frozenset(('birthday', 'food'))
TEXT_MAX = 60
FIELD = '"details": [{"event_id": id, "label": "birthday | work_days | food", "text": "...", "quote": "..."}],'
RULE = "Details: every message whose writer tells their own birthday, their fixed days at work or off, or what they never eat (the food, not why). Not someone else's, nor for one time."
# Signs of a reason in the text itself, in the languages the dashboard speaks
REASON = re.compile('allerg|alerg|intoler|intolér|verträglich|vertrag|celia|coelia|cœlia|celía|zöliak|zoeliak|diabet|medic|médic|medik|farmac|illness|disease|ziek|malad|krank|enferm|'
                    'malatt|doen[çc]|pregnan|zwanger|enceint|schwanger|embaraz|incint|gr[áa]vid|religi|relig|halal|halāl|kosher|koscher|kasher|casher|kosjer|muslim|moslim|musulm|jewish|joods|juif|jüdisch|'
                    'judí|ebre|jude|hindu|christ|lent\\b|vasten|carême|fasten|cuaresma|quaresma|ramad|аллерг|болезн|лекарств|халяль|кошер|アレルギ|病|薬|妊娠|宗教|ハラル|ハラール|コーシャ|알레르기|임신|종교|할랄|过敏|怀孕|宗教|清真')


def checked(entry, message):
    """(the detail to keep, None) or (None, why not). message: id, at, sender (an identifier; None for the owner), title, text, bulk."""
    label, text = entry.get('label'), ' '.join(str(entry.get('text') or '').split())
    if label not in LABELS or not text or len(text) > TEXT_MAX:
        return None, 'shape'
    if message.get('bulk') or not message.get('sender'):
        return None, 'sender'
    said = quoted_in(entry.get('quote'), own_part(message['text'], message.get('title') or ''))
    if not said:
        return None, 'quote'
    if label == 'birthday' and not re.search(r'\d', text):
        return None, 'day'
    if REASON.search(text.casefold()):
        return None, 'reason'
    return {'about': message['sender'], 'label': label, 'text': text, 'quote': None if label == 'food' else said, 'event_id': message['id'],
            'at': message['at'], 'private': label in PRIVATE}, None


def current(found):
    """The details as they stand: the newest birthday and work days of a person, each food once."""
    out = {}
    for d in sorted(found, key=lambda d: (d['at'], d['event_id'])):
        out[(d['about'], d['label'], d['text'].casefold() if d['label'] == 'food' else '')] = d
    return list(out.values())
