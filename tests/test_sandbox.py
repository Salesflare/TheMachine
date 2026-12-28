"""The sandbox (sandbox/): its fixture holds nothing real, its seal holds, and every state loads."""
import datetime as dt
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'sandbox'))
import check_fixture  # noqa: E402

from machine import abilities  # noqa: E402
from machine.runs import activity_log  # noqa: E402
from machine import ai_access  # noqa: E402
import assistant  # noqa: E402
from machine.store import send_later  # noqa: E402


class FixtureTest(unittest.TestCase):
    def test_fixture_is_current_and_clean(self):
        built = subprocess.run([sys.executable, str(ROOT / 'sandbox' / 'fixture.py')], capture_output=True, text=True, check=True).stdout
        self.assertEqual(json.loads(built), json.loads((ROOT / 'sandbox' / 'fixture.json').read_text()), 'run sandbox/fixture.py > sandbox/fixture.json')
        self.assertEqual(check_fixture.static_problems(built), [])

    def test_static_rules_catch_real_looking_values(self):
        self.assertTrue(check_fixture.static_problems('{"from": "Someone <someone@realcompany.com>"}'))
        self.assertTrue(check_fixture.static_problems('see https://realcompany.com/pricing'))
        self.assertTrue(check_fixture.static_problems('call me on +32 470 12 34 56'))
        self.assertEqual(check_fixture.static_problems('mail mila@northwind.example, https://mail.example/x'), [])

    def test_database_check_finds_real_names(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'real.sqlite'
            db = sqlite3.connect(path)
            db.execute('CREATE TABLE checkpoints(account_id TEXT)')
            db.execute('CREATE TABLE events(metadata TEXT)')
            db.execute('CREATE TABLE graph_nodes(kind TEXT, name TEXT)')
            db.execute("INSERT INTO checkpoints VALUES('acme-mail')")
            db.execute("INSERT INTO graph_nodes VALUES('person','Quentin Realperson'),('org','Acmeworks')")
            db.execute('INSERT INTO events VALUES(?)', (json.dumps({'from': 'Quentin Realperson <q@acmeworks.io>'}),))
            db.commit()
            db.close()
            found = check_fixture.real_identifiers(path)
            self.assertEqual(check_fixture.matches('Hi Quentin Realperson from Acmeworks', found), {'name': 1, 'company': 1})
            self.assertEqual(check_fixture.matches('q@acmeworks.io via acme-mail', found), {'email': 1, 'domain': 1, 'company': 1, 'account': 1})
            self.assertEqual(check_fixture.matches((ROOT / 'sandbox' / 'fixture.json').read_text(), found), {})


class SealTest(unittest.TestCase):
    def test_the_demo_reaction_uses_only_the_sandbox_send_log(self):
        with tempfile.TemporaryDirectory() as folder:
            code = ('import sys;from pathlib import Path;sys.path.insert(0,"sandbox");import run\n'
                    f'config,path=run.load.load({folder!r}, run.load.parse_states("busy"))\n'
                    'import assistant;app=assistant.App(config,path);run.guard.install()\n'
                    f'run.quiet_workers(app,run.Sent(Path({folder!r}) / "sent.jsonl"))\n'
                    'with app.store.connect() as db:\n'
                    ' event=db.execute("SELECT id FROM events WHERE source_id=?",("sandbox:story:support:0",)).fetchone()[0]\n'
                    'assert app.store.event_views([event])[0]["reactMode"]=="multiple"\n'
                    'app.action("message_react",{"event":event,"emoji":"🎉"},owner_dashboard=True)\n')
            result = subprocess.run([sys.executable, '-c', code], cwd=ROOT, capture_output=True, text=True, timeout=120)
            self.assertEqual(result.returncode, 0, result.stderr)
            reaction = json.loads((Path(folder) / 'sent.jsonl').read_text())
            self.assertEqual((reaction['channel'], reaction['value']['emoji']), ('reaction', '🎉'))

    def test_guard_refuses_the_world_and_programs(self):
        code = ('import sys,socket,subprocess;sys.path.insert(0,"sandbox");import guard;guard.install()\n'
                'for f in (lambda: socket.create_connection(("192.0.2.1",443),timeout=1), lambda: socket.getaddrinfo("example.com",443),'
                ' lambda: subprocess.run(["true"])):\n'
                '  try: f(); print("open")\n'
                '  except PermissionError: print("refused")\n')
        out = subprocess.run([sys.executable, '-c', code], cwd=ROOT, capture_output=True, text=True, timeout=30).stdout.split()
        self.assertEqual(out, ['refused'] * 3)

    def test_fence_keeps_a_real_install_untouched(self):
        # OPENCLAW_WORKSPACE names the install, as a real Machine's service sets it; the real home's .openclaw is fenced too
        # The account's home is a made-up one here (guard.real_home stubbed): no test ever writes near the real home
        with tempfile.TemporaryDirectory() as folder:
            real, own, home = Path(folder) / 'real', Path(folder) / 'own', Path(folder) / 'home'
            (real / 'skills').mkdir(parents=True)
            (real / 'USER.md').write_text('mine')
            (home / '.openclaw/workspace').mkdir(parents=True)
            (home / '.openclaw/workspace/USER.md').write_text('sentinel')
            code = ('import os,sys,shutil,sqlite3;from pathlib import Path;sys.path.insert(0,"sandbox");import guard\n'
                    f'real,own,home={str(real)!r},{str(own)!r},{str(home)!r};guard.real_home=lambda: Path(home);guard.fence()\n'
                    'os.mkdir(own);os.symlink(real+"/USER.md",own+"/link.md")\n'
                    'for f in (lambda: open(real+"/USER.md","w"), lambda: open(real+"/USER.md","a"), lambda: os.open(real+"/x",os.O_WRONLY|os.O_CREAT),'
                    ' lambda: os.replace(own+"/a",real+"/USER.md"), lambda: os.remove(real+"/USER.md"), lambda: shutil.rmtree(real+"/skills"),'
                    ' lambda: os.mkdir(real+"/new"), lambda: sqlite3.connect(real+"/events.sqlite"),'
                    ' lambda: open(home+"/.openclaw/workspace/USER.md","w"), lambda: open(own+"/link.md","w")):\n'
                    '  try: f(); print("open")\n'
                    '  except PermissionError: print("refused")\n'
                    'print(open(real+"/USER.md").read()); open(own+"/USER.md","w").write("sandbox"); print("own")\n')
            done = subprocess.run([sys.executable, '-c', code], cwd=ROOT, capture_output=True, text=True, timeout=30,
                                  env={**os.environ, 'OPENCLAW_WORKSPACE': str(real)})
            self.assertEqual(done.stdout.split(), ['refused'] * 10 + ['mine', 'own'], done.stderr)
            self.assertEqual(sorted(p.name for p in real.iterdir()), ['USER.md', 'skills'])
            self.assertEqual((home / '.openclaw/workspace/USER.md').read_text(), 'sentinel')

    def test_the_sandbox_never_writes_the_profile_into_a_real_workspace(self):
        # The incident: something imported machine.config (WORKSPACE) before load.load moved HOME, so the sandbox's
        # made-up profile replaced the owner's USER.md and its skills replaced theirs. Now the load stops instead.
        with tempfile.TemporaryDirectory() as folder:
            real, sandbox = Path(folder) / 'real', Path(folder) / 'sandbox'
            real.mkdir()
            env = {**os.environ, 'OPENCLAW_WORKSPACE': str(real)}
            early = f'import sys;sys.path.insert(0,"sandbox");import stub_network,load;load.load({str(sandbox)!r}, load.parse_states("busy"))'
            done = subprocess.run([sys.executable, '-c', early], cwd=ROOT, capture_output=True, text=True, timeout=120, env=env)
            self.assertNotEqual(done.returncode, 0)
            self.assertIn('imported before the sandbox set HOME', done.stderr)
            self.assertEqual(list(real.iterdir()), [])
            # in a sandbox process machine.config itself refuses the real home's workspace: this import only resolves the
            # path (machine.config reads the account's home itself, so it can't be stubbed) and nothing in it writes
            import guard
            mine = {**env, 'THE_MACHINE_SANDBOX': '1', 'OPENCLAW_WORKSPACE': str(guard.real_home() / '.openclaw/workspace')}
            done = subprocess.run([sys.executable, '-c', 'import machine.config'], cwd=ROOT, capture_output=True, text=True, timeout=60, env=mine)
            self.assertIn('imported before the sandbox set HOME', done.stderr)
            # run.py itself imports nothing that reads machine.config before the load
            imports = 'import sys;sys.path.insert(0,"sandbox");import run;print("machine.config" in sys.modules)'
            self.assertEqual(subprocess.run([sys.executable, '-c', imports], cwd=ROOT, capture_output=True, text=True, timeout=60,
                                            env=env).stdout.strip(), 'False')
            served = (f'import sys;sys.path.insert(0,"sandbox");import load;config,path=load.load({str(sandbox)!r}, load.parse_states("busy"))\n'
                      'import assistant;app=assistant.App(config,path);app.skills.sync()')
            done = subprocess.run([sys.executable, '-c', served], cwd=ROOT, capture_output=True, text=True, timeout=120, env=env)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(list(real.iterdir()), [])
            self.assertIn('Observed from my messages', (sandbox / 'workspace' / 'USER.md').read_text())
            self.assertTrue((sandbox / 'workspace' / 'skills' / 'the-machine').is_dir())


class StatesTest(unittest.TestCase):
    def test_every_state_loads(self):
        for state in ('fresh', 'reviews-off', 'busy', 'all,expired', 'goals'):
            with self.subTest(state=state), tempfile.TemporaryDirectory() as folder:
                code = f'import sys;sys.path.insert(0,"sandbox");import load;load.load({folder!r}, load.parse_states({state!r}))'
                subprocess.run([sys.executable, '-c', code], cwd=ROOT, check=True, capture_output=True, timeout=120)
                config = json.loads((Path(folder) / 'config.json').read_text())
                db = sqlite3.connect(Path(folder) / 'events.sqlite')
                cards = db.execute("SELECT count(*) FROM suggestions").fetchone()[0]
                errors = db.execute("SELECT count(*) FROM checkpoints WHERE error IS NOT NULL").fetchone()[0]
                self.assertEqual(config['review_worker']['enabled'], state != 'reviews-off')
                self.assertEqual(config['telegram_owner'], '')
                self.assertEqual(bool(config.get('fleet')), 'all' in state)
                self.assertEqual(cards == 0, state == 'fresh')
                self.assertEqual(errors, 2 if 'expired' in state else 0)
                self.assertTrue(config['fleet']['url'].startswith('http://127.0.0.1:') if config.get('fleet') else True)
                # the demo (recorded from all) has trips and events in Calendar, and nothing of the Notes that are gone
                kinds = {r[0] for r in db.execute("SELECT DISTINCT kind FROM note_pages WHERE key IS NULL OR key NOT LIKE 'folder:%'")}
                self.assertEqual(kinds, set() if state == 'fresh' else {'trip', 'event'})
                # an owner in use has the phone app and the desktop app (Notifications' Phone and Desktop columns); fresh has neither
                phones = db.execute('SELECT label FROM notify_app_devices').fetchall() if state != 'fresh' else []
                robot = db.execute("SELECT count(*) FROM milestones WHERE name='desktop_app'").fetchone()[0]
                self.assertEqual((len(phones), robot), (0, 0) if state == 'fresh' else (1, 1))
                if state == 'goals':
                    self.assertNotIn('goals', config)
                    self.assertEqual(db.execute('SELECT area,status FROM goals ORDER BY area,status').fetchall(),
                                     [('personal', 'active'), ('personal', 'proposed'), ('work', 'active'), ('work', 'proposed')])
                    self.assertEqual(db.execute("SELECT count(*) FROM suggestions WHERE dedupe_key LIKE 'goal:%'").fetchone()[0], 2)


    def test_features_behind_a_flag_each_have_a_state(self):
        # sandbox/ahead.py: in `all` (the site's demo) only once their flag is on for everyone
        code = ('''import sys, json; sys.path.insert(0, "sandbox"); import ahead, load
print(json.dumps([list(ahead.FLAGS), sorted(ahead.on_for_everyone()), sorted(load.parse_states("all") & set(ahead.FLAGS))]))
ahead.feature_flags.ON_BY_DEFAULT |= {"trip_line"}
print(json.dumps(sorted(load.parse_states("all") & set(ahead.FLAGS))))
config, path = load.load(sys.argv[1], load.parse_states(",".join(ahead.FLAGS)))
from machine.admin import page
from machine.app import recap
from machine.knowledge import trip_notes
from machine.people import detail_page
from machine.routines import spam_auto
import assistant, datetime as dt
store, now = assistant.Store(config["database"]), dt.datetime.now(dt.timezone.utc)
app = type("App", (recap.RecapApp,), {"store": store, "config": config})()
with store.connect() as db:
    said = detail_page.answer(db, "email:mila@northwindanalytics.example", "title")
    out = {"flags": [config.get(f) for f in ahead.FLAGS], "trips": [t["name"] for t in trip_notes.ahead(db, now)], "spam": [m["why"] for m in spam_auto.moved(db)],
           "admin": [page.section(db, k, now.date().isoformat())["n"] for k in ("way", "back", "kept")], "bought": len(page.listed(db)["rows"]),
           "said": [v["value"] for v in said["values"]], "before": [b["value"] for b in said["before"]],
           "plans": [r[0] for r in db.execute("SELECT title FROM suggestions WHERE dedupe_key LIKE 'chat-plan:%'")], "school": [r[0].partition(":")[0].rpartition(" ")[0] and r[1].split(":")[0] for r in db.execute("SELECT title,dedupe_key FROM suggestions WHERE dedupe_key LIKE 'school-day:%'")]}
week = app.recap_page_action("recap_page", {}, True)
print(json.dumps({**out, "lead": week["lead"], "needs": len(week["needs"]), "next": len(week["next"])}))''')
        with tempfile.TemporaryDirectory() as folder:
            env = {**os.environ, 'HOME': folder}
            done = subprocess.run([sys.executable, '-c', code, folder + '/box'], cwd=ROOT, capture_output=True, text=True, timeout=180, env=env)
        self.assertEqual(done.returncode, 0, done.stderr[-2000:])
        (flags, on, shown), later, got = (json.loads(line) for line in done.stdout.splitlines())
        self.assertEqual(on, shown)
        self.assertEqual(later, sorted({*on, 'trip_line'}))
        self.assertRegex(got.pop('lead'), r'^A busy week: \d+ to-dos done, \d+ more than usual\.')
        self.assertEqual(got, {'flags': [True] * len(flags), 'trips': ['Lisbon'], 'spam': ['Cold sales pitch', 'Phishing', 'Fake invoice', 'Marked as spam before', 'Scam'],
                               'admin': [3, 4, 5], 'bought': 9, 'said': ['Head of Data', 'Data Analyst'], 'before': ['Senior Data Lead'],
                               'plans': ['Add to your calendar: Dinner with Elise'], 'school': ['school-day', 'school-day'], 'needs': 3, 'next': 3})


class RoutinesTest(unittest.TestCase):
    def test_its_week_is_there_also_when_its_store_was_made_before_its_now(self):
        code = ('import sys, datetime as dt; sys.path.insert(0, "sandbox"); import load, sqlite3; from pathlib import Path; folder = Path(sys.argv[1]); '
                'config, _ = load.load(folder / "data", {"all"}, base=dt.datetime.now(dt.timezone.utc).replace(microsecond=0) + dt.timedelta(minutes=5), workspace=folder / "workspace"); '
                'print(sqlite3.connect(config["database"]).execute("SELECT count(*) FROM recaps").fetchone()[0])')
        with tempfile.TemporaryDirectory() as folder:
            done = subprocess.run([sys.executable, '-c', code, folder], cwd=ROOT, capture_output=True, text=True, timeout=300, env={**os.environ, 'HOME': folder})
        self.assertEqual((done.returncode, done.stdout.split()[-1:]), (0, ['1']), done.stderr[-2000:])

    def test_weekly_routines_ran_on_their_day_whatever_day_it_is_loaded(self):
        code = ('''import sys, json, datetime as dt; sys.path.insert(0, "sandbox"); import load
from machine.routines import core
import assistant
out = []
for day in range(7):
    base = dt.datetime(2026, 12, 28, 10, 0, tzinfo=dt.timezone.utc) + dt.timedelta(days=day)
    store = assistant.Store(sys.argv[1] + f"/{day}.sqlite")
    load.load_routines(store, base)
    with store.connect() as db:
        for r in core.view(db):
            days = [x["period"] for x in r["runs"] if x["period"][:2] == "20"]
            out.append([day, r["name"], r["rule"], days, core.old_job_due(db, core.get(db, r["id"]), base)])
print(json.dumps(out))''')
        with tempfile.TemporaryDirectory() as folder:
            done = subprocess.run([sys.executable, '-c', code, folder], cwd=ROOT, capture_output=True, text=True, timeout=120, env={**os.environ, 'HOME': folder})
        self.assertEqual(done.returncode, 0, done.stderr[-2000:])
        rows = json.loads(done.stdout)
        ran = [(day, name, [dt.date.fromisoformat(d) for d in days]) for day, name, _, days, _ in rows if days]
        for name, n in (('Weekly Intercom', 3), ('Open deals', 2)):
            mine = [days for _, who, days in ran if who == name]
            self.assertEqual([len(days) for days in mine], [n] * 7)
            self.assertEqual({d.weekday() for days in mine for d in days}, {0}, name)
            self.assertEqual({(a - b).days for days in mine for a, b in zip(days, days[1:])}, {7}, name)
        self.assertLess(max(d.weekday() for _, who, days in ran for d in days if who.startswith('List the emails')), 5)
        self.assertEqual({row[4] for row in rows if row[1] == 'Weekly Intercom'}, {True})  # Turn off the old job? still shows


class MeetingsTest(unittest.TestCase):
    def test_a_family_request_is_about_a_day_still_to_come(self):
        import run  # sandbox/run.py
        today = dt.date(2026, 12, 28)
        self.assertEqual(run.coming({'title': 'Football', 'due': '2026-10-23'}, today)['due'], '2027-01-01')
        self.assertEqual(run.coming({'start': '2026-10-25T12:30'}, today)['start'], '2027-01-03T12:30')
        self.assertEqual(run.coming({'due': '2026-10-26'}, today)['due'], '2027-01-04')  # never today
        self.assertEqual(run.coming({'text': 'Any news about the carpet?'}, today), {'text': 'Any news about the carpet?'})

    def test_moving_off_a_weekend_keeps_a_meeting_on_its_side_of_now(self):
        # Loaded early on a Monday, yesterday's meeting moved from Sunday to later that Monday: it had not happened yet,
        # so a person with few other signals fell out of the Graph's active people and the demo recorded then lost them.
        code = ('''import sys, json, datetime as dt; sys.path.insert(0, "sandbox"); import load
out = []
for hour in range(24 * 14):
    base = dt.datetime(2026, 11, 16, 0, 23, tzinfo=dt.timezone.utc) + dt.timedelta(hours=hour)
    for ago in (*range(-9000, 9000, 211), 1503):
        meant = base - dt.timedelta(minutes=ago)
        got = load.working_hours(meant, 45, ago, base).astimezone(load.BRUSSELS)
        out.append([base.isoformat(), meant.astimezone(load.BRUSSELS).weekday() > 4, ago > 0, got <= base, got.weekday(), got.isoformat()])
print(json.dumps(out))''')
        rows = json.loads(subprocess.run([sys.executable, '-c', code], cwd=ROOT, check=True, capture_output=True, text=True, timeout=60).stdout)
        self.assertEqual([r for r in rows if r[4] > 4], [])
        moved = [r for r in rows if r[1]]
        self.assertGreater(len(moved), 1000)
        self.assertEqual([r for r in moved if r[2] != r[3]], [])
        monday = [r for r in rows if r[0].startswith('2026-11-23T05')]
        self.assertTrue([r for r in monday if r[5].startswith('2026-11-20') and r[1]])  # yesterday's is Friday's, over


class SendStubTest(unittest.TestCase):
    """The sandbox's phone and Telegram stubs hold wherever a send is bound: on assistant, in the module its code came
    from, and in a module the code moves to later (machine/). A send that went around a stub fails here."""

    def test_no_send_goes_around_a_stub(self):
        code = r'''
import json, pathlib, sys, tempfile, types
sys.path.insert(0, "sandbox")
import run
import assistant
names = sorted(run.send_stubs(None))
originals = {name: getattr(assistant, name) for name in names}
# code that moved to machine/ and imported the sends there, as a move does
moved = types.ModuleType("machine.delivery.moved")
moved.__file__ = str(pathlib.Path.cwd() / "machine" / "delivery" / "moved.py")
vars(moved).update(originals)
exec("def deliver(config):\n    telegram(config, {'id': 'c1'}, 'new')\n    push_send(None, config, [], {'title': 'x'}, 'x')\n", vars(moved))
sys.modules[moved.__name__] = moved
folder = pathlib.Path(tempfile.mkdtemp())
sent = run.Sent(folder / "sent.jsonl")
app = types.SimpleNamespace(action_step=lambda transport=None: None)
run.quiet_workers(app, sent)
moved.deliver({})
left = sorted(f"{module.__name__}.{name}" for module in list(sys.modules.values()) if module is not None
              for name in names if vars(module).get(name) is originals[name])
lines = [json.loads(line) for line in (folder / "sent.jsonl").read_text().splitlines()]
print(json.dumps({"left": left, "sent": [line["channel"] for line in lines], "names": names}))
'''
        out = subprocess.run([sys.executable, '-c', code], cwd=ROOT, capture_output=True, text=True, timeout=120)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        found = json.loads(out.stdout.strip().splitlines()[-1])
        self.assertEqual(found['left'], [], 'a send is still bound to the real function: the sandbox would send')
        self.assertEqual(found['sent'], ['telegram', 'push'])
        self.assertEqual(found['names'], ['fleet_notice_push', 'fleet_push', 'fleet_telegram', 'push_send', 'telegram'])


class DemoMachineTest(unittest.TestCase):
    """sandbox/load.py --machine: the made-up day in a real Machine's database, sealed, with no accounts added."""

    def test_loads_sealed_without_accounts_and_only_once(self):
        with tempfile.TemporaryDirectory() as folder:
            config = {'database': str(Path(folder) / 'events.sqlite'), 'owner_name': 'App review',
                      'accounts': [{'id': 'openclaw-gateway', 'service': 'gateway'}]}  # every Machine has its gateway
            path = Path(folder) / 'config.json'
            path.write_text(json.dumps(config))
            code = (f'import os,sys;os.environ["HOME"]={folder!r};sys.path.insert(0,".");import assistant;from machine import message_seal;'
                    f'message_seal.load_key({config["database"]!r}, create=True);assistant.Store({config["database"]!r}, protect=True)')
            subprocess.run([sys.executable, '-c', code], cwd=ROOT, check=True, capture_output=True, timeout=60)
            run = lambda: subprocess.run([sys.executable, 'sandbox/load.py', '--machine', str(path)], cwd=ROOT,
                                         capture_output=True, text=True, timeout=120, env={'HOME': folder, 'PATH': '/usr/bin:/bin'})
            done = run()
            self.assertEqual(done.returncode, 0, done.stderr[-2000:])
            counts = json.loads(done.stdout.strip().splitlines()[-1])
            self.assertGreater(counts['todos'], 10)
            self.assertGreater(counts['promises'], 3)
            self.assertEqual(json.loads(path.read_text()), config)  # no accounts, nothing else changed
            db = sqlite3.connect(config['database'])
            self.assertEqual(db.execute('SELECT count(*) FROM checkpoints').fetchone()[0], 0)  # nothing to sync
            titles = [r[0] for r in db.execute('SELECT title FROM events LIMIT 5')]
            self.assertFalse(any(isinstance(t, str) and 'Demo' in t for t in titles))  # sealed at rest, as on any Machine
            again = run()
            self.assertNotEqual(again.returncode, 0)
            self.assertIn('already has signals', again.stderr)
            path.write_text(json.dumps({**config, 'accounts': config['accounts'] + [{'id': 'work-gmail', 'service': 'gmail'}]}))
            mail = run()
            self.assertNotEqual(mail.returncode, 0)
            self.assertIn('accounts connected', mail.stderr)

    def test_with_accounts_a_connected_ai_finds_mail_a_next_meeting_and_skills(self):
        with tempfile.TemporaryDirectory() as folder:
            gateway = {'id': 'openclaw-gateway', 'service': 'gateway'}
            path = Path(folder) / 'config.json'
            path.write_text(json.dumps({'database': str(Path(folder) / 'events.sqlite'), 'owner_name': 'App review', 'accounts': [gateway]}))
            path.chmod(0o600)
            done = subprocess.run([sys.executable, 'sandbox/load.py', '--machine', str(path), '--accounts'], cwd=ROOT,
                                  capture_output=True, text=True, timeout=120, env={'HOME': folder, 'PATH': '/usr/bin:/bin'})
            self.assertEqual(done.returncode, 0, done.stderr[-2000:])
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)
            config = json.loads(path.read_text())
            self.assertEqual(config['accounts'][0], gateway)
            added = config['accounts'][1:]
            self.assertEqual({a['service'] for a in added}, {'gmail', 'calendar'})
            for account in added:
                self.assertFalse(abilities.signals_on(account))  # never read
                self.assertTrue(account['email'].endswith('.example'))
            app = object.__new__(assistant.App)
            app.config, app.store = config, assistant.Store(config['database'])
            app.store.accounts, app.store.config = config['accounts'], config
            with app.store.connect() as db:
                ai_access.ensure(db)
            reader = {'id': 'c', 'level': 'read', 'area': 'both', 'messages': 1}
            ahead = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=200)).date().isoformat()
            meetings = app.ai_tool_list_events(reader, {'day': ahead, 'days': 7})[0]['events']
            self.assertEqual(len(meetings), 5)  # months after the load there is still a next meeting
            self.assertTrue(all(m['with'][0].get('id') for m in meetings))  # with people the Graph knows
            skills = app.ai_tool_list_skills(reader, {})[0]['skills']
            self.assertEqual({s['id'] for s in skills}, {'sk_sandbox_mine', 'sk_sandbox_learned'})
            self.assertTrue(app.store.events(['work-gmail']))

    def test_its_made_up_sends_say_what_allowed_them_also_once_the_scheduled_ones_time_comes(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'config.json'
            path.write_text(json.dumps({'database': str(Path(folder) / 'events.sqlite'), 'owner_name': 'App review',
                                        'accounts': [{'id': 'openclaw-gateway', 'service': 'gateway'}]}))
            done = subprocess.run([sys.executable, 'sandbox/load.py', '--machine', str(path)], cwd=ROOT,
                                  capture_output=True, text=True, timeout=120, env={'HOME': folder, 'PATH': '/usr/bin:/bin'})
            self.assertEqual(done.returncode, 0, done.stderr[-2000:])
            with assistant.Store(json.loads(path.read_text())['database']).connect() as db:
                [row] = db.execute("SELECT * FROM scheduled_sends WHERE state='waiting'").fetchall()
                send_later.ask_late(db, row, (dt.datetime.fromisoformat(row['send_at']) + dt.timedelta(hours=2)).isoformat())
                lines = [x['by'] for x in activity_log.page(db, kind='messages')['items']]
                self.assertEqual(lines, ['Approved in the to-do'] * 2)  # when it was scheduled, and when it didn't go
                kinds = [json.loads(r[0] or '{}').get('kind') for r in db.execute('SELECT basis FROM action_jobs')]
                self.assertEqual(kinds, ['todo'] * len(kinds))
                self.assertFalse(db.execute("SELECT 1 FROM error_feed WHERE kind='NoApprovalRecorded'").fetchall())

    def test_one_loaded_without_accounts_gets_them_later_with_its_day_kept(self):
        with tempfile.TemporaryDirectory() as folder:
            gateway = {'id': 'openclaw-gateway', 'service': 'gateway'}
            path = Path(folder) / 'config.json'
            path.write_text(json.dumps({'database': str(Path(folder) / 'events.sqlite'), 'owner_name': 'App review', 'accounts': [gateway]}))
            run = lambda *more: subprocess.run([sys.executable, 'sandbox/load.py', '--machine', str(path), *more], cwd=ROOT,
                                               capture_output=True, text=True, timeout=120, env={'HOME': folder, 'PATH': '/usr/bin:/bin'})
            self.assertEqual(run().returncode, 0)
            db = sqlite3.connect(Path(folder) / 'events.sqlite')
            before = db.execute("SELECT count(*) FROM events WHERE source_id NOT LIKE 'sandbox:next-meeting:%'").fetchone()[0]
            todos = db.execute('SELECT count(*) FROM suggestions').fetchone()[0]
            done = run('--accounts')
            self.assertEqual(done.returncode, 0, done.stderr[-2000:])
            config = json.loads(path.read_text())
            self.assertEqual({a['service'] for a in config['accounts'][1:]}, {'gmail', 'calendar'})
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE source_id NOT LIKE 'sandbox:next-meeting:%'").fetchone()[0], before)
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], todos)  # the day as it was
            self.assertGreater(db.execute("SELECT count(*) FROM events WHERE source_id LIKE 'sandbox:next-meeting:%'").fetchone()[0], 200)
            self.assertEqual(db.execute("SELECT count(*) FROM skills WHERE input_event_ids IS NOT NULL").fetchone()[0], 2)
            again = run('--accounts')
            self.assertNotEqual(again.returncode, 0)
            self.assertIn('accounts connected', again.stderr)


if __name__ == '__main__':
    unittest.main()
