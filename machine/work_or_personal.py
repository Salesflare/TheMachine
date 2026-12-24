"""Work or Personal for a sign-in, from its address and what its provider says (onboarding.connect, connect_grant): which
addresses are a mail provider's (company_of), the guess (guess_boundary), the one question when in doubt (ask_scope),
and how a boundary reads (scope_label) or is typed (boundary_label). Out of onboarding.py, which imports these back."""
from __future__ import annotations

import re

from machine.site_names import readable_name

LAYER = 0  # Work or Personal for a sign-in, from its address

# Mail providers, not companies: the names in enrichment.FREEMAIL and a few more (tests check they stay in step)
WEBMAIL = {'gmail', 'googlemail', 'outlook', 'hotmail', 'live', 'msn', 'yahoo', 'ymail', 'rocketmail', 'icloud', 'me', 'mac',
           'aol', 'proton', 'protonmail', 'pm', 'gmx', 'web', 'mail', 'yandex', 'zoho', 'fastmail', 'hey', 'tutanota', 'tuta',
           'qq', '163', '126', 'naver', 'libero', 'wanadoo', 'laposte', 't-online', 'seznam', 'skynet', 'telenet', 'proximus',
           'scarlet', 'pandora', 'ziggo', 'kpnmail', 'xs4all', 'btinternet', 'comcast', 'sbcglobal', 'bigpond'}
# Sources that sign in as an address: Work or Personal comes from that address once it is known (guess_boundary), so
# + Add asks neither. A Google Workspace or Microsoft work address is on the company's own domain; a consumer one is not.
ADDRESS_SCOPE = ('gmail', 'calendar', 'outlook', 'outlook_calendar', 'imap', 'icloud_calendar', 'caldav', 'exchange')
CONSUMER_TENANT = '9188040d-6c67-4c5b-b112-36a304b66dad'  # Microsoft's tenant for Outlook.com accounts (machine/sources/ms_graph.py)
NAMED = 5  # letters a company's name has at least before it is looked for in a mail provider's address (named_company)
TENANT_ID = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}')


def company_of(email):
    """A company name guessed from a work address (alex@acme.io -> Acme, sam@mail.acme.co.uk -> Acme); '' for webmail."""
    parts = str(email or '').rpartition('@')[2].lower().split('.')[:-1]
    if parts and parts[-1] in ('co', 'com', 'org', 'net', 'ac', 'gov') and len(parts) > 1:
        parts = parts[:-1]
    name = parts[-1] if parts else ''
    return '' if not name or name in WEBMAIL or name == 'example' else name.capitalize()


def guess_boundary(config, email, account=None, team_domains=(), tid=None):
    """(boundary, by) for a new sign-in from what is known about its address, or (None, None) when that is too weak to
    guess: then the owner is asked. Sharing follows Work, so a wrong Work guess would share personal mail with a team;
    a doubt is asked, never guessed Work. In order: another account on the same address (the owner's marking travels);
    a mail provider's address, or a Microsoft account in the consumer tenant (tid), is Personal; an address on the
    domain of a Work Fleet teammate is Work; an address that carries the name of a company the owner's accounts are
    already in is that company's (named_company). A company's own domain alone is not enough, not even a Google Workspace or
    Microsoft work tenant on it: people use their own domain for personal mail too."""
    email = str(email or '').strip().lower()
    same = [a for a in config.get('accounts', []) if a is not account and str(a.get('email') or '').strip().lower() == email
            and ':' in str(a.get('boundary') or '') and not str(a['boundary']).startswith('owner:')]
    owned = [a for a in same if a.get('boundary_by') == 'owner']
    if owned or same:
        return (owned or same)[0]['boundary'], (owned or same)[0].get('boundary_by') or 'guess'
    named = named_company(config, email, account)
    if named:
        return named, 'guess'
    company = company_of(email)
    if not company or str(tid or '').lower() == CONSUMER_TENANT:
        return 'personal:me', 'guess'
    if email.rpartition('@')[2] in {str(d).lower() for d in team_domains}:
        return 'work:' + company, 'guess'
    return None, None


def named_company(config, email, account=None):
    """The Work boundary of the one company this address names, or None: its domain is that company's under another
    ending (acme.io beside acme.com), or, at a mail provider, the part before the @ has the company's whole name in it
    (acme.signups@outlook.com). Only companies the owner's own accounts are in, never one only guessed, never when
    another account on that company's name is Personal, or at a mail provider when the name is in the owner's own name
    or that name isn't known."""
    local, _, domain = str(email or '').strip().lower().rpartition('@')
    plain = lambda text: ''.join(c for c in str(text or '').casefold() if c.isalnum())  # noqa: E731
    company, mine = plain(company_of(email)), plain(config.get('owner_name'))
    works, personal = {}, set()
    for a in config.get('accounts') or []:
        if not isinstance(a, dict) or a is account or a.get('shared'):
            continue
        boundary, own = str(a.get('boundary') or ''), plain(company_of(a.get('email')))
        if boundary == 'personal:me' or a.get('scope') == 'personal':
            personal.add(own)
        elif boundary.startswith('work:') and a.get('boundary_by') != 'guess':
            works.setdefault(boundary, set()).update({plain(boundary.partition(':')[2]), own} - {'', 'main'})
    found = [b for b, names in works.items() if not names & personal and (
        company in names if company else mine and any(len(n) >= NAMED and n in plain(local) and n not in mine for n in names))]
    return found[0] if domain and len(found) == 1 else None


def ask_scope(config, account, ui, organization=False):
    """The one Work or Personal question for an address that doesn't say (guess_boundary): Work, named only when the
    company's real name is known (known_company; never a name made from the domain), or Personal. The owner's own marking. organization: the sign-in is a Google Workspace or Microsoft
    work account (organization_of), so Work comes first; else Personal does."""
    known = known_company(config, account)
    work = ('work:' + known, scope_label('work:' + known)) if known else ('work:' + (company_of(account.get('email')) or 'Main'), 'Work')
    personal = ('personal:me', 'Personal')
    from onboarding import boundaries  # noqa: PLC0415 - onboarding imports this module
    rest = [(b, scope_label(b)) for b in boundaries(config, account.get('service', 'gmail')) if b not in (work[0], personal[0])]
    options = [work, *rest, personal] if organization else [personal, work, *rest]
    return ui.choose('Is this account work or personal?', list(dict(options).items()))


def known_company(config, account):
    """The company's real name for this address's domain, or '': a Work company the owner gave another account on that
    domain, else the name the Graph has for the organization when it is more than its domain read out (machine/graph/core.py)."""
    email = str(account.get('email') or '').strip().lower()
    domain = email.rpartition('@')[2]
    if not domain or not company_of(email):
        return ''
    for a in config.get('accounts') or []:
        kind, _, name = str(a.get('boundary') or '').partition(':')
        if a is not account and kind == 'work' and name and a.get('boundary_by') == 'owner' \
                and str(a.get('email') or '').strip().lower().rpartition('@')[2] == domain and not made_from_domain(config, name):
            return name
    try:
        import sqlite3
        from contextlib import closing
        from pathlib import Path

        with closing(sqlite3.connect(Path(config['database']).expanduser().as_uri() + '?mode=ro', uri=True)) as db:
            row = db.execute('SELECT name FROM graph_nodes WHERE id=?', ('org:' + domain,)).fetchone()
        name = str(row[0] if row else '').strip()
    except Exception:  # noqa: BLE001 - no Graph yet (a new Machine): plain Work
        return ''
    made = {domain, readable_name(domain).casefold(), company_of(email).casefold()}
    return name[:60] if name and name.casefold() not in made and ':' not in name else ''


def made_from_domain(config, name):
    """Whether a Work company's name is only an address's domain capitalized (company_of: Moreaudesign for
    moreaudesign.io), or the generic Main: not a name anyone gave it."""
    name = str(name or '').strip().casefold()
    return name in ('', 'main') or any(company_of(a.get('email')).casefold() == name for a in config.get('accounts') or []
                                       if isinstance(a, dict) and company_of(a.get('email')))


def work_labels(config):
    """{work boundary: how it reads} for the companies the accounts are in. A real name reads Work · <name>; one made
    from a domain reads plain Work, or Work · <the Graph's name> when the Graph knows it (known_company). Never a
    capitalized domain: when two such companies would both read Work, they read Work · <their domain> as it is."""
    labels, plain = {}, {}
    for a in config.get('accounts') or []:
        kind, _, name = str(a.get('boundary') or '').partition(':') if isinstance(a, dict) else ('', '', '')
        if kind != 'work' or not name or 'work:' + name in labels:
            continue
        if not made_from_domain(config, name):
            labels['work:' + name] = scope_label('work:' + name)
            continue
        known = known_company(config, a) if company_of(a.get('email')).casefold() == name.casefold() else ''
        labels['work:' + name] = scope_label('work:' + known) if known else 'Work'
        if not known:
            plain['work:' + name] = next((str(b.get('email')).strip().lower().rpartition('@')[2] for b in config.get('accounts') or []
                                          if isinstance(b, dict) and company_of(b.get('email')).casefold() == name.casefold()), '')
    if len(plain) > 1:
        labels.update({b: 'Work · ' + domain for b, domain in plain.items() if domain})
    return labels


def boundary_label(text, default='work:Main'):
    """work:<Company> or personal:<name> from what someone typed: 'Acme' is work:Acme, 'personal' or 'me'
    is personal:me, and a full label is kept."""
    text = str(text or '').strip()
    kind, colon, name = text.partition(':')
    if colon and kind.strip().lower() in ('work', 'personal', 'owner') and name.strip():
        return f'{kind.strip().lower()}:{name.strip()}'
    if text.lower().rstrip(':') in ('personal', 'private', 'me', 'home', 'family'):
        return 'personal:' + ('family' if text.lower() == 'family' else 'me')
    if text.lower().rstrip(':') in ('', 'work'):
        return default
    return 'work:' + (name.strip() if colon else text)


def same_boundary(one, other):
    """The same company, or both Personal: an older personal:<kind> is Personal too (onboarding.boundaries)."""
    one, other = str(one or ''), str(other or '')
    return one == other or (one.startswith('personal:') and other.startswith('personal:'))


def ask_boundary(ui, default):
    return boundary_label(ui.ask('Company name, or "personal" (stored as work:<Company> or personal:<name>)', default), default)


def scope_label(boundary):
    """How a boundary reads to the owner: work:Acme is Work · Acme, personal:me is Personal."""
    kind, _, name = str(boundary or '').partition(':')
    if kind == 'work' and name:
        return 'Work · ' + name
    if kind == 'personal':  # a source's kind (personal:whatsapp) is plain Personal, a person's name stays (names.scope_part)
        from machine.names import scope_part  # noqa: PLC0415
        return scope_part(boundary, t=lambda text: text)
    return str(boundary or '')


# What a person is in the owner's own life by: their own word, Family or Friends, or being family or a friend (own_life)
OWN_LIFE = ('owner', 'network', 'relation')


def account_side(account):
    """'work' or 'personal' for one connected account, the way its cards are labeled (assistant.suggestion_scope): its
    own scope when set, else its boundary (work:... or personal:...). None for the server itself and for an account
    that was never placed."""
    scope = account.get('scope')
    if scope in ('work', 'personal'):
        return scope
    kind = str(account.get('boundary') or '').partition(':')[0]
    return kind if kind in ('work', 'personal') else None


def own_life(info):
    """Whether a person (a graph_nodes info) is Personal as part of the owner's own life (OWN_LIFE): the owner said so,
    they're in Family or Friends, or they're family or a friend. Never shared with a Work Fleet."""
    return info.get('side') == 'personal' and info.get('side_why') in OWN_LIFE
