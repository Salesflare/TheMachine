"""Reactions: an emoji someone put on a message (WhatsApp, Gmail's emoji reactions, ...). In every messaging app a
reaction is no message of its own: it sits as a small badge on the message it reacts to. So here:

- A connector that stores a reaction as an event of its own marks it structurally, from the source's own fields, never
  from words: metadata[KEY] = {'to': the reacted-to message's own id (TARGET_KEYS), 'emoji': the emoji, '' when the
  reaction was taken back}. Its body stays as the source wrote it, for everything else that reads it.
- of(kind, metadata) is the one answer to "is this a reaction" for every place that asks: the review never reads one
  (Store.commit_page marks it reviewed, so it never makes a to-do by itself), the Inbox and the follow-ups pass over it
  (it never says who wrote last, needs no reply and is no row's preview: follow_ups.automated), and the message viewer
  draws it as a badge on its message (shown, events-message.js), the latest per person.
- silent(kind, metadata) is that and a vote in a poll, for the places that ask who wrote last or what needs a reply.
- Every mail and chat kind says how its source keeps reactions (machine/kinds.py's 'reactions', one of WAYS): a row of
  its own marked as above, kept on the message or left out by the source (so none ever becomes a message here), or a
  teammate's shared copy. tests/test_reactions.py holds every mail and chat kind to it, so a new connector has to say.

A leaf: plain code over metadata, it imports nothing of the app."""
import re
import unicodedata

LAYER = 0  # whether a message is a reaction, and to what (plain code over its metadata)

KEY = 'reaction'
VOTE = 'poll_vote'  # metadata of a vote in a poll: {'question', 'choice'}, {} when they can't be read (machine/sources/whatsapp_polls.py)
# wacli's own fixed text for a vote or an added option, the same in every language: all a row had before votes were read
POLL_ROW = re.compile(r'Poll (?:vote|option added)')
# How each kind's source keeps them: machine/kinds.py's 'reactions' field. 'stored': WhatsApp (wacli's ReactionToID and
# ReactionEmoji, machine/sources/whatsapp.py) and mail (Gmail's emoji reaction part, also in Outlook and IMAP mail read
# as Gmail's: machine/sources/gmail.py, ms_graph.payload). 'on_message': Slack's reactions field, Teams' reactions
# (only messageType "message" is read), Telegram's (a reaction only edits the message), LinkedIn's reactionSummaries,
# X's message_reactions (a reaction_create or reaction_delete entry has the reader read its message again). Each keeps
# metadata['reaction_counts'] (counts()). Signal's mirror stores reaction envelopes as marked rows too.
# 'skipped': Intercom and the CRM's copy of an email. 'copy': a Fleet copy.
WAYS = ('stored', 'on_message', 'skipped', 'copy')
# Explicit for every mail/chat kind. Multiple means each emoji is independently removable.
MODES = ('none', 'replace', 'multiple', 'mail')
CHOICES = ('👍', '❤️', '😂', '😮', '😢', '🙏', '🙌', '🎉', '🔥', '😍', '👏', '👎', '✅', '🤔')
SLACK_NAMES = dict(zip(CHOICES, ('+1', 'heart', 'joy', 'open_mouth', 'cry', 'pray', 'raised_hands', 'tada', 'fire',
                                 'heart_eyes', 'clap', '-1', 'white_check_mark', 'thinking_face')))
SLACK_EMOJI = {v: k for k, v in SLACK_NAMES.items()}
# The keys a message keeps its own id under, as a reaction names it: a chat's message id, an email's Message-ID
TARGET_KEYS = ('message_id', 'message-id')
EMOJI = 32  # characters at most: one emoji with its modifiers
# Native reactions may use a Unicode sequence or a Slack emoji name, including Slack's skin-tone suffix.
REMOVABLE = re.compile(r'(?::[a-z0-9_+-]{1,64}(?:::skin-tone-[2-6])?:|[\u200d\u20e3\u2100-\u27ff\ufe0f\U0001f000-\U0001faff#*0-9]{1,32})')
# Before reactions were marked, wacli's own fixed text was all a stored WhatsApp reaction had: "Reacted 👍 to …"
# (its buildDisplayText, the same in every language), or "Reacted to …" with no emoji when one was taken back. Read
# only for whatsapp.message rows without the mark.
WACLI = re.compile(r'Reacted (?:([^\w\s]{1,16}) )?to ')  # an emoji or none: never a word ("Reacted badly to ...")


def mark(to, emoji):
    """The metadata a connector stores on a reaction: what it reacts to and the emoji ('' when taken back)."""
    return {'to': ref(to), 'emoji': ' '.join(str(emoji or '').split())[:EMOJI]}


def counts(raw):
    """A message's reactions as a reader sent them, kept as metadata['reaction_counts']: [[emoji, count, mine], ...],
    anything odd left out."""
    return [[r[0], r[1], r[2]] for r in (raw[:20] if isinstance(raw, list) else ()) if isinstance(r, list) and len(r) == 3
            and isinstance(r[0], str) and 0 < len(r[0]) <= EMOJI and type(r[1]) is int and 0 < r[1] < 10**6 and type(r[2]) is bool]


def ref(value):
    """A message id as reactions compare them: an email's Message-ID without its <>, any id without spaces."""
    return str(value or '').strip().strip('<>').strip()[:300]


def of(kind, meta, body=None):
    """{'to', 'emoji'} when this message is a reaction, else None. `body` is only read for an older WhatsApp row (WACLI)."""
    found = meta.get(KEY) if isinstance(meta, dict) else None
    if isinstance(found, dict):
        return {'to': ref(found.get('to')), 'emoji': str(found.get('emoji') or '')[:EMOJI]}
    if kind == 'whatsapp.message' and isinstance(body, str) and not (meta or {}).get('media_type'):
        old = WACLI.match(body)
        if old:
            return {'to': '', 'emoji': old[1] or ''}
    return None


def said_as(kind, meta, body):
    """What a model reads where a chat's lines have a reaction: 'put 👎 on “See you at 6”', so its text never passes for words of whoever
    reacted ("Reacted 👎 to See you at 6" was quoted as the reason of a to-do). None when the message is no reaction."""
    found = of(kind, meta, body)
    if not found:
        return None
    on = WACLI.sub('', ' '.join(str(body or '').split()), count=1) if WACLI.match(str(body or '')) else ''
    on = f'“{on}”' if on else 'a message'
    return f"put {found['emoji']} on {on}" if found['emoji'] else f'took back a reaction on {on}'


def silent(kind, meta, body=None):
    """A row that is something done to another message, never one of its own: a reaction, or a vote in a poll. It makes no
    to-do, never says who wrote last and waits for no answer."""
    return bool(of(kind, meta, body) or isinstance(meta, dict) and isinstance(meta.get(VOTE), dict)
                or kind == 'whatsapp.message' and isinstance(body, str) and (meta or {}).get('display_text') is not False and POLL_ROW.fullmatch(body))


def key_of(meta):
    """The id a reaction names this message by, '' when it has none."""
    meta = meta if isinstance(meta, dict) else {}
    return next((ref(meta[k]) for k in (*TARGET_KEYS, 'message_ts') if meta.get(k)), '')


QUOTES = frozenset('"\'`“”‘’„‚«»')


def words_key(text):
    """A message's words as an older WhatsApp reaction's words (WACLI) are compared with it: case, spacing, quotes,
    emoji and a cut-off's … left out, since wacli may shorten or reword them."""
    text = unicodedata.normalize('NFKC', str(text or '')).casefold().replace('…', ' ')
    return ' '.join(''.join(c for c in text if c not in QUOTES and unicodedata.category(c) not in ('So', 'Sk', 'Cf', 'Mn')).split())


def shown(kind, meta, body):
    """The viewer's fields (message_view.shape): 'key', the message's own id, and for a reaction 'react': {'to',
    'emoji'}. events-message.js puts it on its message as a badge; one whose message isn't shown shows nothing, as in
    WhatsApp, until that message comes in (Show earlier)."""
    out = {}
    own = key_of(meta)
    if own:
        out['key'] = own
    found = of(kind, meta, body)
    if found:
        out['react'] = found
    return out
