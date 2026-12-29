import contextlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import tempfile
import time
import unittest
from unittest import mock
from machine.fleet import core as fleet
import machine.main as machine_main
import onboarding
from machine.sources import reading as sources

from machine import work_removal  # noqa: E402

NOW = '2026-10-21T10:00:00+00:00'
ACCOUNTS = [
    {'id': 'acme-gmail', 'service': 'gmail', 'email': 'alex@acme.com', 'boundary': 'work:Acme'},
    {'id': 'acme-calendar', 'service': 'calendar', 'email': 'alex@eu.acme.com', 'boundary': 'work:Acme'},
    {'id': 'acme-intercom', 'service': 'intercom', 'credential': 'intercom-acme', 'boundary': 'work:Acme'},
    {'id': 'side-gmail', 'service': 'gmail', 'email': 'alex@gmail.com', 'boundary': 'work:Acme'},
    {'id': 'personal-gmail', 'service': 'gmail', 'email': 'alex@gmail.com', 'boundary': 'personal:me'},
    {'id': 'other-slack', 'service': 'slack', 'email': 'alex@othercorp.com', 'boundary': 'work:Othercorp'},
]


def event(account, source, text):
    return {'account_id': account, 'source_id': source, 'kind': 'gmail.message', 'occurred_at': NOW, 'title': text,
            'body': text, 'metadata': {}, 'deleted': False}


class Matching(unittest.TestCase):
    def test_company_address_and_its_boundary_go_personal_and_other_companies_stay(self):
        found = {a['id']: why for a, why in work_removal.matching({'accounts': ACCOUNTS}, ['acme.com'], ['Acme'])}
        self.assertEqual(found, {'acme-gmail': 'address', 'acme-calendar': 'address', 'acme-intercom': 'boundary'})

    def test_boundary_alone_from_the_fleet_name_and_nothing_without_a_match(self):
        found = {a['id'] for a, _ in work_removal.matching({'accounts': ACCOUNTS}, [], ['ACME'])}
        self.assertEqual(found, {'acme-intercom'})  # without the domain an address in the boundary is not known to be theirs
        self.assertEqual(work_removal.matching({'accounts': ACCOUNTS}, ['example.org'], ['Nobody']), [])
        self.assertEqual(work_removal.matching({'accounts': ACCOUNTS}, ['not a domain', '@'], []), [])

    def test_the_owners_own_marking_comes_first(self):
        accounts = [dict(a) for a in ACCOUNTS] + [
            {'id': 'acme-personal', 'service': 'gmail', 'email': 'alex.home@acme.com', 'boundary': 'personal:me', 'boundary_by': 'owner'},
            {'id': 'marked-work', 'service': 'gmail', 'email': 'alex.acme@gmail.com', 'boundary': 'work:Acme', 'boundary_by': 'owner'},
            {'id': 'marked-other', 'service': 'gmail', 'email': 'alex@acme.com', 'boundary': 'work:Othercorp', 'boundary_by': 'owner'}]
        found = {a['id']: why for a, why in work_removal.matching({'accounts': accounts}, ['acme.com'], ['Acme'])}
        self.assertEqual(found, {'acme-gmail': 'address', 'acme-calendar': 'address', 'acme-intercom': 'boundary', 'marked-work': 'marked'})
        # A company named otherwise on the Machine: marked Work at its domain is enough
        renamed = [{'id': 'hq', 'service': 'gmail', 'email': 'alex@acme.com', 'boundary': 'work:Acme HQ', 'boundary_by': 'owner'},
                   {'id': 'hq-slack', 'service': 'slack', 'boundary': 'work:Acme HQ', 'boundary_by': 'owner'}]
        self.assertEqual({a['id'] for a, _ in work_removal.matching({'accounts': renamed}, ['acme.com'], ['Acme Inc'])}, {'hq', 'hq-slack'})


    def test_a_task_app_goes_only_as_the_companys_own_sign_in(self):
        # it holds Personal tasks too: being set or marked Work for the company is not enough
        accounts = [dict(a) for a in ACCOUNTS] + [
            {'id': 'todoist', 'service': 'todoist', 'boundary': 'work:Acme', 'boundary_by': 'owner'},
            {'id': 'tasks', 'service': 'google_tasks', 'email': 'alex@gmail.com', 'boundary': 'work:Acme'},
            {'id': 'acme-tasks', 'service': 'ms_todo', 'email': 'alex@acme.com', 'boundary': 'personal:me'}]
        found = {a['id']: why for a, why in work_removal.matching({'accounts': accounts}, ['acme.com'], ['Acme'])}
        self.assertEqual(found, {'acme-gmail': 'address', 'acme-calendar': 'address', 'acme-intercom': 'boundary', 'acme-tasks': 'address'})
        # its old setting names no company: one at Acme set to another company never takes that company's connections
        accounts += [{'id': 'beta-code', 'service': 'github', 'boundary': 'work:Beta'},
                     {'id': 'acme-tasks-2', 'service': 'google_tasks', 'email': 'sam@acme.com', 'boundary': 'work:Beta'}]
        found = {a['id'] for a, _ in work_removal.matching({'accounts': accounts}, ['acme.com'], ['Acme'])}
        self.assertNotIn('beta-code', found)
        self.assertIn('acme-tasks-2', found)


LEFT, STAYS = 'fl_' + 'b' * 16, 'fl_' + 'a' * 16
# Sam works at an agency and is in a client's Work Fleet, Beta
SAM = [
    {'id': 'beta-mail', 'service': 'gmail', 'email': 'sam@beta.example', 'boundary': 'work:Beta', 'boundary_by': 'guess'},
    {'id': 'beta-slack', 'service': 'slack', 'boundary': 'work:Beta', 'boundary_by': 'owner'},
    {'id': 'agency-mail', 'service': 'gmail', 'email': 'sam@agency.example', 'boundary': 'work:Agency', 'boundary_by': 'owner'},
    {'id': 'agency-calendar', 'service': 'calendar', 'email': 'sam@agency.example', 'boundary': 'work:Agency', 'boundary_by': 'guess'},
    {'id': 'agency-slack', 'service': 'slack', 'boundary': 'work:Agency', 'boundary_by': 'owner'},
    {'id': 'agency-crm', 'service': 'salesflare', 'boundary': 'work:Agency', 'boundary_by': 'guess'},
    {'id': 'home', 'service': 'gmail', 'email': 'sam@gmail.com', 'boundary': 'personal:me', 'boundary_by': 'owner'}]
AGENCY = {'agency-mail', 'agency-calendar', 'agency-slack', 'agency-crm'}


class AnotherCompany(unittest.TestCase):
    """Leaving a client's Work Fleet never takes the owner's own company's accounts, whatever the control plane sends."""

    def sort(self, accounts=SAM, domains=('beta.example',), companies=('Beta',), **more):
        going, kept = work_removal.sorted_out({'accounts': accounts, **more.pop('config', {})}, domains, companies, **more)
        return {a['id'] for a, _ in going}, {a['id'] for a in kept}

    def directory(self, *fleets):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        db = Path(temp.name) / 'events.sqlite'
        with contextlib.closing(sqlite3.connect(db)) as con:
            con.execute('CREATE TABLE fleet_meta(key TEXT PRIMARY KEY, value TEXT)')
            con.execute("INSERT INTO fleet_meta VALUES('directory',?)", (json.dumps({'fleets': list(fleets)}),))
            con.commit()
        return {'database': str(db)}

    def test_a_control_plane_from_before_that_names_the_owners_own_domain_too(self):
        # a colleague was in Beta as well, or Sam was an admin there: it sent both domains
        going, kept = self.sort(domains=['agency.example', 'beta.example'])
        self.assertEqual(going, {'beta-mail', 'beta-slack'})
        self.assertEqual(kept, {'agency-mail', 'agency-calendar'})  # said in the result: at a domain it was asked to take

    def test_a_new_control_plane_says_what_it_could_not_tell(self):
        going, kept = self.sort(stays={'domains': [], 'companies': []}, unsure=['agency.example'])
        self.assertEqual((going, kept), ({'beta-mail', 'beta-slack'}, {'agency-mail', 'agency-calendar'}))

    def test_a_fleet_whose_name_is_not_its_domains(self):
        accounts = [dict(a, boundary=str(a['boundary']).replace('work:Beta', 'work:Beta')) for a in SAM]
        going, _ = self.sort(accounts, companies=['Team Blue'], stays={'domains': [], 'companies': []})
        self.assertEqual(going, {'beta-mail', 'beta-slack'})
        # from a control plane from before nothing says beta.example is Team Blue's: kept, and said
        going, kept = self.sort(accounts, companies=['Team Blue'])
        self.assertEqual((going, kept), (set(), {'beta-mail'}))

    def test_an_owners_mark_for_a_company_with_a_similar_name_stays(self):
        accounts = [{'id': 'labs', 'service': 'gmail', 'email': 'sam@betalabs.example', 'boundary': 'work:Beta Labs', 'boundary_by': 'owner'},
                    {'id': 'labs-slack', 'service': 'slack', 'boundary': 'work:Beta Labs', 'boundary_by': 'owner'},
                    {'id': 'labs-crm', 'service': 'salesflare', 'boundary': 'work:Beta Labs', 'boundary_by': 'guess'},
                    {'id': 'beta-bv', 'service': 'intercom', 'boundary': 'work:BETA BV', 'boundary_by': 'owner'},
                    {'id': 'at-beta', 'service': 'gmail', 'email': 'sam.agency@beta.example', 'boundary': 'work:Agency', 'boundary_by': 'owner'}]
        for more in ({}, {'stays': {'domains': [], 'companies': []}}):
            going, kept = self.sort(accounts, **more)
            self.assertEqual(going, {'beta-bv'})  # the same company with its legal form
            self.assertEqual(kept, {'labs', 'labs-slack', 'labs-crm', 'at-beta'})

    def test_a_partners_workspace_joined_with_the_companys_address_stays(self):
        at = lambda i, service, boundary: {'id': i, 'service': service, 'email': 'sam@beta.example', 'boundary': boundary, 'boundary_by': 'guess'}  # noqa: E731
        going, kept = self.sort([at('partner-slack', 'slack', 'work:Partner'), at('partner-mail', 'gmail', 'work:Partner'), at('crm', 'salesflare', 'work:Main'),
                                 at('beta-slack', 'slack', 'work:Beta'), at('beta-mail', 'gmail', 'work:Main'), at('beta-calendar', 'calendar', None)])
        self.assertEqual((going, kept), ({'beta-slack', 'beta-mail', 'beta-calendar'}, {'partner-slack', 'partner-mail', 'crm'}))

    def test_names_in_other_scripts_are_not_one_company(self):
        accounts = [{'id': 'a', 'service': 'slack', 'boundary': 'work:Ромашка', 'boundary_by': 'owner'},
                    {'id': 'b', 'service': 'slack', 'boundary': 'work:Василек', 'boundary_by': 'owner'}]
        self.assertEqual(self.sort(accounts, [], ['Ромашка'])[0], {'a'})

    def test_accounts_of_a_fleet_they_stay_in_are_kept(self):
        fleet_of = lambda i, name, *people: {'id': i, 'kind': 'work', 'name': name, 'members': [
            {'role': role, 'account_email': email} for role, email in people]}
        # The same company runs both Fleets: leaving one takes nothing the other still uses
        both = self.directory(fleet_of(LEFT, 'Beta', ('owner', 'bo@beta.example')),
                              fleet_of(STAYS, 'Beta Support', ('owner', 'bo@beta.example'), ('member', 'sam@agency.example')))
        self.assertEqual(self.sort(config=both, fleet_id=LEFT), (set(), {'beta-mail', 'beta-slack'}))
        # Another company's Fleet, on this Machine's own directory: also with a control plane from before
        agency = self.directory(fleet_of(STAYS, 'Agency', ('owner', 'ann@agency.example'), ('member', 'sam@agency.example')))
        for more in ({}, {'stays': {'domains': [], 'companies': []}}):
            going, kept = self.sort(domains=['agency.example', 'beta.example'], companies=['Beta'], config=agency, fleet_id=LEFT, **more)
            self.assertEqual((going, kept), ({'beta-mail', 'beta-slack'}, {'agency-mail', 'agency-calendar'}))
        # The Fleet left may still be listed, and what the control plane says counts next to it
        listed = self.directory(fleet_of(LEFT, 'Beta', ('owner', 'bo@beta.example')))
        self.assertEqual(self.sort(config=listed, fleet_id=LEFT)[0], {'beta-mail', 'beta-slack'})
        self.assertEqual(self.sort(stays={'domains': ['beta.example'], 'companies': ['Beta']}, fleet_id=LEFT)[0], set())

    def test_the_owners_own_companys_messages_and_to_dos_stay_and_the_safety_copy_brings_the_rest_back(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        folder = Path(temp.name)
        path, db = folder / 'config.json', folder / 'events.sqlite'
        path.write_text(json.dumps({'database': str(db), 'accounts': SAM, 'credentials': {}}))
        store = machine_main.Store(db)
        for account in ('beta-mail', 'agency-mail', 'agency-slack', 'home'):
            store.commit_page(account, {'cursor': account}, [event(account, account + '-1', 'word' + account.replace('-', ''))])
        with store.connect() as con:
            ids = {r['source_id']: r['id'] for r in con.execute('SELECT id,source_id FROM events')}
            for account in ('beta-mail', 'agency-mail', 'agency-slack'):
                con.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,'pending',?)",
                            (account, account, account, account, json.dumps([ids[account + '-1']]), json.dumps([account]), NOW))

        def there():
            with store.connect() as con:
                return ({r[0] for r in con.execute('SELECT DISTINCT account_id FROM events')},
                        {r[0] for r in con.execute('SELECT id FROM suggestions')})
        before = there()
        result = work_removal.remove(path, ['agency.example', 'beta.example'], ['Beta'], store=store, fleet_id=LEFT,
                                     run=lambda *a, **k: self.fail('no sign-in of theirs goes'))
        self.assertEqual({a['id'] for a in result['accounts']}, {'beta-mail', 'beta-slack'})
        self.assertEqual(result['kept'], [{'id': 'agency-mail', 'service': 'gmail', 'email': 'sam@agency.example'},
                                          {'id': 'agency-calendar', 'service': 'calendar', 'email': 'sam@agency.example'}])
        self.assertEqual({a['id'] for a in json.loads(path.read_text())['accounts']}, AGENCY | {'home'})
        work_removal.settle(json.loads(path.read_text()), store)
        self.assertEqual(there(), ({'agency-mail', 'agency-slack', 'home'}, {'agency-mail', 'agency-slack'}))
        # Back from the safety copy, as docs/fleet.md says: the service stopped, its files put back, then started
        copy = folder / 'work-removal-backups' / result['backup']
        for name in ('events.sqlite-wal', 'events.sqlite-shm', work_removal.PENDING):
            (folder / name).unlink(missing_ok=True)
        for item in copy.iterdir():
            shutil.copy2(item, folder / item.name)
        store = machine_main.Store(db)
        self.assertEqual(there(), before)
        self.assertEqual(len(store.events(['beta-mail'], query='wordbetamail')), 1)
        self.assertEqual(json.loads(path.read_text())['accounts'], SAM)
        self.assertIsNone(work_removal.settle(json.loads(path.read_text()), store))  # and its start takes nothing again
        self.assertEqual(there(), before)


class Removal(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.db = self.dir / 'events.sqlite'
        secret = self.dir / 'intercom.env'
        secret.write_text('INTERCOM_TOKEN=x\n')
        self.config = {'database': str(self.db), 'accounts': [{**a, 'own_id': True} for a in ACCOUNTS],
                       'credentials': {'intercom-acme': str(secret), 'api-token': str(self.dir / 'api-token')}}
        self.path = self.dir / 'config.json'
        self.path.write_text(json.dumps(self.config))
        self.store = machine_main.Store(self.db)
        for account in ('acme-gmail', 'acme-intercom', 'personal-gmail'):
            self.store.commit_page(account, {'cursor': account}, [event(account, f'{account}-1', f'word{account.replace("-", "")} hello'),
                                                                  event(account, f'{account}-2', 'second')])
        with self.store.connect() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            cards = [('work', [ids['acme-gmail-1'], ids['acme-intercom-1']], ['acme-gmail', 'acme-intercom']),
                     ('mixed', [ids['acme-gmail-2'], ids['personal-gmail-1']], ['acme-gmail', 'personal-gmail']),
                     ('home', [ids['personal-gmail-2']], ['personal-gmail'])]
            for card, events, accounts in cards:
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,'pending',?)",
                           (card, card, card, card, json.dumps(events), json.dumps(accounts), NOW))
                db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,'approve','','dashboard',?)",
                           ('d-' + card, card, NOW))
                db.execute("INSERT INTO decision_annotations(decision_id,status,reason) VALUES(?,'ok','')", ('d-' + card,))
                db.execute("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_body,after_body,source,created_at) "
                           "VALUES(?,?,'a','b','edit','x','y','dashboard',?)", ('e-' + card, card, NOW))
                db.execute("INSERT INTO deliveries(suggestion_id,status,updated_at) VALUES(?,'sent',?)", (card, NOW))
            self.ids = ids

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(sql, args)]

    def test_removes_work_accounts_and_only_what_came_from_them(self):
        restarted = []
        result = work_removal.remove(self.path, ['acme.com'], ['Acme'], restart=lambda: restarted.append(1), store=self.store)
        self.assertEqual(sorted(a['id'] for a in result['accounts']), ['acme-calendar', 'acme-gmail', 'acme-intercom'])
        self.assertEqual((result['events'], result['cards'], result['drafts'], result['secrets']), (4, 1, 1, 1))
        self.assertEqual(restarted, [1])
        saved = json.loads(self.path.read_text())
        self.assertEqual([a['id'] for a in saved['accounts']], ['side-gmail', 'personal-gmail', 'other-slack'])
        self.assertNotIn('intercom-acme', saved['credentials'])
        self.assertIn('api-token', saved['credentials'])
        self.assertFalse((self.dir / 'intercom.env').exists())
        self.assertFalse(self.path.with_name('config.json.bak').exists())  # it still listed them
        self.assertEqual(self.rows('SELECT DISTINCT account_id FROM events'), [('personal-gmail',)])
        self.assertEqual(self.rows('SELECT id FROM suggestions ORDER BY id'), [('home',), ('mixed',)])
        self.assertEqual(self.rows('SELECT id FROM decisions ORDER BY id'), [('d-home',), ('d-mixed',)])
        self.assertEqual(self.rows('SELECT suggestion_id FROM draft_edits ORDER BY 1'), [('home',), ('mixed',)])
        self.assertEqual(self.rows('SELECT account_id FROM checkpoints'), [('personal-gmail',)])
        self.assertEqual(self.store.events(['acme-gmail', 'acme-intercom'], query='wordacmegmail'), [])
        self.assertEqual(len(self.store.events(['personal-gmail'], query='wordpersonalgmail')), 1)
        with self.store.connect() as db:
            db.execute("INSERT INTO event_search(event_search,rank) VALUES('integrity-check',1)")
        # The safety copy holds everything as it was, privately, until it is pruned
        folder = self.dir / 'work-removal-backups' / result['backup']
        self.assertEqual(len(json.loads((folder / 'config.json').read_text())['accounts']), len(ACCOUNTS))
        self.assertTrue((folder / 'events.sqlite').is_file())
        self.assertEqual(os.stat(folder).st_mode & 0o777, 0o700)
        self.assertEqual(os.stat(folder / 'events.sqlite').st_mode & 0o777, 0o600)
        old = time.time() - 8 * 86400
        os.utime(folder, (old, old))
        self.assertEqual(work_removal.prune(self.config), 1)
        self.assertFalse(folder.exists())

    def test_a_table_added_later_loses_the_companys_rows_too_whatever_its_name(self):
        odd = '"new ""notes"" {marks} {}; DROP TABLE events; --"'
        with self.store.connect() as db:
            work = db.execute("SELECT id FROM events WHERE account_id='acme-gmail'").fetchone()[0]
            own = db.execute("SELECT id FROM events WHERE account_id='personal-gmail'").fetchone()[0]
            db.execute(f'CREATE TABLE {odd}(event_id INTEGER,suggestion_id TEXT,account_id TEXT,note TEXT)')
            db.executemany(f'INSERT INTO {odd} VALUES(?,?,?,?)', [
                (work, None, None, 'its message'), (None, None, 'acme-gmail', 'its account'), (own, 'home', 'personal-gmail', 'stays')])
        work_removal.remove(self.path, ['acme.com'], ['Acme'], restart=lambda: None, store=self.store)
        self.assertEqual(self.rows(f'SELECT note FROM {odd}'), [('stays',)])

    def test_a_task_imported_as_a_work_to_do_goes_with_the_companys_data_and_the_task_app_stays(self):
        from machine.todos import task_sync
        tasks = {'id': 'todoist', 'service': 'todoist', 'email': 'alex@gmail.com', 'boundary': 'work:Acme'}
        self.config['accounts'].append(tasks)
        self.path.write_text(json.dumps(self.config))
        self.store.commit_page('todoist', None, [{**event('todoist', task_sync.SOURCE + 't1', 'Send Acme the deck'), 'kind': 'todoist.task'},
                                                 {**event('todoist', task_sync.SOURCE + 't2', 'Book the dentist'), 'kind': 'todoist.task'}])
        self.store.commit_page('acme-gmail', None, [{**event('acme-gmail', 'owner:w1', 'Send Acme the deck'), 'kind': 'owner.card'}])
        self.store.commit_page('personal-gmail', None, [{**event('personal-gmail', 'owner:p1', 'Book the dentist'), 'kind': 'owner.card'}])
        with self.store.connect() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            task_sync.ensure(db)
            for card, events, account, external in (('task-work', ['owner:w1', task_sync.SOURCE + 't1'], 'acme-gmail', 't1'),
                                                    ('task-home', ['owner:p1', task_sync.SOURCE + 't2'], 'personal-gmail', 't2')):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,'pending',?)",
                           (card, card, card, card, json.dumps([ids[e] for e in events]), json.dumps([account]), NOW))
                task_sync.link(db, 'todoist', 'todoist', external, card, 'owner')
        work_removal.remove(self.path, ['acme.com'], ['Acme'], restart=lambda: None, store=self.store)
        self.assertEqual(self.rows("SELECT id FROM suggestions WHERE id LIKE 'task-%'"), [('task-home',)])  # the Work one went
        self.assertEqual(self.rows('SELECT suggestion_id FROM task_links ORDER BY 1'), [('task-home',)])
        self.assertEqual(len(self.rows("SELECT id FROM events WHERE account_id='todoist'")), 2)  # the app's own tasks stay
        self.assertIn('todoist', [a['id'] for a in json.loads(self.path.read_text())['accounts']])

    def kept_files(self):
        """A WhatsApp photo and a file added to a to-do on each side, and the Do it job folders of two to-dos."""
        self.config['attachment_root'] = str(self.dir / 'attachments')
        self.path.write_text(json.dumps(self.config))
        photos, chat, jobs = self.dir / 'whatsapp-photos', self.dir / 'chat-files', self.dir / 'attachments'
        with self.store.connect() as db:
            for photo, account, card in (('wp-work', 'acme-gmail', 'work'), ('wp-home', 'personal-gmail', 'home')):
                db.execute("INSERT INTO whatsapp_photos(id,account_id,source_id,chat_id,message_id,status,created_at,updated_at) "
                           "VALUES(?,?,?,'c','m','read',?,?)", (photo, account, account + '-1', NOW, NOW))
                db.execute("INSERT INTO chat_files(id,suggestion_id,decision_id,name,mime,size,created_at) VALUES(?,?,?,'a.png','image/png',5,?)",
                           ('cf_' + card, card, 'd-' + card, NOW))
                db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,?,?,'done',?,?)",
                           (card, 'd-' + card, 'job-' + card, NOW, NOW))
                for path in (photos / photo, chat / ('cf_' + card), jobs / ('job-' + card) / 'invoice.pdf'):
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(b'bytes of ' + card.encode())
        return photos, chat, jobs

    def test_the_files_of_what_goes_leave_the_disk(self):
        photos, chat, jobs = self.kept_files()
        work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        self.assertEqual(self.rows('SELECT id FROM whatsapp_photos'), [('wp-home',)])
        self.assertEqual(sorted(p.name for p in photos.iterdir()), ['wp-home'])
        self.assertEqual(sorted(p.name for p in chat.iterdir()), ['cf_home'])
        self.assertEqual(sorted(p.name for p in jobs.iterdir()), ['job-home'])
        self.assertEqual((jobs / 'job-home/invoice.pdf').read_bytes(), b'bytes of home')

    def test_agent_job_folders_and_prompt_receipts_of_what_goes_leave_the_disk(self):
        from machine.agents import jobs as agent_jobs
        from machine.app import feedback
        self.config['prompt_receipts'] = str(self.dir / 'prompt-receipts')
        self.path.write_text(json.dumps(self.config))
        root, receipts = self.dir / 'agent-jobs', self.dir / 'prompt-receipts'
        jobs = {'work': 'aj_' + '1' * 16, 'home': 'aj_' + '2' * 16}
        with self.store.connect() as db:
            db.executescript(agent_jobs.SCHEMA)
            for card, job in jobs.items():
                db.execute("INSERT INTO agent_jobs(id,suggestion_id,tool,place,status,brief,created_at,updated_at) "
                           "VALUES(?,?,'claude','local','done','brief',?,?)", (job, card, NOW, NOW))
                db.execute("INSERT INTO feedback_prompts(request_id,suggestion_id,card_id,title,status,created_at,updated_at) "
                           "VALUES(?,?,?,'t','sent',?,?)", ('req-' + card, card, card, NOW, NOW))
                for path in (root / job / 'work/BRIEF.md', root / job / 'work/card/messages.md',
                             receipts / feedback.prompt_receipt_name('req-' + card)):
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text('about ' + card)
            # a row whose id is not a job's: its folder is never one of ours to remove
            db.execute("INSERT INTO agent_jobs(id,suggestion_id,tool,place,status,brief,created_at,updated_at) "
                       "VALUES('not-a-job','work','claude','local','done','brief',?,?)", (NOW, NOW))
        (root / 'not-a-job').mkdir()
        (root / 'not-a-job/keep.md').write_text('not ours')
        work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        self.assertEqual(sorted(p.name for p in root.iterdir()), sorted([jobs['home'], 'not-a-job']))
        self.assertEqual((root / jobs['home'] / 'work/BRIEF.md').read_text(), 'about home')
        self.assertEqual([p.name for p in receipts.iterdir()], [feedback.prompt_receipt_name('req-home')])

    def test_a_row_id_that_is_not_one_file_name_never_reaches_outside_its_folder(self):
        photos, _, _ = self.kept_files()
        with self.store.connect() as db:
            db.execute("INSERT INTO whatsapp_photos(id,account_id,source_id,chat_id,message_id,status,created_at,updated_at) "
                       "VALUES('..','acme-gmail','acme-gmail-2','c','m','read',?,?)", (NOW, NOW))
        (self.dir / 'keep.txt').write_text('next to the database')
        work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        self.assertEqual((self.dir / 'keep.txt').read_text(), 'next to the database')
        self.assertTrue(self.db.is_file())
        self.assertEqual(sorted(p.name for p in photos.iterdir()), ['wp-home'])

    def test_files_a_crash_left_behind_go_with_the_next_sweep(self):
        from machine import chat_files
        from machine.sources import whatsapp_images
        photos, chat, _ = self.kept_files()
        with mock.patch.object(work_removal, '_drop_files'):  # the rows went, the files not
            work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        (photos / 'wp-new').write_bytes(b'a photo about to get its row')
        old = time.time() - 2 * 86400
        for path in (photos / 'wp-work', photos / 'wp-home', chat / 'cf_work', chat / 'cf_home'):
            os.utime(path, (old, old))
        with self.store.connect() as db:
            whatsapp_images.sweep(db, self.config, ['personal-gmail'])
            chat_files.sweep(db, self.config, NOW)
        self.assertEqual(sorted(p.name for p in photos.iterdir()), ['wp-home', 'wp-new'])
        self.assertEqual(sorted(p.name for p in chat.iterdir()), ['cf_home'])

    def test_restart_after_config_save_finishes_the_removal(self):
        with mock.patch.object(work_removal, '_forget_google', side_effect=RuntimeError('interrupted')):
            with self.assertRaises(RuntimeError):
                work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        saved = json.loads(self.path.read_text())
        self.assertNotIn('acme-gmail', [a['id'] for a in saved['accounts']])
        self.assertTrue((self.dir / work_removal.PENDING).is_file())
        self.assertIsNone(json.loads((self.dir / work_removal.PENDING).read_text())['fleets'])  # no Fleet id: as wide as before
        result = work_removal.settle(saved, self.store)
        self.assertEqual(result['events'], 4)
        self.assertEqual(self.rows('SELECT DISTINCT account_id FROM events'), [('personal-gmail',)])

    def test_the_fleet_left_is_noted_so_settle_stays_with_it(self):
        left = 'fl_' + 'a' * 16
        with mock.patch.object(work_removal, '_forget_google', side_effect=RuntimeError('interrupted')):
            with self.assertRaises(RuntimeError):
                work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store, fleet_id=left)
        self.assertEqual(json.loads((self.dir / work_removal.PENDING).read_text())['fleets'], [left])
        with mock.patch.object(work_removal, 'purge', return_value={}) as purge:
            work_removal.settle(json.loads(self.path.read_text()), self.store)
        self.assertEqual(purge.call_args.kwargs['fleets'], [left])

    def test_failed_recovery_note_flush_does_not_change_accounts_or_credentials(self):
        with mock.patch.object(work_removal.os, 'fsync', side_effect=OSError('flush failed')):
            with self.assertRaises(OSError):
                work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        self.assertTrue((self.dir / 'intercom.env').is_file())
        self.assertIn('acme-gmail', [a['id'] for a in json.loads(self.path.read_text())['accounts']])

    def test_failed_config_save_does_not_delete_credentials(self):
        import onboarding
        with mock.patch.object(onboarding, 'save', side_effect=OSError('disk full')):
            with self.assertRaises(OSError):
                work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        self.assertTrue((self.dir / 'intercom.env').is_file())
        self.assertIn('acme-gmail', [a['id'] for a in json.loads(self.path.read_text())['accounts']])

    def test_twice_finds_nothing_and_settle_removes_what_a_late_sync_stored(self):
        work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        self.store.commit_page('acme-gmail', {'cursor': 'late'}, [event('acme-gmail', 'late', 'late one')])
        again = work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        self.assertEqual((again['accounts'], again['events']), ([], 0))
        settled = work_removal.settle(json.loads(self.path.read_text()), self.store)
        self.assertEqual(settled['events'], 1)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM events WHERE account_id='acme-gmail'"), [(0,)])
        self.assertIsNone(work_removal.settle(json.loads(self.path.read_text()), self.store))  # once

    def test_work_sign_ins_go_personal_ones_stay(self):
        token = self.dir / 'microsoft-alex-acme-com'
        token.write_text('{}')
        Path(str(token) + '.lock').write_text('')
        keyring = self.dir / 'keyring'
        keyring.mkdir()
        config = json.loads(self.path.read_text())
        config['gog_keyring_dir'] = str(keyring)
        config['credentials'].update({'microsoft-alex-acme-com': str(token), 'gog-password': str(self.dir / 'gog-password')})
        (self.dir / 'gog-password').write_text('pw')
        for a in config['accounts']:
            if a['id'] in ('acme-gmail', 'personal-gmail', 'side-gmail'):
                a.update(transport='gog', client='mine')
        config['accounts'].append({'id': 'acme-outlook', 'service': 'outlook', 'transport': 'graph', 'email': 'alex@acme.com',
                                   'credential': 'microsoft-alex-acme-com', 'boundary': 'work:Acme'})
        self.path.write_text(json.dumps(config))
        for email in ('alex@acme.com', 'alex@gmail.com'):
            sources.gog_token_path(config, {'email': email, 'client': 'mine'}).write_text('token')
        calls = []
        def run(command, **kwargs):
            calls.append(command)
            self.assertEqual(kwargs['env']['GOG_KEYRING_PASSWORD'], 'pw')
            return type('Done', (), {'returncode': 0})()
        result = work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store, run=run)
        self.assertEqual(result['signins'], 2)
        self.assertEqual(calls, [['gog', 'auth', 'remove', 'alex@acme.com', '--client', 'mine', '--force', '--no-input']])
        self.assertFalse(sources.gog_token_path(config, {'email': 'alex@acme.com', 'client': 'mine'}).exists())
        self.assertTrue(sources.gog_token_path(config, {'email': 'alex@gmail.com', 'client': 'mine'}).exists())
        self.assertFalse(token.exists())
        self.assertFalse(Path(str(token) + '.lock').exists())
        self.assertNotIn('microsoft-alex-acme-com', json.loads(self.path.read_text())['credentials'])

    def test_marked_personal_at_the_company_domain_stays_with_its_sign_in(self):
        config = json.loads(self.path.read_text())
        for a in config['accounts']:
            if a['id'] == 'acme-gmail':
                a.update(transport='gog', client='mine', boundary='personal:me', boundary_by='owner')
        self.path.write_text(json.dumps(config))
        result = work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store, run=lambda *a, **k: self.fail('kept'))
        self.assertNotIn('acme-gmail', [a['id'] for a in result['accounts']])
        self.assertEqual(result['signins'], 0)
        self.assertIn('acme-gmail', [a['id'] for a in json.loads(self.path.read_text())['accounts']])

    def disconnect(self, *ids):
        for account in ids:
            onboarding.disconnect(self.path, account)

    def test_an_account_disconnected_before_leaving_goes_by_the_same_rules(self):
        self.store.commit_page('other-slack', {}, [event('other-slack', 'other-slack-1', 'theirs')])
        self.disconnect('acme-gmail', 'acme-intercom', 'personal-gmail', 'other-slack')
        saved = json.loads(self.path.read_text())
        self.assertTrue(saved['left_accounts']['acme-intercom'].pop('at'))
        self.assertEqual(saved['left_accounts']['acme-intercom'], {'id': 'acme-intercom', 'service': 'intercom', 'boundary': 'work:Acme', 'order': 2, 'own': True})  # no credential
        self.assertEqual(len(self.rows('SELECT 1 FROM events')), 7)  # a disconnect alone keeps what they brought in
        result = work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        self.assertEqual({a['id'] for a in result['accounts']}, {'acme-calendar', 'acme-gmail', 'acme-intercom'})
        self.assertEqual((result['events'], result['cards'], result['past']), (4, 1, []))
        self.assertEqual(self.rows('SELECT DISTINCT account_id FROM events ORDER BY 1'), [('other-slack',), ('personal-gmail',)])
        self.assertEqual(set(json.loads(self.path.read_text())['left_accounts']), {'personal-gmail', 'other-slack'})
        copy = self.dir / 'work-removal-backups' / result['backup']  # and it can be undone for 7 days
        with contextlib.closing(sqlite3.connect(copy / 'events.sqlite')) as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM events WHERE account_id LIKE 'acme-%'").fetchone()[0], 4)
        self.assertIn('acme-gmail', json.loads((copy / 'config.json').read_text())['left_accounts'])

    def test_with_only_disconnected_accounts_left_theirs_still_goes(self):
        self.disconnect('acme-gmail', 'acme-calendar', 'acme-intercom')
        result = work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        self.assertEqual({a['id'] for a in result['accounts']}, {'acme-gmail', 'acme-intercom'})  # the calendar brought nothing in
        self.assertEqual(self.rows('SELECT DISTINCT account_id FROM events'), [('personal-gmail',)])

    def test_history_of_accounts_it_cannot_judge_stays_and_is_named(self):
        """One disconnected before accounts were noted, and one that only may be the company's."""
        self.store.commit_page('acme-old', {}, [event('acme-old', 'acme-old-1', 'old')])
        config = json.loads(self.path.read_text())
        config['accounts'].append({'id': 'labs', 'service': 'gmail', 'email': 'alex@labs.example', 'boundary': 'work:Acme Labs'})
        self.path.write_text(json.dumps(config))
        self.store.commit_page('labs', {}, [event('labs', 'labs-1', 'labs')])
        self.disconnect('labs')
        result = work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        self.assertEqual(result['past'], [{'id': 'labs', 'service': 'gmail', 'email': 'alex@labs.example'}, {'id': 'acme-old', 'service': 'gmail', 'email': ''}])
        self.assertEqual(self.rows("SELECT DISTINCT account_id FROM events WHERE account_id IN ('labs','acme-old') ORDER BY 1"), [('acme-old',), ('labs',)])

    def test_a_mailbox_connected_again_and_marked_the_owners_keeps_its_earlier_history(self):
        self.disconnect('acme-gmail')
        config = json.loads(self.path.read_text())
        config['accounts'].append({'id': 'mine', 'service': 'gmail', 'email': 'alex@acme.com', 'boundary': 'personal:me', 'boundary_by': 'owner'})
        self.path.write_text(json.dumps(config))
        result = work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)
        self.assertNotIn('acme-gmail', {a['id'] for a in result['accounts']})
        self.assertEqual([a['id'] for a in result['past']], ['acme-gmail'])
        self.assertEqual(len(self.rows("SELECT 1 FROM events WHERE account_id='acme-gmail'")), 2)

    def connect(self, service, by='owner', **about):
        """A new connection, as the sign-in flows make one: its id is chosen before who it is is known."""
        config = onboarding.load(self.path)
        account = onboarding.new_account(config, service, ui=onboarding.AnswersUI({}))
        account.pop('email', None)
        account.update(about, boundary_by=by)
        config['accounts'].append(account)
        onboarding.save(self.path, config)
        return account['id']

    def slack(self, team, boundary):
        account = self.connect('slack', team_id=team, user_id='U1', email='alex@own.example', boundary=boundary)
        self.store.commit_page(account, {}, [event(account, f'{team}-{boundary}', 'hello')])
        return account

    def leave(self):
        return work_removal.remove(self.path, ['acme.com'], ['Acme'], store=self.store)

    def left(self, account):
        return len(self.rows('SELECT 1 FROM events WHERE account_id=?', account))

    def test_a_new_connection_never_takes_an_id_someone_elses_history_is_under(self):
        personal = self.slack('T1', 'personal:me')
        self.disconnect(personal)
        acme = self.slack('T2', 'work:Acme')
        self.assertNotEqual(acme, personal)
        self.disconnect(acme)
        result = self.leave()
        self.assertEqual((self.left(personal), self.left(acme)), (1, 0))
        self.assertIn(acme, {a['id'] for a in result['accounts']})
        # one from before disconnects were noted: its messages alone keep its id
        config = json.loads(self.path.read_text())
        config.pop('left_accounts')
        self.path.write_text(json.dumps(config))
        self.assertNotEqual(self.slack('T3', 'work:Acme'), personal)

    def test_the_same_account_connected_again_goes_on_under_its_id(self):
        first = self.slack('T2', 'work:Acme')
        self.disconnect(first)
        self.assertEqual(self.slack('T2', 'work:Acme'), first)
        self.disconnect(first)
        self.assertIn(first, {a['id'] for a in self.leave()['accounts']})
        self.assertEqual(self.left(first), 0)

    def test_the_same_account_gets_its_numbered_id_back_and_another_never_does(self):
        """Its first id held someone else's history, so it got a number: connected again it goes on there, each time."""
        self.store.commit_page('acme-slack', {}, [event('acme-slack', 'older', 'whose')])
        mine = self.slack('T2', 'work:Acme')
        self.assertEqual(mine, 'acme-slack-2')
        for _ in range(3):
            self.disconnect(mine)
            self.assertEqual(self.slack('T2', 'work:Acme'), mine)
        self.disconnect(mine)
        other = self.slack('T9', 'work:Acme')
        self.assertNotIn(other, (mine, 'acme-slack'))
        self.assertEqual(self.slack('T2', 'work:Acme'), mine)  # also with another one connected meanwhile
        self.assertEqual(self.left(mine), 1)  # what it read again is the message it had

    def test_an_account_connected_before_this_was_kept_leaves_its_history_and_is_named(self):
        """Its id may hold an older account's messages: nobody can tell, so all of it stays."""
        config = json.loads(self.path.read_text())
        config['accounts'].append({'id': 'work-slack', 'service': 'slack', 'team_id': 'T2', 'user_id': 'U1', 'boundary': 'work:Acme', 'boundary_by': 'owner'})
        self.path.write_text(json.dumps(config))
        self.store.commit_page('work-slack', {}, [event('work-slack', 'older', 'personal'), event('work-slack', 'acmes', 'work')])
        self.disconnect('work-slack')
        self.assertEqual(self.slack('T2', 'work:Acme'), 'acme-slack')  # the same one again elsewhere changes nothing for it
        self.disconnect('acme-slack')
        result = self.leave()
        self.assertEqual((self.left('work-slack'), self.left('acme-slack')), (2, 0))
        self.assertIn('work-slack', [a['id'] for a in result['past']])

    def test_one_made_from_another_account_or_under_a_given_id_is_not_taken_for_its_ids_only_one(self):
        self.slack('T2', 'work:Acme')
        config = onboarding.load(self.path)
        self.assertNotIn('own_id', onboarding.new_account(config, 'slack', 'work-given', onboarding.AnswersUI({})))
        with mock.patch.object(onboarding.left_accounts, 'asked', return_value=None):  # the messages can't be read just now
            unread = onboarding.new_account(config, 'slack', ui=onboarding.AnswersUI({}))
            onboarding.left_accounts.settle(config, unread)
        self.assertNotIn('own_id', unread)

    def test_the_newest_marking_of_an_account_wins_over_every_id_it_had(self):
        for connected in (False, True):
            with self.subTest(connected=connected):
                self.setUp()
                first = self.slack('T2', 'work:Acme')
                self.disconnect(first)
                config = json.loads(self.path.read_text())  # back under another id, marked Personal
                config['accounts'].append({'id': 'again', 'service': 'slack', 'team_id': 'T2', 'user_id': 'U1', 'boundary': 'personal:me', 'boundary_by': 'owner'})
                self.path.write_text(json.dumps(config))
                if not connected:
                    self.disconnect('again')  # it brought nothing in: its marking still counts
                result = self.leave()
                self.assertEqual(self.left(first), 1)
                self.assertIn(first, [a['id'] for a in result['past']])

    def test_marked_the_same_way_as_before_is_newest_again(self):
        first = self.slack('T2', 'personal:me')
        self.disconnect(first)
        for boundary in ('work:Acme', 'personal:me'):
            config = json.loads(self.path.read_text())
            config['accounts'].append({'id': 'again', 'service': 'slack', 'team_id': 'T2', 'user_id': 'U1', 'boundary': boundary, 'boundary_by': 'owner'})
            self.path.write_text(json.dumps(config))
            self.store.commit_page('again', {}, [event('again', boundary, 'hello')])
            self.disconnect('again')
        self.leave()
        self.assertEqual((self.left(first), self.left('again')), (1, 2))

    def test_no_match_changes_nothing(self):
        before = self.path.read_text()
        result = work_removal.remove(self.path, ['example.org'], ['Nobody'], store=self.store)
        self.assertEqual(result['accounts'], [])
        self.assertEqual(self.path.read_text(), before)
        self.assertFalse((self.dir / 'work-removal-backups').exists())


class Relay:
    """The control plane through the Network, faked: one waiting request, and what this Machine reports."""
    def __init__(self, error=None):
        self.calls, self.error = [], error

    def call(self, method, path, body=None, timeout=40):
        self.calls.append((method, path, body))
        if self.error:
            raise self.error
        if (method, path) == ('GET', '/removals?exact=1'):
            return {'removals': [{'id': 'wr_1', 'fleet': 'Acme', 'domains': ['acme.com'], 'companies': ['Acme']}]}
        return {'ok': True}


class FleetRound(unittest.TestCase):
    def make(self, relay):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        config = {'accounts': [], 'fleet': {'url': 'https://cp.example/api/fleet'}, 'credentials': {}}
        return fleet.Fleet(store.connect, config, lambda: 'token', relay=relay)

    def test_does_each_request_and_reports_counts_also_outside_any_fleet(self):
        relay, asked = Relay(), []
        machine = self.make(relay)
        self.assertEqual(machine.removals_round(clock=lambda: 0), [])  # nothing set up to remove with: not even asked
        self.assertEqual(relay.calls, [])
        machine.remove_work = lambda item: asked.append(item) or {'accounts': [{'id': 'acme-gmail'}], 'events': 3}
        self.assertEqual(machine.removals_round(clock=lambda: 0), ['wr_1'])
        self.assertEqual(asked[0]['domains'], ['acme.com'])
        self.assertEqual(relay.calls[-1], ('POST', '/removals', {'id': 'wr_1', 'result': {'ok': True, 'accounts': [{'id': 'acme-gmail'}], 'events': 3}}))
        self.assertEqual(machine.removals_round(clock=lambda: 60), [])  # not again within REMOVALS_EVERY
        machine.remove_work = lambda item: 1 / 0
        self.assertEqual(machine.removals_round(clock=lambda: 10_000), ['wr_1'])
        self.assertEqual(relay.calls[-1][2]['result'], {'ok': False, 'error': 'ZeroDivisionError'})

    def test_an_older_network_or_no_fleet_is_quiet(self):
        machine = self.make(Relay(error=fleet.Off()))
        machine.remove_work = lambda item: self.fail('nothing to do')
        self.assertEqual(machine.removals_round(clock=lambda: 0), [])

    def test_tells_the_network_it_can(self):
        relay = Relay()
        relay.call = lambda method, path, body=None, timeout=40: relay.calls.append((method, path, body)) or {'fleets': []}
        self.make(relay).directory(refresh=True)
        self.assertTrue(next(body for _, path, body in relay.calls if path == '/me')['remove_work'])


if __name__ == '__main__':
    unittest.main()
