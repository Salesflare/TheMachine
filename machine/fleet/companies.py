"""Whose company a Work Fleet is, and which of the owner's connections are that company's: what a Fleet may hear about
(Fleet.fleet_accounts) and what starts on in its Graph (SharedGraph.fleet_domains). Pure: it reads the directory and the
config it is given. No table.

Someone can be in the Work Fleets of two companies with one account, or in a client's only. The address they joined
with then says nothing about the Fleet's company, also not when a colleague of theirs is in it."""
from __future__ import annotations

import collections

import graph
from work_or_personal import company_of


def _domain(address):
    address = str(address or '').strip().lower()
    return address.rsplit('@', 1)[1] if graph.EMAIL.fullmatch(address) else ''


def _works_at(member):
    """The company domains a member works at: the one they signed up with, or with a personal mailbox there, those of
    the work addresses their Machine reads."""
    signed_up = _domain(member.get('account_email'))
    if signed_up and signed_up not in graph.FREEMAIL:
        return {signed_up}
    # The owner of this Machine: never all their addresses, which name their other companies too
    return set() if member.get('me') else {_domain(e) for e in member.get('emails') or ()} - graph.FREEMAIL - {''}


def domains(group, groups=()):
    """The Fleet's own company's email domains. group: its directory entry; groups: every Fleet of this Machine's owner.

    The Fleet owner's company domain (also under another ending: acme.co beside acme.com), and one at least two others
    in it share, unless the owner of this Machine signed up with it. Without a company domain of its owner's, those its
    teammates work at. Never the company of another Work Fleet they are in, unless it is this Fleet owner's too."""
    members = group.get('members') or []
    leads = lambda g: next((_works_at(m) for m in g.get('members') or [] if m.get('role') == 'owner'), set())  # noqa: E731
    owners = leads(group)
    mates = collections.Counter(d for m in members if not m.get('me') for d in _works_at(m))
    mine = {d for m in members if m.get('me') for d in _works_at(m)}
    if owners:
        named = {company_of('x@' + d) for d in owners} - {''}
        found = owners | {d for d, n in mates.items() if n >= 2 and d not in mine} | {
            d for d in {*mates, *mine} if company_of('x@' + d) in named}
    else:
        found = set(mates) or mine
    others = {d for g in groups if g.get('kind') == 'work' and g.get('id') != group.get('id') for d in leads(g)}
    return found - (others - owners)


def accounts(config, work, group, groups=()):
    """The ids, of the work accounts given, that belong to this Fleet's company. One with an address: at the Fleet's own
    domains, or a personal mailbox that is a teammate's or the one the owner joined with. One without (a chat, a CRM, a
    code host): in several Work Fleets only when it is named for this one (its work: boundary); in one, unless it is
    named for a company the owner has an address at that isn't this Fleet's. What the owner marked for another of their
    Fleets never goes to this one."""
    ours = domains(group, groups)
    several = [g for g in groups if g.get('kind') == 'work' and g.get('id') != group.get('id')]
    plain = lambda text: str(text or '').strip().casefold()  # noqa: E731
    name = plain(group.get('name'))
    elsewhere = {plain(g.get('name')) for g in several if not domains(g, groups) & ours} - {name, ''}
    members = group.get('members') or []
    boxes = {plain(m.get('account_email')) for m in members if m.get('me')} | {plain(e) for m in members if not m.get('me') for e in m.get('emails') or ()}
    listed = [a for a in config.get('accounts', []) if a['id'] in work]
    company = lambda a: plain(str(a.get('boundary') or '').partition(':')[2])  # noqa: E731
    addressed = [(a, _domain(a.get('email'))) for a in listed if _domain(a.get('email'))]
    here = {company(a) for a, d in addressed if d in ours} | {name} | {plain(company_of('x@' + d)) for d in ours}
    signed_up = {d for m in members if m.get('me') for d in _works_at(m)} - ours
    theirs = {company(a) for a, d in addressed if d not in ours and d not in graph.FREEMAIL} | {plain(company_of('x@' + d)) for d in signed_up}
    theirs -= here | {'', 'main'}
    out = []
    for a in listed:
        domain, said = _domain(a.get('email')), company(a)
        if a.get('boundary_by') == 'owner' and said in elsewhere:
            continue
        if domain in graph.FREEMAIL:
            fits = plain(a.get('email')) in boxes and said not in elsewhere
        elif domain:
            fits = domain in ours
        else:
            fits = said == name if several else said not in theirs
        if fits:
            out.append(a['id'])
    return out
