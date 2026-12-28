"""What LinkedIn's own mails say about people already in the Graph (flag `linkedin_mail`, which needs `detail_sources`;
docs/sources.md, LinkedIn): "you have a message" gives the sender's headline, "accepted your invitation" also the day they
connected. For someone who doesn't connect LinkedIn itself. Plain code, no model, and nothing here makes a to-do.

- Only mail whose sender the owner's own mail service checked (machine/sources/verified_sender.py). An IMAP mailbox has no
  such check, so it gives nothing.
- By its kind and layout, never its words (machine/sources/linkedin_notice.py).
- Who it is: their profile link, else their full name and the company their headline names.
  Never a name alone, and nobody new.
- Kept as source linkedin_mail with the mail and its day (job_news.keep): a mail never replaces something said later.

The mailbox itself is asked for these mails, one page a step at history's pace: first the ones held already, newest first,
then once a day the new ones."""
import datetime as dt
import json
import re

from machine import folding
from machine.people import job_news, linkedin_connections
from machine.sources import detail_rules, detail_sources, enrichment
from machine.sources.linkedin_notice import KEY, SENDER

FLAG = 'linkedin_mail'
SOURCE = 'linkedin_mail'
PREF = 'linkedin_mail:'
PAGE = 20
AGAIN = dt.timedelta(days=1)
MEMBER = re.compile(r'ACoA[A-Za-z0-9_-]{20,}')  # a member's id in place of their own link
PARTS = re.compile(r'\s*[|｜•·／]\s*|\s+[-–—/]\s+|\s*[,，、]\s*')  # between the parts of a headline
EAST = re.compile('[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]')
ODD = re.compile(r'''[^\w\s|｜•·／/,，、&'’@.–—-]|\d|//|[^\W\d_]{4,}[.](?:\s|$)''')
LEFT = frozenset(('ex', 'экс', '前', '元', '전'))  # before a company or a title: it is over
AROUND = re.compile(r'\s[^\W\d_A-Z]{1,3}\s+[^\Wa-z\d_]')  # "Jefa en Acme": the company may be in it, and it isn't one we know


def _name(text):
    """A full name to compare: one word is none, whichever name comes first. Chinese, Japanese and Korean don't write a space."""
    words = folding.letters(str(text or ''))
    if any(EAST.search(w) for w in words):
        return ''.join(words) if len(''.join(words)) >= 2 else None
    return ' '.join(sorted(words)) if len(words) >= 2 else None


def work(headline, known=()):
    """(title, company) a headline says, either None. "Head of Sales at Acme" by itself. Another way of writing it only
    around a company they are known at (`known`), so it works in any language: "Acme - Head of Sales", "Head of Sales, Acme",
    "Kierownik w Acme". Never one they left ("ex Acme", "formerly at Acme"): there, more than a short word comes before it."""
    if ODD.search(headline or ''):
        return None, None  # a slogan, a sentence or a story: what they do now can't be told from it for sure
    parts = [p.strip(' .;:') for p in PARTS.split(' '.join(str(headline or '').split())) if p.strip(' .;:')][:2]
    title, company = linkedin_connections.job(headline, known)
    if company or not parts:
        return title, company
    first = parts[0].split()
    for name in known:
        key = detail_rules.company_key(name)
        for i, part in enumerate(parts):
            if key and detail_rules.company_key(part) == key:
                return parts[1 - i] if len(parts) == 2 else None, name
        for i in range(1, len(first)):
            left, right = first[:i], first[i:]
            if detail_rules.company_key(' '.join(right)) == key and len(left) > 1 and len(left[-1]) <= 3 and left[-1].casefold().strip('-') not in LEFT:
                return ' '.join(left[:-1]), name
            if EAST.search(name) and detail_rules.company_key(' '.join(left)) == key and right[0][0] not in LEFT:
                return ' '.join(right), name
    return (None if AROUND.search(parts[0]) else title), None


def _who(db, items):
    """[(event, when, person, node)] of the mails about someone known: by profile link, else by full name and company. A link
    one of these mails gives also says whose the others with that link are."""
    found, names, nodes = linkedin_connections.index(db), {}, [None] * len(items)
    for r in db.execute("SELECT id,name FROM graph_nodes WHERE kind='person' ORDER BY id"):
        if name := _name(r['name']):
            names.setdefault(name, []).append(r['id'])
    links = {k: v[0] for k, v in found['links'].items()}
    for i, (_, _, person) in enumerate(items):
        nodes[i] = links.get(person['link'].casefold())
        if not nodes[i]:
            fits = [n for n in names.get(_name(person['name']), ()) if any(job_news.same_part('company', work(person['headline'], [c])[1], c) for c in found['companies'].get(n, ()))]
            if len(fits) == 1:
                nodes[i] = links[person['link'].casefold()] = fits[0]
    return [(event, at, person, node, found['companies'].get(node, ())) for (event, at, person), known in zip(items, nodes)
            if (node := known or links.get(person['link'].casefold()))]


def keep(db, account_id, items):
    """Keeps what these mails say about the people they are of: items are (event id, when it was sent, linkedin_notice.read's),
    newest first. Returns how many facts changed. The caller holds the transaction."""
    changed = 0
    for event, at, person, node, known in _who(db, items) if items else ():
        link, headline = person['link'], person['headline']
        title, company = work(headline, sorted(known))
        own = linkedin_connections.profile_url({'slug': link}) if not MEMBER.fullmatch(link) else None
        stable = {'linkedin_url': own, 'linkedin_since': at[:10] if person['kind'] == 'accepted' else None}
        changed += job_news.keep(db, node, {k: v for k, v in stable.items() if v}, at, SOURCE, account_id, event)
        mine = {f: r for f, r in detail_sources.of(db, node, SOURCE).items() if f in ('title', 'company', 'headline')}
        if not headline or any(r['seen_at'] > at for rows in mine.values() for r in rows):
            continue  # a later mail said what they do, also when it no longer names the company this one does
        now = {'title': title, 'company': company, 'headline': headline}
        changed += job_news.keep(db, node, {k: v for k, v in now.items() if v}, at, SOURCE, account_id, event)
        gone = {k: '' for k, v in now.items() if not v and k in mine}
        if gone:
            changed += enrichment.offer_facts(db, [([node], gone, enrichment.STATED)], SOURCE, at, account=account_id)
    return changed


def due(db, account_id, stamp, target):
    """This mailbox's walk where it is to go on now, or None: {'after', 'before', 'token'}."""
    try:
        state = json.loads(enrichment.pref(db, PREF + account_id) or '{}')
    except ValueError:
        state = {}
    if state.get('next_at', '') > stamp:
        return None
    return state if state.get('before') else {'after': state.get('read_to') or target, 'before': stamp}


def page(config, account, reader, event, walk, held):
    """One page of LinkedIn's mail: [(message id, read's)], and walk gets its next page. held(ids): those the Machine has."""
    after, before = (int(dt.datetime.fromisoformat(walk[k]).timestamp()) for k in ('after', 'before'))
    params = {'q': f'after:{after} before:{before}', 'maxResults': PAGE, **({'pageToken': walk['token']} if walk.get('token') else {})}
    if account.get('service') == 'outlook':
        params['bounceSender'] = SENDER  # Graph's listing filters From itself (machine/sources/ms_graph.py)
    else:
        params['q'] += f' from:{SENDER}'
    source = reader(config, account)
    source.profile()  # the right mailbox, as every sync checks
    listed = source.get('messages', params)
    refs, out = [r['id'] for r in listed.get('messages') or [] if isinstance(r, dict) and r.get('id')], []
    have = held(refs) if refs else ()
    for ref in refs:
        if ref in have:
            message = event(account, source.get('messages/' + ref, {'format': 'full'}), config)
            person = ((message or {}).get('metadata') or {}).get(KEY)
            if person:
                out.append((ref, person))
    walk['token'] = listed.get('nextPageToken')
    return out


def passed(db, account_id, walk, stamp, wait=None):
    """Where the walk is now. At its end it starts again a day later, from where this one began. wait: until when, after an error."""
    state = {k: walk[k] for k in ('after', 'before', 'token') if walk.get(k)}
    if wait:
        state['next_at'] = wait
    elif not walk.get('token'):
        state = {'read_to': walk['before'], 'next_at': (dt.datetime.fromisoformat(stamp) + AGAIN).isoformat()}
    enrichment.set_pref(db, PREF + account_id, json.dumps(state, sort_keys=True))
