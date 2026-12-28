"""Connection suggestions from the team, as the privacy notice says it ("Connection suggestions from your team"): while this
Machine shares its Team Graph with a Work Fleet, it tells the cloud which kinds of Work connection it has there, such as
slack or github. Never an account, address or workspace, and nothing Personal. The cloud's directory gives a member who
shares only how many others in that Fleet have each kind, once at least 2 do, never who (themachine-cloud, docs/fleet.md).
Connections, + Add shows them under Suggested for you (machine/sources/suggest.py): "Used by 4 people on your team".

Behind the `team_connection_suggestions` switch, off: a Machine that never had it on tells and shows nothing."""
from __future__ import annotations

from machine.services import SERVICES

SWITCH = 'team_connection_suggestions'
AT_LEAST = 2      # the cloud's own bar for a count: anything under it isn't one of its counts
KINDS_MAX = 40    # kinds per Fleet the cloud takes
NOT_KINDS = {'gateway'}  # the Machine's own logs


def on(config):
    return (config or {}).get(SWITCH) is True


def told(fleet):
    """What goes with this Machine's addresses (Fleet.directory): work_connectors {Fleet: [kinds]}, for the Work Fleets it
    shares its Team Graph with now. One left out is one it no longer shares with: the cloud removes what it kept. After
    the switch went off, once, none at all."""
    if not on(fleet.config):
        return {'work_connectors': {}} if (fleet.meta('me_sent') or {}).get('work_connectors') else {}
    found = {}
    for ref in shared_with(fleet):
        ids = set(fleet.fleet_accounts(ref))
        kinds = {a.get('service') or 'gmail' for a in fleet.config.get('accounts', []) if a.get('id') in ids and not a.get('retired')}
        found[ref] = sorted((kinds & set(SERVICES)) - NOT_KINDS)[:KINDS_MAX]  # a connector the owner built themselves has a name of its own
    return {'work_connectors': found}


def shared_with(fleet):
    """The Work Fleets this Machine shares its Team Graph with now: started, not paused by an admin, not stopped here, and
    its member confirmed by one."""
    with fleet.connect() as db:
        groups = [group for ref in fleet.work_fleets() if (group := fleet._graph_group(db, ref)) and not fleet._graph_off(db, group)]
    return [group['id'] for group in groups if fleet._me_in(group)['member_id'] in fleet.confirmed(group)[0]]


def used(fleet):
    """{kind: how many teammates have it}, the most in any one Fleet this Machine shares with; {} with the switch off."""
    if fleet is None or not on(fleet.config):
        return {}
    found, fleets = {}, fleet.fleets()
    for ref in shared_with(fleet):
        counts = (fleets.get(ref) or {}).get('team_connectors')
        for kind, n in counts.items() if isinstance(counts, dict) else ():
            if type(n) is int and n >= AT_LEAST:
                found[kind] = max(n, found.get(kind, 0))
    return found
