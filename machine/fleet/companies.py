"""Whose company a Work Fleet is, and which of the owner's connections are that company's: what a Fleet may hear about
(Fleet.fleet_accounts) and what starts on in its Graph (SharedGraph.fleet_domains). Pure: it reads the directory and the
config it is given. No table.

Someone can be in the Work Fleets of two companies with one account, or in a client's only. The address they joined
with then says nothing about the Fleet's company, also not when a colleague of theirs is in it."""
from __future__ import annotations

import collections

from machine.graph import core as graph
from machine.work_or_personal import company_of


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


def _mates(group):
    """How many of a Fleet's members but the owner of this Machine work at each company domain."""
    return collections.Counter(d for m in group.get('members') or [] if not m.get('me') for d in _works_at(m))


def _leads(group, groups):
    """The company domains of a Fleet's owner, as far as they are this Fleet's. Someone who owns several with one
    sign-in: its domain is that of the Fleet named like it, or whose other members work there; in doubt, not this one's."""
    owner = lambda g: next((m for m in g.get('members') or [] if m.get('role') == 'owner'), {})  # noqa: E731
    lead, at = owner(group), _works_at(owner(group))
    same = [g for g in groups if g.get('kind') == 'work' and g.get('id') != group.get('id') and lead.get('account_email')
            and owner(g).get('account_email') == lead['account_email']]
    if not same:
        return at

    def named(g, domain):
        name, company = ''.join(c for c in str(g.get('name') or '').casefold() if c.isalnum()), company_of('x@' + domain).casefold()
        return min(len(name), len(company)) >= 3 and (company in name or name in company)
    others = collections.Counter(d for m in group.get('members') or [] if m is not lead for d in _works_at(m))
    return {d for d in at if named(group, d) or d in others and not (set(others) - {d} and any(named(g, d) for g in same))}


def domains(group, groups=(), own=()):
    """The Fleet's own company's email domains. group: its directory entry; groups: every Fleet of this Machine's owner;
    own: the ones they added as their company's too.

    The Fleet owner's company domain, and one at least two others in it share, unless the owner of this Machine signed
    up with it. Without a company domain of its owner's, those its teammates work at. Also a member's address at the
    same company under another ending (acme.co beside acme.com). Never the company of another Work Fleet they are in,
    unless it is this Fleet owner's too."""
    members = group.get('members') or []
    several = [g for g in groups if g.get('kind') == 'work' and g.get('id') != group.get('id')]
    owners, mates = _leads(group, groups), _mates(group)
    mine = {d for m in members if m.get('me') for d in _works_at(m)}
    if owners:
        found = owners | {d for d, n in mates.items() if n >= 2 and d not in mine}
    else:
        found = set(mates) or (set() if several else mine)
    named = {company_of('x@' + d) for d in found} - {''}
    connected = {_domain(e) for m in members if not m.get('me') for e in m.get('emails') or ()} - graph.FREEMAIL
    found |= {d for d in connected | mine if company_of('x@' + d) in named}
    if mine & found or not mine and not several:  # the owner's own company, not a client's whose Fleet they are in
        found |= set(own) - graph.FREEMAIL
    return found - ({d for g in several for d in _leads(g, groups)} - owners)


def accounts(config, work, group, groups=(), own=()):
    """The ids, of the work accounts given, that belong to this Fleet's company. One with an address: at the Fleet's own
    domains, or a personal mailbox that is a teammate's or the one the owner joined with. One without (a chat, a CRM, a
    code host): in several Work Fleets only when it is named for this one (its work: boundary); in one, unless it is
    named for a company the owner has an address at that isn't this Fleet's. What the owner marked for another of their
    Fleets never goes to this one."""
    ours = domains(group, groups, own)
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
