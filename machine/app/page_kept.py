"""The people, organizations, birthdays, promises, meetings and shared documents The Machine keeps, for a page (machine/app/page_own.py adds
these to its own). Plain code reads and counts them each time the page is shown (machine/graph/tally.py): the counts and their lists
are of the same records, and a page always knows how many there are in all.

A table here is set by the block that shows it: `by` is what it counts by, `only` keeps a part ({'connection': 'linkedin', 'quiet': 90}).
Its `read(days, by, only)` gives {columns, rows, total, note} or, counted, {counts: [{key, name, n}], total, what, note}.
FIELDS checks what the model or a tap gives: a value that isn't there is refused, never shown as an empty list."""
import collections
import datetime as dt
import email.utils
import functools
import json
import re

import timeutil
from i18n import t
from machine import names
from machine.graph import describe, positions, tally
from machine.meetings import calendar_busy
from machine.people import crm_fields, person_birthday
from machine.phone_numbers import calling_code
from machine.sources import enrichment

LIST = ('connection', 'position', 'title', 'organization', 'country', 'industry', 'tag', 'when', 'from', 'until', 'quiet', 'recent')  # when, from and until: of the last contact
WHEN = ('today', 'tomorrow', 'this_week', 'next_week', 'this_month', 'next_month')
PERIOD = ('when', 'from', 'until')
MEETING = ('with', 'title', 'when', 'from', 'until')
WHO = tuple(k for k in LIST if k not in ('industry', 'when', 'from', 'until', 'quiet', 'recent'))  # of people, where a table is about something else of them
NUMBER = re.compile(r'(>=|<=)?\s?(\d{1,5})')
OWN_YEAR = 365  # days back and ahead that a question about somebody's meetings goes
SOON = 60       # days ahead of the birthdays, when they name no time
COUNTRY = {}
for _name, _code in enrichment.COUNTRIES.items():
    COUNTRY.setdefault(_code, _name.title())


class NotThere(ValueError):
    """A filter names something there isn't."""


def today():
    return timeutil.clock(timeutil.local_tz()).date()


def link(node, text):
    return dict(to=node, text=text)


def words(value, most=80):
    return ' '.join(str(value).split())[:most]


def several(value):
    return [words(v) for v in (value if isinstance(value, list) else [value]) if words(v)][:12]


def fields(given, can, there):
    """What a table is asked to keep, checked. there: {'connection': its ids, 'tag': the ones in use}."""
    out = {}
    for key, value in (given or {}).items() if isinstance(given, dict) else ():
        if value in (None, '', []):
            continue
        if key not in can:
            raise NotThere(f'only: {str(key)[:30]} is not one of {", ".join(can)}')
        if key in ('quiet', 'recent', 'still'):
            if not str(value).isdigit() or not 1 <= int(value) <= 3650:
                raise NotThere(f'only: {key} is a number of days')
            out[key] = int(value)
        elif key == 'number':
            found = NUMBER.fullmatch(str(value).strip())
            if not found:
                raise NotThere('only: number is like 3, >=3 or <=3')
            out[key] = (found[1] or '') + found[2]
        elif key == 'late':
            if value is True or str(value).lower() in ('1', 'true', 'yes'):
                out[key] = True
        elif key in ('from', 'until'):
            try:
                out[key] = dt.date.fromisoformat(str(value)[:10]).isoformat()
            except ValueError:
                raise NotThere(f'only: {key} is a day, like 2026-12-31') from None
        elif key == 'when':
            if value not in WHEN:
                raise NotThere('only: when is one of ' + ', '.join(WHEN))
            out[key] = value
        elif key == 'position':
            out[key] = [v for v in several(value) if v in positions.KEYS]
            if not out[key]:
                raise NotThere('only: position is one of ' + ', '.join(positions.KEYS))
        elif key == 'country':
            out[key] = [c for c in (describe.country_of(v) for v in several(value)) if c]
            if not out[key]:
                raise NotThere('only: country is a two-letter code')
        elif key in ('connection', 'tag'):
            known = {describe.folded(x): x for x in there.get(key, ())}
            out[key] = [known[describe.folded(v)] for v in several(value) if describe.folded(v) in known]
            if not out[key]:
                raise NotThere(f'only: {key} is one of {", ".join(list(known.values())[:30]) or "none, as there are none"}')
        else:
            out[key] = words(', '.join(several(value)), 200)
    return out


def span(only, first, last):
    """(first day, last day) a filter means: a named week or month, two days, or the ones given here."""
    now, when = today(), only.get('when')
    monday, one = now - dt.timedelta(days=now.weekday()), now.replace(day=1)
    after = (one + dt.timedelta(days=32)).replace(day=1)
    if when:
        first, last = {'today': (now, now), 'tomorrow': (now + dt.timedelta(days=1),) * 2, 'this_week': (monday, monday + dt.timedelta(days=6)),
                       'next_week': (monday + dt.timedelta(days=7), monday + dt.timedelta(days=13)), 'this_month': (one, after - dt.timedelta(days=1)),
                       'next_month': (after, (after + dt.timedelta(days=32)).replace(day=1) - dt.timedelta(days=1))}[when]
    if only.get('from') or only.get('until'):
        first = dt.date.fromisoformat(only['from']) if only.get('from') else first
        last = dt.date.fromisoformat(only['until']) if only.get('until') else last
    return first, last


def in_days(only):
    """A filter on people with its period as two days; without a first one, from the beginning."""
    if not any(only.get(k) for k in PERIOD):
        return only
    first, last = span(only, None, today())
    return dict({k: v for k, v in only.items() if k not in PERIOD}, **({'from': first.isoformat()} if first else {}), until=last.isoformat())


def as_many(n, wanted):
    """Whether a number is the one asked for: "3", ">=3" or "<=3"."""
    way, number = NUMBER.fullmatch(wanted).groups()
    return n >= int(number) if way == '>=' else n <= int(number) if way == '<=' else n == int(number)


def so_many(wanted):
    way, number = NUMBER.fullmatch(wanted).groups()
    return t('{} or more', number) if way == '>=' else t('{} or fewer', number) if way == '<=' else t('exactly {}', number)


def once(app, read):
    """Read with a connection of its own when a table first needs it, once for the page."""
    @functools.lru_cache(1)
    def found():
        with app.store.connect() as db:
            return read(db)
    return found


# --- people and organizations ---------------------------------------------------------------------------------------------

def group_name(by, key):
    if key == tally.WAIT:
        return t('Not sorted yet')
    if key == tally.UNKNOWN:
        return {'position': t('Position not known'), 'organization': t('Organization not known'), 'country': t('Country not known'), 'industry': t('Industry not known'), 'tag': t('No tag'),
                'since': t('Not known since when'), 'contact': t('No contact kept')}.get(by, t('Not known'))
    if by == 'position':
        return positions.groups().get(key, key)
    if by == 'country':
        return COUNTRY.get(key, key.upper())
    if by == 'connection':
        return names.service_name(key)
    if by == 'people':
        return t('{} people', int(key))
    if by == 'contact':
        return {'month': t('In the last 30 days'), 'quarter': t('1 to 3 months ago'), 'year': t('3 to 12 months ago'), 'older': t('More than a year ago')}[key]
    return key


def part(only):
    """The part of the whole a filter keeps, in words, so a page never shows some as if it were all."""
    say = dict(organization=lambda v: t('at an organization') if v == '*' else v, position=lambda v: ', '.join(positions.groups()[k] for k in v), connection=lambda v: ', '.join(map(names.service_name, v)), country=lambda v: ', '.join(COUNTRY.get(c, c.upper()) for c in v),
               tag=', '.join, number=so_many, quiet=lambda v: t('no contact for more than {} days', v), recent=lambda v: t('contact in the last {} days', v))
    said, days = [say[k](v) if k in say else str(v) for k, v in only.items() if k not in PERIOD], in_days(only)
    if any(k in only for k in PERIOD):
        said.append(t('last contact from {} to {}', days['from'], days['until']) if 'from' in days else t('last contact until {}', days['until']))
    return ' · '.join(said)


def lead(what, only):
    return ' · '.join(x for x in (what, part(only)) if x)


def counted(rows, by, kinds, what, number=None):
    counts = [dict(key=key, name=group_name(by, key), n=n) for key, n in tally.count(rows, by, today(), kinds)]
    if number:  # only the groups with so many: the others are left out, and so is what they add up to
        return dict(counts=[c for c in counts if c['key'] not in (tally.UNKNOWN, tally.WAIT) and as_many(c['n'], number)], total=len(rows), what=what, note='' if any(as_many(c['n'], number) for c in counts if c['key'] not in (tally.UNKNOWN, tally.WAIT)) else t('None'))
    return dict(counts=counts, total=len(rows), what=what,
                note=t('Some have more than one, so the counts add up to more than all of them.') if by in tally.MANY and sum(c['n'] for c in counts) > len(rows) else '')


def person_row(r):
    does = ', '.join(x for x in (r['title'], r['company']) if x) or (r['line'][:80] if not r['company'] else '')
    return [link(r['id'], r['name']), does, r['last']]


def in_use(app, db):
    """The connections and tags there are to pick people by."""
    services = {names.account_service(a) for a in app.config['accounts']}
    return dict(connection=sorted(s for s in services if s != 'browser'),
                tag=[x['tag'] for x in crm_fields.tags_in_use(db)] if db.execute("SELECT 1 FROM sqlite_master WHERE name='crm_tags'").fetchone() else [])


def graph_sources(app, db):
    """People and organizations: each a list, and counted."""
    if not db.execute("SELECT 1 FROM graph_nodes WHERE kind='person' LIMIT 1").fetchone():
        return {}
    services = {a['id']: names.account_service(a) for a in app.config['accounts']}
    kept, everyone, firms = once(app, positions.kept), once(app, lambda db: tally.people(db, services)), once(app, tally.organizations)
    there = in_use(app, db)
    tags = there['tag']
    pick = lambda rows, only: tally.only(rows, in_days(only or {}), today(), kept())  # noqa: E731
    about = dict(zip(('connections', 'tags'), (there['connection'], tags[:20])))

    def persons(days, by, only):
        rows = pick(everyone(), only or {})
        return dict(columns=[t('Person'), t('Position or organization'), t('Last contact')], rows=[person_row(r) for r in rows], total=len(rows), what=lead(people(rows), only))

    def lately(read):
        """A list by last contact, the latest first, as its column shows: any other order looks like none."""
        def rows(days, by, only):
            got = read(days, by, only or {})
            return dict(got, rows=sorted(got['rows'], key=lambda r: r[-1] or '', reverse=True))
        return rows

    def organizations(days, by, only):
        rows = pick(firms(), only)
        return dict(columns=[t('Organization'), t('People'), t('Last contact')], rows=[[link(r['id'], r['name']), str(r['people']), r['last']] for r in rows], total=len(rows), what=lead(t('{} organizations', len(rows)), only))

    def most_people(only):
        """Organizations by the people known there, also the ones only a headline names."""
        rows, out = [r for r in pick(everyone(), only) if r['company']], []
        for key, n in tally.count(rows, 'organization', today()):
            if not only.get('number') or as_many(n, only['number']):
                out.append(dict(key=key, name=key, n=n))
        return dict(counts=out, total=len(out), what=lead(t('{} organizations', len(out)), only), note='')
    people = lambda rows: t('{} people', len(rows))  # noqa: E731

    def count_people(days, by, only):
        rows = pick(everyone(), only)
        return counted(rows, by, kept(), lead(people(rows), only), only.get('number'))

    def count_firms(days, by, only):
        if by == 'people':
            return most_people({k: v for k, v in only.items() if k != 'organization'})
        rows = pick(firms(), only)
        return counted(rows, by, None, lead(t('{} organizations', len(rows)), only), only.get('number'))

    def who(rows, by, key):
        return [[link(r['id'], r['name']), ', '.join(x for x in (r.get('title'), r.get('company')) if x), r['last']] for r in rows if tally.inside(r, by, key, today(), kept())]
    called = dict(position=t('People by position'), organization=t('People by organization'), country=t('People by country'), industry=t('People by industry'), tag=t('People by tag'),
                  connection=t('People by connection'), contact=t('People by last contact'), since=t('Connected on LinkedIn, by year'))
    firm_called = dict(industry=t('Organizations by industry'), country=t('Organizations by country'), tag=t('Organizations by tag'), people=t('Organizations by people you know there'), contact=t('Organizations by last contact'))
    firm_only = tuple(k for k in LIST if k not in ('position', 'title', 'connection'))
    return {
        'people': dict(name=t('People'), about=about, tables={
            'list': dict(name=t('People'), shows='position, organization and last contact', only=LIST, there=there, read=lately(persons), fixed=True),
            # on pages made before 2026-12-28; not offered any more
            'closest': dict(name=t('People you’re most in touch with'), read=persons, fixed=True, old=True),
            'organizations': dict(name=t('Organizations you’re most in touch with'), read=organizations, fixed=True, old=True),
            'count': dict(name=called['position'], names=called, by=tally.PEOPLE_BY, only=(*LIST, 'number'), there=there, read=count_people, fixed=True,
                          open=lambda by, only, key: who(pick(everyone(), only), by, key))}),
        'organizations': dict(name=t('Organizations'), about=dict(tags=tags[:20]), tables={
            'list': dict(name=t('Organizations'), shows='each company or client, how many people they know there, last contact', only=firm_only, there=there, read=lately(organizations), fixed=True),
            'count': dict(name=firm_called['industry'], names=firm_called, by=tally.ORGANIZATIONS_BY, only=(*firm_only, 'number'), there=there, read=count_firms, fixed=True,
                          open=lambda by, only, key: who(pick(everyone(), only), 'organization', key) if by == 'people' else who(pick(firms(), only), by, key))})}


def by_position(block):
    """Whether this block needs the titles read (positions.sort_out)."""
    return str(block.get('table')).startswith(('own/people/', 'own/birthdays/')) and (block.get('by') == 'position' or 'position' in (block.get('only') or {}))


def read_titles(app, ask):
    """Every title and headline not read before, by its meaning; how many are left."""
    with app.store.connect() as db:
        lines = [r['line'] for r in tally.people(db, {a['id']: names.account_service(a) for a in app.config['accounts']}) if r['line']]
    return positions.sort_out(app.store.connect, lines, ask)


# --- birthdays, promises, documents ----------------------------------------------------------------------------------------

def birthdays(app, db):
    if not db.execute("SELECT 1 FROM sqlite_master WHERE name='person_facts'").fetchone():
        return None

    def known(db):
        people = {r['id']: dict(id=r['id'], name=r['name'], info=tally.loaded(r['info'])) for r in db.execute("SELECT id,name,info FROM graph_nodes WHERE kind='person'")}
        return [(people[i], b) for i, b in person_birthday.known(db, people, calling_code(app.config)).items()]
    found = once(app, known)
    if not db.execute("SELECT 1 FROM person_facts WHERE field='birthday' LIMIT 1").fetchone():
        return None

    def those(only):
        """The ones that fit, each with their birthday: "which investors", not everybody."""
        wanted = {k: v for k, v in (only or {}).items() if k in WHO}
        if not wanted:
            return found()
        with app.store.connect() as db:
            fit = {r['id'] for r in tally.only(tally.people(db, {a['id']: names.account_service(a) for a in app.config['accounts']}), wanted, today(), positions.kept(db))}
        return [(p, b) for p, b in found() if p['id'] in fit]

    def following(b, day):
        for year in (day.year, day.year + 1, day.year + 2):
            try:
                on = dt.date(year, b['month'], b['day'])
            except ValueError:  # 29 February
                on = dt.date(year, 2, 28)
            if on >= day:
                return on
        return None

    def rows(days, by, only):
        first, last = span(only, today(), today() + dt.timedelta(days=SOON))
        while last < today():  # "until the end of January" said in December: the next one
            last = last.replace(year=last.year + 1, day=min(last.day, 28) if last.month == 2 else last.day)
        first = max(first, today())
        ahead = sorted(((on, p, b) for p, b in those(only) if (on := following(b, first)) and on <= last), key=lambda x: (x[0], x[1]['name']))
        aged = any(b.get('year') for _, _, b in ahead)
        return dict(columns=[t('Person'), t('Birthday'), *([t('Turns')] if aged else [])], total=len(ahead), what=part({k: v for k, v in only.items() if k in WHO}),
                    rows=[[link(p['id'], tally.clean_name(p['name'])), on.isoformat(), *([str(on.year - b['year']) if b.get('year') else ''] if aged else [])] for on, p, b in ahead],
                    note=t('Of everyone, {} birthdays are known.', len(found())))

    def everyone(days, by, only):
        listed = sorted(((following(b, today()), tally.clean_name(p['name']), p['id']) for p, b in those(only)), key=lambda x: (x[0], x[1]))
        return dict(columns=[t('Person'), t('Next birthday')], rows=[[link(i, name), on.isoformat()] for on, name, i in listed], total=len(listed), what=part(only or {}))
    return dict(name=t('Birthdays'), tables={'next': dict(name=t('Birthdays ahead'), shows='person, day', only=('when', 'from', 'until', *WHO), there=in_use(app, db), read=rows, fixed=True), 'all': dict(name=t('Every birthday you know'), shows='person, day', only=WHO, there=in_use(app, db), read=everyone, fixed=True)})


def promises(app, db):
    if not db.execute('SELECT 1 FROM promises LIMIT 1').fetchone():
        return None

    def open_ones(direction):
        def rows(days, by, only):
            only, late = only or {}, today().isoformat()
            with app.store.connect() as db:
                found = db.execute("SELECT who,what,due FROM promises WHERE direction=? AND status IN ('open','carded') ORDER BY due IS NULL,due,id", (direction,)).fetchall()
            found = [r for r in found if (not only.get('with') or describe.said(f'{r["who"]} · {r["what"]}', only['with'])) and (not only.get('late') or r['due'] and r['due'][:10] < late)]
            return dict(columns=[t('Promise'), t('To') if direction == 'mine' else t('From'), t('Due')], total=len(found),
                        rows=[[r['what'], tally.clean_name(r['who']), (t('{}, late', r['due'][:10]) if r['due'][:10] < late else r['due'][:10]) if r['due'] else ''] for r in found])
        return rows
    return dict(name=t('Promises'), tables={'mine': dict(name=t('What you promised'), shows='promise, to whom, due', only=('with', 'late'), read=open_ones('mine'), fixed=True), 'theirs': dict(name=t('What others promised you'), shows='promise, from whom, due', only=('with', 'late'), read=open_ones('theirs'), fixed=True)})


def documents(app, db):
    accounts = json.dumps([a['id'] for a in app.config['accounts']])
    if not db.execute("SELECT 1 FROM events WHERE account_id IN (SELECT value FROM json_each(?)) AND kind='docs.shared' AND deleted=0 LIMIT 1", (accounts,)).fetchone():
        return None

    def rows(days, by, only):
        with app.store.connect() as db:
            found = db.execute("SELECT id,title,occurred_at,metadata FROM events "
                               "WHERE account_id IN (SELECT value FROM json_each(?)) AND kind='docs.shared' AND deleted=0 ORDER BY occurred_at DESC,id DESC", (accounts,)).fetchall()
        sender = lambda meta: tally.clean_name(meta.get('from_name') or email.utils.parseaddr(str(meta.get('from') or ''))[0])  # noqa: E731
        return dict(columns=[t('Document'), t('From'), t('Shared')], total=len(found),
                    rows=[[dict(event=r['id'], kind='docs.shared', text=r['title']), sender(tally.loaded(r['metadata'])), timeutil.local_day(r['occurred_at']).isoformat()] for r in found])
    return dict(name=t('Documents'), tables={'shared': dict(name=t('Shared with you'), shows='document, from whom, day', read=rows, fixed=True)})


# --- the calendar ---------------------------------------------------------------------------------------------------------

def happening(app, db, first, last):
    """[{id, title, start, hours, day, people: [(node or None, name)], firms}] of what is in the owner's calendar in these days, once
    when two calendars have it; people are the others there."""
    tz = timeutil.local_tz()
    edge = lambda day: dt.datetime.combine(day, dt.time(), tz).astimezone(dt.timezone.utc).isoformat()  # noqa: E731
    found, seen = [], set()
    for r in db.execute("SELECT id,title,occurred_at,metadata FROM events WHERE kind='calendar.event' AND deleted=0 AND +account_id IN (SELECT value FROM json_each(?)) "
                        'AND occurred_at>=? AND occurred_at<? ORDER BY occurred_at,id', (json.dumps(calendar_busy.calendars(app.config)), edge(first), edge(last + dt.timedelta(days=1)))):
        meta = tally.loaded(r['metadata'])
        start, end = calendar_busy.moment(r['occurred_at']), calendar_busy.moment(meta.get('end_at'))
        if not start or not calendar_busy.mine(meta) or (start, r['title']) in seen:
            continue
        seen.add((start, r['title']))
        guests = [a for a in meta.get('attendees') or [] if isinstance(a, dict) and not a.get('self') and not a.get('resource')]
        found.append(dict(id=r['id'], title=words(r['title'], 120) or t('No title'), start=start.astimezone(tz), whole=bool(meta.get('all_day')), blocks=calendar_busy.blocks(meta), guests=guests,
                          hours=(end - start).total_seconds() / 3600 if end and end > start and not meta.get('all_day') else 0))
    said = {}  # who is behind an address, as the Graph knows them
    for r in db.execute("SELECT g.event_id,n.id,n.name,n.info,o.name org FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id LEFT JOIN graph_nodes o ON o.id=json_extract(n.info,'$.org') "
                        "WHERE n.kind='person' AND g.event_id IN (SELECT value FROM json_each(?))", (json.dumps([f['id'] for f in found]),)):
        for i in tally.loaded(r['info']).get('identifiers') or ():
            said[str(i).removeprefix('email:').casefold()] = (r['id'], tally.clean_name(r['name']), r['org'] or '')
    for f in found:
        f['people'], f['firms'] = [], set()
        for g in f.pop('guests'):
            address = str(g.get('email') or '').casefold()
            node, name, firm = said.get(address) or (None, words(g.get('displayName') or address.partition('@')[0]), '')
            f['people'].append((node, name))
            f['firms'] |= {firm, address.partition('@')[2]}
    return found


def titled(title, wanted):
    """Whether what is in the calendar is called one of these: "Harbor check-in" is also a "Harbor Foods check-in"."""
    return any(describe.said(title, name) or (words := re.findall(r'\w+', name)) and all(describe.said(title, w) for w in words) for name in str(wanted).split(','))


def fitting(found, only):
    """Those with the person or organization, and with one of the words in the title, they ask for."""
    def fits(f):
        wide = ', '.join([f['title'], *(n for _, n in f['people']), *f['firms']])
        return (not only.get('with') or (f['people'] if only['with'] == '*' else describe.said(wide, only['with']))) and (not only.get('title') or titled(f['title'], only['title']))
    return [f for f in found if fits(f)]


def with_whom(people):
    """Who else is there, short: one name, and how many more."""
    if not people:
        return ''
    return t('{} and {} more', people[0][1], len(people) - 1) if len(people) > 1 else people[0][1]


def meetings(app, db):
    if not calendar_busy.calendars(app.config):
        return None
    read = functools.lru_cache(8)(lambda first, last: _happening(app, first, last))

    @functools.lru_cache(1)
    def begins():
        """The first week there is anything of: before it, nothing is known, which is not the same as no meetings."""
        with app.store.connect() as db:
            first = db.execute("SELECT min(occurred_at) FROM events WHERE kind='calendar.event' AND deleted=0 AND +account_id IN (SELECT value FROM json_each(?))", (json.dumps(calendar_busy.calendars(app.config)),)).fetchone()[0]
        day = timeutil.local_day(first) if first else today()
        return day - dt.timedelta(days=day.weekday())

    def called():
        """What is in their calendar most, by its name."""
        now = today()
        return [name for name, _ in collections.Counter(f['title'] for f in read(now - dt.timedelta(days=OWN_YEAR), now + dt.timedelta(days=60))).most_common(25)]
    about = lambda only: bool(only.get('with') or only.get('title'))  # noqa: E731
    dated = lambda only: bool(only.get('when') or only.get('from') or only.get('until'))  # noqa: E731 - then the page's own period says nothing

    def ahead(days, by, only):
        now = today()
        first, last = span(only, *((now - dt.timedelta(days=OWN_YEAR), now + dt.timedelta(days=OWN_YEAR)) if about(only) else (now, now + dt.timedelta(days=min(days, OWN_YEAR)))))
        found = fitting(read(first, last), only)  # what they do alone is in their week too
        alone = sum(not f['people'] for f in fitting(read(first, last), {k: v for k, v in only.items() if k != 'with'})) if only.get('with') == '*' else 0
        coming = first >= now or not about(only)
        found = found if coming else list(reversed(found))
        at = lambda f: f['start'].date().isoformat() + ('' if f['whole'] else f['start'].strftime(' %H:%M'))  # noqa: E731
        return dict(columns=[t('What'), t('When'), t('With')], rows=[[dict(event=f['id'], kind='calendar.event', text=f['title']), at(f), with_whom(f['people'])] for f in found], total=len(found), timed=not (about(only) or dated(only)),
                    note=t('Not here: {} that you do alone.', alone) if alone else t('Hours each time: {}', f'{found[0]["hours"]:g}') if about(only) and found and found[0]['hours'] and len({f['hours'] for f in found}) == 1 else '')

    def weeks(days, by, only):
        now = today()
        start = now - dt.timedelta(days=days - 1)
        start = max(start - dt.timedelta(days=start.weekday()), begins())
        first, last = span(only, start, now)
        found = [f for f in fitting(read(first, last), only) if (f['people'] or only.get('title')) and f['blocks'] and f['start'] <= timeutil.clock(timeutil.local_tz())]
        monday, rows = last - dt.timedelta(days=last.weekday()), []
        while monday + dt.timedelta(days=6) >= first:
            these = [f for f in found if monday <= f['start'].date() <= monday + dt.timedelta(days=6)]
            rows.append([monday.isoformat(), str(len(these)), f'{sum(f["hours"] for f in these):g}'])
            monday -= dt.timedelta(days=7)
        hours = sum(f['hours'] for f in found)
        if only.get('number'):  # only the weeks with so many
            some = [r for r in rows if as_many(int(r[1]), only['number'])]
            return dict(columns=[t('Week of'), t('Times') if only.get('title') else t('Meetings'), t('Hours')], rows=some, total=len(some), empty=not some,
                        what=t('{} of {} weeks', len(some), len(rows)) + ' · ' + so_many(only['number']), timed=not dated(only))
        return dict(columns=[t('Week of'), t('Times') if only.get('title') else t('Meetings'), t('Hours')], rows=rows, total=len(rows), empty=not found, partial=last >= now > last - dt.timedelta(days=7) and now.weekday() < 6, timed=not dated(only),
                    note=t('{} times in these weeks, {} hours.', len(found), f'{hours:g}') if only.get('title') else t('{} meetings with others in these weeks, {} hours.', len(found), f'{hours:g}'))
    return dict(name=t('Your calendar'), tables={'meetings': dict(name=t('Meetings'), shows='everything in it, alone or with others: what, day and time, with whom (with "*": only what has others in it)', called=called, only=MEETING, read=ahead), 'weeks': dict(name=t('Meetings per week'), shows='how often and how many hours, per week', called=called, only=(*MEETING, 'number'), read=weeks)})


def _happening(app, first, last):
    with app.store.connect() as db:
        return happening(app, db, first, last)


def connected(app, db, wanted=None):
    """{id: source} in the shape of page_own's, the ones a page uses or all there are."""
    out, need = {}, lambda *ids: wanted is None or any('own/' + i in wanted for i in ids)
    found = graph_sources(app, db) if need('people', 'organizations') else {}
    for key, make in (('birthdays', birthdays), ('promises', promises), ('documents', documents), ('calendar', meetings)):
        if need(key):
            found[key] = make(app, db)
    for key, source in found.items():
        if source and need(key):
            out['own/' + key] = dict(source, own='', metrics={}, tables={f'own/{key}/{k}': dict(v, columns=[], clean=functools.partial(clean, v)) for k, v in source['tables'].items()})
    return out


def clean(table, op, was):
    """What a block keeps of `by` and `only`: checked against the table it shows. NotThere says what fits."""
    out = {}
    if table.get('by'):
        by = op.get('by', was.get('by'))
        if by is not None and by not in table['by']:
            raise NotThere(f'by is one of {", ".join(table["by"])}')
        out['by'] = by or table['by'][0]
    if table.get('only'):
        given = op.get('only', was.get('only'))
        out['only'] = fields(given, table['only'], table.get('there') or {})
    return out
