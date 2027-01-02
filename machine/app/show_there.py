"""Show it there (docs/main-chat.md, flag `hand_over`): one thing they look at or talk about opens on another device of theirs.

They say so in Chat or in Talk ("show that on my computer"), or press it in a page's menu. What goes along is a reference, never what it says: a to-do, a
page, or an answer in Chat. The other device's dashboard asks for it (dashboard/shell-there.js) and takes it once.

Which devices there are comes from the dashboard pages themselves: each browser has a random id for this Machine and says whether it is a phone or a
computer, while the owner touches it. So only a device that is signed in here and that they used themselves can get anything: another person's Machine in the
same browser has its own id and its own list, and a device whose sign-in ended can't ask. What was asked is kept in memory, WAIT seconds; the line in Chat says
whether it was opened. On disk is one row of notify_prefs: those ids, their kind and when they were last used.

A look that finds nothing is held until something is there, HOLD seconds at most, so a device hears of it at once with few requests. Only the page in front
asks, and only when another device was used in the last day. HELD at once, which is a thread and its memory each; the app's stop ends them all. The answer says
when to ask again. The desktop app's robot is a device too (`robot`): where no dashboard shows it, it says so in its bubble, and the press opens it in the app."""
import json
import re
import secrets
import threading
import time

import i18n
from machine import feature_flags, notify, timing
from machine.knowledge import living_pages
from machine.owner_error import OwnerError
from machine.store import main_chat as lines

FLAG = 'hand_over'
KEY = '_show_there'  # its row in notify_prefs
DEVICE = re.compile(r'[a-f0-9]{24}')
KINDS = ('computer', 'phone')
WAIT = 600       # seconds the other device may still open it
USED = 86400     # a device not used for this long is not one they mean
TOUCHED = 120    # seconds since a touch that still count as using it
TOGETHER = 60    # two computers used this close together: he asks which
SAVE_EVERY = 600
HOLD = 25        # seconds: less than any usual proxy waits for an answer
HELD = 8
AGAIN = 15       # seconds until a look that wasn't held asks again
ALONE = 3600     # with no other device: only to stay known
DEVICES = 12
SYSTEMS = {'mac': 'Mac', 'windows': 'Windows', 'linux': 'Linux', 'chromeos': 'Chromebook'}
TODO = re.compile(r'[a-f0-9]{16}')
DESCRIPTION = ('Opens one thing on another device of theirs, only when they ask for that: "show that on my computer", "put it on my phone". what: todo (id: the to-do\'s), page (id: the '
               'page\'s; without an id it gives you their pages) or answer: your last answer with rows or a chart, else your last answer. which: only after it said that two are in use. It sends and '
               'approves nothing.')
PROPERTIES = {'on': {'type': 'string', 'enum': list(KINDS)}, 'what': {'type': 'string', 'enum': ['todo', 'page', 'answer']}, 'id': {'type': 'string'},
              'which': {'type': 'string', 'enum': list(SYSTEMS)}}
SCHEMA = {'type': 'object', 'properties': PROPERTIES, 'required': ['on', 'what']}
TOOL = {'name': 'show_there', 'description': DESCRIPTION + ' A question: this call alone.', 'inputSchema': SCHEMA}
LIVE = {'type': 'function', 'name': TOOL['name'], 'description': DESCRIPTION, 'parameters': {**SCHEMA, 'additionalProperties': False}}
MADE = threading.Lock()


def on(config):
    return feature_flags.on(config, FLAG) and feature_flags.on(config, 'main_chat')


def ready(kind):
    return i18n.t('Ready on your phone') if kind == 'phone' else i18n.t('Ready on your computer')


def shown(kind):
    return i18n.t('Shown on your phone') if kind == 'phone' else i18n.t('Shown on your computer')


def missed(kind):
    return i18n.t('Not opened on your phone') if kind == 'phone' else i18n.t('Not opened on your computer')


def nowhere(kind):
    return i18n.t('I don’t see a phone you used today.') if kind == 'phone' else i18n.t('I don’t see a computer you used today.')


class There:
    """The devices, and what waits for one of them. One thing at a time: a newer one takes its place."""

    def __init__(self, store):
        self.store, self.lock, self.saved, self.asked, self.held = store, threading.Condition(), notify.wall(), None, {}
        with store.connect() as db:
            notify.ensure(db)
            row = db.execute('SELECT value FROM notify_prefs WHERE key=?', (KEY,)).fetchone()
        self.devices = json.loads(row[0]) if row else {}

    def used(self, device, kind, system, idle, robot=False):
        at = notify.wall() - idle
        with self.lock:
            was = self.devices.get(device)
            self.devices[device] = {'kind': kind, 'system': system, 'at': max(at, was['at'] if was else 0), **({'robot': True} if robot else {})}
            for old in sorted(self.devices, key=lambda d: self.devices[d]['at'])[:-DEVICES]:
                del self.devices[old]
            if was and was['kind'] == kind and notify.wall() - self.saved < SAVE_EVERY:
                return
            self.saved, kept = notify.wall(), json.dumps(self.devices)
        with self.store.connect() as db:
            notify._stamp(db, KEY, kept)

    def lately(self, kind):
        """The devices of this kind they used in the last day, the last used first."""
        since = notify.wall() - USED
        with self.lock:
            return sorted(((d, dict(x)) for d, x in self.devices.items() if x['kind'] == kind and x['at'] >= since), key=lambda d: -d[1]['at'])

    def others(self, device):
        """The kinds of device there are besides this one."""
        return [kind for kind in KINDS if any(d != device for d, _ in self.lately(kind))]

    def several(self):
        """Whether there is another device to ask from: two browsers on one computer are one. Or something waits, asked for where no
        dashboard is (a watch, Telegram): the status says so, and the only device asks then."""
        with self.lock:
            if self.waiting():
                return True
        return len({(kind, d['system']) for kind in KINDS for _, d in self.lately(kind)}) > 1

    def key(self, device):
        """What waits for this device, by its key, or ''. With the lock held. The robot says nothing of what a dashboard shows already."""
        found = self.waiting()
        if not found or device not in found['devices'] or found.get('seen') and self.devices.get(device, {}).get('robot'):
            return ''
        return found['key']

    def wait(self, device, known, seconds, stop):
        """Until what waits for this device isn't `known` any more. False: not held at all. A newer look of the same device ends this one."""
        mine = object()
        with self.lock:
            if seconds <= 0 or stop.is_set() or self.key(device) != known:
                return self.key(device) != known
            if device not in self.held and len(self.held) >= HELD:
                return False
            self.held[device] = mine
            self.lock.notify_all()
            self.lock.wait_for(lambda: stop.is_set() or self.held.get(device) is not mine or self.key(device) != known, seconds)
            if self.held.get(device) is mine:
                del self.held[device]
            return not stop.is_set()

    def wake(self):
        with self.lock:
            self.lock.notify_all()

    def waiting(self):
        """What waits now, or None. With the lock held."""
        if self.asked and notify.wall() >= self.asked['until']:
            self.asked = None
        return self.asked

    def put(self, **what):
        with self.lock:
            self.asked = {'until': notify.wall() + WAIT, **what}
            self.lock.notify_all()

    def still(self, key):
        with self.lock:
            found = self.waiting()
            return bool(found and found['key'] == key)

    def drop(self, key):
        """Takes it back: whether it still waited."""
        with self.lock:
            found = self.waiting()
            if not found or found['key'] != key:
                return False
            self.asked = None
            self.lock.notify_all()
            return True

    def take(self, key):
        """What waits, once: of two tabs only the first gets it. Only a device it waits for was told the key, or the app's window its robot opened."""
        with self.lock:
            found = self.waiting()
            if not found or found['key'] != key:
                return None
            self.asked = None
            self.lock.notify_all()
            return found


def there(app):
    with MADE:
        if '_show_there' not in app.__dict__:
            app._show_there = There(app.store)
        return app._show_there


# ---------------------------------------------------------------- asked for
def find(app, what, ref, before=None):
    """(what it refers to, None), or (None, what the model gets instead)."""
    ref = str(ref or '')
    with app.store.connect() as db:
        if what == 'todo':
            if TODO.fullmatch(ref) and db.execute('SELECT 1 FROM suggestions WHERE id=?', (ref,)).fetchone():
                return ref, None
            return None, {'error': 'No to-do with this id.'}
        if what == 'page':
            pages = living_pages.index(db)['items'] if app.config.get('living_pages') is True else []
            if any(p['id'] == ref for p in pages):
                return ref.removeprefix('note:'), None
            return None, {'error': 'No page with this id.' if ref else 'Which page?', 'pages': [{'id': p['id'], 'name': p['name']} for p in pages[:40]]}
        if what == 'answer':
            rows = [r for r in lines.page(db, before)[0] if r['who'] == 'machine' and (r['text'] or r['data'].get('part'))]
            line = next((r for r in reversed(rows) if r['data'].get('part')), None) or (rows[-1] if rows else None)
            return (line['id'], None) if line else (None, {'error': 'There is no answer in this chat yet.'})
    return None, {'error': 'what is todo, page or answer'}


def pick(app, kind, which=None):
    """{'devices'}: the one they used last, {'none': why not, in words} or {'which': the systems to choose from}."""
    found = there(app).lately(kind)
    if which:
        found = [d for d in found if d[1]['system'] == which] or found
    if not found:
        return {'none': nowhere(kind)}
    close = {d['system'] for _, d in found if d['system'] in SYSTEMS and found[0][1]['at'] - d['at'] <= TOGETHER}
    if which is None and kind == 'computer' and len(close) > 1:
        return {'which': sorted(close)}
    same = [d for d in found if d[1]['system'] == found[0][1]['system']]  # of that computer: its browser, and the app's robot
    pages, robots = ([d for d, x in same if bool(x.get('robot')) == robot] for robot in (False, True))
    return {'devices': pages[:1] + robots[:1]}


def asked(app, args, ident, via, before=None):
    """One call of the tool: {'ready': the words}, or what the model goes on from. ident: of the line it gets in Chat."""
    kind, which = args.get('on'), args.get('which')
    if kind not in KINDS:
        return {'error': 'on is computer or phone'}
    ref, wrong = find(app, args.get('what'), args.get('id'), before)
    if wrong:
        return wrong
    got = pick(app, kind, which if which in SYSTEMS else None)
    if got.get('none'):
        return {'none': got['none'] + (' ' + i18n.t('It’s here in Chat.') if args['what'] == 'answer' else '')}
    if got.get('which'):
        return {'error': 'Two computers are in use. Ask which one they mean, then call again with which.', 'which': got['which']}
    key = secrets.token_hex(8)
    with app.store.connect() as db:  # its line first, so that one taken at once has it to say so
        lines.add(db, ident, 'event', ready(kind), via=via, data={'elsewhere': {'key': key, 'on': kind}})
    there(app).put(key=key, devices=got['devices'], what=args['what'], ref=ref)
    return {'ready': ready(kind)}


class Turn:
    """What a message in Chat may do with it."""

    def __init__(self, app, rows, surface):
        self.app, self.rows, self.surface, self.ready = app, rows, surface, None

    def tools(self):
        return {TOOL['name']: (TOOL, self.call)}

    def call(self, args):
        got = asked(self.app, args, 'there-' + self.rows[-1]['ident'], 'voice' if self.surface == 'voice' else 'app', self.rows[0]['id'])
        self.ready = got.get('ready')
        words = self.ready or got.get('none')
        return {'said': words} if words else got

    def quiet(self, answer):
        """Whether the line in Chat already says all of the answer."""
        return bool(self.ready) and answer == self.ready and self.surface != 'voice'


def in_talk(app, args, ident):
    got = asked(app, args, ident, 'voice')
    if got.get('ready'):
        return {'ready': True, 'note': 'It opens there once they use that device. Say so in one short line.'}
    return {'error': got['none']} if got.get('none') else got


# ---------------------------------------------------------------- its line in Chat
def in_view(app, line):
    """What its line says now, for the page."""
    data = line['data'].get('elsewhere')
    if not data or line['data'].get('undone'):
        return {}
    if data.get('shown'):
        return {'text': shown(data['on'])}
    return {'text': ready(data['on']), 'undo': True} if there(app).still(data['key']) else {'text': missed(data['on'])}


def undo(app, line):
    if there(app).drop(line['data']['elsewhere']['key']):
        with app.store.connect() as db:
            lines.change(db, line['id'], data={'undone': True})


# ---------------------------------------------------------------- the dashboard
def seconds(value):
    try:
        return max(0, min(int(value), USED))
    except (TypeError, ValueError):
        return USED


class ShowThereApp:
    ACTIONS = {'show_there': 'show_there_action'}

    def show_there_on(self):
        """For the status: whether the page asks at all; 2: there is another device."""
        return {'show_there': 2 if there(self).several() else 1} if on(self.config) else {}

    def show_there_action(self, name, args, owner_dashboard=False):
        """do: look (is there something for this device; with it how long ago it was touched), take (it opens it), page (a page's menu) or undo (of that)."""
        if not owner_dashboard:
            raise OwnerError('This is for the owner, on the dashboard')
        if not on(self.config) or args.get('automated'):
            return {}
        device, do, now = str(args.get('device') or ''), args.get('do'), there(self)
        if not DEVICE.fullmatch(device):
            raise ValueError('device is the page\'s own id for its browser')
        if do == 'look':
            return self.show_there_look(now, device, args)
        if do == 'take':
            return self.show_there_take(now, str(args.get('key') or ''))
        if do == 'undo':
            return {'undone': now.drop(str(args.get('key') or ''))}
        if do != 'page' or args.get('on') not in KINDS:
            raise ValueError('do is look, take, page or undo')
        ref, wrong = find(self, 'page', args.get('id'))
        if wrong:
            raise OwnerError(i18n.t('This page is gone.'))
        got, key = pick(self, args['on'], ''), secrets.token_hex(8)
        if got.get('none'):
            raise OwnerError(got['none'])
        now.put(key=key, devices=got['devices'], what='page', ref=ref)
        return {'key': key, 'said': ready(args['on'])}

    def show_there_look(self, now, device, args):
        if args.get('kind') not in KINDS:
            raise ValueError('kind is computer or phone')
        idle, known = seconds(args.get('idle')), str(args.get('key') or '')
        if idle < TOUCHED:
            now.used(device, args['kind'], args.get('system'), idle, args.get('robot') is True)
        with now.lock:
            if known and known == now.key(device) and args.get('robot') is not True:
                now.asked['seen'] = True  # this page shows it
                now.lock.notify_all()
        again = AGAIN
        if not now.several():
            again = ALONE
        else:
            timing.request_let_go()
            begun = time.monotonic()
            if now.wait(device, known, min(seconds(args.get('hold')), HOLD) if 'hold' in args else 0, self.stop):
                again = 0
            timing.waited(time.monotonic() - begun)  # on purpose: not a slow request
        with now.lock:
            key = now.key(device)
        words = {'says': i18n.t('Ready to show here'), 'opens': i18n.t('Show')} if args.get('robot') is True else {}
        return {'others': now.others(device), 'again': again, **({'key': key, **words} if key else {})}

    def show_there_take(self, now, key):
        found = now.take(key)
        if not found:
            return {}
        with self.store.connect() as db:
            line = lines.newest(db, 'event', None, lambda r: (r['data'].get('elsewhere') or {}).get('key') == key)
            if line:
                lines.change(db, line['id'], data={'elsewhere': {**line['data']['elsewhere'], 'shown': True}})
        return {'what': found['what'], 'ref': found['ref']}
