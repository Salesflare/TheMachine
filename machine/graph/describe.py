"""The Graph's lists filtered by describing them ("software founders in Belgium I haven't spoken to since summer").

`about_ids` is the filters on what someone does and where they are (a job title, what they are to the owner, city, and
for people the country and industry of their organization). `values` is what the filters can be here, for the small
model's prompt (machine/prompts/graph_filter.py); `checked` keeps of its answer only filters and orders the list has,
with values that exist, and says what is left over. No table, no write."""
import re

from machine.sources import enrichment
from machine.help import search as help_search
from machine.owner_error import OwnerError

ABOUT = {'person': ('title', 'role', 'city', 'country', 'industry'), 'org': ('role', 'city')}
MOST = 30       # values of one filter in the prompt; the rest only when the sentence says them
CANT = 3        # conditions said to be left out
TABS = {'person': ('quiet', 'new', 'work', 'personal'), 'project': ('projects_done',)}


def folded(text):
    return help_search.fold(str(text or '')).casefold()


def said(text, wanted):
    """Whether a text says one of the wanted words (comma-separated). A short one only as a word of its own: "CTO" is
    not in "Director", "Gent" not in "Gentofte"."""
    text = folded(text)
    for want in (' '.join(folded(w).split()) for w in str(wanted).split(',')):
        if want and (re.search(rf'(?<!\w){re.escape(want)}(?!\w)', text) if want.isascii() and len(want) <= 4 else want in text):
            return True
    return False


def country_of(value):
    """A country as its two-letter code: a code, a country's name, or a place that ends in one."""
    value = str(value or '').strip()
    return value.lower() if re.fullmatch(r'[A-Za-z]{2}', value) else enrichment.place_country(value)


def _facts(db, kind):
    """What the ABOUT filters read, per person or organization. Someone whose own place is not known counts for their organization's."""
    rows = db.execute("SELECT id,json_extract(info,'$.role') role,json_extract(info,'$.org') org,json_extract(info,'$.profile.title') title,"
                      "json_extract(info,'$.profile.city') city,json_extract(info,'$.profile.location') location,"
                      "json_extract(info,'$.profile.country') country,json_extract(info,'$.profile.industry') industry FROM graph_nodes WHERE kind=?", (kind,))
    orgs = {o['id']: o for o in _facts(db, 'org')} if kind == 'person' else {}
    for r in rows:
        place = ', '.join(p for p in (r['city'], r['location']) if p)
        org = orgs.get(r['org']) or {}
        yield {'id': r['id'], 'title': r['title'], 'role': r['role'], 'city': place or org.get('city'), 'industry': r['industry'] or org.get('industry'),
               'country': country_of(r['country']) or country_of(r['location']) or org.get('country')}


def about_ids(db, kind, filters):
    """The ids the ABOUT filters keep."""
    wanted = {k: v for k, v in filters.items() if k in ABOUT.get(kind, ())}
    return [f['id'] for f in _facts(db, kind) if all(
        f['country'] == v if k == 'country' else folded(v) in folded(f[k]) if k == 'industry' else said(f[k], v) for k, v in wanted.items())]


def values(db, kind, sentence, owners=()):
    """The values the prompt gives: the most used first, and any other the sentence says."""
    from machine.people import crm_fields
    text = folded(sentence)
    some = lambda found: found[:MOST] + [v for v in found[MOST:] if folded(v) in text][:MOST]
    out = {'tag': some([t['tag'] for t in crm_fields.tags_in_use(db, 500)]), 'owner': bool(owners)}
    if kind == 'project':
        boards = _boards(db)
        out.update(board=some([b['name'] for b in boards]), stage=some(list(dict.fromkeys(s for b in boards for s in b['stages']))))
    else:
        out['industry'] = some(_industries(db))
    return out


def _industries(db):
    return [r[0] for r in db.execute("SELECT json_extract(info,'$.profile.industry') i,count(*) n FROM graph_nodes WHERE kind='org' AND i<>'' "
                                     'GROUP BY i ORDER BY n DESC,i')]


def _boards(db):
    from machine.graph import core as graph
    return [{'id': r['id'], 'name': r['name'], 'stages': graph.stage_names(r)} for r in db.execute('SELECT * FROM boards ORDER BY id')]


def _same(found, wanted):
    """The one of these names that is meant: the same name, else the only one that has these words."""
    want = folded(wanted).strip()
    exact = [v for v in found if folded(v) == want]
    some = exact or [v for v in found if want and re.search(rf'(?<!\w){re.escape(want)}(?!\w)', folded(v))]
    return some[0] if exact or len(some) == 1 else None


def checked(db, kind, answer, sentence, owners=(), counts=None):
    """What of the model's answer the list can do: {'filters': {...}, 'sort', 'tab', 'cant': [the sentence's words no
    filter covers], 'none': [{'key', 'value'}: asked for, but nothing here has it]}. Every filter goes through
    crm.clean_filters, and a value nothing in the Graph has is never set."""
    from machine.people import crm
    filters, none = {}, []
    answer = {k: v[0] if isinstance(v, list) and len(v) == 1 and k != 'cant' else v for k, v in answer.items()}
    for key in crm.KIND_FILTERS[kind]:
        value = answer.get(key)
        if isinstance(value, list):
            value = ', '.join(str(v) for v in value)
        if value in (None, '', False) or isinstance(value, dict):
            continue
        value = ' '.join(str(int(value) if value is True else value).split())[:200]
        try:
            fits = crm.clean_filters(_fitting(db, kind, key, value, owners), kind)
        except OwnerError:
            fits = {}
        if not fits and key == 'role' and 'tag' not in filters:  # "resellers": a tag of the owner's own here
            fits = next(({'tag': t} for w in value.split(',') if (t := _fitting(db, kind, 'tag', w.strip(), owners).get('tag'))), {})
        filters.update(fits)
        if not fits:
            none.append({'key': key, 'value': value})
    if 'last_from' in filters and 'last_to' in filters and filters['last_from'] > filters['last_to']:
        del filters['last_from']
    if filters.get('size', '').count(',') == len(crm.SIZES) - 1:
        del filters['size']  # any size at all
    if 'org' in filters:
        filters.pop('industry', None)  # the company says it already
    # a word read two ways ("resellers": a role and a tag) counts as found when one of them has it
    none = [n for n in none if not any(said(n['value'], v) for v in filters.values() if isinstance(v, str))]
    out = {'filters': filters, 'none': none, 'cant': []}
    if str(answer.get('sort')) in crm.KIND_SORTS[kind]:
        out['sort'] = answer['sort']
    done = kind == 'project' and answer.get('done') and not {'close_from', 'close_to', 'waiting'} & set(filters)  # those are about open ones
    tab = 'projects_done' if done else answer.get('tab')
    if str(tab) in TABS.get(kind, ()):
        if (counts or {}).get(tab):
            out['tab'] = tab
        else:  # an empty tab is not shown
            none.append({'key': 'tab', 'value': tab})
    typed, cant = set(re.findall(r'\w+', folded(sentence))), answer.get('cant') or ()
    for words in [cant] if isinstance(cant, str) else cant if isinstance(cant, list) else ():
        words = ' '.join(str(words).split())[:60]
        if words and typed.issuperset(re.findall(r'\w+', folded(words))):  # only the sentence's own words are ever shown
            out['cant'].append(words)
    out['cant'] = out['cant'][:CANT]
    return out


def _fitting(db, kind, key, value, owners):
    """{filter: value} for a value that exists here, {} when none does."""
    from machine.people import crm
    from machine.people import crm_fields
    if key in ('title', 'role', 'city'):  # only the words someone here has
        value = ', '.join(w for w in dict.fromkeys(w.strip() for w in value.split(',')) if w and about_ids(db, kind, {key: w}))
    elif key == 'industry' and not any(folded(value) in folded(i) for i in _industries(db)):
        special = kind == 'org' and any(folded(value) in folded(s) for (s,) in db.execute(
            "SELECT s.value FROM graph_nodes n,json_each(n.info,'$.profile.specialties') s WHERE n.kind='org'"))
        return {'specialty': value} if special else {}
    elif key == 'country':
        value = country_of(value)
        value = value if value and (value in crm.countries_in_use(db, 300) or kind == 'person' and about_ids(db, kind, {'country': value})) else None
    elif key == 'owner' and value != crm.ME:
        name = _same([m['name'] for m in owners], value)
        value = next((m['id'] for m in owners if m['name'] == name), None)
    elif key == 'tag':
        value = _same([t['tag'] for t in crm_fields.tags_in_use(db, 500)], value)
    elif key == 'org':
        value = _same([r[0] for r in db.execute("SELECT name FROM graph_nodes WHERE kind='org' ORDER BY strength DESC")], value)
    elif key == 'board':
        name = _same([b['name'] for b in _boards(db)], value)
        value = next((b['id'] for b in _boards(db) if b['name'] == name), None)
    elif key == 'stage':
        value = _same(list(dict.fromkeys(s for b in _boards(db) for s in b['stages'])), value)
    return {key: value} if value else {}
