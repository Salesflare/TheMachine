"""The phone's calls through The Machine's own Android app (docs/help/android.md, Calls; mobile/README.md, Calls): the
app reads Android's call log once the owner said yes for this Machine and Android allowed it, and sends each call with
the notifications (machine/sources/phone_app.py accept, the same token and limits).

- A call is what the call log says: incoming, outgoing, missed or declined; the number as the phone has it, the
  contact name the phone shows for it (if any), its country (Android's COUNTRY_ISO), when and for how long, and the
  app it went through when that isn't the phone's own dialer (a phone system's app, which its own connection may
  bring in: exclusions.connected_apps 'calls').
- It waits in android_inbox like a notification (its number and name sealed, message_seal INBOX) and becomes one event
  of kind android.call. One call is one event whatever phone or call log id it comes with (same_call): an app installed
  or connected again is a new device to the Machine and sends its last 30 days again, a new phone may have the old one's
  call log. The event's own id says only when the call was, never the number. The event keeps every field the
  phone sent as it sent it, plus the number in E.164 (+32470123456) read with the call's country, else the owner's
  region, when it fits there (NATIONAL), else none: the Graph knows the person by that number (graph._touches, 'wa:'
  digits as every phone number), and a better reading later can be made from what is kept. A number only calls show
  stays on the Machine: never sent to Network discovery (the Graph's call_only, discovery.network_numbers).
- Bounded: CALLS_MAX calls a batch, inside the phone's PER_HOUR and the inbox's INBOX_MAX. Nothing a call says is
  logged."""
import datetime as dt
import hashlib
import itertools
import json
import re

from machine import message_seal

KIND = 'android.call'
SAME_DIGITS = 8  # the last digits two ways to write one number share, its country code and trunk 0 left out
# By the calls' own index on their time (events_kind_android_call)
AT = "SELECT metadata FROM events WHERE kind='android.call' AND occurred_at=?"
CALLS_MAX = 100  # calls in one batch (the app sends at most this many: PhoneCalls.BATCH_MAX)
NUMBER_MAX, NAME_MAX = 64, 200
DIRECTIONS = ('incoming', 'outgoing', 'missed', 'declined')
# Android's NUMBER_PRESENTATION: a number the caller hid, the network didn't give, or a payphone
PRESENTATIONS = ('allowed', 'restricted', 'unknown', 'payphone')
PACKAGE = re.compile(r'[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z0-9_]+)+')
COUNTRY = re.compile(r'[A-Z]{2}')
AHEAD_MS = 3600 * 1000  # as phone_app.AHEAD_MS: a phone clock ahead of the Machine's counts as at most an hour ahead
WHO_HIDDEN = {'restricted': 'a private number', 'unknown': 'an unknown number', 'payphone': 'a payphone'}
TITLES = {'incoming': 'Call from {}', 'outgoing': 'Call to {}', 'missed': 'Missed call from {}', 'declined': 'Declined call from {}'}


def envelope(device, item, clock):
    """One call from the app as android_inbox keeps it, or ValueError for one it can't read whole. Its time stays the
    phone's in its identity (a retry is the same row) and is brought back to at most an hour ahead of the Machine's."""
    if not isinstance(item, dict):
        raise ValueError('call')
    call_id, at_ms, direction = item.get('id'), item.get('at_ms'), item.get('direction')
    duration = item.get('duration_s', 0)
    number, name = item.get('number') or '', item.get('name') or ''
    presentation, country, via = item.get('presentation') or 'allowed', item.get('country_iso') or '', item.get('via') or ''
    whole = lambda v, top: isinstance(v, int) and not isinstance(v, bool) and 0 <= v < top
    if (not whole(call_id, 2 ** 63) or not whole(at_ms, 10 ** 14) or not at_ms or direction not in DIRECTIONS or not whole(duration, 10 ** 7)
            or not isinstance(number, str) or len(number) > NUMBER_MAX or not isinstance(name, str) or presentation not in PRESENTATIONS
            or not isinstance(country, str) or (country and not COUNTRY.fullmatch(country.upper())) or not isinstance(via, str)
            or (via and (len(via) > 255 or not PACKAGE.fullmatch(via)))):
        raise ValueError('call')
    identity = hashlib.sha256(f'{device}\ncall\n{call_id}\n{at_ms}'.encode()).hexdigest()[:40]
    entry = {'id': 'call:' + identity, 'call': True, 'device': device, 'call_id': call_id, 'at_ms': min(at_ms, int(clock() * 1000) + AHEAD_MS),
             'phone_at_ms': at_ms, 'direction': direction, 'duration_s': duration if direction in ('incoming', 'outgoing') else 0,
             'presentation': presentation, 'number': ' '.join(number.split()), 'name': ' '.join(name.split())[:NAME_MAX]}
    if country:
        entry['country_iso'] = country.upper()
    if via:
        entry['via'] = via
    return entry


# How many digits a national number has after its calling code, per phone_numbers.CALLING code: a national number that
# reads to another length there is no number of that country, so it gets no E.164 rather than a wrong one
NATIONAL = {'32': (8, 9), '31': (9, 9), '33': (9, 9), '49': (6, 13), '44': (9, 10), '353': (7, 9), '34': (9, 9), '351': (9, 9),
            '39': (6, 11), '41': (9, 9), '43': (4, 13), '352': (4, 11), '45': (8, 8), '46': (7, 9), '47': (8, 8), '358': (5, 12),
            '48': (9, 9), '420': (9, 9), '30': (10, 10), '40': (9, 9), '36': (8, 9), '372': (7, 8), '370': (8, 8), '371': (8, 8),
            '1': (10, 10), '61': (9, 9), '64': (8, 10), '91': (10, 10), '65': (8, 8), '27': (9, 9), '55': (10, 11), '52': (10, 10),
            '81': (9, 10), '972': (8, 9), '971': (8, 9)}


def calling_code(config, country=''):
    """The calling code a number without one is read in: the call's own country, else the owner's region. A call
    whose country has no code here (phone_numbers.CALLING) has none: the owner's region would read it wrong."""
    from machine import phone_numbers  # noqa: PLC0415
    country = str(country or '').upper()
    return phone_numbers.CALLING.get(country) if country else phone_numbers.calling_code(config)


def e164(number, config, country=''):
    """The number in E.164, or None when it can't be read for sure: a national number (no + or 00) is read in the
    call's country, else the owner's region, and only when its length fits there (NATIONAL)."""
    from machine import phone_numbers  # noqa: PLC0415
    if not number:
        return None
    digits = re.sub(r'\D', '', re.sub(r'\(0\)', '', number))
    if number.strip().startswith('+') or digits.startswith('00'):
        return phone_numbers.number(number)
    code = calling_code(config, country)
    found = phone_numbers.number(number, code) if code else None
    low, high = NATIONAL.get(code, (1, 15))
    return found if found and low <= len(found) - 1 - len(code) <= high else None


def state(batch):
    """Whether a phone's batch says it sends its calls now: its "call_log" ('on': the owner's yes, Android's permission
    and its token all hold; 'off': not, as when the permission was taken back), else 'on' for a batch that carries
    calls (an app from before call_log), else None: nothing said, what it said last stays (Store.phone_inbox_add)."""
    said = batch.get('call_log')
    if said is not None and said not in ('on', 'off'):
        raise ValueError('call_log')
    return said or ('on' if batch.get('calls') else None)


def away(phone_rows):
    """The live phones that said they send their calls but went quiet past their rhythm, as Needs you's Phone disconnected (phone_app.phones, connectors.phone_out_of_rhythm): the calls
    tile says Phone disconnected for them, as Needs you does, never Connected."""
    return [p for p in phone_rows if p['calls_state'] == 'on' and not p['calls']]


def sending(phone_rows):
    """The live phones (phone_app.phones) that send their calls now: the Android calls tile and page say Connected by
    these, each by its own name (app/connect.py, dashboard/connections-phone-app.js)."""
    return [p for p in phone_rows if p['calls']]


def received(db, account_id):
    """How many calls the Machine kept from this account's phones (android.call events, history included): the phone's
    card counts them apart from its notifications (store/views.py connector_views). By the calls' own index
    (events_kind_android_call): a pass over the calls alone, never over all of the phone's notifications."""
    return db.execute('SELECT count(*) FROM events WHERE kind=? AND +account_id=? AND deleted=0', (KIND, account_id)).fetchone()[0]


def duration_text(seconds):
    """4 min 12 s, 38 s, 1 h 5 min."""
    hours, rest = divmod(int(seconds), 3600)
    minutes, secs = divmod(rest, 60)
    if hours:
        return f'{hours} h {minutes} min' if minutes else f'{hours} h'
    if minutes:
        return f'{minutes} min {secs} s' if secs else f'{minutes} min'
    return f'{secs} s'


def event(account_id, raw, config):
    """The event for one call (raw: the inbox row's payload, opened): who by the phone's contact name, else the number
    in E.164, else what the network said (a private number). Its time as an ISO stamp in UTC."""
    number = e164(raw.get('number'), config, raw.get('country_iso'))
    name, shown = raw.get('name') or '', raw.get('number') or ''
    who = name or number or (shown if re.fullmatch(r'[+\d][\d ()./-]{2,}', shown) else '') or WHO_HIDDEN.get(raw.get('presentation'), 'an unknown number')
    direction, duration = raw['direction'], int(raw.get('duration_s') or 0)
    title = TITLES[direction].format(who)
    lines = [duration_text(duration) if direction in ('incoming', 'outgoing') and duration else 'Not answered' if direction == 'outgoing' else '']
    if name and (number or shown):
        lines.append(number or shown)
    at = dt.datetime.fromtimestamp(raw['at_ms'] / 1000, dt.timezone.utc).isoformat()
    metadata = {'app_name': 'Phone', 'transport': 'machine_app', 'device': raw['device'], 'call_id': raw['call_id'],
                'direction': direction, 'duration_s': duration, 'answered': bool(duration) and direction in ('incoming', 'outgoing'),
                'number': shown, 'number_e164': number, 'contact_name': name, 'presentation': raw.get('presentation') or 'allowed',
                'country_iso': raw.get('country_iso') or '', 'phone_at_ms': raw.get('phone_at_ms', raw['at_ms'])}
    if raw.get('via'):
        metadata['package_name'] = raw['via']  # the app it went through: its connection may bring the same call in
    return {'account_id': account_id, 'source_id': raw['id'], 'kind': KIND, 'occurred_at': at, 'title': title[:1000],
            'body': '\n'.join(x for x in lines if x), 'deleted': False, 'metadata': metadata}


def same_call(a, b):
    """Whether two readings (an event's metadata) of one moment are the same call: the same way, as long, with the same
    number, however each phone writes it (its last digits: 0470 12 34 56 and +32 470 12 34 56), or the same reason for
    none. Another call in the same second has another time, so it is never compared."""
    if (a.get('phone_at_ms'), a.get('direction'), a.get('duration_s')) != (b.get('phone_at_ms'), b.get('direction'), b.get('duration_s')):
        return False
    one, other = (re.sub(r'\D', '', str(m.get('number_e164') or m.get('number') or '')) for m in (a, b))
    if not one or not other:
        return one == other and (a.get('number') or '') == (b.get('number') or '') and a.get('presentation') == b.get('presentation')
    digits = min(len(one), len(other))
    return one[-SAME_DIGITS:] == other[-SAME_DIGITS:] if digits >= SAME_DIGITS else one == other


def call_ids(at_ms):
    """The source ids a call of this moment can have: the moment's own, then one more for each other call in it. Made
    of the time alone, never of the number: a hash of a number is found again by trying every number."""
    moment = hashlib.sha256(f'call\n{at_ms}'.encode()).hexdigest()[:40]
    yield 'call:' + moment
    for n in itertools.count(2):
        yield f'call:{moment}:{n}'


def events(store, config, account, rows):
    """(events, consumed inbox ids) for the call rows of android_inbox, their sealed number and name opened. A call the
    Machine has already (same_call), from this phone or another, is taken and makes no event."""
    out, consumed = [], []
    with store.connect() as db:
        for row in rows:
            raw = json.loads(row['payload'])
            for key in ('number', 'name'):
                if key in raw:  # sealed by Store.phone_inbox_add
                    raw[key] = message_seal.open_inbox(store.sealer, raw[key])
            consumed.append(row['id'])
            found = event(account['id'], raw, config)
            known = [json.loads(r['metadata']) for r in db.execute(AT, (found['occurred_at'],))]
            if any(same_call(found['metadata'], m) for m in [*known, *(e['metadata'] for e in out)]):
                continue
            taken = {e['source_id'] for e in out}
            for source_id in call_ids(found['metadata']['phone_at_ms']):
                stored = db.execute('SELECT metadata FROM events WHERE account_id=? AND source_id=?', (account['id'], source_id)).fetchone()
                if stored and same_call(found['metadata'], json.loads(stored['metadata'])):
                    break  # kept at another time: the phone's clock was ahead (envelope)
                if not stored and source_id not in taken:
                    out.append({**found, 'source_id': source_id})
                    break
    return out, consumed


def touches(m, weights):
    """The Graph's (identifier, name, weight, role) for a call: the person by their number in E.164, by the contact name
    the phone shows. A call that was answered is talking to them, the owner's when they called; a missed or declined
    one, or one nobody picked up, only says they were in touch. No number (a private one): nobody."""
    from machine.sources import enrichment
    identifier = enrichment.phone_identifier(m.get('number_e164'))
    if not identifier:
        return []
    name = m.get('contact_name') or None
    if m.get('answered'):
        role = 'owner' if m.get('direction') == 'outgoing' else 'them'
        return [(identifier, name, weights[role], role)]
    return [(identifier, name, 0.1, 'seen')]
