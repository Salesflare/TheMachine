"""Chats this Machine sees only through the phone's notifications (Messenger, Instagram, texts): who one is with.

A notification says no more than a name and words, so that is all this reads, by its shape and never by its words:
- its title is the other person, or the group with the sender after its name ("Team lunch: Sam Lee") or before the words
  ("Sam Lee: hi"). Before the words it can as well be the message itself ("Quick question: can we meet?"), so it is a
  sender only when the chat has that name again or the Graph knows somebody by it (settle), else nobody;
- only a full name is somebody (app:<app>:<name>): a first name or a handle is anyone's. The Graph joins it to a person it
  knows by its usual rules (machine/graph/join_keys.py: the same full name, one person carrying it per channel, a work
  contact and a personal chat only when more agrees), else it stays a chat of its own the owner can Merge;
- a line about them ("Sam reacted to your photo", "Sam Lee is live") is no message from them: it says who, not that
  they wrote;
- a text's sender is a person only when the Graph knows them by another channel (strangers): shops text too.
What it can't tell: the owner's answers (never in a notification), two people with one name in one app, and a page or
shop that writes under a name of two words. An app with its own connection on is left to that (apps)."""
import collections
import re

from machine import abilities
from machine.people_names import PHONE_CHATS, plain_name
from machine.services import android_apps

KIND = 'android.notification'
APPS = {'com.facebook.orca': 'messenger', 'com.facebook.mlite': 'messenger', 'com.instagram.android': 'instagram',
        'com.whatsapp': 'whatsapp', 'com.whatsapp.w4b': 'whatsapp', 'org.telegram.messenger': 'telegram', 'org.telegram.messenger.web': 'telegram',
        'org.thoughtcrime.securesms': 'signal', 'com.viber.voip': 'viber', 'jp.naver.line.android': 'line',
        'com.google.android.apps.messaging': 'sms', 'com.samsung.android.messaging': 'sms', 'com.android.mms': 'sms'}
FEEDS = ('existing_openclaw_feed', 'machine_app')  # their title is 'Title - Text' (phone_app.text_of); an older row's title is the title
ENVELOPE = re.compile(r'\s+-\s+')
SENDER = re.compile(r'([^\W\d_][^:!?\n]{0,59}):\s+(\S.*)', re.S)
KEY = 'phone_chat'  # where a reader puts what this found, on the metadata it hands on: never stored


def apps(config):
    """The packages whose chats come only from the phone here: not one whose own connection is on."""
    on = {a.get('service') for a in (config or {}).get('accounts') or () if isinstance(a, dict) and not a.get('shared') and abilities.signals_on(a)}
    return {package for package in APPS if not on & set(android_apps().get(package, ()))}


def fold(text):
    return ' '.join(str(text or '').casefold().split())


def chat(m, title, body=''):
    """{'app', 'chat': its name, 'name': who wrote, 'group', 'said': whether they wrote it} of a notification, or None
    when it is no chat message. 'maybe': a name before the words that only the rest of the chat can tell (settle); 'name'
    is empty until then."""
    app = APPS.get(m.get('package_name'))
    # Android's own word when the app gives one; Instagram posts likes and follows too, so it needs that word
    if not app or m.get('category') not in ('msg', None, '') or app == 'instagram' and not m.get('category'):
        return None
    name, text = str(title or ''), str(body or '')
    if m.get('transport') in FEEDS:
        name, _, text = (lambda parts: (parts[0], '', parts[1] if len(parts) > 1 else ''))(ENVELOPE.split(name, maxsplit=1))
    name, text = ' '.join(name.split()), ' '.join(text.split())
    if not name or not text or fold(name) == fold(PHONE_CHATS[app]) or not re.search(r'[^\W\d_]{2}', name):
        return None
    group, sender, maybe = False, name, None
    if ': ' in name:
        name, sender = name.split(': ', 1)
        group = True
    elif said := SENDER.fullmatch(text):
        if fold(said[1]) != fold(name):
            maybe = said[1]
        else:
            text = said[2]
    about = fold(text).startswith(fold(sender).split()[0] + ' ') if fold(sender) else True
    return {'app': app, 'chat': name, 'name': '' if maybe else sender, 'group': group, 'said': not about, **({'maybe': maybe} if maybe else {})}


def read(kind, m, title, body=''):
    """The metadata with what the notification says of its chat (KEY); every other kind's as it is."""
    found = chat(m, title, body) if kind == KIND and m.get('package_name') in APPS else None
    return {**m, KEY: found} if found else m


def of(event):
    """read, for a whole event with its metadata opened."""
    return read(event['kind'], event['metadata'], event.get('title'), event.get('body'))


def settle(found, known=lambda names: ()):
    """found: every chat() of one build, or of one chat. A name before the words is a sender when its chat has it on
    another message too, or known(names) has it (the people the Graph knows). A chat is a group when most of its messages
    name a sender, also on the ones that don't ("Sam sent a photo" in "Team lunch"): its name is then nobody's, and
    every name before the words a sender's. In a chat with one person those words are theirs; with nothing to tell, nobody's."""
    where = lambda c: (c['app'], fold(c['chat']))  # noqa: E731
    again = collections.Counter((where(c), fold(c['maybe'])) for c in found if c.get('maybe'))
    once = {c['maybe'] for c in found if c.get('maybe') and again[where(c), fold(c['maybe'])] == 1}
    sure = {fold(n) for n in known(sorted(once))} if once else set()
    named, alone = collections.Counter(), collections.Counter()  # per chat: the messages with a sender, and without
    for c in found:
        if c['group'] or c.get('maybe') and (again[where(c), fold(c['maybe'])] > 1 or fold(c['maybe']) in sure):
            named[where(c)] += 1
        elif not c.get('maybe'):
            alone[where(c)] += 1
    for c in found:
        chat, maybe = where(c), c.pop('maybe', None)
        if named[chat] and named[chat] >= alone[chat]:
            if not c['group']:
                c.update(group=True, name=maybe or '')
        elif maybe and alone[chat]:
            c['name'] = c['chat']


def identifier(c):
    full = plain_name(c['name']) if c and ' ' in c['name'].strip() else None  # "sam_lee" is a handle
    return f"app:{c['app']}:{full.replace(' ', '-')}" if full else None


def touches(m, weights):
    """The Graph's (identifier, name, weight, role) for a chat's message (graph.touches): the person who wrote it, seen
    only in a group or when the line is about them. One read on its own (before settle) may be from either name, so it
    says both: a person the owner deleted is recognized by either."""
    c = m.get(KEY)
    if c and c.get('maybe'):
        return [(who, name, 0.1, 'seen') for name in (c['chat'], c['maybe']) if (who := identifier({**c, 'name': name}))]
    who = identifier(c)
    if not who:
        return []
    return [(who, c['name'], weights['them'], 'them') if c['said'] and not c['group'] else (who, c['name'], 0.1, 'seen')]


def strangers(group):
    """Whether a person's identifiers are only a text's sender: nobody the Graph knows, maybe a shop."""
    return all(i.startswith('app:sms:') for i in group)
