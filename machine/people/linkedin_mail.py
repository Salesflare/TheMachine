"""What LinkedIn's own mails say about people already in the Graph (flag `linkedin_mail`, which needs `detail_sources`;
docs/sources.md, LinkedIn): "you have a message" gives the sender's headline, "accepted your invitation" also the day they
connected. For someone who doesn't connect LinkedIn itself. Plain code, no model, and nothing here makes a to-do.

- Only mail whose sender the owner's own mail service checked (machine/sources/verified_sender.py). An IMAP mailbox has no
  such check, so it gives nothing.
- By its kind and layout, never its words (machine/sources/linkedin_notice.py).
- Who it is: their profile link, else their full name and the company their headline names (linkedin_connections.match).
  Never a name alone, and nobody new.
- Kept as source linkedin_mail with the mail and its day (job_news.keep): a mail never replaces something said later.

The mailbox itself is asked for these mails, one page a step at history's pace: first the ones held already, newest first,
then once a day the new ones."""
import datetime as dt
import json
import re

from machine.graph import core as graph
from machine.people import job_news, linkedin_connections
from machine.sources import detail_sources, enrichment
from machine.sources.linkedin_notice import KEY, SENDER

FLAG = 'linkedin_mail'
SOURCE = 'linkedin_mail'
PREF = 'linkedin_mail:'
PAGE = 20
AGAIN = dt.timedelta(days=1)
MEMBER = re.compile(r'ACoA[A-Za-z0-9_-]{20,}')  # a member's id in place of their own link


def _named(found, person):
    """The one person with this full name whose company the headline has in it, however the language says "at"."""
    words = f" {graph.folded_words(person['headline'])} "
    fits = [node for node in found['names'].get(graph.plain_name(person['name']), ()) if node not in found['linked']
            and any(len(c) >= 4 and f' {c} ' in words for c in map(graph.folded_words, found['companies'].get(node, ())))]
    return fits[0] if len(fits) == 1 else None


def keep(db, account_id, items):
    """Keeps what these mails say about the people they are of: items are (event id, when it was sent, read's), newest first.
    Returns how many facts changed. The caller holds the transaction."""
    if not items:
        return 0
    found, changed = linkedin_connections.index(db), 0
    for event, at, person in items:
        link, headline = person['link'], person['headline']
        # twins=2: a full name only counts with the company
        node = linkedin_connections.match(found, {'slug': link, 'member': link, 'name': person['name'], 'headline': headline}, twins=2) or _named(found, person)
        if not node:
            continue
        title, company = linkedin_connections.job(headline, found['companies'].get(node, ()))
        own = linkedin_connections.profile_url({'slug': link}) if not MEMBER.fullmatch(link) else None
        stable = {'linkedin_url': own, 'linkedin_since': at[:10] if person['kind'] == 'accepted' else None}
        changed += job_news.keep(db, node, {k: v for k, v in stable.items() if v}, at, SOURCE, account_id, event)
        mine = {f: r for f, r in detail_sources.of(db, node, SOURCE).items() if f in ('title', 'company', 'headline')}
        if any(r['seen_at'] > at for rows in mine.values() for r in rows) or not (title or company or person['kind'] == 'message' and headline):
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
