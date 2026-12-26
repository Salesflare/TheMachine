"""The one `suggestion` an answer to a connected AI may carry, and the owner's no to it (docs/ai-connections.md,
Suggestions). offers.py picks it and remembers what the owner said; here is what this Machine knows for that, in the
connection's area, and the words the AI gets. With ai_setup off, nothing is looked up.

One at a time: an AI often makes several calls for one answer, so after one went out the next waits ANSWER. Nothing
while a source is being connected, and nothing from in use before the first look is over. With nothing to suggest, the
next look is QUIET later: it counts mail and messages, and ordinary calls shouldn't pay for that each time."""
import datetime as dt
import json

from machine import timeutil
from machine import feature_flags, names
from machine.app import ai_connections, ai_gaps, offers
from machine import connection_state as cs
from machine.sources.suggest import DAYS
from machine.store import ai_asks
from machine.store.events import message_check

ANSWER = dt.timedelta(minutes=5)
QUIET = dt.timedelta(hours=1)
WHY = {'unfinished': 'Connecting {label} was started and did not finish.',
       'mail': '{n} recent emails come from {label}, which is not connected here.',
       'meetings': '{n} recent meetings use {label}, which is not connected here.',
       'links': '{n} recent messages link to {label}, which is not connected here.',
       'mentions': '{n} recent emails point to WhatsApp, which is not connected here.',
       'missing': 'No calendar is connected here, so meetings are missing from what The Machine prepares.',
       'wanted': 'This needs {label}, which is not connected here.'}


def _at(stamp):
    return dt.datetime.fromisoformat(str(stamp).replace('Z', '+00:00')) if stamp else None


def words(app, db, o, tiles, have, level='read'):
    """(why, how) for an offer: its evidence in a sentence, and what brings it about."""
    if o['kind'] == 'broken':
        entry = next(x for x in have if x['id'] == o['account'])
        return f"{entry['name']} ({entry['service']}) stopped: {entry['says']}.", f"connect_source with account {o['account']}"
    if o['kind'] in ('cleanup', 'routine'):
        from machine.routines import offers as routine_offers
        if o['kind'] == 'cleanup':
            offer = routine_offers.view(db)
            why = f"{offer['name']}: {offer['what']} " + (f"{o['n']} older messages are in." if offer['key'] == 'revisit' else f"There are {o['n']} for it now.")
        else:
            row = db.execute('SELECT name FROM routines WHERE id=?', (o['key'].partition(':')[2],)).fetchone()
            why = f'A routine is ready to turn on, with a preview: “{row[0]}”.'
        return why, f"propose_routine with suggestion {o['key']}" if level == 'draft' else 'The owner turns it on in The Machine, under Routines.'
    if o['kind'] == 'first_look':
        found = ' and '.join(f'{n} {what}' for what, n in (('to-dos', o['found'].get('todos')), ('promises', o['found'].get('promises'))) if n)
        return f'The first look found {found}. Promises made on WhatsApp come in too once it is connected.', 'connect_source with service whatsapp'
    label = next((t.get('label') for t in tiles if t['name'] == o['source']), o['source'])
    return WHY[o['kind']].format(label=label, n=o['n']), f"connect_source with service {o['source']}"


def evidence(app, db, connection, ids, area, current):
    rules = app.ai_rules(db, connection, ids, area)
    hidden = message_check(db, app.config, area)
    meetings = None

    def visible(row):
        nonlocal meetings
        if row['deleted'] or row['account_id'] not in ids:
            return False
        if row['kind'] == 'calendar.event':
            if meetings is None:
                meetings = {m['id'] for m in app.store.calendar(
                    sorted(ids), (current - dt.timedelta(days=DAYS)).isoformat(), current.isoformat(), app.owner_emails()) if not m['shared']}
            return row['id'] in meetings and not rules.hidden(row) and not hidden(row)
        return rules.messages and row['kind'] in rules.channels and not hidden(row) and not rules.coded(
            row['title'], row['body'], json.loads(row['metadata'] or '{}'))

    return visible


def found(app, connection, moment='use', wanted=None, counts=None, area=None, when=True):
    """{'suggestion': {id, why, how}} to add to an answer, or {}. wanted: the source this call needed. counts: what the
    first look found in the connection's area ({'todos', 'promises'}). when: this answer may carry one."""
    if not when or not feature_flags.on(app.config, 'ai_setup'):
        return {}
    current, quiet = timeutil.clock(), app.__dict__.setdefault('ai_suggest_quiet', {})
    if moment == 'use' and not wanted and quiet.get(connection['id'], current) > current:
        return {}
    sessions = list(app.__dict__.get('connect_sessions', {}).values())
    if any(v.get('state') == 'running' for v in sessions):
        return {}
    ids, want = app.ai_accounts(connection, area)
    own = ai_connections.own(app, ids)
    have_services = {names.account_service(a) for a in own}
    tiles = [{**t, 'connected': t['service'] in have_services} for t in app.connect_catalog() if not t.get('via')]
    with app.store.connect() as db:
        offers.ensure(db)
        if moment == 'use' and not app.first_look_over(db):
            return {}
        if db.execute('SELECT 1 FROM offers_shown WHERE via=? AND at>? LIMIT 1', (connection['id'], offers.stamp(current - ANSWER))).fetchone():
            return {}
        have = ai_connections.connected(app, db, own) if moment == 'first_look' else []
        broken = [(x['id'], x['state'], _at(x.get('since'))) for x in have if x['state'] in (cs.NEEDS_OWNER, cs.SIGNED_OUT)]
        o = offers.pick(db, app.config, moment, current, via=connection['id'], tiles=tiles, accounts=None if want is None else ids, broken=broken,
                        failed=[v['source'] for v in sessions if v.get('state') == 'failed'], found=counts, wanted=wanted,
                        visible=evidence(app, db, connection, ids, want, current), evidence_ids=ids)
        if not o:
            quiet[connection['id']] = current + QUIET
            return {}
        why, how = words(app, db, o, tiles, have, connection.get('level'))
        offers.shown(db, o, connection['id'], None, current)
    return {'suggestion': {'id': o['key'], 'why': why, 'how': how}}


def first_look(app, connection, phase, todos):
    """An offer after the first look, using the same area's open to-do and promise counts as the read tools."""
    if phase != 'done' or not feature_flags.on(app.config, 'ai_setup'):
        return {}
    mine = app.ai_tool_list_promises(connection, {'direction': 'mine', 'limit': 1})[0]
    return found(app, connection, 'first_look', counts={'todos': todos, 'promises': mine.get('total', len(mine['promises']))})


def missing_source(app, connection, channel, area=None):
    """The source a call asked for by its channel, when it isn't connected here: {'suggestion': ...} or {}."""
    services = ai_gaps.channel_services(channel) if channel else ()
    if not services or not feature_flags.on(app.config, 'ai_setup') or any(names.account_service(a) in services for a in ai_connections.own(app, app.ai_accounts(connection, area)[0])):
        return {}
    name = next((t['name'] for t in app.connect_catalog() if t['service'] in services), None)
    return found(app, connection, wanted=name, area=area) if name else {}


def decline(app, connection, key, later=False):
    """The owner said no (for good, everywhere) or not now to one this AI was given, or no to what it proposed with
    propose_routine or propose_setting (the answer's id): that link ends, and a routine The Machine suggested is a no as
    above."""
    with app.store.connect() as db:
        offers.ensure(db)
        if str(key or '').startswith(ai_asks.PROPOSAL):
            ai_asks.ensure(db)
            what = ai_asks.decline(db, connection, key, timeutil.clock())
            if what is None:
                raise ValueError('No such proposal open. It was answered or ended already.')
            if what.get('suggestion'):
                offers.answer(db, what['suggestion'], 'later' if later else 'no', connection['id'], timeutil.clock())
            return {'declined': True, 'note': 'The link no longer works.'}
        if not db.execute('SELECT 1 FROM offers_shown WHERE key=? AND via=? LIMIT 1', (str(key or ''), connection['id'])).fetchone():
            raise ValueError('No such suggestion. Give the id of the one the answer carried.')
        offers.answer(db, key, 'later' if later else 'no', connection['id'], timeutil.clock())
    return {'declined': True, 'note': 'It comes back only with new evidence.' if later else 'It is not suggested again, here or in The Machine.'}
