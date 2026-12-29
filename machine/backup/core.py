"""The built-in backup of a self-hosted Machine (docs/configuration.md#backup; Getting started, Backups).

Off until the owner turns it on: `assistant backup setup --repository <where>` makes a recovery key, shows it once
to write down, print or store, and sets config.json `backup` ({"on": true, "repository": ...}). Then, with restic
(https://restic.net) installed:

- every night at the quiet hour (retention.quiet), a restic snapshot of what a full export holds (moving.plan):
  databases copied consistently and still sealed, settings, keys and tokens, the workspace, connectors built here,
  OpenClaw's settings and conversations. The message key itself is never in it: only its copy sealed with the
  recovery key (message_seal.RECOVERY_NAME). A large database goes in cut into pieces (_cut), so a night adds what
  changed in it, not most of it again;
- copies of a database made before a change (retention.before_change) become snapshots of their own first; on the
  disk only the newest of each kind stays;
- restic keeps 7 daily, 5 weekly, 12 monthly and every yearly snapshot (POLICY), the newest 3 before-change
  snapshots of each kind and the newest 3 journals;
- once a week the data no snapshot needs any more is pruned (_clean_up), also when a night found too little room;
- once a month a restore check: restic reads a twelfth of the repository's data (all of it over a year), and the
  newest snapshot's main database is restored into a private folder, checked and read with this Machine's message
  key, then shredded;
- the journal: what was deleted and revoked, without content (journal()), goes to the repository within ten
  minutes of a change, so a restore applies it whatever snapshot it starts from.

A restic that was cut off (a power cut, a crash) leaves its lock in the repository, which stops the clean-up and the
check: each run first removes stale locks (_alone). A night that failed is tried again hours later (RETRY_HOURS), and
the owner gets one to-do when none succeeded for three days (machine/backup_watch.py).

`assistant backup restore` puts a snapshot back on a clean install with the printed recovery key only: it opens the
repository (its password is derived from the key), opens the message key, puts everything in place the way an
import does (moving.apply_staged: what waited to go out stays waiting), seals the messages again with the new
install's own key, then applies the newest journal before the service first starts. A journal it can't use stops
it before anything is put in place, and a failure half way takes back what it put there.

A hosted Machine's server makes its snapshots and restores them itself, with the same journal: the app writes it
(hosted_journal), the server's agent sends it to the Machine's own repository, and after a restore the agent has the
app check and apply the newest one before the first start (apply_hosted).

What it keeps next to the data folder, in `.<data folder>.backup/` (never in an export or a snapshot): the
repository's password (derived from the recovery key, owner-only), restic.env (optional: a cloud repository's
access keys, as KEY=value lines, written by the owner), the folder a snapshot is put together in, and state.json
(times, snapshot ids, sizes and error kinds of the last RUNS runs: no content, no key)."""
from __future__ import annotations

import base64
import contextlib
import copy
import datetime as dt
import hashlib
import hmac
import json
import logging
import math
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile
import threading

from machine.backup import apart
from machine.export import chat_mirrors
from machine import message_seal
from machine.store import schema_version, seal_all
import portable
import timeutil

LOG = logging.getLogger('personal-assistant')

POLICY = ('--keep-daily', '7', '--keep-weekly', '5', '--keep-monthly', '12', '--keep-yearly', '1000')  # 1000: every year
KEEP_BEFORE = 3       # before-change snapshots of each kind
KEEP_JOURNALS = 3
CHECK_DAYS = 28       # a restore check about once a month
PRUNE_DAYS = 7        # what no snapshot needs any more goes about once a week
REPACK = '2G'         # at most this much written again by one prune, which takes that much room first
UNFINISHED = 'restore-unfinished'  # in a data folder whose restore isn't over
RUNS = 60             # runs remembered in state.json
ROOM, SPARE = 1.1, 1 << 30  # free space a run needs: what it writes and a tenth, and 1 GB that always stays free
PIECE, CUT_FROM = 32 << 10, 64 << 20  # a database from CUT_FROM bytes goes into a snapshot in files of PIECE bytes
TIMEOUT = 6 * 3600    # one restic command at most
PASSWORD_NAME = 'repository.password'
ENV_NAME = 'restic.env'
STATE_NAME = 'state.json'
LOCK_NAME = 'restic.lock'
RETRY_HOURS = (2, 4, 8, 12)  # after the first, second, ... failed night in a row; the last one from then on
# A hosted Machine's: the repository password derived from the owner's recovery key, waiting for the server's agent to
# add it to this Machine's repository (restic key add), which then removes it (hosted_key)
OWNER_KEY_NAME = 'owner-key.password'
RUNNING = threading.Lock()  # one snapshot at a time in this process: the ten-minute look and the dashboard's Back up now
NIGHTLY, BEFORE, JOURNAL = 'nightly', 'before-change', 'journal'
FORMAT = 1


class BackupError(Exception):
    pass


class NoRoom(BackupError):
    """Putting the snapshot together doesn't fit on the disk; `needs` as the owner reads it ('45.2 GB')."""

    def __init__(self, needs):
        super().__init__(f'Not enough free disk space for this backup. It needs about {needs} free.')
        self.needs = needs


def settings(config):
    """config.json `backup`: {'on': bool, 'repository': str, 'restic': the program}. Off unless set up."""
    found = config.get('backup') if isinstance(config.get('backup'), dict) else {}
    return {'on': found.get('on') is True and bool(found.get('repository')), 'repository': str(found.get('repository') or ''),
            'restic': str(found.get('restic') or 'restic')}


def folder(database):
    """`.<data folder>.backup` next to the data folder: never exported (moving.plan walks the data folder only)."""
    data = Path(database).expanduser().parent
    return data.parent / f'.{data.name}.backup'


# ------------------------------------------------------------------ restic

class Restic:
    """restic with the repository and its password file in its environment, never on its command line. Output is
    read as JSON; an error says which command failed and its exit code, never what restic printed (it can name
    files)."""

    def __init__(self, repository, password_file, binary='restic', env_file=None, cache_dir=None):
        self.repository, self.password_file, self.binary = repository, str(password_file), binary
        self.env_file, self.cache_dir = env_file, cache_dir

    def env(self):
        env = {k: v for k, v in os.environ.items() if not k.startswith(('RESTIC_PASSWORD', 'RESTIC_REPOSITORY', 'RESTIC_FROM_'))}
        if self.env_file and Path(self.env_file).is_file():
            for line in Path(self.env_file).read_text().splitlines():
                key, sep, value = line.strip().partition('=')
                if sep and key and not key.startswith('#') and key.replace('_', '').isalnum():
                    env[key] = value
        env.update(RESTIC_REPOSITORY=self.repository, RESTIC_PASSWORD_FILE=self.password_file)
        if self.cache_dir:
            env['RESTIC_CACHE_DIR'] = str(self.cache_dir)
        return env

    def run(self, *args, timeout=TIMEOUT):
        try:
            done = subprocess.run([self.binary, *args], env=self.env(), stdin=subprocess.DEVNULL, capture_output=True,
                                  timeout=timeout)
        except FileNotFoundError:
            raise BackupError('restic is not installed: install it (https://restic.net) and try again') from None
        except subprocess.TimeoutExpired:
            raise BackupError(f'restic {args[0]} took too long') from None
        if done.returncode == 12:
            raise BackupError('The recovery key does not open this backup repository')
        if done.returncode:
            raise BackupError(f'restic {args[0]} failed (exit {done.returncode})')
        return done.stdout.decode('utf-8', 'replace')

    def init(self):
        self.run('init')

    def opens(self):
        """Whether the repository is there and opens with the password; False when there is none yet."""
        try:
            self.run('cat', 'config', timeout=300)
            return True
        except BackupError as error:
            if 'recovery key' in str(error):
                raise
            return False

    def backup(self, paths, tags, cwd=None):
        args = ['backup', '--json']
        for tag in tags:
            args += ['--tag', tag]
        out = self.run(*args, *map(str, paths))
        for line in reversed(out.splitlines()):
            with contextlib.suppress(ValueError):
                found = json.loads(line)
                if isinstance(found, dict) and found.get('message_type') == 'summary':
                    return {'id': found.get('snapshot_id'), 'bytes': found.get('total_bytes_processed'),
                            'added': found.get('data_added'), 'stored': found.get('data_added_packed')}
        raise BackupError('restic backup said nothing about the snapshot it made')

    def snapshots(self, tag=None):
        out = self.run('snapshots', '--json', *(['--tag', tag] if tag else []), timeout=600)
        found = json.loads(out or '[]') or []
        return sorted(found, key=lambda s: s.get('time') or '')

    def restore(self, snapshot, target, include=None):
        self.run('restore', snapshot, '--sparse', '--target', str(target), *(['--include', include] if include else []))

    def dump(self, snapshot, path):
        return self.run('dump', snapshot, path, timeout=600)

    def forget(self, tag, *policy, group_by=''):
        self.run('forget', '--tag', tag, '--group-by', group_by, *policy, timeout=3600)

    def unlock(self):
        """Remove stale locks only: restic keeps one whose process still runs here, or that was refreshed in the last
        half hour (another computer's)."""
        self.run('unlock', timeout=600)

    def prune(self, repack=REPACK):
        self.run('prune', '--max-repack-size', repack)

    def check(self, subset):
        self.run('check', '--read-data-subset', subset)

    def new_password(self, password_file):
        self.run('key', 'passwd', '--new-password-file', str(password_file), timeout=600)


def _write_private(path, text):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix='.' + path.name + '-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as out:
            out.write(text)
            out.flush()
            os.fsync(out.fileno())
        os.chmod(name, 0o600)
        os.replace(name, path)
    finally:
        with contextlib.suppress(FileNotFoundError):
            os.unlink(name)


def restic_for(database, config, cache_dir=None):
    found, place = settings(config), folder(database)
    return Restic(found['repository'], place / PASSWORD_NAME, found['restic'], place / ENV_NAME, cache_dir)


# ------------------------------------------------------------------ state (content-free)

def load_state(database):
    try:
        found = json.loads((folder(database) / STATE_NAME).read_text())
        return found if isinstance(found, dict) else {}
    except (OSError, ValueError):
        return {}


@contextlib.contextmanager
def _alone(database, restic):
    """One run of ours at a time in the repository, also across processes (the service and `assistant backup now`): the
    next one waits. Nothing of ours runs then, so a lock an earlier restic left when it was cut off can go first."""
    place = folder(database)
    place.mkdir(mode=0o700, parents=True, exist_ok=True)
    with open(place / LOCK_NAME, 'w') as handle:
        portable.lock(handle)
        try:
            with contextlib.suppress(BackupError):  # the run itself says what is wrong with the repository
                restic.unlock()
            yield
        finally:
            portable.unlock(handle)


def _note(database, kind, ok, now, **fields):
    state = load_state(database)
    run = {'kind': kind, 'at': now.isoformat(timespec='seconds'), 'ok': bool(ok), **fields}
    state['runs'] = ([run] + list(state.get('runs') or []))[:RUNS]
    failed = {k: v for k, v in (state.get('failed') or {}).items() if k != kind}
    if ok:
        state[kind] = run
    else:  # failures in a row, so the next try can wait longer
        before = (state.get('failed') or {}).get(kind) or {}
        failed[kind] = {'tries': int(before.get('tries') or 0) + 1, 'since': before.get('since') or run['at'], 'at': run['at'],
                        'error': fields.get('error'), **({'needs': fields['needs']} if fields.get('needs') else {})}
    state['failed'] = failed
    _write_private(folder(database) / STATE_NAME, json.dumps(state, indent=1) + '\n')
    return run


def status(config, database):
    """What `assistant backup status` shows: on or off, the recovery key's id (never the key), the last run of each
    kind and the last failure."""
    state = load_state(database)
    runs = state.get('runs') or []
    return {'on': settings(config)['on'], 'repository_set': bool(settings(config)['repository']),
            'recovery_key': (message_seal.recovery_info(database) or {}).get('id'),
            'nightly': state.get(NIGHTLY), 'check': state.get('check'), 'journal': state.get(JOURNAL),
            'last_failure': next((r for r in runs if not r.get('ok')), None)}


def _since(now, at):
    return now - dt.datetime.fromisoformat(at)


def due(state, now, zone):
    """Whether tonight's snapshot is due (retention.quiet), once the wait after a failed one is over."""
    import retention  # noqa: PLC0415
    last, failed = (state.get(NIGHTLY) or {}).get('at'), (state.get('failed') or {}).get(NIGHTLY)
    if failed and _since(now, failed['at']) < dt.timedelta(hours=RETRY_HOURS[min(failed['tries'], len(RETRY_HOURS)) - 1]):
        return False
    if failed and not last and _since(now, failed['since']) >= dt.timedelta(hours=retention.OVERDUE_HOURS):
        return True  # none was ever made: not only at night any more
    return retention.quiet(now, zone, last)


# ------------------------------------------------------------------ the journal: what was deleted and revoked

def _digest(salt, *parts):
    return hmac.new(bytes.fromhex(salt), '\x00'.join(map(str, parts)).encode(), hashlib.sha256).hexdigest()


def _has_tables(store, table):
    with store.connect() as db:
        return _has(db, table)


def _has(db, table):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone())


ACCOUNT_EXCLUSIONS = ('exclude', 'excluded_terms', 'excluded_title_terms')  # an account's own exclusion rules (config.json)


LEFT_KEEP = 50  # Work Fleets left, newest first, that the journal names (note_left)


def _journal_key(database, message_key=None):
    """The key the journal's lists are hashed and sealed with: derived from this Machine's message key (or the one
    given: a restore's, opened with the recovery key), which is never in a snapshot or a journal (only its copy sealed
    with the owner's recovery key), so the journal's reader can't test a guess at an account or a Fleet, nor read the
    exclusion rules. None without a message key: no lists then."""
    key = message_key
    if key is None and database:
        try:
            key = message_seal.load_key(Path(database).expanduser())
        except (message_seal.SealError, OSError):
            return None
    return hashlib.blake2b(b'journal-lists', key=key, digest_size=32).digest() if key else None


def _fp(key, kind, value):
    return hmac.new(key, f'{kind}\x00{value}'.encode(), hashlib.sha256).hexdigest()[:32]


def note_left(database, fleets):
    """Work Fleets left (work_removal.remove with their ids), kept where the backup keeps its state, so the journal
    says so (as keyed hashes) and a restore of a snapshot from before leaves them again. Only with backups on."""
    database = Path(database).expanduser()
    if not fleets or not folder(database).is_dir():
        return
    state = load_state(database)
    state['left_fleets'] = [*sorted(set(fleets)), *(f for f in state.get('left_fleets') or [] if f not in fleets)][:LEFT_KEEP]
    _write_private(folder(database) / STATE_NAME, json.dumps(state, indent=1) + '\n')


def note_data_gone(database, gone, make=False):
    """Connections whose data the owner deleted (machine/connection_data.py), kept as note_left does: a restore of a snapshot from before
    takes out what came in until then, also when the same account was connected again since. gone: {account id: when}. Only with
    backups on, or on a Machine just restored from one (make), whose own journals say it from then on."""
    database = Path(database).expanduser()
    if not gone or not (make or folder(database).is_dir()):
        return
    state = load_state(database)
    before = {a: at for a, at in state.get('data_gone') or []}
    now = {**before, **{a: max(at, before.get(a, '')) for a, at in gone.items()}}
    state['data_gone'] = sorted(map(list, now.items()), key=lambda g: g[1], reverse=True)[:LEFT_KEEP]
    _write_private(folder(database) / STATE_NAME, json.dumps(state, indent=1) + '\n')


def _fleet_ids(db):
    try:
        found = json.loads((db.execute("SELECT value FROM fleet_meta WHERE key='directory'").fetchone() or ['{}'])[0] or '{}')
    except (sqlite3.Error, ValueError, TypeError):
        return None
    fleets = found.get('fleets') if isinstance(found, dict) else None
    return [str(f['id']) for f in fleets if isinstance(f, dict) and f.get('kind') == 'work' and f.get('id')] if isinstance(fleets, list) else None


def journal(db, now, config=None):
    """What was deleted and revoked on this Machine, without content, so a restore of any snapshot applies it:
    - people deleted permanently: the keyed hashes machine/forgotten_people.py keeps of their identifiers and the key;
    - facts and rules removed: their ids;
    - messages deleted or revoked at their source: a keyed hash of (account, source id), with the same key;
    - permissions: the newest grant_history row of each setting, as codes (machine/grant_history.py holds no credential,
      address or name);
    - with `config`, under `lists`, keyed with _journal_key (not in the journal): the connections there are and those
      whose messages are kept, as hashes of their ids (a connection a snapshot has and the journal doesn't went after
      the snapshot: a Work Fleet removal takes its grant history with it, so the permissions can't say so); the Work
      Fleets left (note_left), as hashes; the connections whose data was deleted, with when, sealed (note_data_gone); the exclusion rules, sealed, so a restore adds back the ones it lacks.
    The caller's transaction: the key is made here when there is none yet. Its size follows what was deleted."""
    from machine import forgotten_people  # noqa: PLC0415
    salt = forgotten_people.salt(db, create=True) if _has(db, 'forgotten_salt') else None
    out = {'format': FORMAT, 'at': now.isoformat(timespec='seconds'), 'salt': salt, 'people': [], 'facts': [], 'events': [], 'grants': []}
    if _has(db, 'forgotten_people'):
        out['people'] = forgotten_people.all_digests(db)
    if _has(db, 'facts'):
        out['facts'] = [r[0] for r in db.execute('SELECT id FROM facts WHERE removed_at IS NOT NULL ORDER BY id')]
    if _has(db, 'events') and salt:
        out['events'] = sorted(_digest(salt, r[0], r[1]) for r in db.execute('SELECT account_id,source_id FROM events WHERE deleted=1'))
    from machine import grant_history  # noqa: PLC0415
    out['grants'] = grant_history.newest(db)
    key = _journal_key(config['database']) if isinstance(config, dict) and config.get('database') else None
    if key and _has(db, 'events'):
        accounts = [a for a in config.get('accounts') or [] if isinstance(a, dict) and a.get('id')]
        rules = {_fp(key, 'account', str(a['id'])): {k: a[k] for k in ACCOUNT_EXCLUSIONS if isinstance(a.get(k), list) and a[k]}
                 for a in accounts if any(isinstance(a.get(k), list) and a[k] for k in ACCOUNT_EXCLUSIONS)}
        subjects = config['excluded_email_subjects'] if isinstance(config.get('excluded_email_subjects'), list) else None
        plain = json.dumps({'accounts': rules, 'subjects': subjects}, sort_keys=True)
        # rejoined: a leave takes every grant history row about its Fleet (grant_history.forget_work), so a row about
        # it now was recorded since, from a directory that lists it again
        joined = {g.get('target_id') for g in out['grants'] if g.get('target_kind') == 'fleet'}
        noted = load_state(config['database'])
        left = [f for f in noted.get('left_fleets') or [] if f not in joined]
        gone = json.dumps(sorted(noted.get('data_gone') or []))
        out['lists'] = {'check': _fp(key, 'check', ''),
                        'accounts': sorted({_fp(key, 'account', str(a['id'])) for a in accounts}),
                        'kept': sorted({_fp(key, 'account', r[0]) for r in db.execute('SELECT DISTINCT account_id FROM events')}),
                        'left': sorted({_fp(key, 'fleet', f) for f in left}),
                        'gone': base64.b64encode(message_seal.Sealer(key).seal(gone)).decode(),
                        'gone_mac': _fp(key, 'gone', gone),
                        'exclusions': base64.b64encode(message_seal.Sealer(key).seal(plain)).decode(),
                        'exclusions_mac': _fp(key, 'exclusions', plain)}  # what journal_digest compares (the seal differs each time)
    return out


def journal_digest(found):
    plain = {k: v for k, v in found.items() if k != 'at'}
    if isinstance(plain.get('lists'), dict):
        plain['lists'] = {k: v for k, v in plain['lists'].items() if k not in ('exclusions', 'gone')}
    return hashlib.sha256(json.dumps(plain, sort_keys=True).encode()).hexdigest()


# A setting's values from narrowest to widest. A restore moves a setting toward the start of its list only: to what the
# journal says when that is narrower than what the snapshot holds, never wider.
AI_LEVELS = ('off', 'read', 'draft')   # ai_access.LEVELS
RULES = ('never', 'ask', 'always')     # fleet.RULES


def _narrower(order, wanted, held):
    return wanted in order and held in order and order.index(wanted) < order.index(held)


def _narrow_ai(db, ref, setting, grant):
    """A connected AI's access, area or expiry narrowed after the snapshot, through ai_access's own setters: Off as
    the owner's Turn off now (its tokens stop at once). An area that is neither the snapshot's nor wider than it
    (Work then, Personal now) can't be kept narrow: the connection goes Off and _differs lists it."""
    from machine import ai_access  # noqa: PLC0415
    row = db.execute('SELECT level,area,expires_at FROM ai_connections WHERE id=?', (ref,)).fetchone()
    if not row or grant['change'] == 'removed':
        return False
    level, area, until, wanted = row[0], row[1], row[2], grant['now']
    if setting == 'level':
        changed = False
        if _narrower(AI_LEVELS, wanted, level):
            ai_access.turn_off(db, ref) if wanted == 'off' else ai_access.change(db, ref, level=wanted)
            changed = True
        if grant.get('until') and until and grant['until'] < until:  # its expiry brought forward
            changed = ai_access.end_by(db, ref, grant['until']) or changed
        return changed
    if setting == 'area' and wanted != area and wanted in ('work', 'personal'):
        if area == 'both':
            ai_access.change(db, ref, area=wanted)
            return True
        if level != 'off':
            ai_access.turn_off(db, ref)
            return True
    return False


def _narrow_security(db, setting, grant):
    """One of the owner's own security settings (security_levels.OWN) moved toward Careful after the snapshot."""
    from machine import security_levels  # noqa: PLC0415
    values = security_levels.OWN.get(setting)
    if not values or grant['change'] == 'removed' or not _narrower((values[1], values[0]), grant['now'], security_levels.pref(db, setting)):
        return False
    security_levels.set_pref(db, setting, grant['now'])
    return True


def _revoke_sharing(db, setting, now, gone):
    """What goes to The Machine team (machine/learning/help_improve.py), turned off or to Ask me first after the
    snapshot. All but auto_personal are on when nothing is stored, so nothing stored is no reason to leave it."""
    from machine import error_feed  # noqa: PLC0415
    from machine.learning import team_learnings  # noqa: PLC0415
    if setting == 'errors':
        if gone or now != 'off' or not error_feed.on(db):
            return False
        error_feed.set_on(db, False)
        return True
    if not _has(db, 'team_learning_prefs'):
        team_learnings.ensure(db)
    held = team_learnings.pref(db, setting)
    if setting.startswith('no_') or setting == 'vote' and now == 'ask':  # a no kept for later, or votes that ask first
        if gone or now not in ('off', 'ask') or held in ('off', now):
            return False
        team_learnings.set_pref(db, setting, now)
        return True
    if not (gone or now == 'off') or held == 'off' or held is None and (gone or setting == 'auto_personal'):
        return False
    team_learnings.set_pref(db, setting, 'off')
    return True


def _revoke(db, config, grant):
    """Apply one revocation from a journal to a restored Machine: True when something changed. Only a removal, a
    switch turned off or a value narrower than the snapshot's is applied: a restore never turns anything on or
    widens it."""
    kind, ref, setting, gone = grant['target_kind'], grant['target_id'], grant['setting'], grant['change'] == 'removed'
    if kind == 'ai_connection' and setting in ('level', 'area') and _has(db, 'ai_connections'):
        return _narrow_ai(db, ref, setting, grant)
    if (kind, ref) == ('machine', 'security'):
        return _narrow_security(db, setting, grant)
    if kind == 'fleet' and setting.startswith(('rule:', 'details:', 'scope:', 'team_graph:')):
        return FLEET  # through the Fleet's own setters, after this connection (_revoke_fleet)
    if (kind, ref) == ('machine', 'learnings'):
        return _revoke_sharing(db, setting, grant['now'], gone)
    off = gone or grant['now'] == 'off'
    if not off:
        return False
    if kind == 'account':
        accounts = config.get('accounts') or []
        account = next((a for a in accounts if isinstance(a, dict) and str(a.get('id')) == ref), None)
        if account is None:
            return False
        if setting == 'connected' and gone:
            accounts.remove(account)
            return True
        if setting in ('signals', 'actions') and account.get(setting) is not False:
            account[setting] = False
            return True
        if setting == 'replies' and gone and account.get('reply_credential'):  # its own reply sign-in taken out
            for key in ('reply_credential', 'reply_admin_id', 'reply_admin_name'):
                account.pop(key, None)
            return True
        return False
    if (kind, ref) == ('machine', 'config'):
        from machine import grant_history  # noqa: PLC0415
        if setting == 'paired' and gone and (config.get('credentials') or {}).get('fleet'):
            from machine.fleet import pairing  # noqa: PLC0415 - unpaired after the snapshot: the same as the owner's own Unpair
            pairing.forget(config, None)
            return True
        if setting in ('gbrain', 'gbrain_work') and isinstance(config.get('gbrain'), dict):
            key = 'on' if setting == 'gbrain' else 'work'
            changed = config['gbrain'].get(key) is not False
            config['gbrain'][key] = False
            return changed
        known, default = grant_history.config_default(setting)
        if not known:
            return False
        if isinstance(default, bool):
            changed = config.get(setting, default) is not False
            config[setting] = False
            return changed
        if gone and setting in config:  # a consent or an owner set or not: removed means not set
            config.pop(setting)
            return True
        return False
    if kind == 'ai_connection' and _has(db, 'ai_connections'):
        if not db.execute('SELECT 1 FROM ai_connections WHERE id=?', (ref,)).fetchone():
            return False
        if gone:
            from machine import ai_access  # noqa: PLC0415
            ai_access.remove(db, ref)
            return True
        from machine import ai_access  # noqa: PLC0415
        row = db.execute('SELECT messages,events FROM ai_connections WHERE id=?', (ref,)).fetchone()
        if setting == 'messages' and row[0]:
            ai_access.change(db, ref, messages=False)
            return True
        if setting == 'events' and row[1]:
            ai_access.change(db, ref, events=[])  # none watched reads as off
            return True
        return False
    if (kind, ref) == ('machine', 'network'):
        return FLEET  # through the Fleet's own setters, after this connection (_revoke_fleet)
    if kind in ('board', 'project') and setting in ('follow_ups', 'follow_ups_auto') and _has(db, 'follow_up_rules'):
        row = db.execute('SELECT settings FROM follow_up_rules WHERE scope=? AND ref=?', (kind, ref)).fetchone()
        found = json.loads(row[0]) if row and row[0] else {}
        key = 'on' if setting == 'follow_ups' else 'auto'
        if isinstance(found, dict) and found.get(key) is True:
            from machine.people import follow_ups  # noqa: PLC0415
            with contextlib.suppress(follow_ups.OwnerError):  # its board or project is gone: nothing left to turn off
                follow_ups.save(db, kind, ref, {**found, key: False}, timeutil.stamp())
                return True
        return False
    return False


FLEET = 'fleet'


class _NoRelay:
    """A restore never talks to the Network: the Fleet is made only for its own setters."""
    def __getattr__(self, name):
        raise BackupError('The Network is not reached during a restore')


def _scope_change(now, newest):
    """What differs between two Fleet list rows (grant_history._read_fleet): 'same', 'lists', 'work_only', or
    'unknown'. Different counts changed plainly; same counts are compared by the keyed fingerprint (grant_history.
    lists_key), which a snapshot carries: a row without one (from before fingerprints) or made with another key (a
    snapshot from before the key) can't tell a swap within a list from no change."""
    def parts(value):
        out = dict(p.partition(':')[::2] for p in str(value).split(','))
        check, _, mac = out.get('lists', '').partition('-')
        return (out.get('only'), out.get('never')), out.get('work_only'), (check, mac) if check and mac else None
    (counts, work, mark), (counts_was, work_was, mark_was) = parts(now), parts(newest)
    if counts != counts_was:
        return 'lists'
    if counts != ('0', '0'):
        if not mark or not mark_was or mark[0] != mark_was[0]:
            return 'unknown'
        if mark != mark_was:
            return 'lists'
    return 'same' if work == work_was else 'work_only'


def _same(held, grant):
    """Whether a setting holds as the journal's row says: True, False, or None when that can't be told (a Fleet
    list's, _scope_change)."""
    newest = None if grant['change'] == 'removed' else grant['now']
    now = (held or {}).get('now')
    if newest is not None and now is not None and str(grant['setting']).startswith('scope:'):
        change = _scope_change(now, newest)
        return None if change == 'unknown' else change == 'same'
    return now == newest


def _revoke_fleet(store, config, grants):
    """The Network switches and Fleet sharing rules the journal says went off, through fleet.Fleet's own setters
    (set_meta, set_rule), before the service first starts. Returns how many changed."""
    from machine.fleet import core as fleet_module  # noqa: PLC0415
    from machine.owner_error import OwnerError  # noqa: PLC0415
    from machine import grant_history  # noqa: PLC0415
    found = fleet_module.Fleet(store.connect, {k: v for k, v in config.items() if k != 'network_keys'}, '', relay=_NoRelay())
    with store.connect() as db:
        now = grant_history.held(db, config)
    done = 0
    for grant in grants:
        ref, setting = grant['target_id'], grant['setting']
        if _same(now.get((grant['target_kind'], ref, setting)), grant) is True:
            continue  # the snapshot holds it as the journal says
        gone, wanted = grant['change'] == 'removed', grant['now']
        if (grant['target_kind'], ref) == ('machine', 'network'):
            network = found.meta('network', {})
            if (gone or wanted == 'off') and isinstance(network, dict) and network.get(setting):
                found.set_meta('network', {**network, setting: False})
                done += 1
            continue
        what, _, rest = setting.partition(':')
        if what == 'team_graph':  # the owner's own switch for one connection's sharing to the Team Graph
            chosen = found.meta('graph_conn:' + ref) or {}
            if (gone or wanted == 'off') and isinstance(chosen, dict) and chosen.get(rest) is not False:
                found.set_meta('graph_conn:' + ref, {**chosen, rest: False})
                done += 1
            continue
        rule_kind, _, member = rest.partition(':')
        if not member:
            continue
        with store.connect() as db:
            held = db.execute('SELECT rule,details FROM fleet_rules WHERE fleet=? AND member_id=? AND kind=?', (ref, member, rule_kind)).fetchone()
        if not held:
            continue  # nothing here wider than the Fleet's own rule: the journal's row of that rule narrows it
        change = {}
        if what == 'rule' and gone and member != fleet_module.ALL:
            change = {'clear': True}  # the exception went: they follow the Fleet's rule again
        elif what == 'rule' and _narrower(RULES, wanted, held[0]):
            change = {'rule': wanted}
        elif what == 'details' and (gone or wanted == 'off') and held[1]:
            change = {'details': False}
        elif what == 'scope' and not gone and held[0] == 'always':
            # an Only about or Never about list changed, or can't be told (_same): it can't be rebuilt, so every
            # answer waits for the owner until they check it (_differs lists it, with no Put back)
            change = {'rule': 'ask'}
        if change:
            with contextlib.suppress(OwnerError, ValueError):  # no longer in that Fleet, or a rule it no longer takes: _differs lists it
                found.set_rule(ref, member, rule_kind, **change)
                done += 1
    return done


def _differs(db, config, grants):
    """Settings a restored Machine still holds otherwise than the journal's newest row says, after what _revoke
    applied (grant_history's own readers): {'kind', 'ref', 'setting', 'now', 'back'}, with `back` the journal's value.
    A setting turned on later is not turned on by a restore, so it is listed too: the owner keeps it as it is or puts
    it back, one by one in Settings (machine/backup/review.py). A connected AI this Machine doesn't have is not listed."""
    from machine import grant_history  # noqa: PLC0415
    now = grant_history.held(db, config)
    out = {}
    for grant in grants:
        key = (grant['target_kind'], grant['target_id'], grant['setting'])
        held = now.get(key)
        newest = None if grant['change'] == 'removed' else grant['now']
        same = _same(held, grant)
        if same is True or (held is None and grant['target_kind'] == 'ai_connection'):
            continue
        only_work = held and newest and key[2].startswith('scope:') and _scope_change(held['now'], newest) == 'work_only'
        out[key] = {'kind': key[0], 'ref': key[1], 'setting': key[2], 'now': (held or {}).get('now'), 'back': newest,
                    **({'unknown': True} if same is None else {}), **({'work_only': True} if only_work else {})}
    return list(out.values())


def _lists(found, config, message_key=None):
    """The journal's keyed lists and the key that reads them, or (None, None): an older journal, none at all, a
    Machine without a message key, or a key that isn't the one they were made with."""
    lists = found.get('lists') if isinstance(found.get('lists'), dict) else None
    key = _journal_key(config.get('database'), message_key) if lists else None
    if not key or not hmac.compare_digest(str(lists.get('check') or ''), _fp(key, 'check', '')):
        return None, None
    return lists, key


def _departed(store, config_path, config, lists, key):
    """Connections the snapshot has and the journal's Machine no longer had leave config.json (a removal of any kind,
    also one whose grant history went with it). Where their messages went too (a Work Fleet removal), they go again
    through work_removal's own replay, with the Work Fleets the journal says were left: only those, never one
    whose rows are merely missing. Returns how many connections went."""
    if not lists or not isinstance(lists.get('accounts'), list) or not isinstance(lists.get('kept'), list):
        return 0
    there, kept, gone = set(lists['accounts']), set(lists['kept']), set(lists.get('left') or [])
    removed = [a for a in config.get('accounts') or [] if isinstance(a, dict) and a.get('id') and _fp(key, 'account', str(a['id'])) not in there]
    with store.connect() as db:
        stored = [r[0] for r in db.execute('SELECT DISTINCT account_id FROM events')] if _has(db, 'events') else []
        fleets = _fleet_ids(db) if _has(db, 'fleet_meta') else None
        # a connection whose own data the owner deleted goes by its own rule (_data_gone), which touches nothing of another's; one that
        # read on under the same id after that, and then left with its Work Fleet, still goes with the Fleet
        own = {i for i, at in _gone_by(lists, key).items() if i in stored and not _newer(db, i, at)}
    data = sorted({i for i in [*(str(a['id']) for a in removed), *stored] if _fp(key, 'account', i) not in there | kept} - own)
    left = [f for f in fleets or [] if _fp(key, 'fleet', f) in gone]
    if left:  # out of the directory the snapshot holds, as the Network's next one says too, through the Fleet's own setter
        from machine.fleet import core as fleet_module  # noqa: PLC0415
        found_fleet = fleet_module.Fleet(store.connect, {k: v for k, v in config.items() if k != 'network_keys'}, '', relay=_NoRelay())
        directory = found_fleet.meta('directory', {'fleets': []})
        directory['fleets'] = [f for f in directory.get('fleets') or [] if not (isinstance(f, dict) and f.get('id') in left)]
        found_fleet.set_meta('directory', directory)
    import onboarding  # noqa: PLC0415
    if removed:  # saved before what they brought in goes, as work_removal.remove does: their grant history goes with it
        config['accounts'] = [a for a in config.get('accounts') or [] if a not in removed]
        onboarding.save(config_path, config, by='admin' if data else 'owner')
    if data or left:
        from machine import work_removal  # noqa: PLC0415
        work_removal.replay(config, [a for a in removed if str(a['id']) in data], data, store, left)
        onboarding.save(config_path, config, by='admin')  # their own sign-ins are out of it now
    return len(removed)


def _gone_by(lists, key):
    """{account: when} of the connections whose data the owner deleted (note_data_gone)."""
    if not lists or not isinstance(lists.get('gone'), str):
        return {}
    try:
        found = json.loads(message_seal.Sealer(key).open(base64.b64decode(lists['gone'])))
    except (ValueError, TypeError, message_seal.SealError):
        return {}
    return {g[0]: g[1] for g in found if isinstance(g, list) and len(g) == 2 and all(isinstance(v, str) for v in g)} if isinstance(found, list) else {}


def _newer(db, account, at):
    """Whether it read on after that, under the same id."""
    return bool(db.execute('SELECT 1 FROM events WHERE account_id=? AND ingested_at>? LIMIT 1', (account, at)).fetchone())


def _data_gone(store, config, lists, key, snapshot, workspace=None):
    """What a connection brought in until its data was deleted goes again (machine/connection_data.py), with the chats its mirror
    kept, and this Machine keeps that it was deleted, for its own journals. snapshot: config.json as the backup had it. Returns how
    many connections had something here."""
    gone = _gone_by(lists, key)
    if not gone:
        return 0
    from machine import connection_data  # noqa: PLC0415
    from machine.fleet import left_accounts  # noqa: PLC0415
    note_data_gone(config['database'], gone, make=True)
    known = [a for a in (*left_accounts.everyone(snapshot), *(snapshot.get('accounts') or [])) if isinstance(a, dict)]
    here = {a.get('id') for a in config.get('accounts') or [] if isinstance(a, dict)}
    done = 0
    for account, at in sorted(gone.items()):
        with store.connect() as db:
            stored = _has(db, 'events') and db.execute('SELECT 1 FROM events WHERE account_id=? LIMIT 1', (account,)).fetchone()
            newer = bool(stored) and _newer(db, account, at)
        if stored:
            connection_data.delete(store, config, [account], before=at, workspace=workspace)
        chats = 0
        if not newer and account not in here:
            stores = {str(a['store']): a for a in known if a.get('id') == account and a.get('store') and a.get('service')}
            chats = connection_data.forget_chats(config, stores.values())
            left_accounts.drop(config, [account])
        done += bool(stored or chats)
    return done


def _exclusions(config, lists, key):
    """Exclusion rules the journal's Machine had and the snapshot lacks are added back. One the snapshot has and the
    journal doesn't stays: a restore never lets more in. Returns how many rules were added."""
    if not lists or not isinstance(lists.get('exclusions'), str):
        return 0
    try:
        found = json.loads(message_seal.Sealer(key).open(base64.b64decode(lists['exclusions'])))
    except (ValueError, TypeError, message_seal.SealError):
        return 0
    rules = found.get('accounts') if isinstance(found, dict) and isinstance(found.get('accounts'), dict) else {}
    added = 0
    for account in config.get('accounts') or []:
        wanted = rules.get(_fp(key, 'account', str(account.get('id')))) if isinstance(account, dict) and account.get('id') else None
        for name in ACCOUNT_EXCLUSIONS if isinstance(wanted, dict) else ():
            more = [r for r in wanted.get(name) or [] if r not in (account.get(name) or [])]
            if more:
                account[name] = [*(account.get(name) or []), *more]
                added += len(more)
    if isinstance(found.get('subjects'), list):
        from machine.sources import exclusions  # noqa: PLC0415
        have = config.get('excluded_email_subjects', exclusions.DEFAULT_EXCLUDED_EMAIL_SUBJECTS)
        more = [s for s in found['subjects'] if isinstance(s, str) and s not in have]
        if more:
            config['excluded_email_subjects'] = [*have, *more]
            added += len(more)
    return added


def apply_journal(store, config_path, found, workspace=None, message_key=None):
    """A restored Machine, before its first start: what the journal says was deleted or revoked is deleted or
    revoked here too, through the same code as the owner's own Delete permanently, Forget, a deletion at the
    source and Remove. Browsers' pairings end (a token ended after the snapshot never comes back): they pair again.
    Returns counts, and the revocations no code here can apply (`not_applied`: kinds only).
    message_key: the key the journal's lists were keyed with (_journal_key), when it isn't this database's own."""
    from machine.app import graph_actions  # noqa: PLC0415 - the app's own deletion
    from machine.store import core, events as event_store  # noqa: PLC0415
    from machine import grant_history  # noqa: PLC0415
    import onboarding  # noqa: PLC0415
    config_path = Path(config_path)
    config = json.loads(config_path.read_text())
    before = copy.deepcopy(config)
    done = {'people': 0, 'facts': 0, 'events': 0, 'connections': 0, 'exclusions': 0, 'revoked': 0, 'browsers': 0, 'not_applied': []}
    salt = found.get('salt')
    with store.connect() as db:
        from machine import forgotten_people  # noqa: PLC0415
        if found.get('people') and salt and _has(db, 'forgotten_salt'):
            if not forgotten_people.restore(db, salt, found['people'], found.get('at') or ''):
                done['not_applied'].append('people')  # one key per Machine: only another Machine's journal differs
        gone = forgotten_people.check(db)
        if _has(db, 'chat_groups'):  # a member list keeps someone the Graph may not know yet: by the hashes alone
            from machine.sources import chat_groups  # noqa: PLC0415
            chat_groups.forget(db, gone)
        people = []
        for node_id, info in db.execute("SELECT id,info FROM graph_nodes WHERE kind='person'").fetchall() if _has(db, 'graph_nodes') else ():
            with contextlib.suppress(ValueError, TypeError):
                ids = {node_id, *map(str, (json.loads(info or '{}').get('identifiers') or ()))}
                if any(gone(i) for i in ids):
                    people.append(node_id)
        removed = set(found.get('facts') or ())
        facts = [r[0] for r in db.execute('SELECT id FROM facts WHERE removed_at IS NULL')] if removed and _has(db, 'facts') else []
        deleted = set(found.get('events') or ())
        events = [(r[0], r[1]) for r in db.execute('SELECT account_id,source_id FROM events WHERE deleted=0')
                  if salt and _digest(salt, r[0], r[1]) in deleted] if deleted and _has(db, 'events') else []
    if found.get('people'):
        graph_actions.group_asks_gone(config)  # nor a Telegram mirror's group answer from the snapshot
    for node_id in people:
        with contextlib.suppress(ValueError):  # gone already with someone deleted before it
            graph_actions.delete_person_everywhere(store, config, node_id, workspace)
            done['people'] += 1
    for fact_id in facts:
        if fact_id in removed:
            store.forget_fact(fact_id)
            done['facts'] += 1
    for account, source_id in events:
        with store.connect() as db:
            event, state = event_store.tombstone(db, account, source_id), core.checkpoint(db, account)
        if event:
            store.commit_page(account, state, [event], record_sync=False)
            done['events'] += 1
    with store.connect() as db:
        if _has(db, 'browser_devices'):
            from machine.sources import browser_history  # noqa: PLC0415
            done['browsers'] = browser_history.revoke(store, why='restored', db=db)
        if _has(db, 'linkedin_sequences') or _has(db, 'linkedin_welcome'):  # what they sent or the owner changed after the snapshot
            import linkedin_sequences  # noqa: PLC0415 - isn't known here: only a fresh Approve starts one again
            linkedin_sequences.withdraw(db)
    lists, key = _lists(found, config, message_key)
    if found.get('lists') and not lists:
        done['not_applied'].append('connections')  # made with another key: what went after the snapshot can't be told
    done['connections'] = _departed(store, config_path, config, lists, key)
    done['data_gone'] = _data_gone(store, config, lists, key, before, workspace)
    done['exclusions'] = _exclusions(config, lists, key)
    fleet_grants = []
    with store.connect() as db:
        for grant in found.get('grants') or []:
            changed = _revoke(db, config, grant)
            if changed == FLEET:
                fleet_grants.append(grant)
            else:
                done['revoked'] += changed
        grant_history.note_restore(db, config)
    if fleet_grants and _has_tables(store, 'fleet_meta'):
        done['revoked'] += _revoke_fleet(store, config, fleet_grants)
    with store.connect() as db:
        kept = _differs(db, config, found.get('grants') or [])
    done['not_applied'] += [f"{i['kind']}:{i['setting'].partition(':')[0]}" for i in kept]
    from machine.backup import review as backup_review  # noqa: PLC0415
    backup_review.add(config['database'], kept, 'kept', found.get('at') or '')
    if config != before:
        onboarding.save(config_path, config)
    done['not_applied'] = sorted(set(done['not_applied']))
    return done


def _read_journal(read):
    """A journal as read(): (journal, None) when it is whole; (the parts of it that can be trusted, 'it is incomplete')
    when a list is missing or of the wrong kind, or deletions come without the key that matches them; (None, why) when
    it isn't there, can't be read or comes from a newer version than this one."""
    try:
        found = json.loads(read())
    except (OSError, ValueError, BackupError):
        return None, 'it could not be read'
    if not isinstance(found, dict) or not isinstance(found.get('format'), int) or found['format'] < 1:
        return None, 'it could not be read'
    if found['format'] > FORMAT:
        return None, 'it was made by a newer version of The Machine: update The Machine first, then restore again'
    salt = found.get('salt')
    salt = salt if isinstance(salt, str) and len(salt) == 64 and all(c in '0123456789abcdef' for c in salt) else None
    kept = {'format': found['format'], 'at': found.get('at') if isinstance(found.get('at'), str) else '', 'salt': salt}
    def entries(name, fits):  # only entries of the right kind: one that isn't makes the journal incomplete
        return [e for e in found[name] if fits(e)] if isinstance(found.get(name), list) else None
    for name in ('people', 'events') if salt else ():  # digests: they match only with the key they were made with
        kept[name] = entries(name, lambda e: isinstance(e, str))
    kept['facts'] = entries('facts', lambda e: isinstance(e, int) and not isinstance(e, bool))
    kept['grants'] = entries('grants', lambda g: isinstance(g, dict) and all(
        isinstance(g.get(k), str) for k in ('target_kind', 'setting', 'change')) and isinstance(g.get('target_id'), (str, int)) and isinstance(g.get('now'), (str, type(None))))
    if isinstance(found.get('lists'), dict):
        kept['lists'] = found['lists']
    whole = (kept['at'] and all(kept.get(k) is not None and len(kept[k]) == len(found[k])
                                for k in ('facts', 'grants', *(('people', 'events') if salt else ())))
             and ('lists' not in found or 'lists' in kept)
             and (salt or (found.get('salt') is None and not found.get('people') and not found.get('events'))))
    return (found, None) if whole else ({k: v for k, v in kept.items() if v is not None}, 'it is incomplete')


def _snapshot_salt(tree, meta):
    """The forgotten-people key in the snapshot's own database (None before its first deletion): a journal of this
    Machine has the same one."""
    return _salt_in(tree / 'copies' / 'data' / Path(meta.get('database') or 'events.sqlite').name)


def _version_in(tree, meta):
    """The schema version of the snapshot's main database (0 when it can't be told)."""
    path = tree / 'copies' / 'data' / Path(meta.get('database') or 'events.sqlite').name
    try:
        with contextlib.closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True)) as db:
            return schema_version.version(db)
    except sqlite3.Error:
        return 0


def _salt_in(path):
    """The forgotten-people key in the database at `path`, read only, or None."""
    from machine import forgotten_people  # noqa: PLC0415
    try:
        with contextlib.closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True)) as db:
            return forgotten_people.salt(db) if _has(db, 'forgotten_salt') else None
    except sqlite3.Error:
        return None


def _untrusted(found, meta, salt):
    """Why a journal that reads can't be fully trusted for this snapshot, and what of it can, or (found, None):
    older than the snapshot (its deletions and narrowings still hold, but which connections went since it can't tell:
    its lists go), or another Machine's (another forgotten-people key: nothing of it is about this Machine)."""
    if salt and found.get('salt') and not hmac.compare_digest(salt, found['salt']):
        return None, 'it belongs to another Machine'
    if (found.get('at') or '') < (meta.get('created_at') or ''):
        return {k: v for k, v in found.items() if k != 'lists'}, 'it is older than the snapshot'
    return found, None


def _sealed_with(restic, source, work, recovery_key, earlier_key):
    """The message key sealed with the recovery key next to a journal in the repository (source: its snapshot and
    the journal's path in it), and why not when there is none. A restore gives the new install a key of its own, which
    keys the lists of the journals it sends: each carries that key sealed, the way a snapshot does."""
    try:
        snap, name = source
        sealed = restic.dump(snap['id'], snap['paths'][0] + name.replace('journal.json', message_seal.RECOVERY_NAME))
    except (BackupError, OSError, KeyError, IndexError, TypeError):
        return None, ('it was sent by an older version of The Machine, without the key its list of the connections '
                      'removed since needs')
    try:
        _write_private(work / 'journal.recovery', sealed)
        return _open_key(work / 'journal.recovery', recovery_key, earlier_key), None
    except (BackupError, message_seal.SealError, OSError):
        return None, "its list of the connections removed since can't be opened with this recovery key"


class JournalError(BackupError):
    """A restore stopped before anything was put in place: what was deleted or taken back after the snapshot can't be
    known for sure (backup.restore)."""


# The owner's own switches that share or answer for them, which a restricted restore turns off (security_levels.OWN)
RESTRICT_PREFS = ('meet_asks', 'people_lookup', 'help_topics', 'learnings')


def restrict(store, config_path):
    """A restored Machine with no journal it can read: what the owner took away after the snapshot is unknown, so what
    acts or shares for them without asking waits for them, through the same setters as Settings: connected AIs Off,
    Send without asking off for follow-ups, all that goes to The Machine team off (machine/learning/help_improve.py), a
    Fleet's questions answered by themselves (Always) asked first, or Never where a question takes no Ask me first (one that follows the Team Graph held there:
    security_levels.hold_for_restore), sharing to the Team Graph per connection, the Network's Find and Discoverable,
    Work in the second brain, and the owner's sharing switches (RESTRICT_PREFS) off. Nothing is deleted (a teammate's
    exception stays, keep=True) and nothing else changes (Do it, its tools, coding agents and self-fix stay as they
    were: never tightened). Returns what it restricted, each with its
    value before ({'kind', 'ref', 'setting', 'now', 'back'}), which Settings lists to keep or put back (machine/backup/review.py)."""
    from machine import ai_access, error_feed  # noqa: PLC0415
    from machine.backup import review as backup_review  # noqa: PLC0415
    from machine.fleet import core as fleet_module  # noqa: PLC0415
    from machine.people import follow_ups  # noqa: PLC0415
    from machine.learning import team_learnings  # noqa: PLC0415
    from machine.owner_error import OwnerError  # noqa: PLC0415
    config = json.loads(Path(config_path).read_text())
    out = []
    with store.connect() as db:
        for ref, level in db.execute("SELECT id,level FROM ai_connections WHERE level!='off'").fetchall() if _has(db, 'ai_connections') else ():
            ai_access.change(db, ref, level='off')  # its tokens stay, unusable while Off: Put back needs no new sign-in
            out.append({'kind': 'ai_connection', 'ref': ref, 'setting': 'level', 'now': 'off', 'back': level})
        for scope, ref, raw in db.execute('SELECT scope,ref,settings FROM follow_up_rules').fetchall() if _has(db, 'follow_up_rules') else ():
            with contextlib.suppress(ValueError, TypeError):
                settings = json.loads(raw or '{}')
                if isinstance(settings, dict) and settings.get('auto') is True:
                    with contextlib.suppress(follow_ups.OwnerError):  # its board or project is gone
                        follow_ups.save(db, scope, ref, {**settings, 'auto': False}, timeutil.stamp())
                        out.append({'kind': scope, 'ref': str(ref), 'setting': 'follow_ups_auto', 'now': 'off', 'back': 'on'})
        team_learnings.ensure(db)
        for key, unset in (('auto', 'on'), ('auto_personal', 'off'), ('vote', 'on')):  # on when nothing is stored
            was = team_learnings.pref(db, key, unset)
            if was != 'off':
                team_learnings.set_pref(db, key, 'off')
                out.append({'kind': 'machine', 'ref': 'learnings', 'setting': key, 'now': 'off', 'back': was})
        if error_feed.on(db):
            error_feed.set_pref(db, 'on', 'off')  # what waits stays, held while off
            out.append({'kind': 'machine', 'ref': 'learnings', 'setting': 'errors', 'now': 'off', 'back': 'on'})
        from machine import security_levels  # noqa: PLC0415
        for key in RESTRICT_PREFS:
            was = security_levels.pref(db, key)
            if was not in (None, 'off'):
                security_levels.set_pref(db, key, 'off', keep=True)  # Help's topics wait, not deleted
                out.append({'kind': 'machine', 'ref': 'security', 'setting': key, 'now': 'off', 'back': was})
    brain = config.get('gbrain') if isinstance(config.get('gbrain'), dict) else {}
    if brain.get('work') is True:  # Work in the second brain
        import onboarding  # noqa: PLC0415
        saved = onboarding.load(config_path)
        saved['gbrain'] = {**saved['gbrain'], 'work': False}
        onboarding.save(config_path, saved)
        out.append({'kind': 'machine', 'ref': 'config', 'setting': 'gbrain_work', 'now': 'off', 'back': 'on'})
    if _has_tables(store, 'fleet_meta'):
        found = fleet_module.Fleet(store.connect, {k: v for k, v in config.items() if k != 'network_keys'}, '', relay=_NoRelay())
        network = found.meta('network', {})
        for key in ('find', 'discoverable') if isinstance(network, dict) else ():
            if network.get(key):
                network = {**network, key: False}
                found.set_meta('network', network)
                out.append({'kind': 'machine', 'ref': 'network', 'setting': key, 'now': 'off', 'back': 'on'})
        for ref in found.fleets():
            # as Settings sees each one: a company Work connection with no entry is on too; what the Fleet requires stays
            for conn in found.graph_connections(ref):
                if conn['on'] and not conn['required']:
                    chosen = found.meta('graph_conn:' + ref)
                    found.set_meta('graph_conn:' + ref, {**(chosen if isinstance(chosen, dict) else {}), conn['id']: False})
                    out.append({'kind': 'fleet', 'ref': ref, 'setting': f"team_graph:{conn['id']}", 'now': 'off', 'back': 'on'})
    if _has_tables(store, 'fleet_rules') and _has_tables(store, 'fleet_meta'):
        found = fleet_module.Fleet(store.connect, {k: v for k, v in config.items() if k != 'network_keys'}, '', relay=_NoRelay())
        with store.connect() as db:
            always = [(ref, fleet_module.ALL, kind) for ref in found.fleets() for kind in fleet_module.RULE_KINDS.get(found.kind_of(ref), ())
                      if found.rule(db, ref, fleet_module.ALL, kind, raw=True)[0] == 'always']
            always += [tuple(r) for r in db.execute("SELECT fleet,member_id,kind FROM fleet_rules WHERE rule='always' AND member_id!=?", (fleet_module.ALL,))]
        for ref, member, kind in always:
            held = member == fleet_module.ALL and found.follows_graph(ref, kind)
            if held:  # Always or Never only while it follows the Team Graph: held at Ask me first
                security_levels.hold_for_restore(found, ref, kind)
            for rule in ('ask', 'never'):  # one that takes no Ask me first at all (brief facts, a teammate's own) goes to Never
                try:
                    found.set_rule(ref, member, kind, rule=rule, keep=True)  # a teammate's exception stays as it is
                except (OwnerError, ValueError):
                    continue
                if held:
                    security_levels.hold_for_restore(found, ref, kind, setting=False)
                out.append({'kind': 'fleet', 'ref': ref, 'setting': f'rule:{kind}:{member}', 'now': rule, 'back': 'always'})
                break
    backup_review.add(config['database'], out, 'restricted', timeutil.stamp())
    return out


# ------------------------------------------------------------------ making a snapshot

def _farm_entry(source, target):
    """The file at `target` in the folder a snapshot is put together in: a hard link (no copy, no space) where it can
    be, else a copy. Returns whether it is a copy (copies are shredded after)."""
    target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    try:
        os.link(source, target)
        return False
    except OSError:
        target.unlink(missing_ok=True)  # a link there already is a live file: never written through
        portable.copy_file(source, target)
        return True


def to_copy(items, place):
    """The bytes putting `items` (moving.plan) together in `place` really writes: every database, and what is on another
    file system, where no hard link can be. A sparse file's holes take none."""
    from machine.export import moving  # noqa: PLC0415
    device, total = os.stat(place).st_dev, 0
    for kind, path, _ in items:
        with contextlib.suppress(OSError):  # gone or closed by now: stage() skips or names it
            found = path.stat()
            if found.st_dev != device or kind not in ('file', 'secret') or (kind == 'secret' and moving.is_db(path)):
                total += portable.allocated(found)
    return total


def growth(database, items):
    """About how much the repository grows tonight: what the last night stored, or all of it the first time."""
    last = load_state(database).get(NIGHTLY) or {}
    known = last.get('stored') or last.get('added')
    if known:
        return known
    total = 0
    for _, path, _ in items:
        with contextlib.suppress(OSError):
            total += portable.allocated(path.stat())
    return total


def _room(config, database, items, place):
    """NoRoom when the copies, and what the repository grows by when it is a folder on this computer, don't fit. Returns
    (what the run needs free on this disk, what has to stay free of it once everything is copied)."""
    grows, keep = growth(database, items) * ROOM, SPARE
    repository = Path(settings(config)['repository'])
    if repository.is_dir():
        if repository.stat().st_dev == place.stat().st_dev:
            keep += grows
        elif shutil.disk_usage(repository).free < grows + SPARE:
            raise NoRoom(_gb(grows + SPARE))
    needs = to_copy(items, place) * ROOM + keep
    if shutil.disk_usage(place).free < needs:
        raise NoRoom(_gb(needs))
    return needs, keep


def _gb(size):
    return f'{math.ceil(size / (1 << 30) * 10) / 10} GB'


def _clear(place):
    """_clear_here in a program of its own (machine/backup/apart.py); here when that one fails: no copy may stay."""
    if not place.is_dir():
        return
    try:
        apart.run('clear', str(place))
    except apart.Failed:
        _clear_here(place)


def _clear_here(place):
    """The folder a snapshot is put together in, emptied: the links only unlinked (shredding one would overwrite the
    live file), the copies shredded."""
    place = Path(place)
    with contextlib.suppress(FileNotFoundError):
        shutil.rmtree(place / 'export')
    for name in ('copies', 'meta'):
        portable.shred_tree(place / name, at_once=True)


def clear_leftover(config):
    """What a run that was killed half way left (the service restarted, a power cut) goes: the snapshot's folder, as
    _clear does, a before-change copy's and the restore check's. Run when the service starts. Nothing while a run of ours is busy, here or in another
    process (_alone). Returns whether something went; never raises."""
    try:
        place = folder(config['database'])
        left = [p for p in (place / 'snapshot', place / 'before-change', *place.glob('check-*')) if p.is_dir()]
        if not left:
            return False
        with open(place / LOCK_NAME, 'w') as handle:
            portable.lock(handle, blocking=False)
            try:
                _clear(place / 'snapshot')
                for path in left:
                    portable.shred_tree(path)
            finally:
                portable.unlock(handle)
        return True
    except BlockingIOError:
        return False
    except Exception as error:  # noqa: BLE001 - the next run clears it
        LOG.error('backup leftover error=%s', type(error).__name__)
        return False


def _piece(folder, n):
    return folder / f'{n // 1000:06d}' / f'{n % 1000:03d}'


def _cut(path):
    """A staged database as a folder of PIECE-sized files in its place. A database changes in small spots all over the
    file; restic stores again every chunk (about a megabyte) with one such spot in it, but only the piece when each is a
    file of its own. From the end, each part zeroed and given back once it is cut: no room for a second copy is needed."""
    folder = path.with_name(path.name + '.pieces')
    folder.mkdir(mode=0o700)
    step = 1000 * PIECE
    with open(path, 'r+b') as data:
        size = os.fstat(data.fileno()).st_size
        for start in range((size - 1) // step * step, -1, -step):
            _piece(folder, start // PIECE).parent.mkdir(mode=0o700)
            data.seek(start)
            for n in range(start // PIECE, (min(start + step, size) + PIECE - 1) // PIECE):
                _piece(folder, n).write_bytes(data.read(PIECE))
            data.seek(start)
            data.write(bytes(min(step, size - start)))
            data.flush()
            os.fsync(data.fileno())
            data.truncate(start)
    path.unlink()
    return size


def _join(copies, cut):
    """The databases a restored snapshot has in pieces (backup.json's `cut`: name and size) made whole again."""
    for entry, size in cut.items():
        path = copies / entry
        folder = path.with_name(path.name + '.pieces')
        try:
            with open(path, 'xb') as out:
                for n in range((size + PIECE - 1) // PIECE):
                    out.write(_piece(folder, n).read_bytes())
                    _piece(folder, n).unlink()
                whole = out.tell() == size
        except FileNotFoundError:
            whole = False
        if not whole:
            raise BackupError('A database in this snapshot is not complete')
        shutil.rmtree(folder)


def stage(config_path, place, now, workspace=None, openclaw_home=None, home=None):
    """Put a snapshot together in `place`: export/ as a full export lays it out (hard links), copies/ the databases
    (consistent copies, still sealed) and any file that could not be linked, meta/ what a restore needs (backup.json,
    the journal, the message key sealed with the recovery key). An ordinary file gone since it was listed is skipped;
    one that can't be read is named in backup.json's `unreadable`. NoRoom, before anything is copied, when it doesn't fit
    on the disk. Returns backup.json's content."""
    from machine.export import moving  # noqa: PLC0415
    from machine.main import Store  # noqa: PLC0415
    config_path = Path(config_path).expanduser()
    config = json.loads(config_path.read_text())
    database = Path(config['database']).expanduser()
    given = [str(p) if p else None for p in (workspace, openclaw_home, home)]
    laid = apart.run('lay_out', str(config_path), str(place), *given)
    store = Store(database)
    with store.connect() as db:
        found = journal(db, now, config)
    (place / 'meta' / 'journal.json').write_text(json.dumps(found))
    if message_seal.recovery_path(database).is_file():
        shutil.copyfile(message_seal.recovery_path(database), place / 'meta' / message_seal.RECOVERY_NAME)
    meta = {'format': FORMAT, 'created_at': now.isoformat(timespec='seconds'), 'data_dir': str(config_path.parent), 'unreadable': laid['unreadable'],
            'workspace_dir': str(moving._workspace(workspace)), 'database': str(database), 'entries': laid['entries'], 'cut': laid['cut'],
            'telegram': moving.telegram(openclaw_home), 'reconnect': moving.reconnect(config, True),
            'protected': message_seal.state(database)[0] is True, 'journal': journal_digest(found)}
    (place / 'meta' / 'backup.json').write_text(json.dumps(meta, indent=1))
    return meta


def _lay_out(config_path, place, workspace=None, openclaw_home=None, home=None):
    """stage()'s export/ and copies/, all of its work that grows with the files there are; meta/ made, empty. Returns how
    many entries, which files were unreadable and which databases were cut, with their size."""
    from machine.export import moving  # noqa: PLC0415
    from machine.export import home as elsewhere  # noqa: PLC0415
    place = Path(place)
    config = json.loads(Path(config_path).read_text())
    database = Path(config['database']).expanduser()
    _clear_here(place)
    for name in ('export', 'copies', 'meta'):
        (place / name).mkdir(mode=0o700, parents=True, exist_ok=True)
    entries, unreadable, cut = 0, [], {}
    items = moving.plan(config_path, workspace, openclaw_home, home=home, unreadable=unreadable)
    needs, keep = _room(config, database, items, place)
    for kind, path, entry in items:
        if shutil.disk_usage(place).free < to_copy([(kind, path, entry)], place) + keep:  # something else filled the disk meanwhile
            raise NoRoom(_gb(needs))
        if not moving.reachable(kind, path, entry, unreadable):
            continue
        if kind in ('db', 'store-db') or (kind == 'secret' and moving.is_db(path)):  # a key's database too (signal-keys/)
            chat_mirrors.scrubbed_copy(path, place / 'copies' / 'db.tmp')  # group asks: a passing cache, never kept
            (place / 'copies' / entry).parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            os.replace(place / 'copies' / 'db.tmp', place / 'copies' / entry)
        elif kind == 'openclaw-db':
            (place / 'copies' / entry).parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            elsewhere.copy_db(path, place / 'copies' / entry, True)
        else:
            try:
                copied = _farm_entry(path, place / 'export' / entry)
            except FileNotFoundError:
                if entry in moving.CONFIGS or path.exists():
                    raise
                portable.shred(place / 'export' / entry)  # gone just now, maybe with a copy half made
                continue
            if copied:
                (place / 'copies' / entry).parent.mkdir(mode=0o700, parents=True, exist_ok=True)
                os.replace(place / 'export' / entry, place / 'copies' / entry)
        copy = place / 'copies' / entry
        if kind != 'file' and copy.is_file() and copy.stat().st_size >= CUT_FROM:
            cut[entry] = _cut(copy)
        entries += 1
    return {'entries': entries, 'unreadable': unreadable, 'cut': cut}


def _export(config_path, out, passphrase, keys, source, paths):
    """moving.export, as the service has it done: (where the export is, its manifest)."""
    from machine.export import moving  # noqa: PLC0415
    path, manifest = moving.export(config_path, out, passphrase=passphrase, keys=keys, source=source, **paths)
    return str(path), manifest


APART = {'lay_out': _lay_out, 'clear': _clear_here, 'export': _export}  # what machine/backup/apart.py runs in a program of its own


def before_change_copies(database, live=()):
    """Copies of a database or config.json made before a change (retention.py's own rule), newest first."""
    import retention  # noqa: PLC0415
    data = Path(database).expanduser().parent
    found = []
    for path in retention.backup_copies(data, [database, *live], configs=True):
        with contextlib.suppress(FileNotFoundError):  # gone just now
            if retention.before_change(path, data):
                found.append((path.stat().st_mtime, path))
    return [path for _, path in sorted(found, key=lambda pair: pair[0], reverse=True)]


def snapshot_before_change(restic, database, now, live=()):
    """Each copy made before a change becomes a snapshot of its own (tagged with its kind); on the disk only the
    newest of each kind stays, the others go once their snapshot is made. A Telegram mirror's copy goes through the
    same SQLite copy and scrub as the nightly one (chat_mirrors.scrubbed_copy), under its own name. Returns how many
    were taken."""
    import retention  # noqa: PLC0415
    taken, kept = 0, set()
    for path in before_change_copies(database, live):
        kind = retention._kind(path)
        if chat_mirrors.is_mirror_db(path):
            scrubbed = folder(database) / 'before-change'
            portable.shred_tree(scrubbed)
            scrubbed.mkdir(mode=0o700, parents=True)
            try:
                chat_mirrors.scrubbed_copy(path, scrubbed / path.name)
                restic.backup([scrubbed / path.name], [BEFORE, 'of:' + kind])
            finally:
                portable.shred_tree(scrubbed)
        else:
            restic.backup([path], [BEFORE, 'of:' + kind])
        taken += 1
        if kind in kept:
            for item in [path] + [path.with_name(path.name + end) for end in retention.COMPANIONS]:
                with contextlib.suppress(FileNotFoundError):
                    item.unlink()
        kept.add(kind)
    return taken


def nightly(config_path, now, restic=None, workspace=None, openclaw_home=None, home=None):
    """Tonight's backup: before-change copies, then the snapshot, then restic's keep policy. Returns the run."""
    config_path = Path(config_path).expanduser()
    config = json.loads(config_path.read_text())
    database = Path(config['database']).expanduser()
    restic = restic or restic_for(database, config)
    with RUNNING, _alone(database, restic):
        return _nightly(config_path, database, now, restic, workspace, openclaw_home, home)


def _nightly(config_path, database, now, restic, workspace, openclaw_home, home):
    place = folder(database)
    try:
        before = snapshot_before_change(restic, database, now)
        meta = stage(config_path, place / 'snapshot', now, workspace, openclaw_home, home)
        made = restic.backup([place / 'snapshot'], [NIGHTLY])
        # noted before the copies are cleared, which takes a while: a restart meanwhile doesn't lose the night
        run = _note(database, NIGHTLY, True, now, snapshot=(made['id'] or '')[:12], bytes=made['bytes'], added=made['added'],
                    stored=made.get('stored'), before_change=before, unreadable=len(meta['unreadable']))
        if (load_state(database).get(JOURNAL) or {}).get('digest') != meta['journal']:  # the snapshot carries the newest journal: no separate push needed for it
            _note(database, JOURNAL, True, now, digest=meta['journal'], snapshot=(made['id'] or '')[:12])
    except Exception as error:  # noqa: BLE001 - whatever it was: noted, so the next try waits
        run = _note(database, NIGHTLY, False, now, error=str(error) if isinstance(error, (BackupError, apart.Failed)) else type(error).__name__,
                    **({'needs': error.needs} if isinstance(error, NoRoom) else {}))
    finally:
        _clear(place / 'snapshot')
        with contextlib.suppress(OSError):
            (place / 'snapshot').rmdir()
    if run['ok'] or run.get('needs'):  # after the snapshot is noted: a clean-up that fails neither hides it nor makes another one
        _clean_up(database, now, restic, full=not run['ok'])
    return run


def _clean_up(database, now, restic, full=False):
    """The keep policy, and once a week the data no snapshot needs any more. `full`: tonight's didn't fit, so what can
    go without writing anything goes now, for the next try."""
    last = (load_state(database).get('clean-up') or {}).get('at')
    try:
        restic.forget(NIGHTLY, *POLICY)
        restic.forget(BEFORE, '--keep-last', str(KEEP_BEFORE), group_by='tags')
        if full:
            restic.prune(repack='0')
        elif not last or _since(now, last) >= dt.timedelta(days=PRUNE_DAYS):
            restic.prune()
            _note(database, 'clean-up', True, now)
    except BackupError as error:
        _note(database, 'clean-up', False, now, error=str(error))


def push_journal(config_path, now, restic=None):
    """The journal, when it changed since the last one the repository has: a small snapshot of its own. Returns the
    run, or None when nothing changed."""
    from machine.main import Store  # noqa: PLC0415
    config = json.loads(Path(config_path).expanduser().read_text())
    database = Path(config['database']).expanduser()
    with Store(database).connect() as db:
        found = journal(db, now, config)
    digest = journal_digest(found)
    if (load_state(database).get(JOURNAL) or {}).get('digest') == digest:
        return None
    restic = restic or restic_for(database, config)
    place = folder(database) / 'journal'
    with _alone(database, restic):
        try:
            _write_private(place / 'journal.json', json.dumps(found))
            sealed = message_seal.recovery_path(database)  # what keyed its lists, sealed with the recovery key (restore)
            if sealed.is_file():
                _write_private(place / message_seal.RECOVERY_NAME, sealed.read_text())
            made = restic.backup([place], [JOURNAL])
        except (BackupError, OSError) as error:
            return _note(database, JOURNAL, False, now, error=str(error) if isinstance(error, BackupError) else type(error).__name__)
        run = _note(database, JOURNAL, True, now, digest=digest, snapshot=(made['id'] or '')[:12])
        with contextlib.suppress(BackupError):  # the next journal cleans up
            restic.forget(JOURNAL, '--keep-last', str(KEEP_JOURNALS))
    return run


def check(config_path, now, restic=None):
    """The monthly restore check: restic reads a twelfth of the repository's data (another twelfth each month), and
    the newest snapshot's main database is restored into a private folder next to the data folder, checked, and
    read with this Machine's message key; then shredded."""
    config = json.loads(Path(config_path).expanduser().read_text())
    database = Path(config['database']).expanduser()
    restic = restic or restic_for(database, config)
    with _alone(database, restic):
        return _check(database, now, restic)


def _check(database, now, restic):
    work = None
    try:
        restic.check(f'{now.month}/12')
        snaps = restic.snapshots(NIGHTLY)
        if not snaps:
            raise BackupError('There is no snapshot yet')
        newest = snaps[-1]
        work = Path(portable.private_dir(folder(database), 'check-'))
        root = newest['paths'][0]
        # only what is read here, never the whole snapshot: that can be larger than the room there is
        restic.restore(f'{newest["id"]}:{root}/meta', work / 'meta')
        meta = json.loads((work / 'meta' / 'backup.json').read_text())
        name = Path(meta['database']).name
        cut = (meta.get('cut') or {}).get('data/' + name)
        needs = database.stat().st_size * ROOM + SPARE
        if shutil.disk_usage(work).free < needs:
            raise NoRoom(_gb(needs))
        restic.restore(f'{newest["id"]}:{root}/copies/data', work / 'copies', include='/' + name + ('.pieces' if cut else ''))
        if cut:
            _join(work / 'copies', {name: cut})
        copy = work / 'copies' / name
        with contextlib.closing(sqlite3.connect(copy, factory=message_seal.Connection)) as db:
            if db.execute('PRAGMA quick_check').fetchone()[0] != 'ok':
                raise BackupError('The restored database failed its check')
            if message_seal.is_protected(db):
                key = message_seal.load_key(database)
                if not key:
                    raise BackupError('The message key is not readable right now')
                message_seal.attach(db, message_seal.Sealer(key))
            rows = db.execute('SELECT count(*) FROM events').fetchone()[0] if _has(db, 'events') else 0
            for (title,) in db.execute('SELECT title FROM events ORDER BY rowid DESC LIMIT 20') if rows else ():
                if not isinstance(title, str):
                    raise BackupError('A restored message did not open')
        recovery = (message_seal.recovery_info(database) or {}).get('id')
        sealed = (work / 'meta' / message_seal.RECOVERY_NAME)
        same = sealed.is_file() and json.loads(sealed.read_text()).get('id') == recovery
    except (BackupError, OSError, sqlite3.Error, ValueError, KeyError, IndexError) as error:
        return _note(database, 'check', False, now, error=str(error) if isinstance(error, BackupError) else type(error).__name__)
    finally:
        if work:
            portable.shred_tree(work)
    return _note(database, 'check', True, now, snapshot=newest['id'][:12], messages=rows, recovery_key_current=same)


def step(config_path, now, zone):
    """The service's ten-minute look (machine/app/workers.py), when backup is on: the journal when it changed, the
    nightly snapshot when it is due (due), the restore check about once a month. Never raises."""
    done = []
    try:
        config = json.loads(Path(config_path).expanduser().read_text())
        if not settings(config)['on']:
            return done
        database = Path(config['database']).expanduser()
        state = load_state(database)
        if due(state, now, zone):
            done.append(nightly(config_path, now))
            last_check = (state.get('check') or {}).get('at')
            if done[0]['ok'] and (not last_check or _since(now, last_check) >= dt.timedelta(days=CHECK_DAYS)):
                done.append(check(config_path, now))
        elif state.get(NIGHTLY):
            pushed = push_journal(config_path, now)
            if pushed:
                done.append(pushed)
    except Exception as error:  # noqa: BLE001 - tried again in ten minutes
        LOG.error('backup error=%s', type(error).__name__)
    for run in done:
        LOG.info('backup %s ok=%s', run['kind'], run['ok'])
    return done


# ------------------------------------------------------------------ the owner's commands

def setup(config_path, repository, binary='restic', now=None, cache_dir=None):
    """Turn the backup on: a new recovery key (returned once, never kept), the repository's password derived from
    it, the repository made (or opened, when this key already made it), the message key sealed with the recovery key
    next to the database, config.json `backup` set. Returns {'key', 'id'}."""
    import onboarding  # noqa: PLC0415
    now = now or timeutil.clock()
    config_path = Path(config_path).expanduser()
    config = json.loads(config_path.read_text())
    database = Path(config['database']).expanduser()
    key = message_seal.new_recovery_key()
    place = folder(database)
    password = place / PASSWORD_NAME
    restic = Restic(str(repository), place / (PASSWORD_NAME + '.new'), binary, place / ENV_NAME, cache_dir)
    _write_private(Path(restic.password_file), message_seal.repository_password(key) + '\n')
    try:
        if restic.opens():
            raise BackupError('There is a backup repository there already: restore from it (assistant backup restore), '
                              'or pick another place')
        restic.init()
        os.replace(restic.password_file, password)
    finally:
        with contextlib.suppress(FileNotFoundError):
            os.unlink(restic.password_file)
    message_seal.seal_with_recovery(database, key, at=now.isoformat(timespec='seconds'))
    config['backup'] = {**(config.get('backup') if isinstance(config.get('backup'), dict) else {}), 'on': True,
                        'repository': str(repository), **({'restic': binary} if binary != 'restic' else {})}
    onboarding.save(config_path, config)
    return {'key': key, 'id': message_seal.recovery_id(key)}


def new_key(config_path, now=None, restic=None, snapshot=True, **where):
    """A new recovery key in place of the current one (lost, or seen by someone else): the repository's password
    and the sealed copy of the message key change with it, and a fresh snapshot follows so the newest one opens
    with the new key. Snapshots made before keep needing the key they were made with. The old key opens nothing
    made from now on, nor the repository. Returns {'key', 'id', 'snapshot'} once."""
    now = now or timeutil.clock()
    config = json.loads(Path(config_path).expanduser().read_text())
    database = Path(config['database']).expanduser()
    if not settings(config)['repository']:
        raise BackupError('Backup is not set up: assistant backup setup --repository <where>')
    restic = restic or restic_for(database, config)
    key = message_seal.new_recovery_key()
    fresh = folder(database) / (PASSWORD_NAME + '.new')
    _write_private(fresh, message_seal.repository_password(key) + '\n')
    try:
        restic.new_password(fresh)
        os.replace(fresh, folder(database) / PASSWORD_NAME)
    finally:
        with contextlib.suppress(FileNotFoundError):
            os.unlink(fresh)
    message_seal.seal_with_recovery(database, key, at=now.isoformat(timespec='seconds'))
    run = nightly(config_path, now, restic=restic, **where) if snapshot else {}  # the dashboard takes it in a thread
    return {'key': key, 'id': message_seal.recovery_id(key), 'snapshot': bool(run.get('ok'))}


def hosted_key(config_path, now=None):
    """A hosted Machine's own recovery key, made here and shown once, so the server and the control plane never see
    it. The message key is sealed with it next to the database (message_seal.RECOVERY_NAME), so the server's nightly
    backup holds that copy from then on. The repository password derived from it waits in OWNER_KEY_NAME until the
    server's agent adds it to this Machine's repository as a key of its own (before its next backup) and removes the
    file; the control plane keeps only the newest owner key when it thins the backups out (cloud/backups.py). A new
    key replaces the one before it the same way. Returns {'key', 'id'} once."""
    now = now or timeutil.clock()
    config = json.loads(Path(config_path).expanduser().read_text())
    if not config.get('manage_url'):
        raise BackupError('This is for a hosted Machine: assistant backup setup --repository <where>')
    database = Path(config['database']).expanduser()
    key = message_seal.new_recovery_key()
    if not message_seal.seal_with_recovery(database, key, at=now.isoformat(timespec='seconds')):
        raise BackupError('Message protection is off on this Machine, so there is no message key to keep with it')
    _write_private(folder(database) / OWNER_KEY_NAME, message_seal.repository_password(key) + '\n')
    return {'key': key, 'id': message_seal.recovery_id(key)}


def hosted_status(database):
    """A hosted Machine's recovery key: its id and when it was made (never the key), and whether the server has
    still to add it to the repository."""
    info = message_seal.recovery_info(database) or {}
    return {'hosted': True, 'recovery_key': info.get('id'), 'made_at': info.get('at') or None,
            'waiting': (folder(database) / OWNER_KEY_NAME).exists()}


def hosted_journal(config_path, place, digest=None, now=None):
    """A hosted Machine's journal (journal()), written to `place`/journal.json for the server's agent, which holds the
    repository's access: it sends it to this Machine's repository as a snapshot of its own, tagged JOURNAL like
    push_journal's (the cloud repository's agent, backups). Returns {'digest', 'at'}, or {} when its digest is still
    `digest` (the last one the agent sent)."""
    from machine.main import Store  # noqa: PLC0415
    now = now or timeutil.clock()
    config = json.loads(Path(config_path).expanduser().read_text())
    with Store(Path(config['database']).expanduser()).connect() as db:
        found = journal(db, now, config)
    if journal_digest(found) == digest:
        return {}
    _write_private(Path(place) / 'journal.json', json.dumps(found))
    return {'digest': journal_digest(found), 'at': found['at']}


def apply_hosted(config_path, later, made_at, restricted=False, workspace=None):
    """A hosted Machine its server's agent put back in place from the newest nightly snapshot, before its first start.
    `later` is the text of the newest journal in its repository, or None when there is none; one made before the
    snapshot changes nothing (the snapshot holds what it says). It is checked as restore() checks one (_read_journal, _untrusted)
    and applied the same way (apply_journal). One that can't be fully trusted stops it (JournalError) before anything
    is applied, unless `restricted`: then what of it can be trusted is applied and the Machine starts restricted
    (restrict). `made_at`: when the snapshot was made, in journal()'s format. Returns what was applied."""
    from machine.main import Store  # noqa: PLC0415
    config_path = Path(config_path).expanduser()
    config = json.loads(config_path.read_text())
    database = Path(config['database']).expanduser()
    found, why = _read_journal(lambda: later) if later is not None else (None, None)
    if found is not None and '' < found['at'] < made_at:
        found, why = None, None  # whole or not, the snapshot already holds all it could say
    if found is not None:
        found, untrusted = _untrusted(found, {'created_at': made_at}, _salt_in(database))
        why = why or untrusted
    if why and not restricted:
        raise JournalError(f"The restore stopped before the Machine started. Its journal of what was deleted and taken "
                           f"back after the snapshot can't be fully used: {why}. Without it, those could come back. A "
                           'restricted restore applies what of the journal can be trusted and starts what acts or '
                           'shares for the owner off.')
    store = Store(database, protect=message_seal.wanted(config))
    applied = apply_journal(store, config_path, found or {}, workspace)
    limited = restrict(store, config_path) if why else []
    # counts and kinds only: the server's agent reports it in its health (Settings lists what was restricted)
    return {'journal_at': (found or {}).get('at'), 'applied': applied, 'restricted': len(limited), 'why': why}


def _open_key(sealed, recovery_key, earlier_key=None):
    """The snapshot's message key, with the current recovery key or the one the snapshot was made with."""
    try:
        return message_seal.open_with_recovery(sealed, recovery_key)
    except message_seal.RecoveryError:
        if not earlier_key:
            raise
    return message_seal.open_with_recovery(sealed, earlier_key)


def _open_tree(tree, key):
    """The restored databases and sealed files opened with the backup's message key, as a full export holds them;
    the import seals them again with the new install's own key."""
    for path in sorted(tree.rglob('*')):
        if not path.is_file():
            continue
        if path.suffix in ('.sqlite', '.db'):
            with contextlib.closing(sqlite3.connect(path, factory=message_seal.Connection)) as db:
                if not message_seal.is_protected(db):
                    continue
                if not key:
                    raise BackupError('The messages in this backup are sealed and it holds no copy of their key')
                message_seal.attach(db, message_seal.Sealer(key))
                with db:
                    seal_all.unprotect(db)
                db.execute('VACUUM')
        elif message_seal.is_sealed_file(path):
            if not key:
                raise BackupError('A file in this backup is sealed and it holds no copy of its key')
            path.write_bytes(message_seal.Sealer(key).open_bytes(path.read_bytes()))


def _take_back(data, before, placed, place=None):
    """A restore that failed after it began putting things in place: everything it put there goes again
    (moving.take_back, which an import that fails half way uses too)."""
    from machine.export import moving  # noqa: PLC0415
    moving.take_back(data, before, placed, place)


def unfinished(config_path):
    """What the service says instead of starting on an install a crash or power cut left half restored, else None. What was
    deleted or taken back after the snapshot is still in it, and what waited to go out isn't held yet."""
    data = Path(config_path).expanduser().parent
    return (f'A restore into {data} was stopped half way (a crash or a power cut), so The Machine does not start on it. Move that folder '
            'aside, then run assistant backup restore again.') if (data / UNFINISHED).exists() else None


def _clear_restores(data):
    """What a restore that was killed left next to the data folder goes: the messages it had opened, the snapshot, the
    repository's password. Its copies of files that were here before (`before`, `aside`) stay, for the owner. Not one that runs."""
    for work in [p for p in data.parent.iterdir() if p.name.startswith(f'.{data.name}.restore-') and p.is_dir()]:
        with open(work / LOCK_NAME, 'a') as handle:
            try:
                portable.lock(handle, blocking=False)
            except BlockingIOError:
                continue
            for path in list(work.iterdir()):
                if path.name not in ('before', 'aside', LOCK_NAME):
                    portable.shred_tree(path)
            portable.unlock(handle)
        if not any(p.is_file() for name in ('before', 'aside') for p in (work / name).rglob('*')):
            portable.shred_tree(work)


def restore(recovery_key, repository, config_path, snapshot=None, workspace=None, openclaw_home=None, binary='restic',
            now=None, home=None, cache_dir=None, env_file=None, earlier_key=None, restricted=False):
    """Put a snapshot back on a clean install with the recovery key only (its password and the message key both come
    from it): the newest nightly snapshot, or `snapshot` (an id or its start). Everything goes in place the way an
    import does, the messages are sealed again with this install's own key, the newest journal is applied, the
    message key is sealed with the same recovery key again, and the backup goes on into the same repository.
    A snapshot made before a key change also needs the key it was made with (`earlier_key`): the current key opens
    the repository, the earlier one the snapshot's messages.
    A journal that can't be read, is incomplete, newer, older than the snapshot, another Machine's, or has lists that
    neither the snapshot's key nor the key sent with it opens (_sealed_with) stops it before anything is put in place
    (JournalError), unless the owner chose `restricted`: then what of it can be trusted is still applied and the
    Machine starts restricted (restrict). A failure or Ctrl+C after things went in place takes them all out again
    (_take_back). A crash or power cut can't: the install then has connected sources, and the next restore refuses
    until the owner moves its data folder aside. The service must be stopped (moving.offline_target). Returns what
    was restored and applied."""
    from machine.export import moving  # noqa: PLC0415
    from machine.main import Store  # noqa: PLC0415
    now = now or timeutil.clock()
    config_path = Path(config_path).expanduser()
    password = message_seal.repository_password(recovery_key)  # a typo is caught here, before anything is read
    data = config_path.parent
    data.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    _clear_restores(data)
    if moving.occupied(config_path):
        with contextlib.suppress(OSError, ValueError, AttributeError):  # one a stopped restore left: never imported without its journal
            if json.loads((moving._staged_dir(config_path) / 'staged.json').read_text()).get('source') == 'backup':
                moving.discard_staged(config_path)  # the owner's own pending export stays
        raise BackupError(f'{data} already has connected sources, maybe from a restore a crash or power cut stopped half '
                          'way. A restore only goes onto a clean install: with the service stopped, move that folder '
                          'aside (keep it until the restore works), then restore again.')
    work = Path(portable.private_dir(data.parent, f'.{data.name}.restore-'))
    keep_work, busy = False, open(work / LOCK_NAME, 'a')
    try:
        portable.lock(busy, blocking=False)
        _write_private(work / 'password', password + '\n')
        restic = Restic(str(repository), work / 'password', binary, env_file, cache_dir)
        with contextlib.suppress(BackupError):  # a lock the lost computer left; the next line says what else is wrong
            restic.unlock()
        snaps = restic.snapshots(NIGHTLY)
        chosen = [s for s in snaps if not snapshot or str(s.get('id', '')).startswith(snapshot) or s.get('short_id') == snapshot]
        if not chosen:
            raise BackupError('There is no such snapshot in this repository' if snapshot else 'This repository has no snapshot yet')
        picked = chosen[-1]
        tree = work / 'restored'
        restic.restore(f'{picked["id"]}:{picked["paths"][0]}', tree)
        meta = json.loads((tree / 'meta' / 'backup.json').read_text())
        _join(tree / 'copies', meta.get('cut') or {})
        if _version_in(tree, meta) > schema_version.SCHEMA_VERSION:  # a text it seals and this version doesn't know would never open again
            raise BackupError('This backup was made by a newer version of The Machine: update The Machine first, then restore again. '
                              'Nothing was changed.')
        found, why = _read_journal((tree / 'meta' / 'journal.json').read_text)
        # a newer journal than the snapshot's own (a later night's, or one sent since): deletions and revocations made since
        later = sorted([(s, '/journal.json') for s in restic.snapshots(JOURNAL)] + [(s, '/meta/journal.json') for s in snaps],
                       key=lambda pair: pair[0].get('time') or '')
        later = [(s, name) for s, name in later if (s.get('time') or '') > (picked.get('time') or '')]
        source = None
        if later:
            newer, newer_why = _read_journal(lambda: restic.dump(later[-1][0]['id'], later[-1][0]['paths'][0] + later[-1][1]))
            if newer is None or newer_why or found is None or (newer.get('at') or '') >= (found.get('at') or ''):
                found, why, source = newer, newer_why, later[-1]  # a newer one, also when what it says can't be (fully) known
        sealed = tree / 'meta' / message_seal.RECOVERY_NAME
        key = _open_key(sealed, recovery_key, earlier_key) if sealed.is_file() else None
        if found is not None:
            found, untrusted = _untrusted(found, meta, _snapshot_salt(tree, meta))
            why = why or untrusted
        lists_key = key
        if found is not None and found.get('lists') and _lists(found, {}, key or b'')[0] is None:
            lists_key, no_key = _sealed_with(restic, source, work, recovery_key, earlier_key) if source else (None, None)
            if not lists_key or _lists(found, {}, lists_key)[0] is None:  # the connections removed since can't be told
                found, lists_key = {k: v for k, v in found.items() if k != 'lists'}, key
                why = why or no_key or "its list of the connections removed since can't be opened with this recovery key"
        if why and not restricted:  # before anything is put in place: deleted data and revoked access never come back
            raise JournalError(f"The restore stopped and changed nothing. Its journal of what was deleted and taken back after "
                               f"this snapshot can't be fully used: {why}. Without it, those could come back. To restore "
                               'anyway, run it again with --restricted: what of the journal can be trusted is still applied, '
                               'what acts or shares for you starts off, and the rest of what was deleted or taken back after '
                               'the snapshot may be back.')
        if (tree / 'copies').is_dir():
            for path in sorted((tree / 'copies').rglob('*')):
                if path.is_file():
                    target = tree / 'export' / path.relative_to(tree / 'copies')
                    target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
                    os.replace(path, target)
        export = tree / 'export'
        export.mkdir(mode=0o700, exist_ok=True)
        _open_tree(export, key)
        mirror_keys = chat_mirrors.sealed_with(export, key)  # in memory only: the import seals them with this install's key
        from machine.export import inventory  # noqa: PLC0415
        files = {str(p.relative_to(export)): {'bytes': p.stat().st_size, 'sha256': inventory.file_digest(p)}
                 for p in sorted(export.rglob('*')) if p.is_file()}
        manifest = {'format': moving.FORMAT, 'created_at': meta.get('created_at'), 'source': 'backup', 'data_dir': meta.get('data_dir'),
                    'workspace_dir': meta.get('workspace_dir'), 'includes_keys': True, 'telegram': meta.get('telegram'),
                    'reconnect': meta.get('reconnect') or [], 'left_out': {}, 'files': files, 'parts': {}, 'not_exported': []}
        (export / 'manifest.json').write_text(json.dumps(manifest))
        before, placed = work / 'before', {'aside': str(work / 'aside')}
        place = None if folder(data / 'events.sqlite').exists() else folder(data / 'events.sqlite')
        stage = 'import'
        try:  # from staging on: the opened export never stays behind
            staged = moving._staged_dir(config_path)
            moving.discard_staged(config_path)
            staged.mkdir(mode=0o700, parents=True)
            os.replace(export, staged / 'export')
            (staged / 'staged.json').write_text(json.dumps({'created_at': meta.get('created_at'), 'source': 'backup', 'parts': {},
                                                            'not_exported': [], 'includes_keys': True,
                                                            'staged_at': now.isoformat(timespec='seconds')}))
            if data.is_dir():  # a clean install's few files (checked above), put back if it fails half way
                shutil.copytree(data, before / 'data', symlinks=True)
            data.mkdir(mode=0o700, exist_ok=True)
            (data / UNFINISHED).touch()
            done = moving.apply_staged(config_path, workspace=workspace, openclaw_home=openclaw_home, now=now, home=home, placed=placed,
                                       mirror_keys=mirror_keys)
            stage = 'journal'
            config = json.loads(config_path.read_text())
            database = Path(config['database']).expanduser()
            store = Store(database, protect=message_seal.wanted(config))  # seals the messages again, with a key of its own
            applied = apply_journal(store, config_path, found or {}, workspace, message_key=lists_key)
            # a journal not fully trusted, and the owner chose to go on: what was taken away since may be unknown,
            # so what acts or shares for them starts off
            limited = restrict(store, config_path) if why else []
        except BaseException as error:  # Ctrl+C too: nothing half applied stays
            moving.discard_staged(config_path)  # the export, opened
            if 'created' not in placed:  # stopped before anything was put in place (the service still runs, say)
                (data / UNFINISHED).unlink(missing_ok=True)
                raise
            try:
                _take_back(data, before / 'data', placed, place)
            except BaseException:
                keep_work = True  # what was there before stays, for the owner to put back
                raise BackupError(f'The restore stopped half way and could not take back all it had put in place. What was '
                                  f'there before is kept in {work}: put it back from there before you try again. That folder '
                                  'also holds the backup repository\'s password: delete it once you are done.') from None
            if isinstance(error, (BackupError, moving.MoveError)) or not isinstance(error, Exception):  # these say what to do
                raise
            if stage == 'journal' and not isinstance(error, (OSError, sqlite3.OperationalError)):  # not the disk: an entry
                raise BackupError(f'The restore stopped while applying its journal ({type(error).__name__}) and took out '
                                  'everything it had put back. The backup is unchanged, but trying again will stop the same '
                                  'way: please report it.') from None
            raise BackupError(f'The restore stopped half way ({type(error).__name__}) and everything it had put back was '
                              'taken out again, so nothing of it is left. The backup itself is unchanged: try again.') from None
        (data / UNFINISHED).unlink()
        place = folder(database)
        _write_private(place / PASSWORD_NAME, password + '\n')
        if env_file and Path(env_file).is_file() and Path(env_file).resolve() != (place / ENV_NAME).resolve():
            _write_private(place / ENV_NAME, Path(env_file).read_text())
        message_seal.seal_with_recovery(database, recovery_key, at=now.isoformat(timespec='seconds'))
        config = json.loads(config_path.read_text())
        if settings(config)['repository'] != str(repository):
            import onboarding  # noqa: PLC0415
            config['backup'] = {**(config.get('backup') if isinstance(config.get('backup'), dict) else {}), 'repository': str(repository)}
            onboarding.save(config_path, config)
        return {'snapshot': picked['id'][:12], 'made_at': meta.get('created_at'), 'journal_at': (found or {}).get('at'),
                'applied': applied, 'restricted': limited, 'held': done.get('held') or {}, 'notes': done.get('notes') or [],
                'reconnect': done.get('reconnect') or []}
    finally:
        busy.close()
        if not keep_work:
            portable.shred_tree(work)
