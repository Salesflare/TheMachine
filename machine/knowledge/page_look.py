"""An experiment (`page_looks`, off): a new page looked up in steps by the owner's main model, in a run of our own engine (kind 'page_look') that only reads.

It reads what The Machine keeps itself and the messages (`look`), lets code do every sum (`work_out`), and hands the page in (`hand_in`). Everything it was
given has a ref: t2.5 is row 5 of the second table it read, m123 a message, c1 something code worked out. Every row it hands in names the refs it comes from, and
code looks there for each number, day, time and known name in it. What isn't there goes back once; after that the page names it under "Couldn't confirm", with where to look: nothing is dropped in silence.
A request that is just one ready table is handed in as that table, without looking (`quick`). What a run read is kept in memory only: a run cut off begins again."""
import concurrent.futures
import json
import re
from decimal import Decimal

import timeutil
from i18n import t
from machine import names
from machine.app import page_kept
from machine.graph import describe, tally
from machine.knowledge import living_pages, page_answer, page_fill, page_work
from machine.knowledge import page_shape as shape

KIND, FLAG = 'page_look', 'page_looks'
ROWS, READS, TEXT = 80, 8, 16_000   # of one table given, reads in one call, characters of one answer
FOUND, BODY = 24, 420               # messages of one search, and characters of each
PAST = 400                          # days back a board's moves and a week table go
HOW = ('total', 'count', 'average', 'highest', 'lowest', 'difference', 'times', 'days')
REF = re.compile(r'\{(c\d+)\}')


class Read:
    """What one run was given: {t1: table}, {id: message}, {c1: answer}."""
    def __init__(self):
        self.tables, self.sums, self.messages, self.looks, self.refused = {}, {}, set(), 0, 0
        self.words, self.other, self.calls = [], None, []  # searched with; words the small model gives meanwhile; what it asked for
        self.checked, self.turned = 0, []  # values looked up in what they come from, and each it didn't find there: how often the check is wrong


def of(app, job):
    return app.__dict__.setdefault('_page_looked', {}).setdefault(job, Read())


def on(app, page):
    return app.config.get(FLAG) is True and not page['blocks']


def waiting(page, request):
    """The block that stands on a new page until its run hands it in."""
    page['last'] = page.get('last', 0) + 1
    page['blocks'] = [dict(page_work.EMPTY, key=f'b{page["last"]}', type='table', title='', find=request[:300], terms=[], wait=True, near=False, missing='', want=[], replied_in='', deep=True, looked_up=True, **{'from': []})]
    return page


def is_one(page):
    return any(b.get('looked_up') and b.get('wait') for b in page.get('blocks') or ())


def start(app, page):
    with app.store.connect() as db:
        data, _ = living_pages.sources(app, db)
    for source in data['services'].values():  # a period is asked for as days
        source['tables'] = {k: dict(v, only=tuple(x for x in v['only'] if x not in ('quiet', 'recent'))) if v.get('only') else v for k, v in source['tables'].items()}
    told = dict(data, mail=living_pages.subjects(app), messages=living_pages.talks(app))
    return '\n'.join([shape.outline(dict(page, title='', blocks=[]), told).partition('\n')[2], f'TODAY {timeutil.clock(timeutil.local_tz()):%A %Y-%m-%d}', 'REQUEST ' + json.dumps(page['work']['say'], ensure_ascii=False)])


# --- reading ----------------------------------------------------------------------------------------------------------------

def dated(given):
    """A filter on the last contact as days: a number of days back means another day tomorrow."""
    only = given.get('only')
    if isinstance(only, dict) and str(given.get('table')).startswith(('own/people/', 'own/organizations/')):
        only, now = dict(only), page_kept.today()
        for key, side, more in (('quiet', 'until', 1), ('recent', 'from', 0)):
            if str(back := only.pop(key, '')).isdigit():
                only.setdefault(side, (now - page_kept.dt.timedelta(days=min(int(back), 3650) + more)).isoformat())
        return dict(given, only=only)
    return given


def text(cell, app=None):
    if isinstance(cell, dict) and cell.get('money') is not None:
        code = str((app.config if app else {}).get('currency') or 'EUR').upper()
        return {'EUR': '€', 'USD': '$', 'GBP': '£'}.get(code, code + ' ') + f'{cell["money"]:,.2f}'.removesuffix('.00')
    return page_answer.text(cell) if isinstance(cell, (str, dict)) else shape.said(cell)


def people_table(app, db, got):
    """The people a list has, with all that is known of each: a request rarely stops at the name."""
    known = {p['id']: p for p in tally.people(db, {a['id']: names.account_service(a) for a in app.config['accounts']})}
    born = {}
    if db.execute("SELECT 1 FROM person_facts WHERE field='birthday' LIMIT 1").fetchone():
        source = page_kept.connected(app, db, {'own/birthdays'}).get('own/birthdays')
        born = {r[0]['to']: r[1] for r in source['tables']['own/birthdays/all']['read'](365, None, {})['rows']} if source else {}
    rows = [[r[0], p.get('line', '')[:80], p.get('company', ''), page_kept.group_name('country', p['country']) if p.get('country') else '', ', '.join(p.get('tags') or ()), born.get(r[0]['to'], ''), r[-1]]
            for r in got['rows'] for p in (known.get(r[0]['to'], {}),)]
    return ['Person', 'Position', 'Organization', 'Country', 'Tags', 'Next birthday', 'Last contact'], rows


def firms_table(db, got):
    about = {}
    for row in db.execute("SELECT id,info FROM graph_nodes WHERE kind='org'"):
        info = tally.loaded(row['info'])
        about[row['id']] = tally.record(dict(row, name='', last_at='', strength=0), info)[0], (info.get('profile') or {})
    out = []
    for r in got['rows']:
        found, profile = about.get(r[0]['to'], ({}, {}))
        out.append([r[0], found.get('industry', ''), str(profile.get('location') or profile.get('city') or ''), page_kept.group_name('country', found['country']) if found.get('country') else '', r[1], ', '.join(found.get('tags') or ()), r[2]])
    return ['Organization', 'Industry', 'City', 'Country', 'People known', 'Tags', 'Last contact'], out


def calendar_table(app, only):
    """Everything in the calendar in those days, also what they do alone, with how long and with whom."""
    now = page_kept.today()
    wide = page_kept.dt.timedelta(days=page_kept.OWN_YEAR)
    first, last = page_kept.span(only, *((now - wide, now + wide) if only.get('with') or only.get('title') else (now - page_kept.dt.timedelta(days=60), now + page_kept.dt.timedelta(days=30))))  # what they do is seen from what they did
    with app.store.connect() as db:
        found = page_kept.fitting(page_kept.happening(app, db, first, last), only)
    rows = [[dict(event=f['id'], kind='calendar.event', text=f['title']), f['start'].date().isoformat() + ('' if f['whole'] else f['start'].strftime(' %H:%M')),
             '' if f['whole'] else (f['start'] + page_kept.dt.timedelta(hours=f['hours'])).strftime('%H:%M'), f'{f["hours"]:g}' if f['hours'] else '', ', '.join(n for _, n in f['people'])] for f in found]
    return ['What', 'Starts', 'Ends', 'Hours', 'With'], rows


def table_of(app, data, given):
    """(block, columns, rows, note) of a table The Machine keeps, or of a service's numbers per day."""
    if given.get('metric'):
        page, _ = shape.apply(dict(title='', days=30, blocks=[]), [dict(op='add', type='chart', metric=given['metric'], **{k: given[k] for k in ('with', 'days') if given.get(k)})], data)
        block, service = page['blocks'][0], shape.names(data)[0][given['metric']]
        series, brands = service['metrics'][given['metric']]['series'], [service['own'], *page['blocks'][0]['with']]
        days = sorted({d for b in brands for d, _ in series.get(b, ())})[-(block.get('days') or 30):]
        by = [dict(series.get(b, ())) for b in brands]
        return block, ['Day', *brands], [[d, *(f'{v[d]:g}' if d in v else '' for v in by)] for d in days], ''
    given = dated(given)
    op = {k: given[k] for k in ('table', 'by', 'only', 'where', 'days') if given.get(k)}
    page, _ = shape.apply(dict(title='', days=PAST, blocks=[]), [dict(op, op='add', type='table')], data)
    block = page['blocks'][0]
    days = int(given['days']) if str(given.get('days') or '').isdigit() else PAST
    if page_kept.by_position(block):
        app.page_titles([block], living_pages.model(app))
        with app.store.connect() as db:
            data, _ = living_pages.sources(app, db)
    if block['table'] == 'own/calendar/meetings':
        columns, rows = calendar_table(app, block.get('only') or {})
        if block.get('where'):
            rows = [r for r in rows if describe.said(' '.join(map(text, r)), ','.join(block['where']))]
        return block, columns, rows, '' if (block.get('only') or {}).keys() - {'with', 'title'} else 'Also what was: compare with TODAY'
    got = shape.read(shape.names(data)[1][block['table']]['tables'][block['table']], block, days)
    if got.get('counts') is not None:
        return block, ['Group', 'How many'], [[c['name'], str(c['n'])] for c in got['counts']], got.get('note') or ''
    columns, rows = got['columns'], got['rows']
    with app.store.connect() as db:
        if block['table'] == 'own/people/list':
            columns, rows = people_table(app, db, got)
        elif block['table'] == 'own/organizations/list':
            columns, rows = firms_table(db, got)
    return block, columns, rows, ' '.join(x for x in (got.get('note'), f'Not there: {got["missing"]}' if got.get('missing') else '') if x)


def keep(app, read, name, columns, rows, note='', most=ROWS, period=False):
    """A table kept under its ref, and as the model reads it: each row with its own."""
    ref = f't{len(read.tables) + 1}'
    rows = [[text(c, app) for c in r] for r in rows]
    read.tables[ref] = dict(name=name, columns=columns, rows=rows, period=period)
    return '\n'.join([f'{ref} {name}: {len(rows)} rows' + (f', the first {most}; pick or count for the rest' if len(rows) > most else '') + (f'. {note}' if note else ''),
                      'ref | ' + ' | '.join(columns), *(f'{ref}.{n} | ' + ' | '.join(c[:120] for c in r) for n, r in enumerate(rows[:most], 1))])


def messages(app, job, read, given, most=FOUND):
    """Messages for words and meaning, the best first, as lines with a ref each."""
    find = ' '.join(str(given.get('find') or '').split())[:300]
    words = shape.strings(given.get('words'), 24, 60)
    read.words += [w for w in words if w not in read.words]
    who, first, last = str(given.get('person') or '').strip(), str(given.get('after') or ''), str(given.get('before') or '')
    block = dict(find=' '.join([find, who]).strip() or who, terms=[*words, *([who] if who else [])], sources=[], **{'from': []})
    narrow = bool(who or first or last)
    most = min(int(given['limit']), 60) if str(given.get('limit') or '').isdigit() else most
    found, _ = living_pages.evidence(app, block, living_pages.by_meaning(app, block), most=140 if narrow else most)
    day = lambda m: re.search(r'\d{4}-\d\d-\d\d', m['date'])[0]  # noqa: E731
    found = [m for m in found if (not who or describe.said(f'{m["sender"]} {m["title"]} {m["body"]}', who)) and (not first or day(m) >= first[:10]) and (not last or day(m) <= last[:10])]
    ids = [m['id'] for m in found[:most]]
    return lines_of(app, read, ids, f'messages for {block["find"]!r}' + (f', {len(found) - most} more' if len(found) > most else ''), BODY)


def lines_of(app, read, ids, name, most):
    with app.store.connect() as db:
        rows = page_work.visible(app, db, ids)
        back = {i: page_work.answered(app, db, rows[i]) for i in ids if i in rows}
    read.messages |= set(rows)
    apps = {a['id']: names.service_name(names.account_service(a)) for a in app.config['accounts']}
    out = [f'{name}: {len(rows)}']
    for i in ids:
        if i in rows:
            r = rows[i]
            mine = page_work.own_message(r, app.store.owner_user_ids)
            out.append(f'm{i} | {living_pages.when(r)} | {apps.get(r["account_id"], "")} | ' + ('from the owner' if mine else f'from {living_pages.sender(r)}') + f' | {r["title"][:120]} | {" ".join(r["body"].split())[:most]}' + (' [the owner wrote back]' if back[i] else ' [no answer from the owner]' if not mine else ''))
    return '\n'.join(out)


def about(app, job, read, data, name):
    """All The Machine keeps of one person, organization, project or subject, by its name, and the messages closest to it."""
    out = []
    for source in data['services'].values():
        if source.get('service') not in ('board', 'own') or source.get('quiet'):
            continue
        for key, table in source['tables'].items():
            if table.get('old') or table.get('pipeline') or table.get('by') or key.endswith('/weeks') or key == 'own/calendar/meetings':
                continue
            try:
                _, columns, rows, _ = table_of(app, data, dict(table=key, **({'days': PAST} if source['service'] == 'board' else {})))
            except (ValueError, KeyError):
                continue
            rows = [r for r in rows if describe.said(' | '.join(map(text, r)), name)]
            if rows:
                out.append(keep(app, read, f'{source["name"]}, {table["name"]} ({key})', columns, rows, most=20))
    now = page_kept.today()
    if 'own/calendar' in data['services']:
        rows = {json.dumps(r): r for only in ({'with': name}, {'title': name}) for r in calendar_table(app, dict(only, **{'from': (now - page_kept.dt.timedelta(days=90)).isoformat(), 'until': (now + page_kept.dt.timedelta(days=90)).isoformat()}))[1]}
        if rows:
            out.append(keep(app, read, 'Calendar, 90 days back and ahead', ['What', 'Starts', 'Ends', 'Hours', 'With'], sorted(rows.values(), key=lambda r: r[1]), most=30))
    return '\n'.join([*(out or [f'Nothing The Machine keeps itself has {name!r} in it.']), messages(app, job, read, dict(find=name, words=[name]), 10)])


def look(app, args):
    """Up to READS reads at once. An error in one is its answer; the others go on."""
    job = str(args.get('_page_run') or '')
    read, out = of(app, job), []
    with app.store.connect() as db:
        if not (page_ := page_work.of_job(db, job)):
            raise ValueError(page_work.GONE)
        data, _ = living_pages.sources(app, db)
    given = args.get('reads')
    if not isinstance(given, list) or not given:
        raise ValueError('reads: a list of what to read')
    read.calls.append(given)
    if not read.other and any(isinstance(g, dict) and g.get('find') for g in given):  # for hand_in, which looks once more
        pool = concurrent.futures.ThreadPoolExecutor(1)
        read.other = pool.submit(page_fill.other_words, app, page_['work']['say'])
        pool.shutdown(wait=False)
    for one in given[:READS]:
        one = one if isinstance(one, dict) else {}
        read.looks += 1
        what = str(one.get('about') or one.get('find') or one.get('person') or '')
        if what:
            page_work.doing(app, job, dict(query=what))
        try:
            if one.get('about'):
                out.append(about(app, job, read, data, str(one['about'])[:80]))
            elif one.get('messages'):
                ids = [int(str(i).lstrip('m')) for i in one['messages'] if str(i).lstrip('m').isdigit()]
                out.append(lines_of(app, read, ids[:12], 'whole messages', 4000))
            elif one.get('table') or one.get('metric'):
                block, columns, rows, note = table_of(app, data, one)
                out.append(keep(app, read, str(one.get('table') or one.get('metric')) + (f' {json.dumps(block["only"], ensure_ascii=False)}' if block.get('only') else ''), columns, rows, note, period=block['table'] == 'own/calendar/meetings' and not (block.get('only') or {}).keys() & {'with', 'title'} and bool(block.get('only')) and not block.get('where') if one.get('table') else False))
            elif what:
                out.append(messages(app, job, read, one))
            else:
                out.append('A read has one of: table, metric, about, find, person, messages.')
        except (ValueError, KeyError, TypeError) as error:
            out.append(f'Could not read {json.dumps(one, ensure_ascii=False)[:120]}: {type(error).__name__ if isinstance(error, KeyError) else ""} {str(error)[:300]}')
    return '\n\n'.join(x[:TEXT] for x in out)[:3 * TEXT]


# --- worked out by code -------------------------------------------------------------------------------------------------------

def rows_of(app, read, refs):
    """What refs stand for, as messages page_work can look in: ([row], the ones that are nothing it was given)."""
    out, ids, wrong = [], [], []
    for ref in refs if isinstance(refs, list) else [refs]:
        ref = str(ref).strip('{} ')
        table = re.fullmatch(r'(t\d+)\.(\d+)', ref)
        if table and table[1] in read.tables and 0 < int(table[2]) <= len(read.tables[table[1]]['rows']):
            kept = read.tables[table[1]]
            words = ' | '.join(kept['rows'][int(table[2]) - 1])
            out.append(dict(title=kept['name'], body=words, kind='kept', occurred_at=timeutil.now(), metadata={}, ref=ref))
        elif re.fullmatch(r'm?\d+', ref) and int(ref.lstrip('m')) in read.messages:
            ids.append(int(ref.lstrip('m')))
        elif ref in read.sums:
            out.append(dict(title='', body=f'{read.sums[ref]["value"]} {read.sums[ref]["rests"]}', kind='kept', occurred_at=timeutil.now(), metadata={}, ref=ref))
        else:
            wrong.append(ref[:20])
    with app.store.connect() as db:
        seen = page_work.visible(app, db, ids)
    return out + [dict(seen[i], ref=f'm{i}') for i in ids if i in seen], wrong


def one_value(app, read, item):
    """(the value as written, its row) of one thing to work with: it has to stand in what it comes from."""
    if not isinstance(item, dict):
        item = {'from': item}
    ref, value = str(item.get('from') or '').strip('{} '), ' '.join(str(item.get('value') or '').split())
    if ref in read.sums:
        return read.sums[ref]['value'], ref
    if value.casefold() == 'today':
        return page_kept.today().isoformat(), 'today'
    rows, wrong = rows_of(app, read, [ref])
    if wrong or not rows:
        raise ValueError(f'{ref or "from"} is no ref you were given')
    if not value:
        raise ValueError(f'say which value of {ref}')
    read.checked += 1
    if lost := page_work.not_said(value, rows, own=True):
        read.turned.append(dict(value=value, lost=lost[:3], where='work_out', said=[f'{r["title"]} {r["body"]}'[:600] for r in rows]))
        raise ValueError(f'{lost[0]} isn’t in {ref}')
    return value, ref


def sum_of(app, read, asked):
    how, table = asked.get('how'), read.tables.get(str(asked.get('table') or ''))
    if how not in HOW:
        raise ValueError(f'how is one of {", ".join(HOW)}')
    if table:
        picked = [r for r in table['rows'] if not asked.get('where') or describe.said(' | '.join(r), str(asked['where']))]
        if how == 'count':
            return str(len(picked)), table['name'][:60]
        if asked.get('column') not in table['columns']:
            raise ValueError(f'column is one of {", ".join(table["columns"])}')
        at = table['columns'].index(asked['column'])
        given = [(r[at], r[0]) for r in picked]
    else:
        items = asked.get('items')
        if not isinstance(items, list) or not items:
            raise ValueError('items: [{"from":ref,"value":"as it stands there"}], or a table with its column')
        if how == 'count':
            rows, wrong = rows_of(app, read, [i.get('from') if isinstance(i, dict) else i for i in items])
            if wrong:
                raise ValueError(f'{", ".join(wrong[:5])}: no refs you were given')
            return str(len({r['ref'] for r in rows})), ''
        given = [one_value(app, read, i) for i in items]
    if how == 'days':
        days = [page_kept.dt.date.fromisoformat(m[0]) if (m := re.search(r'\d{4}-\d\d-\d\d', v)) else None for v, _ in given]
        if len(days) != 2 or not all(days):
            raise ValueError('days needs two values with a day like 2026-12-14; one can be {"value":"today"}')
        return str(abs((days[1] - days[0]).days)), ''
    known = [(page_answer.amount(v), who) for v, who in given]
    if off := [v for (a, _), (v, _) in zip(known, given) if v and not a]:
        raise ValueError(f'{off[0][:40]!r} is not one number: give only the number with its currency')
    known = [k for k in known if k[0]]
    if not known:
        raise ValueError('there are no numbers')
    if len({(a[1] + a[2]).replace(' ', '').casefold() for a, _ in known if a[1] or a[2]}) > 1:
        raise ValueError('not all in the same currency or unit')
    like, numbers = [a for a, _ in known], [a[0] for a, _ in known]
    if how == 'times':
        if len(numbers) != 1 or not re.fullmatch(r'\d{1,3}', str(asked.get('by') or '')):
            raise ValueError('times needs one item and by, a whole number')
        return page_answer.written(numbers[0] * int(asked['by']), like), f'{given[0][0]} × {asked["by"]}'
    if how == 'difference':
        if len(numbers) != 2:
            raise ValueError('difference needs two items')
        return page_answer.written(abs(numbers[0] - numbers[1]), like), t('{} against {}', given[0][0], given[1][0])
    if how in ('highest', 'lowest'):
        best = (max if how == 'highest' else min)(numbers)
        return page_answer.written(best, like), ', '.join(dict.fromkeys(str(who) for a, who in known if a[0] == best))[:120]
    value = sum(numbers, Decimal(0)) / (len(numbers) if how == 'average' else 1)
    return page_answer.written(value, like), t('{} added up', len(numbers)) if how == 'total' else t('Of {}', len(numbers))


def refs_of(asked):
    items = asked.get('items') if isinstance(asked.get('items'), list) else []
    return [x for x in (str(asked.get('table') or ''), *(str(i.get('from') if isinstance(i, dict) else i).strip('{} ') for i in items)) if x and x != 'None']


def sources_of(read, refs):
    """(the tables' names, the messages) that refs come from, also through what was worked out."""
    named, ids, todo, seen = [], set(), list(refs), set()
    while todo:
        ref = todo.pop(0)
        if ref in seen:
            continue
        seen.add(ref)
        table = read.tables.get(ref.partition('.')[0])
        if ref in read.sums:
            todo += read.sums[ref]['refs']
        elif table:
            named.append(table['name'].partition(' (')[0].partition(' {')[0])
        elif ref.lstrip('m').isdigit() and int(ref.lstrip('m')) in read.messages:
            ids.add(int(ref.lstrip('m')))
    return list(dict.fromkeys(named)), sorted(ids)


def work_out(app, args):
    read, out = of(app, str(args.get('_page_run') or '')), []
    given = args.get('sums')
    if not isinstance(given, list) or not given:
        raise ValueError('sums: a list')
    for asked in given[:20]:
        try:
            value, rests = sum_of(app, read, asked if isinstance(asked, dict) else {})
            ref = f'c{len(read.sums) + 1}'
            read.sums[ref] = dict(value=value, rests=rests, refs=refs_of(asked))
            out.append(f'{{{ref}}} = {value}' + (f' ({rests})' if rests else ''))
        except (ValueError, KeyError, TypeError, ArithmeticError) as error:
            out.append(f'not worked out: {str(error)[:300]}')
    return '\n'.join(out)


# --- handed in ----------------------------------------------------------------------------------------------------------------

def known_names(app):
    """The names of everyone and everything the Graph has, folded: one of them on a page has to be in what its row comes from."""
    with app.store.connect() as db:
        found = [tally.clean_name(r[0]) for r in db.execute("SELECT name FROM graph_nodes WHERE kind IN ('person','org','project')")]
    return {describe.folded(n) for n in found if len(n) > 5 and (' ' in n or len(n) > 7)}


def off(read, text_, rows, known, own=''):
    """What stands in a piece of text and not in what it comes from: numbers, days, times, and names The Machine knows."""
    worked = {n for s in read.sums.values() for n in page_work.figures_of(s['value'])}
    read.checked += 1
    lost = [w for w in page_work.not_said(text_, rows, own=True) if not (page_work.figures_of(w) and page_work.figures_of(w) <= worked and not re.search(r'\d[-/:]\d', w))]
    there, here = describe.folded(' '.join(f'{r["title"]} {r["body"]} {living_pages.sender(r) + " " + page_work.values_of(r["metadata"] or {}) if r.get("kind") != "kept" else ""}' for r in rows) + ' ' + own), describe.folded(text_)
    lost += [n for n in known if n in here and n not in there and re.search(rf'\b{re.escape(n)}\b', here)]
    if lost:
        read.turned.append(dict(value=text_, lost=lost[:3], where='page', said=[f'{r["title"]} {r["body"]}'[:600] for r in rows]))
    return lost


def unsure(value, what, rows):
    """A value nothing seems to say, for the line under the page: what it is of, itself, and where to look."""
    seen = next((page_answer.text(r['title']) if r.get('kind') != 'kept' else r['body'].partition(' | ')[0] for r in rows if r.get('ref', '')[:1] != 'c'), '')
    return (f'{what}: ' if what and what != value else '') + value[:80] + (f' ({t("see {}", seen[:60])})' if seen else '')


def hand_in(app, args):
    """The page, checked. The first time with what is off, for the model to put right; the second time without those parts, and the page says so."""
    job = str(args.get('_page_run') or '')
    read, given = of(app, job), args.get('blocks')
    with app.store.connect() as db:
        page = page_work.of_job(db, job)
        data, _ = living_pages.sources(app, db)
    if not page:
        raise ValueError(page_work.GONE)
    parts = [p for p in args.get('parts') or () if isinstance(p, dict)]
    if not isinstance(given, list) or not given and not any(p.get('missing') for p in parts):
        raise ValueError('blocks: a list; or say in parts what is missing')
    request, known, wrong, left_out = page['work']['say'], known_names(app), [], []
    made = dict(title='', days=30, blocks=[], last=0)
    for n, one in enumerate(given[:8], 1):
        one = one if isinstance(one, dict) else {}
        try:
            made = live(app, made, one, data) if isinstance(one.get('live'), dict) else handed(app, read, made, one, request, known, wrong, left_out, n)
        except (ValueError, KeyError, TypeError) as error:
            wrong.append(f'block {n}: {str(error)[:500]}')
    lines, shown = [], ' '.join([request, *(c for b in made['blocks'] if b.get('handed') for r in b['rows'] for c in r), *(c for b in made['blocks'] if b.get('handed') for c in (b['title'], *(a['value'] for a in b['large'])))])
    if not parts:
        wrong.append('parts: name each thing REQUEST wants to know, with what of it is missing or ""')
    for part in parts[:8]:
        if x := shape.line(part.get('missing'), 240, need=False):
            if page_work.figures_of(x) <= page_work.figures_of(shown) | {float(page_kept.today().year), float(page_kept.today().year + 1)}:
                lines.append(x)
            else:
                wrong.append(f'missing {x[:60]!r}: only what is missing, without numbers that are not on the page')
                lines.append(shape.line(part.get('asked'), 160, need=False) or request[:160])
    lines += [x for x, who in blanks(made) if not any(all(describe.said(y, w) for w in who) for y in lines)]  # not what the model said already
    if beside := not_shown(read, made):
        wrong.append(f'the calendar has more then, alone or with others, that is not on the page: {beside}')
    more = '' if read.refused else left(app, read, made, request)
    if (wrong or more) and not read.refused:
        read.refused = 1
        return dict(saved=False, **({'fix': wrong[:20]} if wrong else {}), **({'not_on_the_page': more} if more else {}), now='Put these right and hand in the whole page again: name the ref that has it, let work_out do a sum, or leave it out.' + (' Of not_on_the_page: each that REQUEST asks for too belongs on it.' if more else ''))
    if not made['blocks'] and not lines:
        lines = [request[:160]]
    notes = []
    if left_out:
        notes.append(t('Couldn’t confirm: {}', '; '.join(dict.fromkeys(left_out))[:600]))
    if beside:
        notes.append(t('Also in the calendar then: {}', beside))

    called = {k: v['name'] for k, v in shape.names(data)[1].items()}
    for b in made['blocks']:
        if b.get('handed'):
            b['names'] = list(dict.fromkeys(called.get(x, x) for x in b['names']))

    def fill(kept):
        if (kept.get('work') or {}).get('job') != job:
            raise ValueError(page_work.GONE)
        kept.update(blocks=[dict(b, key=f'b{i}') for i, b in enumerate(made['blocks'], 1)], last=len(made['blocks']), title=kept['title'] or shape.line(args.get('title'), 80, need=False) or request[:80],
                    not_found=list(dict.fromkeys(lines)), notes=notes, made=dict(checked=read.checked, turned=read.turned, quick=not read.looks, looks=read.looks, refused=read.refused, wrong=wrong[:20], calls=read.calls))
        return True
    page_work.update(app, page['id'], fill, stamp=True)
    app.__dict__['_page_looked'].pop(job, None)
    return dict(saved=True, left=[])


def blanks(made):
    """What a table says of some of its rows and not of others, as lines: an empty cell looks like nothing."""
    out = []
    for b in made['blocks']:
        for i, column in enumerate(b['columns'] if b.get('handed') else ()):
            empty = [r[0] for r, asked in zip(b['rows'], b['blank']) if i and i in asked]
            if empty:
                out.append((column if len(empty) == len(b['rows']) > 1 else f'{column}: {", ".join(empty[:6])}' + (f' +{len(empty) - 6}' if len(empty) > 6 else ''), empty))
        b.pop('blank', None)
    return out


def not_shown(read, made):
    """What is in the calendar in a period the page is about and on no row of it. About it: at least half of what was in it is there."""
    used = {r for b in made['blocks'] if b.get('handed') for ids in b['rests'] for r in ids}
    for ref, table in read.tables.items():
        rows = [f'{ref}.{n}' for n in range(1, len(table['rows']) + 1)]
        gone = [r for r in rows if r not in used]
        if table['period'] and gone and len(gone) * 2 <= len(rows):
            return ', '.join(dict.fromkeys(f'{r[0]} {r[1]}' for r in (table['rows'][int(x.partition('.')[2]) - 1] for x in gone)))[:300]
    return ''


def left(app, read, made, request):
    """The messages that seem to belong in a table and are in none of its rows, as lines with a ref: a list that misses one looks whole."""
    blocks = [b for b in made['blocks'] if b.get('handed') and b['sources']]
    if not blocks:
        return ''
    try:
        words = [*read.words, *(read.other.result(page_fill.QUICK) if read.other else ())]
    except concurrent.futures.TimeoutError:
        words = read.words
    used, more = {i for b in blocks for i in b['sources']}, []
    asked = dict(find=request, terms=list(dict.fromkeys(words))[:40], sources=[], **{'from': []})
    ids = [m['id'] for m in living_pages.evidence(app, asked, most=100)[0]]
    with app.store.connect() as db:
        rows = page_work.visible(app, db, [*ids, *used])
    talk = lambda r: (r['account_id'], page_work.routine_triggers.thread_key(r))  # noqa: E731
    covered = {talk(rows[i]) for i in used if i in rows}
    ids = [i for i in ids if i in rows and i not in used and talk(rows[i]) not in covered and not page_work.own_message(rows[i], app.store.owner_user_ids) and rows[i]['kind'] != 'calendar.event']
    if ids:
        table = dict(asked, title=' · '.join(b['title'] for b in blocks), columns=blocks[0]['columns'], rows=[r for b in blocks for r in b['rows']])
        try:
            more = shape.belong(living_pages.model(app, 20), table, [living_pages.brief(rows[i], asked, 200) for i in ids]) or []
        except living_pages.Slow:
            pass
    return lines_of(app, read, more[:20], 'messages', BODY) if more else ''


def live(app, made, one, data):
    """A ready table, live: read again each time the page is shown."""
    given = dated(one['live'])
    op = {k: given[k] for k in ('table', 'metric', 'by', 'only', 'where', 'answer', 'with', 'as') if given.get(k)}
    after, _ = shape.apply(made, [dict(op, op='add', type='chart' if given.get('metric') else 'table', title=str(one.get('title') or ''))], data)
    if str(given.get('days') or '').isdigit():
        after['days'] = max(1, min(int(given['days']), 3650))
    app.page_titles(after['blocks'][-1:], living_pages.model(app))
    if why := shape.nothing_left(after, data, {b['key'] for b in made['blocks']}):
        raise ValueError(why)
    return after


def handed(app, read, made, one, request, known, wrong, left_out, n):
    columns = [shape.plain_head(c) for c in shape.strings(one.get('columns'), 3, 60)]
    given = [r for r in one.get('rows') or () if isinstance(r, dict)][:60]
    title = shape.line(one.get('title'), 100, need=False)
    if given and len(columns) < 2:
        raise ValueError('columns: 2 or 3 short names')
    rows, rests, blank, large = [], [], [], []
    also = lambda words, refs: [*refs, *(r for r in REF.findall(str(words)) if r in read.sums and r not in refs)]  # noqa: E731 - what it worked out names itself
    put = lambda words: REF.sub(lambda m: read.sums[m[1]]['value'] if m[1] in read.sums else m[0], ' '.join(str(words if words is not None else '').split())[:300])  # noqa: E731
    everything = []
    for at, row in enumerate(given, 1):
        cells, (sources, none) = row.get('cells'), rows_of(app, read, also(row.get('cells'), [str(r) for r in (row.get('from') if isinstance(row.get('from'), list) else [])]))
        if not isinstance(cells, list) or len(cells) != len(columns):
            wrong.append(f'block {n} row {at}: {len(columns)} cells, one for each column')
            continue
        cells = [put(c) for c in cells]
        if none or not sources:
            wrong.append(f'block {n} row {at}: from needs refs you were given{": " + ", ".join(none[:4]) + " is none" if none else ""}')
            if not sources:
                left_out.append(' · '.join(c for c in cells if c)[:120])
                continue
        everything += sources
        empty = {i for i, c in enumerate(cells) if not c and not any('calendar' in s['title'].casefold() for s in sources if s.get('kind') == 'kept')}  # nobody else there is nothing missing
        for i, cell in enumerate(cells):
            if lost := off(read, cell, sources, known):
                wrong.append(f'block {n} row {at}, {columns[i]}: {lost[0]!r} isn’t in {", ".join(s["ref"] for s in sources[:5])}')
                left_out.append(unsure(cell, f'{columns[i]}, {cells[0]}' if i else columns[0], sources))
                kept = next((s for s in sources if s['ref'][0] != 'c'), None)
                cells[i] = '' if i or not kept else (kept['body'].partition(' | ')[0] if kept.get('kind') == 'kept' else kept['title'])[:120]  # the row stays, by the name its source has
        if cells[0]:
            rows.append(cells)
            blank.append(empty)
            rests.append([s['ref'] for s in sources])
    for one_ in (one.get('large') or [])[:4]:
        one_ = one_ if isinstance(one_, dict) else {}
        value, sources = put(one_.get('value')), rows_of(app, read, also(one_.get('value'), [str(r) for r in (one_.get('from') if isinstance(one_.get('from'), list) else [])]))[0]
        if not value:
            continue
        if not sources:
            wrong.append(f'block {n} large {str(one_.get("name"))[:40]!r}: from needs refs you were given; what nothing says goes in parts')
            left_out.append(unsure(value, str(one_.get('name') or ''), []))
            continue
        if lost := off(read, value, sources, known):
            wrong.append(f'block {n} large: {lost[0]!r} isn’t in what it comes from; a sum is work_out’s, given as {{c1}}')
            left_out.append(unsure(value, str(one_.get('name') or ''), sources))
            continue
        large.append(dict(name=shape.line(one_.get('name'), 60, need=False), value=value, rests=''))
        everything += sources
    if title and off(read, title, everything, known, request) and not page_work.figures_of(title) <= page_work.figures_of(request):
        wrong.append(f'block {n} title: it says more than its rows and the request')
        title = ''
    if given and not rows and not large:
        raise ValueError('no row is left of it')
    made['last'] += 1
    named, ids = sources_of(read, [s['ref'] for s in everything])
    block = dict(key=f'b{made["last"]}', type='table', title=title, handed=True, columns=columns, rows=rows, large=large, rests=rests, blank=blank, at=timeutil.now(), names=named, sources=ids)
    return dict(made, blocks=[*made['blocks'], block])

