"""Places under an answer in Chat (flag `answer_map`, with `answer_parts`): a list with how far each is, and a map above it, from files of our own
(machine/people/map_store.py). The address is one the results gave, as they wrote it; where it lies is looked up once and kept with the part.

A distance is a straight line, never a route, and only between two addresses that were found themselves, or a door a few numbers away (then it says about). Nothing here tells another company where
someone looks: only their own press on Open in Maps does. An address never goes in a log or an error."""
import datetime as dt
import json
import math
import threading
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, wait
from pathlib import Path

import i18n
import timeutil
from machine import ai_access, feature_flags, folding, locale_prefs
from machine.config import LOG
from machine.people import map_store
from machine.text import clamp

FLAG = 'answer_map'
FILES = 'answer_map_files'  # config: {'tiles', 'addresses'}, a link or a path each
STORAGE = '.blob.core.windows.net'  # the only place such a link may lead to
SOONER, AGAIN = 3600, 600  # seconds: new links this long before the old ones end; asked again this long after none came
ADDRESS = 200
LINE = 120
LOOK_SECONDS = 6   # for all addresses of a part together: later ones show in the list only
MILES = ('US', 'GB', 'LR', 'MM')
WORDS = ('{"kind": "places", "title", "near": {"name": "your hotel" in their language, "address"} or null, "rows": [{"from", "name", "address": exactly as a result has it, with its town, "line": a few words that help '
         'to choose, or ""}], "pick": true to choose one}: two or more places with an address; the app adds the distances and a map, so say nothing of how far they are.')


def on(config):
    return feature_flags.on(config, FLAG)


def given(app, wait=True):
    """Where the map's files are read from: named in the config, else what the account side gives this Machine, each link for a day (the cloud's
    map_links.py); None where it gives none. wait: False while the chat is drawn, which goes on with what is known and asks meanwhile."""
    if app.config.get(FILES):
        return app.config[FILES]
    if not getattr(app, 'fleet', None):
        return None
    had = app.__dict__.setdefault('_answer_map_links', {'until': 0, 'links': None, 'lock': threading.Lock()})
    if had['until'] > time.time():
        return had['links']
    if not wait:
        if not had['lock'].locked():
            threading.Thread(target=given, args=(app,), name='answer-map-links', daemon=True).start()
        return had['links']
    with had['lock']:
        if had['until'] > time.time():
            return had['links']
        try:
            found = app.fleet.relay.call('GET', '/map-links', timeout=5)
            links = {k: found[k] for k in ('tiles', 'addresses')}
            if not all(u.scheme == 'https' and str(u.hostname).endswith(STORAGE) for u in map(urllib.parse.urlsplit, links.values())):
                raise ValueError(FILES)
            had.update(links=links, until=dt.datetime.fromisoformat(found['until']).timestamp() - SOONER)
        except Exception as error:  # noqa: BLE001 - not offered here, or not reached: a list
            LOG.info('answer map: no links error=%s', type(error).__name__)
            had.update(links=None, until=time.time() + AGAIN)
        return had['links']


def world(app, wait=True):
    """The map of this Machine, or None where there is none (then it is a list)."""
    sources = given(app, wait) if on(app.config) else None
    if not isinstance(sources, dict) or not sources.get('addresses') and not sources.get('tiles'):
        return None
    key = json.dumps(sources, sort_keys=True)
    had = app.__dict__.get('_answer_map')
    if not had or had[0] != key:
        try:
            had = app.__dict__['_answer_map'] = (key, map_store.Map(sources, Path(app.config['database']).expanduser().parent / 'map'))
        except OSError as error:
            LOG.warning('answer map: its files can\'t be read error=%s', type(error).__name__)
            return None
    return had[1]


def written(address, text):
    """Whether an address stands in the results: each of its words, and its numbers."""
    there = set(folding.words(text))
    return bool(folding.words(address)) and all(w in there for w in folding.words(address))


def places(app, value, rows, results, said, known):
    """(the rows of a part, what it is near, what is wrong). known: {id: what it is} of the results."""
    clean = lambda v, most: clamp(ai_access.unmarked(str(v or '')).strip(), most)  # noqa: E731
    text = json.dumps([r for _, r in results], ensure_ascii=False, default=str).replace('\\n', ' ') + ' ' + said
    out = []
    for r in rows:
        source, name, address = str(r.get('from') or '').removeprefix('event:'), clean(r.get('name'), LINE), clean(r.get('address'), ADDRESS)
        if source not in known:
            return None, None, f'the row "{name}" needs in "from" the id of what it rests on, as a result gave it'
        if not name or not written(address, text):
            return None, None, f'the row "{name}" needs a name, and its address exactly as the results have it'
        out.append({'ref': {known[source]: int(source) if known[source] == 'event' else source}, 'cells': [name, address, clean(r.get('line'), LINE)]})
    near = value.get('near') if isinstance(value.get('near'), dict) else {}
    hub = {'name': clean(near.get('name'), LINE), 'address': clean(near.get('address'), ADDRESS)}
    hub = hub if hub['name'] and written(hub['address'], text) else None
    found = look(app, [r['cells'][1] for r in out] + ([hub['address']] if hub else []))
    for row, at in zip([*out, *([hub] if hub else [])], found):
        if at:
            row['place'] = at
    return out, hub, None


def look(app, addresses):
    """Where each lies (map_store.Map.place), None for one that isn't found in time."""
    book = world(app)
    if not book:
        return [None] * len(addresses)
    home = locale_prefs.zone_countries().get(str(timeutil.local_tz()))

    def one(address):
        try:
            return book.place(address, (home,) if home else ())
        except OSError as error:  # map_store.Away: its words never have the address
            LOG.warning('answer map: no place error=%s', type(error).__name__)
        except Exception as error:  # noqa: BLE001 - a strange address costs its pin, never the answer
            LOG.warning('answer map: a place could not be read error=%s', type(error).__name__)
        return None
    pool = ThreadPoolExecutor(4, thread_name_prefix='places')
    jobs = [pool.submit(one, a) for a in addresses]
    wait(jobs, timeout=LOOK_SECONDS)
    pool.shutdown(wait=False, cancel_futures=True)
    return [j.result() if j.done() and not j.cancelled() else None for j in jobs]


def meters(a, b):
    """Between two [latitude, longitude], in a straight line."""
    (x, p), (y, q) = ((math.radians(v) for v in at) for at in (a, b))
    h = math.sin((y - x) / 2) ** 2 + math.cos(x) * math.cos(y) * math.sin((q - p) / 2) ** 2
    return 12_742_000 * math.asin(min(1, math.sqrt(h)))


def far(distance, region):
    """How far, as it is said: 50 m, 400 m, 1.2 km, 15 km; or 200 ft, 0.3 mi, 4 mi."""
    if region in MILES:
        miles = distance / 1609.344
        if miles < .1:
            return i18n.t('{} ft', max(50, round(distance * 3.28084 / 50) * 50))
        return i18n.t('{} mi', number(miles))
    if distance < 950:
        return i18n.t('{} m', max(50, round(distance / 50) * 50))
    return i18n.t('{} km', number(distance / 1000))


def number(value):
    if value >= 9.95:
        return f'{round(value):,}'.replace(',', '\u202f') if value >= 10_000 else str(round(value))
    return f'{value:.1f}'.replace('.', locale_prefs.MARKS.get(locale_prefs.language(), ',.')[1])


def texts(app, part, own=True):
    """Beside what a table's rows say (answer_parts._table_texts): how far, and the point for its pin."""
    hub, region = part.get('hub') or {}, locale_prefs.region(locale_prefs.view()['locale'])
    start = hub.get('place') or {}
    out = {}
    for r in part['rows']:
        name, address, line = r['cells']
        place = r.get('place') or {}
        says = [line]
        loose = {place.get('near'), start.get('near')}
        if place and start and not loose & {'street', 'town'}:
            how = far(meters(place['at'], start['at']), region)
            says.insert(0, i18n.t('About {} from {}', how, hub['name']) if 'door' in loose else i18n.t('{} from {}', how, hub['name']))
        out[r['n']] = {'name': name, 'line': ', '.join(s for s in says if s) or address, 'address': address, **r['ref'],
                       **({'at': place['at']} if place and place.get('near') != 'town' else {}), **({'about': True} if place.get('near') == 'street' else {})}
    return out


def about(part):
    sure = lambda x: (x or {}).get('at') and x.get('near') not in ('street', 'town')  # noqa: E731
    return i18n.t('Distances in a straight line') if sure((part.get('hub') or {}).get('place')) and any(sure(r.get('place')) for r in part['rows']) else ''


def view(app, part, rows):
    """What the page needs for the map: which file it is, and what the places are near."""
    book = world(app, wait=False)
    hub = part.get('hub') or {}
    at = (hub.get('place') or {}).get('at') if (hub.get('place') or {}).get('near') != 'town' else None
    return {**({'map': book.name} if book and book.name and any(r.get('at') for r in rows) else {}), **({'hub': {'name': hub['name'], **({'at': at} if at else {})}} if hub else {})}


def tile(app, z, x, y):
    """A piece of the map, packed with gzip: b'' for one with nothing in it, None without a map."""
    book = world(app)
    return None if not book or 'tiles' not in book.files else book.tile(z, x, y) or b''
