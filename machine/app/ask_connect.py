"""Asked for something a source would know that isn't there yet (docs/main-chat.md, flag `ask_connect`): one sentence with the button under it, and
once it is connected the question goes on by itself.

The model names the source that would help ("connect" beside its answer); what is so is decided here, from the connections: not there is Connect, signed out
is Reconnect, its reading off is Turn on, and one that works goes back to the model, which then uses it. The question waits on its own line
(state 'needs'). wake() looks whether it is there by now and puts the line back to 'waits' in one write, so it is answered once, whatever tab, device or
restart that comes from. The owner's "Not now" is kept with every other one (offers.py). Connecting is an OK for nothing else."""
import datetime as dt

import i18n
import timeutil
from machine import abilities, connection_state as cs, feature_flags, owner_tools, services
from machine.app import ai_connect, ai_connections, answer_parts, offers, source_stopped
from machine.dashboard_link import dashboard_link
from machine.bot import jobs
from machine.owner_error import OwnerError
from machine.store import main_chat as lines, telegram_said

FLAG = 'ask_connect'
VIA = 'chat'
CHOICES = 2
QUIET = dt.timedelta(days=30)  # after Not now, or buttons they left: no buttons for that source, one link
HOURS = 24           # a question goes on by itself this long
FIRST_READ = dt.timedelta(minutes=3)  # its first read takes longer: the question goes on with what there is
LOOK_SECONDS = 3     # the page asks often: the connections are looked at again after this
TIMES = 3            # a question goes on, at most
PAIRS = (('calendar', 'outlook_calendar'), ('gmail', 'outlook'))
EITHER = {'calendar': PAIRS[0], 'mail': PAIRS[1], 'email': PAIRS[1]}  # named without whose: both, the one of what they use first
MICROSOFT = ('outlook', 'outlook_calendar')
PLACES = ('chat', 'voice', 'telegram', 'slack')  # where a question may wait for a source
AWAY = ('telegram', 'slack')  # and its answer goes back there too

WORDS = (
    'When what they ask needs a source (mail, calendar, chat, any service) that is not connected, signed out or switched off, per the line "Connected", first look in what is connected: if that answers it, say nothing of this. '
    'Only if it does not, your answer is one sentence with "connect": {"sources": [one or two by name, the likeliest first; just "calendar" or "mail" unless they said whose], "asked": true when they ask to connect it}. '
    'Like "I can check that if you connect your calendar.", or "Google Calendar signed you out. Sign in again and I\'ll check.", or "You turned Google Calendar off. Turn it on and I\'ll check." '
    'The button shows under it and the answer comes by itself after: never say how or where, and never speak of connecting something without "connect". Never say that there is nothing when the source that would know is missing, and if connecting would not help, say plainly that you can\'t.')
BUILD_WORDS = ' A service The Machine doesn\'t know can be built: name only that one, and say that you can build a connection to it first.'
STATES = {cs.READY: 'works', cs.READING: 'still being read for the first time', cs.WAITING: 'not read yet', cs.BEHIND: 'works, but was not read for a while', cs.NEEDS_OWNER: 'needs them to sign in again',
          cs.SIGNED_OUT: 'signed out', cs.AWAY: 'its phone or Mac is out of reach', cs.PAUSED: 'not read: switched off'}

ALOUD = {'': 'You say your answer aloud: say too that the button is in the chat on their screen.', 'wear': 'They talk on their watch: say "I need your calendar for that, I\'ve put it on your phone", in their language.'}
OFFER = {'type': 'function', 'name': 'offer_connect', 'description': (
    'Puts a button in the chat on their screen to connect a source, or to sign one in again, when what they ask needs one and nothing that is connected has the answer (your tools say when a source is not connected). '
    'Then say in one sentence what you can do once it is connected, and that the button is on their screen, or on their phone when they talk on a watch. Their question is answered in the chat by itself once it is connected. '
    'Never ask for a password, key or code aloud. Never for something that connecting would not give them.'),
    'parameters': {'type': 'object', 'additionalProperties': False, 'required': ['sources'], 'properties': {
        'sources': {'type': 'array', 'items': {'type': 'string'}, 'minItems': 1, 'maxItems': CHOICES, 'description': 'One or two by name, the likeliest first; just "calendar" or "mail" unless they said whose'},
        'asked': {'type': 'boolean', 'description': 'They asked to connect it'}}}}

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
    """'there', 'reading', or what it lacks: 'reconnect', 'on' (its reading is switched off) or 'blocked' (their organization keeps it out: signing in again changes nothing)."""
    account = next((a for a in app.config.get('accounts') or [] if a.get('id') == entry['id']), {})
    if not abilities.signals_on(account):
        return 'on'
    if entry['state'] in (cs.SIGNED_OUT, cs.NEEDS_OWNER):
        return 'blocked' if error_of(app, entry['id']) == 'microsoft_signin_blocked' else 'reconnect'
    return 'reading' if entry['state'] in (cs.READING, cs.WAITING) else 'there'


# ---------------------------------------------------------------- one turn of the chat
class Turn:
    """What a turn may offer: its words in the prompt, the line on what is connected, and the check of what it names."""

    def __init__(self, app, rows):
        self.app, self.rows, self.have, self.sources = app, rows, connections(app), sources(app)
        self.can_build = str(app.config.get('manage_url') or '').startswith('https://')  # where "Ask for a source" is (shell-here.js)

    @property
    def words(self):
        return [WORDS + (BUILD_WORDS if self.can_build else '')]

    def named(self, name):
        """The source they mean: by its key or its name, else the shortest name with all of these words in it ("Teams")."""
        want = ai_connect.plain(name)
        exact = next((s for s in self.sources if want in (ai_connect.plain(s['service']), ai_connect.plain(s['name']))), None)
        return exact or min((s for s in self.sources if want and set(want.split()) <= set(ai_connect.plain(s['name']).split())), key=lambda s: len(s['name']), default=None)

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
        for name in dict.fromkeys(x for n in named for x in EITHER.get(ai_connect.plain(n), (n,))):
            made, why = self.one(name, asked)
            if made and made not in offers_:
                offers_.append(made)
            elif why:
                wrong.append(why)
        if wrong and not offers_ or any(w.startswith(('there', 'their organization')) for w in wrong) and not asked and not any(o.get('account') for o in offers_):
            return None, '; '.join(w.removeprefix('there ') for w in wrong)
        if any(o['do'] == 'build' for o in offers_):  # never beside one that is there to connect
            offers_ = [o for o in offers_ if o['do'] != 'build'] or offers_[:1]
        if all(o['do'] == 'connect' for o in offers_):
            offers_.sort(key=self.rank)
        elif not asked and any(o.get('account') for o in offers_):  # one of theirs that only needs a sign-in goes before a new one
            offers_ = [o for o in offers_ if o['do'] != 'connect']
        return {'offers': offers_, **({'asked': True} if asked else {})}, None

    def one(self, name, asked):
        source = self.named(name)
        name = source['service'] if source else name
        mine = [x for x in self.have if (ai_connect.is_for(self.app, x, source) if source else x['service'] == name)]
        for entry in mine:
            lacks = state_of(self.app, entry)
            if lacks == 'blocked':
                return None, f"their organization keeps {name} out until its Microsoft 365 admin allows The Machine: say that, and who can allow it, and offer nothing"
            if lacks != 'there':
                return {'do': {'reading': 'wait'}.get(lacks, lacks), 'source': entry['service'], 'account': entry['id'], 'label': services.SERVICES.get(entry['service'], {}).get('name') or (source or {}).get('name') or entry['service']}, None
        if mine:
            return None, f'there {name} is connected and is read: use it, and if it does not have the answer, say so'
        twin = next((other for pair in PAIRS if name in pair for other in pair if other != name), None)
        if not asked and any(x['service'] == twin and state_of(self.app, x) in ('there', 'reading') for x in self.have):
            return None, f'there they have {twin}, which is read: look there, and if it does not have the answer, say so'
        if not source and self.can_build and 1 < len(name.strip()) <= 60:
            return {'do': 'build', 'source': ai_connect.plain(name), 'label': name.strip()}, None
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
    return offer if offer and offer['do'] != 'build' else False


def key_of(offer):
    return 'source:' + offer['source'] if offer['do'] in ('connect', 'build') else 'fix:' + offer['account']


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
    shy = not made.get('asked') and any(quiet(db, key_of(o), current) for o in asks)
    if not shy:
        for o in asks:
            offers.shown(db, {'key': key_of(o), 'kind': 'wanted', 'n': 0}, VIA, rows[-1]['ident'], current)
    lines.change(db, rows[-1]['id'], data={'needs': {'offers': made['offers'], 'with': [r['id'] for r in rows[:-1]], **({'quiet': True} if shy else {})}})
    return {'of': rows[-1]['id'], 'offers': made['offers'], **({'quiet': True} if shy else {})}


# ---------------------------------------------------------------- in a call, and in Telegram and Slack
def aloud(db, row, made, ident):
    """What the voice offers, in the chat under what they said: that line waits."""
    lines.add(db, ident, 'machine', '', via='voice', data={'connect': offered(db, [row], made)})
    lines.change(db, row['id'], state='needs')


def in_talk(app, args, said, ident):
    """offer_connect in a call. said: the start of the ident of what they say in it."""
    made, wrong = Turn(app, ()).check(args)
    if wrong:
        return {'error': wrong}
    with app.store.connect() as db:
        row = next((r for r in reversed(lines.page(db)[0]) if r['who'] == 'owner' and r['ident'].startswith(said)), None)
        if not row:
            return {'error': 'The button only shows in the chat. Say that they can connect it under Connections.'}
        if row['state'] != 'needs':
            aloud(db, row, made, ident)
    return {'shown': [o['label'] for o in made['offers']]}


def button(app, ident):
    """(words, address) of the one link that goes with an answer elsewhere, while its question waits; None when there is none to give."""
    with app.store.connect() as db:
        line = lines.by_ident(db, ident)
    needs = line['data'].get('needs') if line and line['state'] == 'needs' else None
    asks = [o for o in needs['offers'] if o['do'] != 'wait'] if needs and not needs.get('quiet') else ()
    if not asks:
        return None
    first = asks[0]
    account = next((a for a in app.config.get('accounts') or [] if a.get('id') == first.get('account')), None)
    if len(asks) > 1 or first['do'] in ('on', 'build'):
        words, to = i18n.t('Open the chat'), '#chat'
    elif first['do'] == 'connect':
        words, to = i18n.t('Connect {}', first['label']), '#connect=' + first['source']
    else:
        words, to = i18n.t('Sign in again'), '#reconnect=' + source_stopped.ref(account, error_of(app, first['account'])) if account else '#connections'
    url = dashboard_link(app.config, to)
    return (words, url) if url else None


def error_of(app, account):
    with app.store.connect() as db:
        row = db.execute('SELECT error FROM checkpoints WHERE account_id=?', (account,)).fetchone()
    return (row and row[0]) or ''


def place_of(rows):
    """Where the answer to a question that goes on goes too, or None."""
    return rows[-1]['via'] if rows[-1]['data'].get('went') and rows[-1]['via'] in AWAY else None


def asked_as(row):
    """The ident it came under, before answered()."""
    went = row['data'].get('went')
    return row['ident'].removeprefix(f"on{went['times']}-") if went else row['ident']


# ---------------------------------------------------------------- going on
def still_told(db, line):
    """Whether the sentence with the offer is still on its way to Telegram or Slack: the answer goes there after it, never past it."""
    if line['via'] == 'telegram':
        return telegram_said.on_its_way(db, asked_as(line).removeprefix('telegram-'))
    job = jobs.job(db, asked_as(line)) if line['via'] == 'slack' else None
    return bool(job) and job['state'] in (jobs.NEW, jobs.RUNNING)


def gone(app, needs):
    """The name of the account it waited for, once that was disconnected and nothing else was offered. Another one of its kind is not what they meant."""
    there = {a.get('id') for a in app.config.get('accounts') or []}
    return needs['offers'][0]['label'] if all(o.get('account') and o['account'] not in there for o in needs['offers']) else None


def one_question(waiting):
    """The lines answered next. What goes on once its source is there is a turn of its own: its answer goes to where that one was asked."""
    of = [(r['data'].get('went') or {}).get('of') for r in waiting]
    return [r for r, question in zip(waiting, of) if question == of[0]]


def came(app, have, needs, current):
    """(the offer that is there by now, whether its first read still runs, when it was first seen), or None while none is."""
    for o in needs['offers']:
        for entry in have:
            if entry['id'] != o['account'] if o.get('account') else not ai_connect.is_for(app, entry, {'service': o['source']}) and o['source'] not in (ai_connect.plain(entry['service']), ai_connect.plain(entry['name'])):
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
    ended, told = [], set()
    for line in waiting:
        current = timeutil.clock()
        late = lines.hours(line['at']) >= HOURS
        left = None if late else gone(app, line['data']['needs'])
        found = None if late or left else came(app, have, line['data']['needs'], current)
        if found is None and not left and not late or found and found[2] and line['data']['needs'].get('seen'):
            continue
        with app.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            now = lines.line(db, line['id'])
            if not now or now['state'] != 'needs':
                continue  # another look was first
            if still_told(db, now):
                continue  # the next look has it
            needs = now['data']['needs']
            if found is None:
                lines.change(db, now['id'], state=None)
                if left:
                    words = i18n.t('{} was disconnected. Ask again if you still want to know.', left)
                    lines.add(db, f"gone-{answered(now)['ident']}", 'machine', words, via=now['via'])
                    ended.append((now, words))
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
                offers.forget_shown(db, key_of(offer), VIA)
                if said not in told:  # two questions that waited for the same one: said once
                    lines.add(db, f"conn-{times}-{now['ident']}", 'event', said, via=now['via'])
                told.add(said)
            did = [*((now['data'].get('went') or {}).get('did') or ()), *lines.did(db, answered(now)['ident'])]
            for number in [*needs.get('with', ()), now['id']]:
                if row := lines.line(db, number):
                    lines.change(db, number, state='waits', data={'went': {'of': now['id'], 'times': times, 'asked': row['at'], 'now': f"{offer['label']} is connected", **({'reading': True} if reading else {}), **({'did': did} if did else {})}})
            went = True
    for line, words in ended:
        app.main_chat_ended(line, words)
    return went


def answered(row):
    """The line as its next answer is kept under: its ident says the how manieth one that is, so the same one is never kept twice."""
    went = row['data'].get('went')
    return {**row, 'ident': f"on{went['times']}-{row['ident']}"} if went else row


def done_already(rows):
    """owner_tools.ask's `sure` for a question that goes on and changed something before: now it only looks. None for any other."""
    if not rows[-1]['data'].get('went', {}).get('did'):
        return None
    return lambda name, args, calls=(): None if owner_tools.only_looks(name) else 'Nothing changed: you did this for the same message before.'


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
