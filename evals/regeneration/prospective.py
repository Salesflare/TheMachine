"""R0b prospective check: arms B and C of R0 on a snapshot frozen at T0, scored on the owner's next decisions.

    python3 evals/regeneration/prospective.py freeze --data DIR --run RUN
    python3 evals/regeneration/prospective.py collect --data DIR --run RUN [--route-approved P/M] [--wait-for-load] [--model fake]
    python3 evals/regeneration/prospective.py units --run RUN
    python3 evals/regeneration/prospective.py read --run RUN --arm B1|B2|C1|C2 [--wait-window]
    python3 evals/regeneration/prospective.py heldout --run RUN [--wait-window]
    python3 evals/regeneration/prospective.py review --run RUN [--labels FILE] [--no-serve] [--wait-window]
    python3 evals/regeneration/prospective.py report --run RUN
    python3 evals/regeneration/prospective.py purge --run RUN

`freeze` copies the Machine's database now (T0) and calls no model: nothing after T0 can be in the snapshot. The
held-out set is the owner's next decisions, picked by heldout_rule.py, whose hash `freeze` records. `collect` makes a
second copy when they have happened: until the rule says the set is ready it only prints counts and deletes that
copy. The readers read the snapshot alone; the later copy feeds the held-out to-dos' own messages and the scorer, and
says what was deleted after T0, which no prompt or judge then sees. Everything else is R0's (run.py): the same
prompts, model route, cap, twins, judge, owner page and verdict rules."""
import argparse
import datetime as dt
import importlib.util
import json
import os
import sqlite3
import subprocess
import sys
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name, alias):
    spec = importlib.util.spec_from_file_location(alias, HERE / f'{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


r0 = _load('run', 'r0b_run')
rule = _load('heldout_rule', 'r0b_heldout_rule')
allowlist, prompts, timeutil, message_seal = r0.allowlist, r0.prompts, r0.timeutil, r0.message_seal

SEED = 20261129
LIFETIME = dt.timedelta(days=45)  # the snapshot is purged by T0 + 45 days at the latest, whatever happened
RATE_DAYS = 14  # the freeze's estimate of the ready date counts the owner's decisions of the last 14 days
# R0's groups, two fewer no-todo threads and one fewer dismissed to-do: with 30 held-out to-dos (R0 had 20) the planned
# worst case stays under R0's 1,000,000-token cap. Same model, same cap, same prompts, same twins as R0.
PLAN = {'edited_sent': 8, 'sent': 6, 'dismissed': 5, 'snoozed_open': 4, 'no_todo': 3}  # 26
HELDOUT_TOKENS = 1_500  # a held-out to-do's messages, clipped (R0: 2,000)


class ProspectiveRun(r0.Run):
    """An R0b run: the snapshot (copy.sqlite, frozen at T0) and, once collected, the later copy (later.sqlite)."""
    title = 'R0b report'
    plan = PLAN
    heldout_tokens = HELDOUT_TOKENS
    rich = True

    def __init__(self, run_id, create=False):
        super().__init__(run_id, create)
        self.later = self.folder / 'later.sqlite'
        self._gone = None
        if not create and self.get('kind') != 'r0b':
            raise SystemExit(f'{run_id} is not an R0b run: use run.py for R0')

    def check(self, stopped_ok=False):
        super().check(stopped_ok)
        if rule.digest() != self.get('rule') and not self.get('stopped'):
            self.stop('rule')
        return self

    def gone(self):
        """{table: {column: values}} deleted after T0, as `collect` found them (ids only, in the run's meta)."""
        if self._gone is None:
            self._gone = {table: {'id': set(ids)} for table, ids in (self.get('gone') or {}).items() if ids}
            for table, (column, *_) in allowlist.GONE_BY.items():  # a to-do that went takes every row naming it
                if column == 'suggestion_id' and self._gone.get('suggestions'):
                    self._gone.setdefault(table, {})['suggestion_id'] = self._gone['suggestions']['id']
            if self._gone.get('promises'):
                self._gone.setdefault('promise_log', {})['promise_id'] = self._gone['promises']['id']
        return self._gone

    def reader(self):
        """The snapshot as it stood at T0 (rewritten messages as they read then), less what was deleted since."""
        return allowlist.Reader(self.copy, allowlist.at(self.get('cutoff')), self.sealer, rewritten=True, gone=self.gone())

    def heldout_reader(self):
        """The later copy, by R0's rules: deleted and rewritten messages left out."""
        if not self.later.exists():
            raise SystemExit('not collected yet: run `collect` when the held-out set is ready')
        return allowlist.Reader(self.later, allowlist.at(self.get('cutoff')), self.sealer)

    def draw_heldout(self, reader, rng):
        return self.db.execute("SELECT count(*) FROM r0_units WHERE kind='heldout'").fetchone()[0]

    def report_extra(self):
        held = self.get('heldout_counts') or {}
        line = lambda name, d: f'- {name}: ' + (', '.join(f'{k} {v}' for k, v in sorted(d.items())) or 'none')
        return ['', f'- snapshot frozen before the held-out set: rule hash recorded at freeze, unchanged: '
                f'{"yes" if self.get("rule") == rule.FROZEN else "no"}',
                line('held-out left out by the rule', held.get('left_out', {})),
                line('held-out answers', held.get('answers', {})),
                line('held-out answer proof', held.get('proof', {})),
                line('held-out outcomes within the settle time', held.get('outcomes', {})),
                line('deleted after the snapshot (rows)', held.get('gone', {}))]


def _commit():
    """The harness's git commit at freeze, when it runs from a checkout (the rule's committed hash)."""
    try:
        return subprocess.run(['git', '-C', str(HERE), 'rev-parse', 'HEAD'], capture_output=True, text=True, timeout=10,
                              check=True).stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def backup_copy(live, target):
    """SQLite's backup API from a read-only open, as R0's freeze does; never cp."""
    source = sqlite3.connect(f'file:{urllib.parse.quote(str(live))}?mode=ro', uri=True, timeout=30)
    copy = sqlite3.connect(target)
    try:
        source.backup(copy)
        copy.execute('PRAGMA journal_mode=DELETE')
    finally:
        copy.close()
        source.close()
    os.chmod(target, 0o600)


def freeze(data, run_id):
    """The snapshot at T0: a backup-API copy in a new run folder, its hash, the rule's hash and commit, and an estimate
    of when the held-out set will be ready. No model, no route, no key needed: nothing is sent."""
    data = Path(data).expanduser().resolve()
    live = data / 'events.sqlite'
    if not live.is_file():
        raise SystemExit(f'no events.sqlite in {data}')
    folder = r0.home() / run_id
    if folder == data or data in folder.parents or folder in data.parents:
        raise SystemExit('the run folder may not be in the data folder, nor the other way round')
    if rule.digest() != rule.FROZEN:
        raise SystemExit('heldout_rule.py differs from its frozen hash: a rule is fixed before a snapshot, never after')
    if prompts.digest() != prompts.FROZEN:
        raise SystemExit('the prompts changed after they were frozen: update prompts.FROZEN in a reviewed change first')
    if not message_seal.load_key(live):
        raise SystemExit('the database has no message key: the harness keeps prompts and findings sealed with it')
    run = ProspectiveRun(run_id, create=True)
    backup_copy(live, run.copy)
    t0 = timeutil.clock()
    for key, value in (('kind', 'r0b'), ('data_db', str(live)), ('copy_sha', r0.sha256(run.copy)), ('frozen_at', t0.isoformat()),
                       ('cutoff', t0.isoformat()), ('purge_by', (t0 + LIFETIME).isoformat()), ('rule', rule.FROZEN),
                       ('rule_commit', _commit()), ('prompts', prompts.FROZEN), ('seed', SEED), ('cap', r0.CAP), ('used', 0),
                       ('model', None), ('route_host', None)):
        run.set(key, value)
    run.set('projected', projection(run, t0))
    return run


def projection(run, t0):
    """{per_day, ready_by}: the rule's candidates per day over the last RATE_DAYS days in the snapshot, and the day
    the set would settle at that rate. An estimate for planning; the rule alone says when the set is ready."""
    reader = run.reader()
    try:
        rows = reader.rows(allowlist.SCORER, 'decisions', ('id', 'suggestion_id', 'choice', 'actor', 'created_at'), when='any')
    finally:
        reader.close()
    since = t0 - dt.timedelta(days=RATE_DAYS)
    firsts, _ = rule.candidates(since, rows, set(), lambda *_: None)
    per_day = len(firsts) / RATE_DAYS
    if not per_day:
        return {'per_day': 0, 'ready_by': None}
    return {'per_day': round(per_day, 1), 'ready_by': (t0 + dt.timedelta(days=rule.HELDOUT_N / per_day) + rule.SETTLE).isoformat()}


# ------------------------------------------------------------------ collect: the held-out set, once it exists


def collect(data, run_id, approved=None, wait_for_load=False, model=None):
    """A second backup-API copy of the same database. The rule picks the held-out decisions from it. Not ready: counts
    only, and the copy is deleted. Ready: preflight for the route (unless the stub model), then what was deleted after
    T0 (ids only), the held-out to-dos with their answers, and the copy kept and hashed. Returns (ready, [line])."""
    run = ProspectiveRun(run_id).check()
    if run.get('collected_at'):
        raise SystemExit('collected already: the held-out set is fixed')
    data = Path(data).expanduser().resolve()
    live = data / 'events.sqlite'
    if str(live) != run.get('data_db'):
        raise SystemExit('collect reads the same Machine the snapshot came from')
    t0, now = allowlist.at(run.get('frozen_at')), timeutil.clock()
    pending = run.folder / 'later.pending.sqlite'
    pending.unlink(missing_ok=True)
    backup_copy(live, pending)
    try:
        chosen, counts, ready, ready_at, ids_of = pick(run, pending, t0, now)
        lines = [f'held-out decisions so far: {len(chosen)} of {rule.HELDOUT_N}',
                 'left out by the rule: ' + (', '.join(f'{k} {v}' for k, v in sorted(counts.items())) or 'none'),
                 f'ready at: {ready_at.isoformat() if ready_at else "not yet"}']
        run.set('checks', (run.get('checks') or []) + [{'at': now.isoformat(), 'found': len(chosen)}])
        if not ready:
            return False, lines + ['not ready: nothing drawn, no model called, the second copy deleted']
        if model != 'fake':
            ok, said, (provider, model, host, approved) = r0.preflight(data, approved, wait_for_load)
            if not ok:
                return False, lines + said + ['preflight says no: nothing drawn, the second copy deleted']
        else:
            host = approved = None
        keep(run, pending, t0, chosen, counts, ids_of)
        for key, value in (('model', model), ('route_host', host), ('route_approved', approved if model != 'fake' else None),
                           ('embeddings', r0._embedding_settings(data)), ('ready_at', ready_at.isoformat()), ('collected_at', now.isoformat())):
            run.set(key, value)
        os.replace(pending, run.later)
        run.set('later_sha', r0.sha256(run.later))
        return True, lines + ['collected: the held-out set is fixed; run `units` next']
    finally:
        pending.unlink(missing_ok=True)


def pick(run, later, t0, now):
    """The rule on the later copy: (chosen, left-out counts, ready, ready_at, {suggestion id: its usable message ids})."""
    snap = allowlist.Reader(run.copy, t0, None, rewritten=True)
    after = allowlist.Reader(later, t0, run.sealer, rewritten=True)  # rule 3 asks "not deleted" only
    try:
        in_snapshot = {d['id'] for d in snap.rows(allowlist.SCORER, 'decisions', ('id',), when='any')}
        decisions = after.rows(allowlist.SCORER, 'decisions', ('id', 'suggestion_id', 'choice', 'actor', 'created_at'), when='any')
        todos = {t['id']: t for t in after.rows(allowlist.HELDOUT, 'suggestions', ('id', 'event_ids', 'created_at'), when='any')}
        ids_of = {}

        def usable(sid, decided):
            if sid not in todos:
                return 'gone'
            wanted = [int(i) for i in json.loads(todos[sid]['event_ids'] or '[]') if str(i).isdigit()]
            rows = after.rows(allowlist.HELDOUT, 'events', ('id', 'occurred_at', 'ingested_at'), {'id': wanted}, when='any')
            kept = [r['id'] for r in rows if allowlist.at(r['occurred_at']) <= decided and allowlist.at(r['ingested_at']) <= decided]
            if not kept:
                return 'no_messages'
            ids_of[sid] = kept
            return None
        chosen, counts, ready, ready_at = rule.select(t0, now, decisions, in_snapshot, usable)
        return chosen, counts, ready, ready_at, ids_of
    finally:
        snap.close()
        after.close()


def keep(run, later, t0, chosen, counts, ids_of):
    """What was deleted after T0 (ids only), and the held-out to-dos with their answers. Counts go to the report."""
    snap = allowlist.Reader(run.copy, t0, None, rewritten=True)
    after = allowlist.Reader(later, t0, run.sealer, rewritten=True)
    try:
        gone = {}
        for table in ('events', 'suggestions', 'promises', 'facts'):
            columns = allowlist.ALLOWED[table][allowlist.GONE]
            live = lambda reader: {r['id'] for r in reader.rows(allowlist.GONE, table, columns, when='any')
                                   if not r.get('removed_at')}
            gone[table] = sorted(live(snap) - live(after), key=str)
        answers, proof, outcomes = {}, {}, {}
        with run.atomic():
            run.set('gone', gone)
            for k, d in enumerate(chosen):
                sid = d['suggestion_id']
                edits = after.rows(allowlist.SCORER, 'draft_edits', ('suggestion_id', 'source', 'created_at'), {'suggestion_id': sid}, when='any')
                done = after.rows(allowlist.SCORER, 'outcomes', ('suggestion_id', 'kind', 'at'), {'suggestion_id': sid}, when='any')
                said, why = rule.answer(d, edits, done)
                answers[said], proof[why] = answers.get(said, 0) + 1, proof.get(why, 0) + 1
                for c in rule.outcome(d, done):
                    outcomes[c] = outcomes.get(c, 0) + 1
                r0.add_heldout(run, k, sid, ids_of[sid], said)
            run.set('heldout_counts', {'left_out': counts, 'answers': answers, 'proof': proof, 'outcomes': outcomes,
                                       'gone': {t: len(v) for t, v in gone.items()}})
        run._gone = None
    finally:
        snap.close()
        after.close()


# ------------------------------------------------------------------ command line


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='command', required=True)
    f = sub.add_parser('freeze')
    f.add_argument('--data', required=True)
    f.add_argument('--run', required=True)
    c = sub.add_parser('collect')
    c.add_argument('--data', required=True)
    c.add_argument('--run', required=True)
    c.add_argument('--model', choices=('fake',))
    c.add_argument('--route-approved', metavar='PROVIDER/MODEL',
                   help='the owner approved, by name, this fallback for reviews configured on the Machine')
    c.add_argument('--wait-for-load', action='store_true', help=f'wait (6 hours at most) for a load under {r0.LOAD_UNDER}')
    for name in ('units', 'read', 'heldout', 'review', 'report', 'purge'):
        s = sub.add_parser(name)
        s.add_argument('--run', required=True)
        if name in ('read', 'heldout', 'review'):
            s.add_argument('--wait-window', action='store_true', help='wait out 01:30-03:30 instead of pausing')
        if name == 'read':
            s.add_argument('--arm', required=True, choices=r0.ARMS)
        if name == 'review':
            s.add_argument('--labels')
            s.add_argument('--no-serve', action='store_true')
    a = p.parse_args(argv)
    try:
        if a.command == 'freeze':
            run = freeze(a.data, a.run)
            said = run.get('projected') or {}
            print(f'frozen: run {run.id} at T0, copy hashed, rule {run.get("rule")[:12]} recorded; '
                  f'owner decisions the rule takes: {said.get("per_day")} a day; ready by about {said.get("ready_by") or "unknown"}')
        elif a.command == 'collect':
            ready, lines = collect(a.data, a.run, a.route_approved, a.wait_for_load, a.model)
            print('\n'.join(lines))
            return 0 if ready else 5
        elif a.command == 'purge':
            r0.purge(ProspectiveRun(a.run))
            print(f'purged run {a.run}; the count report stays in {r0.home() / "reports"}')
        else:
            run = ProspectiveRun(a.run).check(stopped_ok=a.command == 'report')
            run.wait_window = bool(getattr(a, 'wait_window', False))
            if not run.get('collected_at'):
                raise SystemExit('the held-out set is not collected yet: nothing is drawn before it is (heldout_rule.py, rule 5)')
            if a.command == 'units':
                if run.db.execute("SELECT 1 FROM r0_units WHERE kind='unit' LIMIT 1").fetchone():
                    raise SystemExit('the units are drawn already')
                counts, held = r0.draw_units(run)
                print('units: ' + ', '.join(f'{g} {counts.get(g, [0])[0]}' for g in PLAN) +
                      f' (filled from another group: {sum(x[1] for x in counts.values())}); held-out to-dos: {held}')
            elif a.command == 'read':
                got = r0.read(run, a.arm)
                print(f'{a.arm}: findings kept {got.get("kept", 0)}, unsupported {got.get("no_evidence", 0) + got.get("unknown_id", 0)}, '
                      f'left out {got.get("too_long", 0) + got.get("over_ten", 0)}; tokens used {run.get("used")} of {run.get("cap")}')
            elif a.command == 'heldout':
                print(f'held-out to-dos: {r0.heldout(run)}; tokens used {run.get("used")} of {run.get("cap")}')
            elif a.command == 'review':
                r0.review(run, a.labels, serve=not a.no_serve)
                print('labels saved' if run.get('labels_at') else 'review page written')
            elif a.command == 'report':
                print(r0.report(run), end='')
    except r0.Stop as stop:
        print(f'stopped: {stop.reason}. One round only: no retry, no scoring.')
        return 3
    except r0.Paused:
        print('paused: no calls 01:30-03:30. Every finished call is kept; run the same command after 03:30 to resume, '
              'or pass --wait-window to wait.')
        return 4
    return 0


if __name__ == '__main__':
    sys.exit(main())
