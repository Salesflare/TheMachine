"""After a restore: the settings the owner confirms one by one (Settings, Export, Backup; docs/configuration.md#backup).

A restore never turns on what the snapshot had off, so a setting turned on or widened after the snapshot stays as the
snapshot had it (backup.apply_journal, `kept`); with no journal it can read, what acts or shares without asking is
restricted (backup.restrict, `restricted`). Each such setting is an item here with its value now and the one it can
go back to, until the owner keeps it as it is or puts it back, through the same setters as Settings.

The items live in REVIEW_NAME in the backup's own folder, owner-only, as codes (a target's id, a setting, two short
values): names are read from the Machine when they are shown, never kept in the file."""
from __future__ import annotations

import contextlib
import json
from pathlib import Path

import timeutil

REVIEW_NAME = 'review.json'
WHY = ('kept', 'restricted')
MAX_ITEMS = 200


def _path(database):
    from machine.backup import core as backup  # noqa: PLC0415
    return backup.folder(Path(database).expanduser()) / REVIEW_NAME


def load(database):
    try:
        found = json.loads(_path(database).read_text())
    except (OSError, ValueError):
        return []
    return [i for i in found if isinstance(i, dict) and i.get('why') in WHY] if isinstance(found, list) else []


def _save(database, items):
    from machine.backup import core as backup  # noqa: PLC0415
    path = _path(database)
    if not items:
        with contextlib.suppress(FileNotFoundError):
            path.unlink()
        return
    backup._write_private(path, json.dumps(items[-MAX_ITEMS:], indent=1) + '\n')  # noqa: SLF001 - the backup folder's own writer


def add(database, items, why, at=''):
    """Items {'kind', 'ref', 'setting', 'now', 'back'} to confirm, for one reason (WHY). A setting already listed is
    listed once, with the newest values."""
    if why not in WHY or not items:
        return load(database)
    have = load(database)
    key = lambda i: (i.get('kind'), i.get('ref'), i.get('setting'))
    fresh = {key(i): i for i in items}
    # a Fleet rule whose Only about or Never about list changed too: putting Always back would bring it back with the
    # snapshot's list, which may lack a name excluded since, so that rule is only kept, and changed on the Fleet's page
    lists = {(i.get('ref'), str(i.get('setting'))[len('scope:'):]) for i in [*have, *items]
             if i.get('kind') == 'fleet' and str(i.get('setting') or '').startswith('scope:')}
    out = [i for i in have if key(i) not in fresh]
    top = max([int(i.get('id') or 0) for i in have] + [0])
    for n, item in enumerate(fresh.values(), 1):
        stale = item.get('kind') == 'fleet' and (item.get('ref'), str(item.get('setting'))[len('rule:'):]) in lists
        out.append({'id': top + n, 'why': why, 'at': at, **{k: item.get(k) for k in ('kind', 'ref', 'setting', 'now', 'back')},
                    **({'list_changed': True} if stale and str(item.get('setting')).startswith('rule:') else {}),
                    **({'unknown': True} if item.get('unknown') else {}),  # a list the Machine can't tell changed
                    **({'work_only': True} if item.get('work_only') else {})})  # only its Work-only option changed
    _save(database, out)
    return out


# ------------------------------------------------------------------ what the owner sees

def _fleet(found, db, ref):
    if found is not None:
        directory = found.meta('directory', {})
    else:
        row = db.execute("SELECT value FROM fleet_meta WHERE key='directory'").fetchone() if _has(db, 'fleet_meta') else None
        try:
            directory = json.loads(row[0]) if row else {}
        except (ValueError, TypeError):
            directory = {}
    return next((f for f in (directory or {}).get('fleets') or [] if isinstance(f, dict) and f.get('id') == ref), None)


def _account_name(config, ref):
    account = next((a for a in config.get('accounts') or [] if isinstance(a, dict) and str(a.get('id')) == str(ref)), None)
    return str((account or {}).get('email') or (account or {}).get('name') or '')


def _shown(item, db, config, found):
    """One item as Settings shows it: names for its target, the setting as a code the page words, never an id."""
    kind, ref, setting = item.get('kind'), str(item.get('ref') or ''), str(item.get('setting') or '')
    head, _, rest = setting.partition(':')
    out = {'id': item['id'], 'why': item['why'], 'now': item.get('now'), 'back': item.get('back'), 'setting': head,
           'what': '', 'question': '', 'asked': '', 'who': '', 'can_back': _can_back(item),
           'unknown': bool(item.get('unknown')), 'work_only': bool(item.get('work_only'))}
    if kind == 'ai_connection':
        row = db.execute('SELECT name FROM ai_connections WHERE id=?', (ref,)).fetchone() if _has(db, 'ai_connections') else None
        out['what'] = row[0] if row else ''
        out['setting'] = 'ai_' + head
    elif kind == 'fleet':
        group = _fleet(found, db, ref)
        out['what'] = str((group or {}).get('name') or '')
        if head in ('rule', 'details', 'scope'):
            question, _, member = rest.partition(':')
            from machine.fleet import core as fleet_module  # noqa: PLC0415
            asked = fleet_module.KIND_LABEL.get(question, '')
            out['question'], out['asked'] = question, asked[:1].upper() + asked[1:]  # as the Fleet's page words it
            if member and member != '*':
                teammate = next((m for m in (group or {}).get('members') or [] if isinstance(m, dict) and m.get('member_id') == member), None)
                out['who'] = fleet_module.label(teammate) if teammate else ''
        elif head == 'team_graph' and rest:
            out['who'] = _account_name(config, rest)
            out['setting'] = 'team_graph_account'
    elif kind == 'account':
        out['what'] = _account_name(config, ref)
        out['setting'] = 'account_' + head
        account = next((a for a in config.get('accounts') or [] if isinstance(a, dict) and str(a.get('id')) == ref), None)
        if account and head in ('signals', 'actions'):
            from machine import abilities  # noqa: PLC0415
            out['asked'] = abilities.labels(account).get(head, '')  # its switch's words on the card
    elif kind in ('board', 'project'):
        out['setting'] = head
    return out


def _has(db, table):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone())


def shown(database, store, config, found=None):
    """The items to confirm, as Settings shows them, newest first."""
    items = load(database)
    if not items:
        return []
    with store.connect() as db:
        return [_shown(i, db, config, found) for i in reversed(items)]


# ------------------------------------------------------------------ keep it, or put it back

BOOL_CONFIG = ('self_fix_auto', 'self_fix_auto_push', 'self_fix_push', 'prepare_ahead', 'ai_learnings', 'browser_exit')


def _can_back(item):
    kind, ref, setting, back = item.get('kind'), item.get('ref'), str(item.get('setting') or ''), item.get('back')
    head = setting.partition(':')[0]
    if item.get('list_changed'):
        return False  # its list changed after the snapshot too (add): Put back would share with the older list
    if back is None:
        return kind == 'fleet' and head == 'rule' and not setting.endswith(':*')  # a teammate's exception that went
    if kind == 'ai_connection':
        return head in ('level', 'area')
    if kind == 'fleet':
        return head in ('rule', 'details') or head == 'team_graph' and bool(setting.partition(':')[2]) and back in ('on', 'off')
    if kind == 'machine':
        return (ref == 'learnings' or ref == 'network' or ref == 'security' and head != 'level'
                or ref == 'config' and head in (*BOOL_CONFIG, 'gbrain_work') and back in ('on', 'off'))
    return kind in ('board', 'project') and head in ('follow_ups', 'follow_ups_auto')


def put_back(store, config_path, item, fleet=None):
    """The item's earlier value, through the setter Settings uses. OwnerError when it can't be set here."""
    from machine.owner_error import OwnerError  # noqa: PLC0415
    if not _can_back(item):
        raise OwnerError('Change this one in Settings.')
    kind, ref, back = item['kind'], str(item['ref']), item.get('back')
    head, _, rest = str(item['setting']).partition(':')
    if kind == 'ai_connection':
        from machine import ai_access  # noqa: PLC0415
        with store.connect() as db:
            if head == 'level' and back == 'off':
                ai_access.turn_off(db, ref)
            else:
                ai_access.change(db, ref, **{head: back})
    elif kind == 'fleet':
        question, _, member = rest.partition(':')
        fleet = fleet or _fleet_for(store, config_path)
        if head == 'team_graph':  # one connection's sharing to the Fleet's Team Graph
            chosen = fleet.meta('graph_conn:' + ref) or {}
            fleet.set_meta('graph_conn:' + ref, {**(chosen if isinstance(chosen, dict) else {}), rest: back == 'on'})
        elif head == 'rule' and back is None:
            fleet.set_rule(ref, member, question, clear=True)
        elif head == 'rule':
            fleet.set_rule(ref, member, question, rule=back)
        else:
            fleet.set_rule(ref, member, question, details=back == 'on')
    elif kind == 'machine' and ref == 'learnings':
        from machine.learning import team_learnings  # noqa: PLC0415
        with store.connect() as db:
            if head == 'errors':
                from machine import error_feed  # noqa: PLC0415
                error_feed.set_pref(db, 'on', back)
            else:
                team_learnings.set_pref(db, head, back)
    elif kind == 'machine' and ref == 'security':
        from machine import security_levels  # noqa: PLC0415
        with store.connect() as db:
            security_levels.set_pref(db, head, back)
    elif kind == 'machine' and ref == 'network':
        fleet = fleet or _fleet_for(store, config_path)
        network = fleet.meta('network', {}) or {}
        fleet.set_meta('network', {**network, head: back == 'on'})
    elif kind == 'machine':
        import onboarding  # noqa: PLC0415
        config = onboarding.load(config_path)
        if head == 'gbrain_work':  # Work in the second brain
            config['gbrain'] = {**(config.get('gbrain') if isinstance(config.get('gbrain'), dict) else {}), 'work': back == 'on'}
        else:
            config[head] = back == 'on'
        onboarding.save(config_path, config)
    else:
        from machine.people import follow_ups  # noqa: PLC0415
        with store.connect() as db:
            row = db.execute('SELECT settings FROM follow_up_rules WHERE scope=? AND ref=?', (kind, ref)).fetchone()
            settings = json.loads(row[0] or '{}') if row else {}
            key = {'follow_ups': 'on', 'follow_ups_auto': 'auto'}[head]
            follow_ups.save(db, kind, ref, {**settings, key: back == 'on'}, timeutil.stamp())


def _fleet_for(store, config_path):
    from machine.backup import core as backup  # noqa: PLC0415
    from machine.fleet import core as fleet_module  # noqa: PLC0415
    config = json.loads(Path(config_path).read_text())
    return fleet_module.Fleet(store.connect, {k: v for k, v in config.items() if k != 'network_keys'}, '', relay=backup._NoRelay())  # noqa: SLF001


def settle(database, store, config_path, item_id, choice, fleet=None):
    """The owner's choice for one item: 'keep' leaves the setting as it is, 'back' puts the earlier value back. The
    item goes either way. Returns whether there was such an item."""
    items = load(database)
    item = next((i for i in items if str(i.get('id')) == str(item_id)), None)
    if item is None:
        return False
    if choice == 'back':
        put_back(store, config_path, item, fleet=fleet)
    elif choice != 'keep':
        raise ValueError('keep or back')
    _save(database, [i for i in items if i is not item])
    return True
