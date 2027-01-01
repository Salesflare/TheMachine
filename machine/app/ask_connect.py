"""Asked for something a source would know that isn't there yet (docs/main-chat.md, flag `ask_connect`): one sentence with the button under it, and
once it is connected the question goes on by itself.

The model names the source that would help ("connect" beside its answer); what is so is decided here, from the connections: not there is Connect, signed out
is Reconnect, its reading off is Turn on, and one that works goes back to the model, which then uses it. The question waits on its own line
(state 'needs'). wake() looks whether it is there by now and puts the line back to 'waits' in one write, so it is answered once, whatever tab, device or
restart that comes from. The owner's "Not now" is kept with every other one (offers.py). Connecting is an OK for nothing else."""
import datetime as dt

import i18n
import timeutil
from machine import abilities, ai_access, connection_state as cs, feature_flags, services
from machine.app import ai_connect, ai_connections, answer_parts, offers
from machine.owner_error import OwnerError
from machine.store import main_chat as lines

FLAG = 'ask_connect'
VIA = 'chat'
CHOICES = 2
QUIET = dt.timedelta(days=30)  # after Not now, or buttons they left: no buttons for that source, one link
HOURS = 24           # a question goes on by itself this long
FIRST_READ = dt.timedelta(minutes=3)  # its first read takes longer: the question goes on with what there is
LOOK_SECONDS = 3     # the page asks often: the connections are looked at again after this
TIMES = 3            # a question goes on, at most
PAIRS = (('calendar', 'outlook_calendar'), ('gmail', 'outlook'))
MICROSOFT = ('outlook', 'outlook_calendar')

WORDS = (
    'Sources they can connect, by name: {}. When what they ask needs one that is not connected, is signed out or is not read (below it says how the connected ones are), look first in what is connected: if that answers it, '
    'say nothing of connecting. Only if it does not, your answer is one sentence on what you can do with it, like "I can check that if you connect your calendar.", with "connect": {{"sources": [one or two of these names, the likeliest first; '
    'for mail or a calendar Google\'s and Microsoft\'s, unless they named one], "asked": true when they ask to connect it}}. The buttons show under it and your answer comes by itself once it is connected, so never say how or where. '
    'Never name one that would not give them this: say plainly that you can\'t. Never say that there is nothing when the source that would know isn\'t connected.')
STATES = {cs.READY: 'works', cs.READING: 'still being read for the first time', cs.WAITING: 'not read yet', cs.BEHIND: 'works, but was not read for a while', cs.NEEDS_OWNER: 'needs them to sign in again',
          cs.SIGNED_OUT: 'signed out', cs.AWAY: 'its phone or Mac is out of reach', cs.PAUSED: 'not read: switched off'}

# Work that is no question: what a to-do's run and a routine's are told of it
RUN_WORDS = (
    ' The same connect= goes for one that is signed out or switched off. First look in what is connected: only what nothing there can give is a reason to ask, and only when connecting it would give it. '
    'For a calendar that is calendar (Google) or outlook_calendar.')
ROUTINE_WORDS = (
    'When it can\'t be done at all without a source that isn\'t connected, is signed out or is not read, and nothing that is connected has it: routine_result with needs: that source as Connections names it '
    '(gmail, outlook, calendar, outlook_calendar, slack, whatsapp...), and nothing else. Its page then asks for it, and it runs again once it is there.')


def on(config):
    return feature_flags.on(config, FLAG)


def connections(app):
    """The owner's own, as they are now: [{id, service, name, state, ...}]."""
    accounts = app.config.get('accounts') or []
    with app.store.connect() as db:
        return ai_connections.connected(app, db, ai_connections.own(app, {a.get('id') for a in accounts}))


def sources(app, fresh=False):
    return answer_parts.kept(app, 'connect sources', lambda: [s for s in ai_connections.available(app) if s['can_add']], fresh)


def state_of(app, entry):
    """'there', 'reading', or what it lacks: 'reconnect', or 'on' (its reading is switched off)."""
    account = next((a for a in app.config.get('accounts') or [] if a.get('id') == entry['id']), {})
    if not abilities.signals_on(account):
        return 'on'
    if entry['state'] in (cs.SIGNED_OUT, cs.NEEDS_OWNER):
        return 'reconnect'
    return 'reading' if entry['state'] in (cs.READING, cs.WAITING) else 'there'


# ---------------------------------------------------------------- one turn of the chat
class Turn:
    """What a turn may offer: its words in the prompt, the line on what is connected, and the check of what it names."""

    def __init__(self, app, rows):
        self.app, self.rows, self.have, self.sources = app, rows, connections(app), sources(app)

    @property
    def words(self):
        return [WORDS.format(', '.join(s['service'] if s['service'].replace('_', ' ') == s['name'].casefold() else f"{s['service']} ({s['name']})" for s in self.sources))]

    def here(self):
        own = {x['id'] for x in self.have}
        shared = sorted({services.SERVICES.get(a.get('service', 'gmail'), {}).get('name') or str(a.get('service')) for a in self.app.config.get('accounts') or [] if a.get('shared') and a.get('id') not in own})
        out = ['Connected: ' + ('; '.join(f"{x['service']}: {STATES[x['state']]}" for x in self.have) or 'nothing') + '.'
               + (' Shared with them by someone in their Fleet, whose sign-in it is: ' + ', '.join(shared) + '.' if shared else '')]
        went = self.rows[-1]['data'].get('went')
        if went:
            out.append(f"They asked this on {went['asked'][:16]}, when a source for it was missing. Now: {went['now']}. Answer it now, and say in it what it is about, as other things may have been said since. "
                       'If all they asked was to connect it, one sentence says that it is connected.'
                       + (' It is still being read for the first time: answer with what is there, say that it is still coming in, and never that there is nothing. If that leaves the answer open, give "connect" with this source: you then go on once it is in.' if went.get('reading') else '')
                       + (' You changed things for this message already (' + '; '.join(went['did']) + '): change nothing more.' if went.get('did') else ''))
        return out

    def check(self, value):
        """(the offer, None), or (None, what is wrong with it, for the model)."""
        value = value if isinstance(value, dict) else {}
        asked = value.get('asked') is True
        named = [str(n) for n in value['sources'] if n][:CHOICES] if isinstance(value.get('sources'), list) else []
        if not named:
            return None, '"sources" has one or two of the names that can be connected'
        offers_, wrong = [], []
        for name in named:
            made, why = self.one(name, asked)
            if made and made not in offers_:
                offers_.append(made)
            elif why:
                wrong.append(why)
        if wrong and not offers_ or any(w.startswith('there') for w in wrong) and not asked:
            return None, '; '.join(w.removeprefix('there ') for w in wrong)
        if all(o['do'] == 'connect' for o in offers_):
            offers_.sort(key=self.rank)
        elif not asked:  # one of theirs that only needs a sign-in goes before a new one
            offers_ = [o for o in offers_ if o['do'] != 'connect']
        return {'offers': offers_, **({'asked': True} if asked else {})}, None

    def one(self, name, asked):
        source = next((s for s in self.sources if ai_connect.plain(name) in (ai_connect.plain(s['service']), ai_connect.plain(s['name']))), None)
        mine = [x for x in self.have if (ai_connect.is_for(self.app, x, source) if source else x['service'] == name)]
        for entry in mine:
            lacks = state_of(self.app, entry)
            if lacks != 'there':
                return {'do': {'reading': 'wait'}.get(lacks, lacks), 'source': entry['service'], 'account': entry['id'], 'label': services.SERVICES.get(entry['service'], {}).get('name') or (source or {}).get('name') or entry['service']}, None
        if mine:
            return None, f'there {name} is connected and is read: use it, and if it does not have the answer, say so'
        twin = next((other for pair in PAIRS if name in pair for other in pair if other != name), None)
        if not asked and any(x['service'] == twin and state_of(self.app, x) in ('there', 'reading') for x in self.have):
            return None, f'there they have {twin}, which is read: look there, and if it does not have the answer, say so'
        if not source:
            return None, f'{name} can not be connected here: say plainly that you can\'t'
        return {'do': 'connect', 'source': source['service'], 'label': source['name']}, None

    def rank(self, offer):
        """Of Google's and Microsoft's, the one whose mail or calendar they have goes first."""
        have = {x['service'] for x in self.have}
        pair = next((p for p in PAIRS if offer['source'] in p), None)
        if not pair or bool(have & {'outlook', 'outlook_calendar'}) == bool(have & {'gmail', 'calendar'}):
            return 0
        return 0 if (offer['source'] in MICROSOFT) == bool(have & set(MICROSOFT)) else 1


# ---------------------------------------------------------------- work that is no question: a to-do's run, a routine
def need(app, name):
    """What a run lacks that says it can't read this source: {'do', 'source', 'label'} (and the account), None when it can, or False for no source we know."""
    have, pair = connections(app), next((p for p in PAIRS if name in p), (name,))
    offer = Turn(app, ()).one(name, True)[0]
    if offer and offer['do'] != 'connect':
        first_look = offer['do'] == 'wait' and all(x['state'] == cs.READING for x in have if x['id'] == offer['account'])
        return None if first_look else offer  # some of it is in
    if any(x['service'] in pair and state_of(app, x) in ('there', 'reading') for x in have):
        return None
    if offer and len(pair) > 1 and {x['service'] for x in have} & set(MICROSOFT) and not {x['service'] for x in have} & {'gmail', 'calendar'}:
        twin = next(p for p in pair if p in MICROSOFT)
        offer = {**offer, 'source': twin, 'label': services.SERVICES[twin]['name']}
    return offer or False


def key_of(offer):
    return 'source:' + offer['source'] if offer['do'] == 'connect' else 'fix:' + offer['account']


def quiet(db, key, current):
    """Whether they said no to it, or had its buttons, not long ago."""
    offers.ensure(db)
    if offers.said(db, key)[0] == 'no':
        return True
    since = offers.stamp(current - QUIET)
    return bool(db.execute("SELECT 1 FROM offers WHERE key=? AND state='later' AND at>? UNION ALL SELECT 1 FROM offers_shown WHERE key=? AND via=? AND at>? LIMIT 1", (key, since, key, VIA, since)).fetchone())


def offered(db, rows, made):
    """The offer as it goes on the answer, once the question waits for it (main_chat.finish, in its transaction)."""
    current = timeutil.clock()
    asks = [o for o in made['offers'] if o['do'] != 'wait']
    if made.get('asked'):
        for o in asks:
            offers.raised(db, key_of(o), current)
    shy = bool(asks) and not made.get('asked') and all(quiet(db, key_of(o), current) for o in asks)
    if not shy:
        for o in asks:
            offers.shown(db, {'key': key_of(o), 'kind': 'wanted', 'n': 0}, VIA, rows[-1]['ident'], current)
    lines.change(db, rows[-1]['id'], data={'needs': {'offers': made['offers'], 'with': [r['id'] for r in rows[:-1]]}})
    return {'of': rows[-1]['id'], 'offers': made['offers'], **({'quiet': True} if shy else {})}


# ---------------------------------------------------------------- going on
def came(app, have, needs, current):
    """(the offer that is there by now, whether its first read still runs, when it was first seen), or None while none is."""
    there = {x['id'] for x in have}
    for o in needs['offers']:
        for entry in have:
            if entry['id'] != o['account'] if o.get('account') in there else not ai_connect.is_for(app, entry, {'service': o['source']}):
                continue
            state = state_of(app, entry)
            if state == 'there':
                return o, False, None
            if state == 'reading':
                seen = needs.get('seen') or timeutil.now()
                late = o['do'] != 'wait' and current - dt.datetime.fromisoformat(seen) >= FIRST_READ
                return o, True, None if late else seen
    return None


def wake(app, fresh=True):
    """Questions whose source is there by now wait for their answer again. True when there are any."""
    if not on(app.config):
        return False
    with app.store.connect() as db:
        waiting = lines.needing(db)
    if not waiting:
        return False
    have, went = answer_parts.kept(app, 'connect look', lambda: connections(app), fresh, LOOK_SECONDS), False
    for line in waiting:
        current = timeutil.clock()
        found = None if lines.hours(line['at']) >= HOURS else came(app, have, line['data']['needs'], current)
        if found is None and lines.hours(line['at']) < HOURS or found and found[2] and line['data']['needs'].get('seen'):
            continue
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            now = lines.line(db, line['id'])
            if not now or now['state'] != 'needs':
                continue  # another look was first
            needs = now['data']['needs']
            if found is None:
                lines.change(db, now['id'], state=None)
                continue
            offer, reading, seen = found
            if seen:
                lines.change(db, now['id'], data={'needs': {**needs, 'seen': seen}})
                continue
            times = (now['data'].get('went') or {}).get('times', 0) + 1
            said = i18n.t('{} is connected', offer['label']) if offer['do'] != 'wait' else ''
            if times > TIMES:
                lines.change(db, now['id'], state=None)
                continue
            if said:
                db.execute('DELETE FROM offers_shown WHERE key=? AND via=?', (key_of(offer), VIA))  # it helped: gone again one day, its button is welcome
                lines.add(db, f"conn-{times}-{now['ident']}", 'event', said, via=now['via'])
            did = [*((now['data'].get('went') or {}).get('did') or ()), *lines.did(db, answered(now)['ident'])]
            for number in [*needs.get('with', ()), now['id']]:
                if row := lines.line(db, number):
                    lines.change(db, number, state='waits', data={'went': {'times': times, 'asked': row['at'], 'now': f"{offer['label']} is connected", **({'reading': True} if reading else {}), **({'did': did} if did else {})}})
            went = True
    return went


def answered(row):
    """The line as its next answer is kept under: its ident says the how manieth one that is, so the same one is never kept twice."""
    went = row['data'].get('went')
    return {**row, 'ident': f"on{went['times']}-{row['ident']}"} if went else row


def done_already(rows):
    """owner_tools.ask's `sure` for a question that goes on and changed something before: now it only looks. None for any other."""
    if not rows[-1]['data'].get('went', {}).get('did'):
        return None
    return lambda name, args, calls=(): None if ai_access.TOOLS[name][0] == 'read' and name not in ai_access.ASKS else 'Nothing changed: you did this for the same message before.'


# ---------------------------------------------------------------- the page
def in_view(db, rows):
    """{the answer's line id: {'connect': what its buttons are}} while its question waits."""
    out = {}
    for r in rows:
        made = r['data'].get('connect')
        line = made and lines.line(db, made['of'])
        if not line or line['state'] != 'needs' or line['data']['needs']['offers'] != made['offers']:
            continue
        seen = line['data']['needs'].get('seen') or all(o['do'] == 'wait' for o in made['offers'])
        out[r['id']] = {'connect': {'id': r['id'], 'offers': made['offers'], **({'reading': True} if seen else {}), **({'quiet': True} if made.get('quiet') else {})}}
    return out


def pressed(app, args):
    """Not now on an offer in the chat. Its other buttons are Connections' own."""
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        line = lines.line(db, args.get('id')) if type(args.get('id')) is int else None
        made = line and line['data'].get('connect')
        if not made or args.get('do') != 'later':
            raise OwnerError(i18n.t('This is gone. Ask again.'))
        for o in made['offers']:
            if o['do'] != 'wait':
                offers.answer(db, key_of(o), 'later', VIA, timeutil.clock())
        lines.change(db, line['id'], data={'connect': {**made, 'quiet': True}})
    return {'ok': True}
