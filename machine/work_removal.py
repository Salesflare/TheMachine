"""Removing a company's work data from this Machine, when its owner leaves (or is removed from) that company's Work
Fleet and keeps their Machine. The control plane asks for it: a hosted Machine through its agent, a self-hosted one
through the Network (machine/fleet/core.py, /removals). Personal sources stay.

What goes (sorted_out):
- the accounts whose address is at one of the company's email domains (alex@acme.com, also @eu.acme.com);
- the accounts in that company's boundary (work:Acme, exactly the Fleet's name or its domain's) that have no address
  elsewhere: the company Slack, Intercom, Salesflare or GitHub org;
- the accounts the owner marked Work for that company themselves (onboarding.set_boundary), whatever their address;
  one they marked Personal, or another company's, never goes;
Never an account of a Work Fleet the owner stays in, nor one that only may be the company's (its name is a bit like it,
its domain is the owner's own): those stay and are named in the result (kept), so the owner can disconnect one by hand.
- what they brought in: their messages and events, the cards and drafts made only from those, the promises, graph
  entries, search entries and sync state that came from them, their WhatsApp photos, the files added to those cards
  and their Do it jobs' attachments folders, the job folders The Machine made for Claude Code and Codex
  (agent-jobs/<id>) and Change prompt receipts (off the disk too, so no export takes them), and their own secrets
  when no other account uses them (Claude Code's and Codex's own session transcripts in their home folders stay);
- run detail kept for good (machine/runs/experience.py): those cards' Do it tool calls, the first-pass verdicts and memory-use
  lines of what goes, the tool calls tied to its messages (experience.forget_messages), and the evidence of every run
  that ended;
- what the Work Fleet left allowed (grant_history.forget_work) and the owner's kept decisions on its seat requests
  (fleet_log.forget_work), by the Fleet's id the control plane sends; another Work Fleet's stay. Rows from before
  Fleet ids, and every Work Fleet's when a control plane from before sends no id, go too;
- their own sign-ins on this Machine: a Google one in gog's keyring, an Outlook one's token file. Never a sign-in an
  account that stays uses.

Everything learned from notes on those to-dos goes too, except that a lesson that is about the owner and names
nothing of the company can wait, cut from all it came from, for the owner to keep or remove until the safety copy
goes (machine/learning/kept_lessons.py; `"keep_own_lessons": false` turns that off).

First a copy of config.json and the database goes into work-removal-backups/ next to the database (private, removed
after BACKUP_DAYS), so a mistake can be undone. The accounts leave config.json, then their data goes, then the
service restarts; on its start it deletes once more what a sync finishing in between may still have stored (settle).
"""
import contextlib
import datetime as dt
import json
import logging
import os
import re
import shutil
import sqlite3
import time
import unicodedata
from pathlib import Path

from machine import change_log
import deletion_reach
from machine.runs import experience
from machine.fleet import left_accounts
from machine.fleet import log as fleet_log
from machine import grant_history
from machine.learning import kept_lessons
import portable
from machine.sources import enrichment, gog_docs, reading as sources, slack_emoji
from machine.todos import task_sync
import timeutil
from machine import stamps, table_names
from machine.bot import jobs as bot_jobs
from machine.graph import fill as graph_fill
from machine.store import connections_left, entities, review_whys
from machine.work_or_personal import ADDRESS_SCOPE, company_of

LAYER = 4  # a company's work data leaves this Machine: its accounts, their sign-ins and what they brought in

LOG = logging.getLogger('personal-assistant')
BACKUP_DAYS = 7
BACKUPS = 'work-removal-backups'
PENDING = 'work-removal-pending.json'
OWN_ADDRESS = {*ADDRESS_SCOPE, 'docs', 'google_meet'}  # their address is the account; elsewhere (Slack, a CRM) it is only who signs in
FLEET_ID = re.compile(r'fl_[0-9a-f]{16}')  # fleet.FLEET_ID, a Work Fleet's
CORE_CREDENTIALS = {'api-token', 'owner-token', 'gog-password', 'fleet', 'network', 'openai', 'anthropic'}


def _norm(text):
    """A company's name for comparing: letters and digits of any script, without accents or its legal form (Acme, ACME BV)."""
    from machine.graph import core as graph  # noqa: PLC0415
    text = unicodedata.normalize('NFKD', graph.ORG_LEGAL.sub('', str(text or '').strip()))
    text = unicodedata.normalize('NFC', re.sub('[\u0300-\u036f]', '', text)).casefold()
    return ''.join(c for c in text if c.isalnum() or unicodedata.category(c)[0] == 'M')


def _clean_domains(domains):
    out = []
    for d in domains or []:
        d = str(d or '').strip().lower().lstrip('@')
        if re.fullmatch(r'[a-z0-9](?:[a-z0-9-]*[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]*[a-z0-9])?)+', d) and d not in out:
            out.append(d)
    return out


def _addresses(account):
    found = [account.get('email'), account.get('handle'), *(account.get('owner_emails') or [])]
    return [str(a).strip().lower() for a in found if isinstance(a, str) and '@' in a]


def _at(address, domains):
    host = address.rsplit('@', 1)[-1]
    return any(host == d or host.endswith('.' + d) for d in domains)


def _names(domains, companies):
    """The names a company goes by in a boundary: its Fleet's, and its email domains' (alex@eu.acme.com: Acme)."""
    return ({_norm(c) for c in companies or []} | {_norm(company_of('x@' + d)) for d in domains}) - {''}


def _like(name, names):
    """A name that may be the company's: one holds the other (Acme, Acme Labs). Never enough to remove anything."""
    return any(min(len(name), len(n)) >= 4 and (n in name or name in n) for n in names)


def marked(account):
    """The owner marked this sign-in Work (with its company) or Personal themselves (onboarding.set_boundary)."""
    return account.get('boundary_by') == 'owner'


def other_fleets(config, fleet_id=None, companies=()):
    """The Work Fleets the owner is still in, from the directory this Machine keeps: {'domains': [...], 'companies':
    [...]}. A Fleet's domains are its owner's and those two of its members share. fleet_id: the Fleet left, which the
    directory may still list; without it (an older control plane) its name says which."""
    from machine.graph import core as graph  # noqa: PLC0415
    out = {'domains': [], 'companies': []}
    path = Path(str(config.get('database') or '')).expanduser()
    if not config.get('database') or not path.is_file():
        return out
    try:
        with contextlib.closing(sqlite3.connect(path, timeout=60)) as db:
            row = db.execute("SELECT value FROM fleet_meta WHERE key='directory'").fetchone()
        fleets = (json.loads(row[0] if row else '{}') or {}).get('fleets') or []
    except (sqlite3.Error, ValueError, AttributeError):
        return out  # never in a Fleet here
    for fleet in fleets:
        if not isinstance(fleet, dict) or fleet.get('kind') != 'work':
            continue
        if fleet.get('id') == fleet_id if fleet_id else _norm(fleet.get('name')) in {_norm(c) for c in companies}:
            continue
        people = [(m.get('role'), str(m.get('account_email') or '').lower().rpartition('@')[2]) for m in fleet.get('members') or [] if isinstance(m, dict)]
        found = [d for _, d in people]
        out['domains'] += _clean_domains({d for role, d in people if d not in graph.FREEMAIL and (role == 'owner' or found.count(d) >= 2)})
        out['companies'].append(str(fleet.get('name') or ''))
    return out


def sorted_out(config, domains=(), companies=(), stays=None, unsure=(), fleet_id=None):
    """(going, kept). going: the accounts to remove, [(account, why)], why 'marked', 'address' or 'boundary'. kept: the
    ones that may be the company's and stay, to name to the owner.

    The owner's own marking comes first: one they marked Work for exactly this company goes, one they marked Personal
    or another company's stays, whatever its address. Unmarked: a mailbox or calendar at the company's domains goes,
    unless its own boundary names another company; a workspace (Slack, Teams, a CRM, a code host) only when it is in the
    company's own boundary, since a company address signs in to a partner's too; one in that boundary goes when it has no
    address elsewhere (someone's personal Gmail filed under work stays). A task app goes only by its address. An account of a Work Fleet the owner stays in never goes.

    stays: those Fleets' domains and names as the control plane knows them, next to this Machine's own directory
    (other_fleets). unsure: domains it could not tell are the company's. A control plane from before sends neither, and
    its domains can be the owner's own company's: then only a domain with the Fleet's own name counts."""
    domains, unsure = _clean_domains(domains), _clean_domains(unsure)
    here = other_fleets(config, fleet_id, companies)
    if isinstance(stays, dict):
        here = {k: [*here[k], *(v for v in stays.get(k) or [] if isinstance(v, str))] for k in here}
    else:
        said = {_norm(c) for c in companies or []} - {''}
        unsure += [d for d in domains if _norm(company_of('x@' + d)) not in said]
        domains = [d for d in domains if d not in unsure]
    other_domains = _clean_domains(here['domains'])
    # The company of the Fleet left can be in one of theirs too (the owner's own domain there): those stay as well
    domains, unsure = [d for d in domains if not _at('x@' + d, other_domains)], [*unsure, *(d for d in domains if _at('x@' + d, other_domains))]
    others = _names(other_domains, here['companies'])
    names = _names(domains, companies)
    going, kept = [], []
    for a in config.get('accounts', []):
        if not isinstance(a, dict) or not a.get('id'):
            continue
        boundary, addresses = str(a.get('boundary') or ''), _addresses(a)
        at_company, elsewhere = any(_at(e, domains) for e in addresses), any(_at(e, other_domains) for e in addresses)
        maybe = at_company or any(_at(e, unsure) for e in addresses)
        if a.get('service') in task_sync.SERVICES:
            if at_company and not elsewhere:  # it holds Personal tasks too: it goes only when it is the company's own sign-in
                going.append((a, 'address'))
            elif maybe:
                kept.append(a)
            continue
        if marked(a) and not boundary.startswith('work:'):
            continue  # marked Personal: theirs
        name = _norm(boundary.split(':', 1)[1]) if boundary.startswith('work:') else ''
        exact = name in names - others
        if elsewhere or (marked(a) and not exact):
            why = None
        elif marked(a):
            why = 'marked'
        elif at_company:
            why = 'address' if exact or a.get('service', 'gmail') in OWN_ADDRESS and name in ('', 'main') else None
        else:
            why = 'boundary' if exact and not addresses else None
        if why:
            going.append((a, why))
        elif maybe or name and (name in names or _like(name, names)):
            kept.append(a)
    ids = {a['id'] for a, _ in going}  # a Gmail account that goes takes the Google Docs read with its sign-in along
    along = [d for a, _ in going for d in gog_docs.with_mail(config, a) if d['id'] not in ids]
    return [*going, *((d, 'address') for d in along)], [a for a in kept if not any(a is d for d in along)]


def matching(config, domains=(), companies=(), **more):
    """The accounts to remove: sorted_out's first."""
    return sorted_out(config, domains, companies, **more)[0]


def past(config, staying, domains=(), companies=(), **more):
    """(going, unsure) of the accounts disconnected before (left_accounts) whose messages are still here, by the same
    rules as sorted_out. unsure, to name to the owner: one that may be the company's; one whose id also has another account's
    history, or may have; one that stays or was marked otherwise since, under any id; one with the address of an account
    that stays; and one from before disconnects were noted (its id and service only)."""
    path = Path(str(config.get('database') or '')).expanduser()
    if not config.get('database') or not path.is_file():
        return [], []
    try:
        with contextlib.closing(sqlite3.connect(path, timeout=60)) as db:
            stored = left_accounts.stored(db)
    except sqlite3.Error:
        return [], []  # no messages here yet
    here = {a.get('id') for a in config.get('accounts', []) if isinstance(a, dict)}
    every = left_accounts.everyone(config)
    found, kept = sorted_out({**config, 'accounts': every}, domains, companies, **more)
    going = [n for n, _ in found]
    notes = [n for n in every if n['id'] in stored and n['id'] not in here]  # one connected again is judged as it is now
    found, kept = [n for n in notes if n in going], [n for n in notes if n in kept]
    mixed = {n['id'] for n in notes if n not in found or not n.get('own')}
    newest = lambda n: [m for m in every if m is n or left_accounts.same(m, n)][-1]  # itself when nothing says who it is
    otherwise = [n for n in found if newest(n) not in going or any(left_accounts.same(a, n) for a in staying)]
    still = {(a.get('service', 'gmail'), e) for a in staying for e in _addresses(a)}
    doubt = [n for n in found if n['id'] in mixed or n in otherwise or {(n.get('service', 'gmail'), e) for e in _addresses(n)} & still]
    known = {n['id'] for n in notes} | here
    unsure = {n['id']: n for n in [*kept, *doubt, *({'id': i, 'service': s} for i, s in stored.items() if i not in known)]}
    return [n for n in found if n not in doubt], list(unsure.values())


def _data_dir(config):
    return Path(config['database']).expanduser().parent


def prune(config, days=BACKUP_DAYS):
    """Backups older than `days` go: they hold the removed company's data, but for the copy of a deletion that isn't done yet
    (machine/connection_data.py writes in it). So do lessons that waited that long for the owner without being kept (kept_lessons.expire)."""
    with contextlib.suppress(OSError, sqlite3.Error):
        path = Path(config['database']).expanduser()
        if path.is_file():
            with contextlib.closing(sqlite3.connect(path, timeout=60)) as db:
                kept_lessons.expire(db)
    root = _data_dir(config) / BACKUPS
    if not root.is_dir():
        return 0
    gone, wanted = 0, {i.get('copy') for i in connections_left.items(config)}
    for folder in root.iterdir():
        if folder.name not in wanted and folder.is_dir() and not folder.is_symlink() and time.time() - folder.stat().st_mtime > days * 86400:
            shutil.rmtree(folder, ignore_errors=True)
            gone += 1
    return gone


def backup(config_path, config):
    """A private copy of config.json and the database (with its sealing key), before anything changes."""
    folder = backup_folder(config)
    shutil.copy2(config_path, folder / 'config.json')
    backup_database(config, folder)
    return folder


def backup_folder(config):
    """A private folder for a safety copy (prune)."""
    stamp = timeutil.clock().strftime('%Y%m%dT%H%M%SZ')
    root = _data_dir(config) / BACKUPS
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.chmod(root, 0o700)
    folder = root / stamp
    folder.mkdir(mode=0o700, exist_ok=True)
    return folder


def backup_database(config, folder):
    """The database and its sealing key into that folder. One that was cut off is made again."""
    db_path = Path(config['database']).expanduser()
    if db_path.is_file():
        with contextlib.closing(sqlite3.connect(db_path, timeout=60)) as source, \
                contextlib.closing(sqlite3.connect(folder / db_path.name)) as target:
            source.backup(target)  # a consistent copy while the service keeps writing
        from machine import message_seal
        key = message_seal.key_path(db_path)
        if Path(key).is_file() and not message_seal.held_elsewhere(db_path):  # a hosted key stays off the disk
            shutil.copy2(key, folder / Path(key).name)
    for item in folder.iterdir():
        os.chmod(item, 0o600)


def _store(config):
    from machine.main import Store
    return Store(config['database'], protect=config.get('message_protection'))


def _ids(value):
    try:
        found = json.loads(value or '[]')
    except ValueError:
        return []
    return found if isinstance(found, list) else []


def tables_of(db):
    """{table: its columns}, without the search index's own."""
    return {r[0]: {c[0] for c in db.execute('SELECT name FROM pragma_table_info(?)', (r[0],))}
            for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND sql NOT LIKE 'CREATE VIRTUAL%' "
                                "AND name NOT LIKE 'event_search%' AND name NOT LIKE 'sqlite_%'")}


def drop_cards(db, cards):
    """These to-dos and the decisions on them, last: what hangs on them went before."""
    _chunks(db, 'DELETE FROM decisions WHERE suggestion_id IN ({})', cards)
    _chunks(db, 'DELETE FROM suggestions WHERE id IN ({})', cards)


def _leaving(db, account_ids):
    """What these accounts brought in, read only: (tables with their columns, event ids, the to-dos made only from
    them, the decisions on those)."""
    gone_accounts = set(account_ids)
    tables = tables_of(db)
    events = {r[0] for r in db.execute('SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(gone_accounts)),))}
    # A task app's task (machine/todos/task_sync.py) is evidence of the to-do it was imported as, never a source of its own: the to-do's
    # text is filed under the mailbox it was placed on (its owner.card event), so it goes with that mailbox's work data
    tasks = {r[0] for r in db.execute('SELECT id FROM events WHERE kind IN (SELECT value FROM json_each(?))',
                                      (json.dumps([task_sync.kind_of(s) for s in task_sync.SERVICES]),))} - events
    cards = set()
    for r in db.execute('SELECT id,event_ids,account_ids FROM suggestions'):
        accounts, linked = set(map(str, _ids(r['account_ids']))), {_int(i) for i in _ids(r['event_ids'])} - tasks
        if (linked and linked <= events) or (not linked and accounts and accounts <= gone_accounts):
            cards.add(r['id'])  # made only from them; a card that also used a personal source stays
    decisions = set()
    if cards:
        decisions = {r[0] for r in _chunks(db, 'SELECT id FROM decisions WHERE suggestion_id IN ({})', cards)}
    return tables, events, cards, decisions


def _file_folders():
    """{table: (its key column, folder(config), the file or folder name of a key, None for one that is not a name)}:
    rows whose file or folder on disk is named by the row, which their sweepers find only by that row."""
    from machine.agents import jobs as agent_jobs  # noqa: PLC0415
    from machine import chat_files  # noqa: PLC0415
    from machine.sources import whatsapp_images  # noqa: PLC0415
    from machine.app import feedback  # noqa: PLC0415
    return {'whatsapp_photos': ('id', whatsapp_images.folder, _plain_name),
            'chat_files': ('id', chat_files.folder, _plain_name),
            'agent_jobs': ('id', agent_jobs.root, lambda key: key if agent_jobs.JOB_ID.fullmatch(str(key)) else None),
            'feedback_prompts': ('request_id', feedback.prompt_receipt_dir, feedback.prompt_receipt_name)}


def _file_rows(db, tables):
    return {table: {r[0] for r in db.execute(f'SELECT {column} FROM {table}')}
            for table, (column, _, _) in _file_folders().items() if column in tables.get(table, ())}


def _drop_files(config, dropped, jobs, presses=True):
    """The files of the rows that went (WhatsApp photos, files added to to-dos, the agent-jobs/<id> folders,
    Change prompt receipts) and the attachments folders of the to-dos' Do it jobs: gone from the disk, so no export or
    backup takes them. A photo or chat file a crash leaves behind is a stray their own sweep removes
    (portable.drop_strays). presses: the presses noted on a to-do go too, all of them (False: the caller takes its own)."""
    from machine.sources import mail_attachments  # noqa: PLC0415
    if presses and config.get('database'):  # a press noted on one of them (machine/app/presses.py): one still going in needs no note
        portable.shred_tree(Path(config['database']).expanduser().parent / 'presses')
    folders = _file_folders()
    for table, keys in dropped.items():
        _, folder, name_of = folders[table]
        root = folder(config)
        for key in keys:
            name = name_of(key)
            if name and _plain_name(name):
                portable.shred_tree(root / name)
    root = mail_attachments.root(config)
    for job in jobs:
        if _plain_name(job) and (root / job).is_dir() and not (root / job).is_symlink():
            portable.shred_tree(root / job)


def _plain_name(name):
    """An id that is one file name here, never a path out of its folder; None otherwise."""
    name = str(name or '')
    return name if name and name not in ('.', '..') and '/' not in name and '\\' not in name and '\0' not in name else None


def _learned(db, tables, cards, decisions):
    """The ids of the facts and rules learned on these to-dos or from these decisions."""
    facts = set()
    for column, sql, values in (('suggestion_id', 'SELECT id FROM facts WHERE suggestion_id IN (SELECT value FROM json_each(?))', cards),
                                ('decision_id', 'SELECT id FROM facts WHERE decision_id IN (SELECT value FROM json_each(?))', decisions)):
        if values and column in tables.get('facts', ()):
            facts |= {r[0] for r in db.execute(sql, (json.dumps(list(values)),))}
    return facts


def own_lessons(config, account_ids, removed=(), names=(), store=None, ask=None):
    """With keep_own_lessons on (machine/learning/kept_lessons.py; on by default): of the lessons this removal is about to delete, the
    ones that are the owner's own and name nothing of the company. Read and judged before anything goes, outside any
    write. removed: the accounts already out of config; names: the company's names and domains. Anything that fails
    keeps nothing."""
    if not kept_lessons.keeps(config) or not account_ids or not Path(config['database']).expanduser().is_file():
        return []
    try:
        with (store or _store(config)).connect() as db:
            tables, _, cards, decisions = _leaving(db, account_ids)
            facts = _learned(db, tables, cards, decisions)
            known = {**config, 'accounts': [*config.get('accounts', []), *removed]}
            rows = kept_lessons.candidates(db, facts, known, [*names, *(d.split('.')[0] for d in _clean_domains(names))])
        return kept_lessons.choose(rows, config, ask)
    except Exception as error:  # noqa: BLE001 - when unsure, delete: the removal goes on and keeps nothing
        LOG.info('own lessons at leaving: none kept error=%s', type(error).__name__)
        return []


def fleet_ids(value):
    """The Work Fleets left, as ids (fleet_id in a removal; a list in the pending note), or None when not said: a
    control plane from before says only the name, and then every Work Fleet's rows go, as before."""
    value = [value] if isinstance(value, str) else value
    if not isinstance(value, list) or not value or not all(isinstance(v, str) and FLEET_ID.fullmatch(v) for v in value):
        return None
    return sorted(set(value))


def purge(config, account_ids, store=None, keep=(), fleets=None):
    """Deletes what these accounts brought in. Returns counts: events, cards, drafts, graph. keep: lessons
    own_lessons chose, which stay detached and wait for the owner (kept_lessons.hold); () keeps none. fleets: the ids of
    the Work Fleets left (fleet_ids): only their grant history and kept decisions go; None: every Work Fleet's."""
    account_ids = sorted(set(account_ids))
    counts = {'events': 0, 'cards': 0, 'drafts': 0, 'graph': 0}
    if not account_ids or not Path(config['database']).expanduser().is_file():
        return counts
    store = store or _store(config)
    gone_accounts = set(account_ids)
    with store.connect() as db:
        db.execute('PRAGMA secure_delete=ON')  # nothing deleted stays readable in a free page
        db.execute('BEGIN IMMEDIATE')
        graph_fill.empty(db)  # what the Graph's builds read is made again without them; before the sweep by column below takes some of its rows
        tables, events, cards, decisions = _leaving(db, account_ids)
        held = _file_rows(db, tables)  # rows with a file of their own: what goes below is found by its row
        for name in ('action_jobs', 'draft_edits'):
            if name in tables and cards:
                counts['drafts'] += sum(r[0] for r in _chunks(db, f'SELECT COUNT(*) FROM {name} WHERE suggestion_id IN ({{}})', cards))
        if 'graph_nodes' in tables:
            counts['graph'] = db.execute('SELECT COUNT(*) FROM graph_nodes').fetchone()[0]
        # Run detail kept for good (machine/runs/experience.py), which no clock clears: the tool calls of the to-dos that go (they
        # have only a job id), what is tied to the messages that go (also tool calls of to-dos that stay, and rows whose
        # text carries one of them), the memory-use lines of the notes that go, and the
        # evidence of every run that ended, which may have read the company's messages. Found before the rows that link
        # them go below.
        facts = _learned(db, tables, cards, decisions)
        jobs = experience.jobs(db, cards)
        experience.forget_jobs(db, jobs)
        experience.forget_messages(db, experience.messages(db, events))
        experience.forget_facts(db, facts)
        experience.clear_evidence(db)
        enrichment.read_in_gone(db, events, gone_accounts)  # before the sweep by column below: another source's detail counts again
        # replaced values that rested on a message that goes, as old or new, and the to-dos' that go
        change_log.forget(db, change_log.nodes('suggestions', cards), events)
        if keep:  # the owner's own lessons leave their to-do, note and quote behind and wait for the owner
            kept_lessons.hold(db, keep, facts, BACKUP_DAYS)
        entities.leaving(db, events, config, timeutil.stamp(), gone_accounts)  # a permanent id someone known personally too gets back on the rebuild below
        # Everything linked to them, by its column: rows from those accounts, events, cards and decisions on those cards
        for table in sorted(tables):
            columns = tables[table]
            if table in ('events', 'suggestions', 'decisions', 'analyses') or table.startswith('admin_'):
                continue  # admin_*: go with their messages below, by triggers that still need the links between them (machine/admin/papers.py)
            for column, values in (('decision_id', decisions), ('suggestion_id', cards), ('event_id', events), ('account_id', gone_accounts)):
                if column in columns and values:
                    values = list(values)
                    for i in range(0, len(values), 500):
                        part = values[i:i + 500]
                        db.execute(table_names.sql(db, 'DELETE FROM {table} WHERE {columns} IN ({marks})', table, column, len(part)), part)
        grant_history.forget_work(db, fleets)  # what the Fleet left allowed: the accounts' rows went by their column just above
        fleet_log.forget_work(db, fleets)  # and the owner's kept decisions on its requests
        bot_jobs.forget(db, fleets)  # and what was said to the bot through it
        if 'decisions' in tables and cards:
            _chunks(db, 'DELETE FROM decisions WHERE suggestion_id IN ({})', cards)
        if cards:
            _chunks(db, 'DELETE FROM suggestions WHERE id IN ({})', cards)
        if events:
            # Old review receipts keep their ids (no text), marked like other evidence the owner took out
            for review in db.execute('SELECT id,items FROM analyses').fetchall():
                items = _ids(review['items'])
                if any(isinstance(i, dict) and i.get('id') in events for i in items):
                    for i in items:
                        if isinstance(i, dict) and i.get('id') in events:
                            i['excluded'] = 'work_removed'
                    db.execute('UPDATE analyses SET items=? WHERE id=?', (json.dumps(items, separators=(',', ':')), review['id']))
                    review_whys.drop(db, review['id'], events)
            _chunks(db, 'DELETE FROM events WHERE id IN ({})', events)
            graph_fill.empty(db)  # again: the deletion just noted their ids as changed
        # Every other row the registry ties to what goes (inventory.LINKS), by a column the loop above doesn't know
        for kind, values in (('message', events), ('decision', decisions), ('todo', cards), ('job', jobs), ('account', gone_accounts)):
            deletion_reach.gone(db, kind, values)
        change_log.prune(db)  # what the notes and promises that went said before (a lesson held back keeps its own)
        dropped = {table: ids - _file_rows(db, tables).get(table, set()) for table, ids in held.items()}
        stamps.removed(db)  # in this transaction: a Graph build computing from before it never publishes it back
        db.execute('COMMIT')
        counts['events'], counts['cards'] = len(events), len(cards)
    _drop_files(config, dropped, jobs)
    slack_emoji.tidy(config)
    if 'graph_nodes' in tables:
        before = counts['graph']
        try:
            from machine.graph import core as graph
            with store.connect() as db:
                db.isolation_level = None  # graph.build runs its own transaction
                graph.build(db, config, timeutil.stamp())
                counts['graph'] = max(0, before - db.execute('SELECT COUNT(*) FROM graph_nodes').fetchone()[0])
        except Exception:  # noqa: BLE001 - the graph is rebuilt again on the service's next round
            counts['graph'] = 0
    return counts


def _int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return value


def _chunks(db, sql, values, size=500):
    values, out = list(values), []
    for i in range(0, len(values), size):
        part = values[i:i + size]
        out += db.execute(sql.format(','.join('?' * len(part))), part).fetchall()
    return out


def _credential(account):
    name = account.get('credential')
    if not name and account.get('transport') == 'graph' and account.get('email'):
        from machine.sources import ms_graph
        name = ms_graph.credential_name(account['email'])  # an Outlook sign-in with this install's own app
    return name


def _drop_secrets(config, removed, unlink=True):
    """A removed account's own secret (its credential: also an Outlook sign-in's token file), when no account that
    stays uses it."""
    kept = {_credential(a) for a in config.get('accounts', [])}
    dropped = []
    for account in removed:
        name = _credential(account)
        if not name or name in kept or name in CORE_CREDENTIALS or name not in (config.get('credentials') or {}):
            continue
        path = Path(str(config['credentials'].pop(name))).expanduser()
        if unlink:
            for item in (path, Path(str(path) + '.lock')):
                with contextlib.suppress(OSError):
                    item.unlink()
        dropped.append(name)
    return dropped


def _forget_google(config, removed, run=None):
    """A removed account's Google sign-in in gog's keyring (gog auth remove), when no account that stays signs in with
    the same address and client. Only these: a sign-in that stays is never touched. Returns how many went."""
    import subprocess
    run = run or subprocess.run
    kept = {(str(a.get('email') or '').lower(), a.get('client')) for a in config.get('accounts', []) if a.get('transport') == 'gog'}
    gone = 0
    for key in dict.fromkeys((str(a.get('email') or '').lower(), a.get('client')) for a in removed if a.get('transport') == 'gog'):
        if '@' not in key[0] or key in kept:
            continue
        account = {'email': key[0], 'client': key[1] or ''}
        try:
            env = {**os.environ, 'GOG_KEYRING_BACKEND': 'file', 'GOG_KEYRING_PASSWORD': sources.credential(config, 'gog-password')}
            env.pop('DBUS_SESSION_BUS_ADDRESS', None)
            done = run([config.get('gog') or 'gog', 'auth', 'remove', key[0], *(['--client', key[1]] if key[1] else []), '--force', '--no-input'],
                       env=env, capture_output=True, text=True, timeout=60).returncode == 0
        except Exception:  # noqa: BLE001 - no gog, no keyring password: the token file goes below
            done = False
        try:
            path = sources.gog_token_path(config, account)
            if path.is_file():
                path.unlink()
                done = True
        except Exception:  # noqa: BLE001
            pass
        gone += done
    return gone


def _told(accounts):
    return [{'id': a['id'], 'service': a.get('service', 'gmail'), 'email': (_addresses(a) or [''])[0]} for a in accounts]


def remove(config_path, domains=(), companies=(), restart=None, store=None, run=None, ask=None, fleet_id=None, stays=None, unsure=()):
    """The whole removal: backup, accounts out of config.json with their own sign-ins (gog keyring, Outlook token
    file; personal ones stay), their data deleted, a note for settle, then restart() (when given). fleet_id: the Work
    Fleet left (fleet_ids), so another Work Fleet's grant history and kept decisions stay. stays, unsure: sorted_out.
    What accounts disconnected before brought in goes by the same rules (past).
    Returns {accounts: [{id, service, email}], kept: [the same, for those that may be the company's and stay], past: [the
    same, for the disconnected ones whose history stays as it can't tell], events, cards, drafts, graph, secrets,
    signins, backup, kept_days}."""
    import onboarding
    config_path = Path(config_path)
    config = onboarding.load(config_path)
    prune(config)
    rules = {'stays': stays, 'unsure': unsure, 'fleet_id': next(iter(fleet_ids(fleet_id) or []), None)}
    going, kept = sorted_out(config, domains, companies, **rules)
    found = [a for a, _ in going]
    gone_before, untold = past(config, [a for a in config.get('accounts', []) if isinstance(a, dict) and a not in found], domains, companies, **rules)
    out = {'accounts': _told([*found, *gone_before]), 'kept': _told(kept), 'past': _told(untold), 'events': 0, 'cards': 0, 'drafts': 0, 'graph': 0, 'secrets': 0, 'signins': 0}
    if not found and not gone_before:
        return out
    folder = backup(config_path, config)
    ids = list(dict.fromkeys(a['id'] for a in [*found, *gone_before]))
    left_accounts.drop(config, ids)
    config['accounts'] = [a for a in config['accounts'] if a.get('id') not in ids]
    # Record cleanup before configuration changes: a restart can finish after any later interruption.
    note = _data_dir(config) / PENDING
    previous = json.loads(note.read_text()) if note.is_file() else {}
    credentials = dict(config.get('credentials') or {})
    fleets = fleet_ids(fleet_id)
    if fleets is not None and (not previous or fleet_ids(previous.get('fleets')) is not None):
        fleets = sorted(set(fleets) | set(fleet_ids(previous.get('fleets')) or []))
    else:
        fleets = None  # a removal not scoped to a Fleet is still pending: its settle goes as wide as it did
    pending = {'accounts': sorted(set(previous.get('accounts', [])) | set(ids)), 'at': time.time(), 'fleets': fleets,
               'removed': [*previous.get('removed', []), *found],
               'credentials': {**previous.get('credentials', {}), **credentials}}
    onboarding.write_private(note, json.dumps(pending))
    # The recovery note must survive a power loss before configuration changes or secret removal.
    with note.open('rb') as handle:
        os.fsync(handle.fileno())
    if os.name != 'nt':
        fd = os.open(note.parent, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    out['secrets'] = len(_drop_secrets(config, found, unlink=False))
    onboarding.save(config_path, config, by='admin')
    # Never remove a credential file before the configuration that stops using it was saved.
    _drop_secrets({**config, 'credentials': credentials}, found)
    outlook = {_credential(a) for a in found if a.get('transport') == 'graph'} - {_credential(k) for k in config['accounts']}
    out['signins'] = _forget_google(config, found, run) + len(outlook - {None})
    Path(config_path).with_name(config_path.name + '.bak').unlink(missing_ok=True)  # it still lists them
    out.update(purge(config, ids, store, own_lessons(config, ids, [*found, *gone_before], [*domains, *companies], store, ask), fleet_ids(fleet_id)))
    if fleet_ids(fleet_id) and config.get('database'):
        from machine.backup import core as nightly_backup  # noqa: PLC0415 - backup() here is the removal's own copy
        nightly_backup.note_left(config['database'], fleet_ids(fleet_id))  # the journal says so: a restore leaves it again
    out.update(backup=folder.name, kept_days=BACKUP_DAYS)
    if restart:
        restart()
    return out


def replay(config, removed, account_ids, store=None, fleets=(), run=None):
    """A restore (backup.apply_journal), before the service first starts: what a removal took after the snapshot goes
    again. removed: the accounts, already out of `config` (the caller saves it); account_ids: those and the ones
    whose messages alone stayed; fleets: the Work Fleets left, by id ([]: none known, so no other Fleet's rows go).
    Their own sign-ins go when no account that stays uses them, then what they brought in. Returns purge's counts."""
    _drop_secrets(config, removed)
    _forget_google(config, removed, run)
    return purge(config, account_ids, store, fleets=sorted(set(fleets)))


def settle(config, store=None):
    """At the service's start: what a sync finishing during a removal still stored goes too. Once."""
    try:
        note = _data_dir(config) / PENDING
        if not note.is_file():
            return None
        pending = json.loads(note.read_text())
        ids = [i for i in pending.get('accounts', []) if isinstance(i, str)]
        ids = [i for i in ids if i not in {a.get('id') for a in config.get('accounts', [])}]
        removed = [a for a in pending.get('removed', []) if isinstance(a, dict) and a.get('id') in ids]
        if removed:
            _drop_secrets({**config, 'credentials': {**pending.get('credentials', {}), **(config.get('credentials') or {})}}, removed)
            _forget_google(config, removed)
        result = purge(config, ids, store, fleets=fleet_ids(pending.get('fleets'))) if ids else None
        note.unlink(missing_ok=True)
        return result
    except (OSError, ValueError, sqlite3.Error):
        return None
