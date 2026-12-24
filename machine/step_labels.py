"""What a step's button label may hold, and what a label is at save (next_actions.validate). It goes out in Telegram
texts too, so it never holds what a chat app makes a mention or a tag of. Imports nothing of The Machine's."""
import re

LAYER = 0  # what a label may hold (a leaf)

WORDS = r"[^\W\d_](?:[^\W_]|[ ,’'&€$£\-/])+"  # a name's accents, an amount too
MAX = 28
TAGS = re.compile(r'[@#]|\$(?=[^\W\d_])')  # @sam, #offers, $USD
SENDS = ('email', 'linkedin', 'x', 'slack', 'whatsapp', 'telegram', 'signal', 'teams', 'imessage', 'intercom', 'doc_reply')  # the steps that send words to someone
REPLIES = ('x', 'intercom')  # of those, the ones whose button may say Reply
GENERIC = ('done', 'mark done', 'dismiss', 'reject', 'snooze', 'change', 'prepare', 'continue', 'do it', 'yes')


def label_text(value):
    """A label without what a chat app makes a mention or a tag of."""
    return re.sub(' {2,}', ' ', TAGS.sub('', value)).strip(' ') if TAGS.search(value) else value


def send_label(kind, label):
    """A sending step's button always says Send, or Reply where that is what it does: a run's own words for it (the owner's
    language, like "Versturen") are replaced, never refused. The app shows it in the owner's language."""
    if kind == 'doc_reply':
        return label if re.match(r'(?:Post|Reply|Send)\b', label) else 'Post reply'
    return label if re.match(r'(?:Send|Reply)\b' if kind in REPLIES else r'Send(?: |$)', label) else 'Send'


def handoff_label(to_name):
    """A handoff's button: the first name of who it goes to, when that fits."""
    name = label_text(' '.join(['Hand off to', *str(to_name or '').split()[:1]]))
    return name if to_name and len(name) <= MAX and re.fullmatch(WORDS, name) else 'Hand off'


def to_shown(action, chat=None):
    """Who a chat draft goes to, a group named as one ("the group X (5 people)"), never just a name a person may share.
    With chat (the target the service checked, card_actions.group_sizes): marks the draft's group on it first."""
    if chat:
        action.update({k: chat[k] for k in ('group', 'group_size') if chat.get(k)})
    size = f" ({action['group_size']} people)" if action.get('group_size') else ''
    return 'the group ' + action.get('to_name', '') + size if action.get('group') else action.get('to_name', '')


def usable(label):
    """A specific label in words, not a generic or owner-status button. Its length is checked apart (MAX)."""
    return isinstance(label, str) and bool(re.fullmatch(WORDS, label)) and label.lower() not in GENERIC
