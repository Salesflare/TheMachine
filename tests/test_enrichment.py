import http.client
import http.server
import json
import sqlite3
import threading
import unittest
import urllib.parse
from pathlib import Path
from unittest.mock import patch

import test_graph as tg
from machine.sources import enrichment
import machine.actions as machine_actions
import machine.app.workers as machine_app_workers
import machine.main as machine_main
import served  # noqa: E402
from machine.sources import reading as sources
import machine.web.loopback as machine_web_loopback

graph = tg.graph
enrichment = enrichment
KEY = 'not-a-real-key'  # a test value; a realistic-looking one trips secret scanners


# Salesflare's lead API shape for a person (GET /enrich/people?name=&domain=), with the much more it says than is kept.
LEE = {'name': 'Lee Parker', 'linkedin_id': 'lee-parker-1', 'linkedin_url': 'https://www.linkedin.com/in/lee-parker-1',
       'image_url': 'https://media.example/lee.jpg', 'location': {'address': '1 Main St', 'city': 'Springfield', 'state': 'IL', 'country_code': 'us'},
       'title': 'Head of Sales at Globex | Speaker | Dad', 'position': 'Head of Sales',
       'company': {'name': 'Globex', 'domain': 'globex.com', 'linkedin_id': 'globex', 'employees_num': 120},
       'about_me': 'I love selling.', 'social_followers': 900, 'social_connections': 500,
       'experience': [{'position': 'Head of Sales', 'company': {'name': 'Globex'}}], 'education': [{'school': 'Springfield U'}],
       'languages': ['English'], 'websites': ['https://lee.example']}
# The lead API's fuller person shape: their about text, their roles (newest first, a board seat held alongside), and
# their company's whole profile with its specialties. Made up.
ARI = {'name': 'Ari Vance', 'position': 'VP Engineering', 'title': 'VP Engineering at Initech | Speaker',
       'location': {'city': 'Austin', 'country_code': 'us'}, 'about_me': 'Building teams that ship. ' * 20,
       'company': {'name': 'Initech', 'domain': 'initech.example', 'website': 'https://www.initech.example/', 'employees_num': 640,
                   'size': '501-1000', 'industry': 'Computer Software', 'headquarters': 'Austin, Texas', 'about_us': 'Initech makes software.',
                   'specialties': ['Cloud Computing', 'cloud computing', 'TPS Reports', 'x' * 80, 'Payroll', 'Compliance', 'APIs', 'Mobile'],
                   'image_url': 'https://media.example/initech.png', 'social_followers': 12000, 'crunchbase_url': 'https://crunchbase.example/initech',
                   'location': {'address': '1 Main St', 'city': 'Austin', 'country_code': 'us'}, 'type': 'Privately Held'},
       'experience': [{'position': 'VP Engineering', 'company': {'name': 'Initech', 'image_url': 'https://media.example/i.png'},
                       'start_time': 'Feb 2021', 'end_time': 'Present', 'duration': '4 yrs', 'location': 'Austin'},
                      {'position': 'Board Member', 'company': {'name': 'Code Club'}, 'start_time': '2019', 'end_time': 'Present'},
                      {'position': 'Engineering Manager', 'company': {'name': 'Hooli'}, 'start_time': '2016', 'end_time': '2021'},
                      {'position': 'Software Engineer', 'company': {'name': 'Globex'}, 'start_time': 'Jun 2012', 'end_time': '2016'},
                      {'position': 'Intern', 'company': {'name': 'Umbrella'}, 'start_time': '2011', 'end_time': '2012'}],
       'education': [{'institution_name': 'Somewhere U', 'start_time': '2008', 'end_time': '2012'}], 'social_followers': 3000}
PEOPLE = {('Lee Parker', 'globex.com'): LEE, ('Ari Vance', 'initech.example'): ARI,
          ('Kai Novak', 'hooli.example'): {'name': 'Someone Else', 'position': 'CEO', 'company': {'name': 'Hooli', 'domain': 'hooli.example'}},
          ('Rae Quinn', 'initech.example'): {'name': 'Rae Quinn', 'position': 'CTO', 'company': {'name': 'Other', 'domain': 'other.example'}}}
# Salesflare's lead API shape for a company, made up: its country_code names another country than its address.
NORTHWIND = {'name': 'Northwind Robotics', 'domain': 'northwind.example', 'website': 'https://northwind.example', 'industry': 'Robotics',
             'location': {'address': '12 Harbor Rd, Springfield,Illinois 62701,United States', 'city': 'springfield', 'state': 'illinois',
                          'country_code': 'gb'},
             'headquarters': 'Springfield, Illinois'}
WORK = {'work': 'work:Acme', 'home': 'personal:me', 'chat': 'personal:whatsapp', 'slack': 'work:Acme'}


class Service(http.server.BaseHTTPRequestHandler):
    """A fake enrichment service: Globex is known, nobody else; a wrong key is refused."""
    seen = []

    def do_GET(self):
        Service.seen.append((self.path, self.headers.get('Authorization')))
        if self.headers.get('Authorization') != 'Bearer ' + KEY:
            self.send_response(401); self.end_headers(); return
        if self.path.startswith('/enrich/people'):
            asked = urllib.parse.parse_qs(urllib.parse.urlsplit(self.path).query)
            body = PEOPLE.get((asked.get('name', [''])[0], asked.get('domain', [''])[0]))
            if body is None:
                self.send_response(404); self.end_headers(); return
            body = json.dumps(body).encode()
            self.send_response(200); self.send_header('Content-Type', 'application/json'); self.end_headers(); self.wfile.write(body); return
        if 'mismatch.example' in self.path:  # the service matched a page that merely links to this domain
            body = json.dumps({'name': 'Srsr company', 'website': 'https://mismatch.example/blog/post', 'about_us': 'srsr'}).encode()
            self.send_response(200); self.send_header('Content-Type', 'application/json'); self.end_headers(); self.wfile.write(body); return
        if 'northwind.example' in self.path:
            body = json.dumps(NORTHWIND).encode()
            self.send_response(200); self.send_header('Content-Type', 'application/json'); self.end_headers(); self.wfile.write(body); return
        if 'globex.com' not in self.path:
            self.send_response(404); self.end_headers(); return
        body = json.dumps({'name': 'Globex', 'industry': 'Manufacturing', 'size': '51-200', 'headquarters': 'Springfield', 'founded': '1989',
                           'about_us': 'Globex makes   everything.', 'linkedin_url': 'https://www.linkedin.com/company/globex'}).encode()
        self.send_response(200); self.send_header('Content-Type', 'application/json'); self.end_headers(); self.wfile.write(body)

    def log_message(self, *args):
        pass


class Enrichment(unittest.TestCase):
    add = tg.Graph.add
    build = tg.Graph.build
    node = tg.Graph.node
    ids = tg.Graph.ids
    def setUp(self):
        tg.Graph.setUp(self)
        self.server = machine_web_loopback.Server(('127.0.0.1', 0), Service)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close); self.addCleanup(self.server.shutdown)
        self.key = Path(self.temp.name) / 'enrich.key'; self.key.write_text(KEY + '\n')
        self.config = {'enrichment': {'url': f'http://127.0.0.1:{self.server.server_port}/enrich/companies?domain={{domain}}',
                                      'headers': {'Authorization': 'Bearer {key}'}, 'key_file': str(self.key)}}
        Service.seen.clear()

    def test_a_shared_first_name_or_surname_is_not_the_same_person(self):
        for wrong in ('Lee Jones', 'Kai Parker'):
            self.assertIsNone(enrichment.normalise_person({'name': wrong, 'position': 'CFO'}, 'Lee Parker', 'globex.com'))
        self.assertEqual(enrichment.normalise_person({'name': 'Lée M. Parker', 'position': 'CFO'}, 'Lee Parker', 'globex.com'), {'title': 'CFO'})

    def test_any_service_shape_becomes_one_small_profile(self):
        flat = enrichment.normalise({'name': 'Acme', 'employees_num': 7, 'size': '2-10', 'industry': 'Software', 'founded': 2014,
                                     'headquarters': 'Antwerp', 'linkedin_id': 'acme', 'about_us': 'word ' * 100})
        self.assertEqual((flat['employees'], flat['founded'], len(flat['about']) <= 300, flat['about'][-6:]), (7, 2014, True, ' word…'))
        wrapped = enrichment.normalise({'organization': {'name': 'Initech', 'industry': 'software', 'estimated_num_employees': '120',
                                                         'linkedin_url': 'http://linkedin.com/company/initech', 'founded_year': 1998}})
        self.assertEqual(wrapped, {'name': 'Initech', 'industry': 'software', 'employees': 120, 'founded': 1998, 'linkedin_url': 'http://linkedin.com/company/initech'})
        nested = enrichment.normalise({'data': {'name': 'Hooli', 'category': {'industry': 'Internet'}, 'metrics': {'employees': 900},
                                                'geo': {'city': 'Palo Alto'}, 'linkedin': {'handle': 'company/hooli'}}})
        self.assertEqual((nested['industry'], nested['employees'], nested['location'], nested['linkedin_url']),
                         ('Internet', 900, 'Palo Alto', 'https://www.linkedin.com/company/hooli'))
        self.assertEqual(enrichment.normalise({'data': {'custom_sector': 'Retail', 'name': 'Shop'}}, {'industry': ['custom_sector']})['industry'], 'Retail')
        self.assertIsNone(enrichment.normalise({'status': 'not_found'}))
        self.assertEqual(enrichment.summary({'industry': 'Software', 'size': '2-10', 'location': 'Antwerp', 'founded': 2014}),
                         'Software, 2-10 people, Antwerp, founded 2014')
        preset = enrichment.settings({'enrichment': {'provider': 'apollo', 'key_env': 'X'}})
        self.assertEqual((preset['url'], preset['headers']), ('https://api.apollo.io/api/v1/organizations/enrich?domain={domain}', {'X-Api-Key': '{key}'}))
        self.assertIsNone(enrichment.settings({'enrichment': {'url': 'https://example.com/no-domain'}}))
        self.assertIsNone(enrichment.settings({}))

    def test_an_organizations_country_is_the_one_its_address_names_not_the_lead_apis_country_code(self):
        self.assertEqual(enrichment.normalise(NORTHWIND)['country'], 'us')
        abroad = {'name': 'Fjordline', 'location': {'address': 'Strandkaien 3, 5013 Bergen, Norway', 'state': 'vestland', 'country_code': 'de'},
                  'headquarters': 'Bergen, Vestland'}
        self.assertEqual(enrichment.normalise(abroad)['country'], 'no')
        # No country in the address: the US state, then the headquarters; the country_code only when nothing else says.
        self.assertEqual(enrichment.normalise({'name': 'Redwood Labs', 'location': {'address': '1 Main St', 'state': 'washington', 'country_code': 'fr'}})['country'], 'us')
        self.assertEqual(enrichment.normalise({'name': 'Maple Ops', 'location': {'country_code': 'gb'}, 'headquarters': 'Toronto, Ontario'})['country'], 'ca')
        self.assertEqual(enrichment.normalise({'name': 'Remy', 'location': {'country_code': 'be'}, 'headquarters': 'Antwerp, Flemish Region'})['country'], 'be')
        self.assertEqual(enrichment.normalise({'name': 'Peach Co', 'location': {'address': '9 Peachtree St, Atlanta, Georgia 30303'}})['country'], 'us')
        self.assertEqual(enrichment.normalise({'name': 'Kartuli', 'headquarters': 'Tbilisi, Georgia'})['country'], 'ge')
        self.assertEqual(enrichment.normalise({'name': 'Lyon Soft', 'location': {'address': '4 Rue Neuve, 69002 Lyon, France', 'country_code': 'fr'}})['country'], 'fr')
        # Other services' country fields stay as they were.
        self.assertEqual(enrichment.normalise({'name': 'Initech', 'country': 'United States'})['country'], 'United States')
        self.assertEqual(enrichment.normalise({'name': 'Hooli', 'location': {'country': 'united states', 'name': 'palo alto, california'}})['country'], 'united states')
        self.assertEqual(enrichment.normalise({'name': 'Vandelay', 'geo': {'countryCode': 'US'}, 'location': 'Bern, CH'})['country'], 'US')

    def test_countries_found_before_the_fix_are_looked_up_once_more_within_the_budget(self):
        self.add(tg.mail(3, 'Lee <lee@northwind.example>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Lee <lee@northwind.example>', ('SENT',)),
                 tg.mail(3, 'Kim <kim@globex.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Kim <kim@globex.com>', ('SENT',)),
                 tg.mail(3, 'Ann <ann@initech.example>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Ann <ann@initech.example>', ('SENT',)))
        self.build()
        earlier, now = (tg.NOW - tg.dt.timedelta(days=10)).isoformat(), tg.NOW.isoformat()
        with self.store.connect() as db:
            enrichment.save(db, 'northwind.example', 'found', {'name': 'Northwind Robotics', 'country': 'gb', 'logo': 'https://media.example/n.png'}, earlier)
            enrichment.save(db, 'globex.com', 'found', {'name': 'Globex', 'logo': 'https://media.example/g.png'}, earlier)  # no country: nothing to fix
            enrichment.save(db, 'initech.example', 'found', {'name': 'Initech', 'country': 'gb', 'logo': 'https://media.example/i.png'}, now)  # already checked
            self.assertEqual(enrichment.due(db, now, 10, countries=False), [])  # another service: its countries are fine
            self.assertEqual(enrichment.due(db, now, 0), [])  # never over the day's budget
            self.assertEqual(enrichment.due(db, now, 10), ['northwind.example'])
        lead = 'http://127.0.0.1:%d' % self.server.server_port  # this test's service stands in for the lead API
        with patch.object(enrichment, 'LEADAPI', lead):
            self.assertEqual(enrichment.step(self.store.connect, self.config, now), 1)
            self.assertEqual(enrichment.step(self.store.connect, self.config, now), 0)  # once
        self.assertEqual([p for p, _ in Service.seen], ['/enrich/companies?domain=northwind.example'])
        self.build()
        self.assertEqual(self.node('org:northwind.example')['profile']['country'], 'us')
        with self.store.connect() as db:  # done for good: the start stays where it was
            self.assertEqual(enrichment.due(db, (tg.NOW + tg.dt.timedelta(days=1)).isoformat(), 10), [])

    def test_the_country_recheck_neither_holds_the_write_lock_nor_reads_the_graph_once_per_profile(self):
        orgs = [f'org{i}.example' for i in range(30)]
        self.add(*[m for o in orgs for m in (tg.mail(3, f'Lee <lee@{o}>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', f'Lee <lee@{o}>', ('SENT',)))])
        self.build()
        earlier, now = (tg.NOW - tg.dt.timedelta(days=10)).isoformat(), tg.NOW.isoformat()

        def work(extra):
            """VM steps of the first re-check pass with `extra` more found profiles of domains not in the graph; asserts
            another connection can write while it reads."""
            with self.store.connect() as db:
                enrichment.pref(db, 'country_recheck')  # makes the table
                db.execute('CREATE TABLE IF NOT EXISTS probe(x)')  # here: a table made during the read has the schema read again, in the write
                db.execute('DELETE FROM enrich_prefs'); db.execute('DELETE FROM org_profiles')
                for d in orgs + [f'other{i}.example' for i in range(extra)]:
                    enrichment.save(db, d, 'found', {'name': 'Some Org', 'country': 'gb', 'logo': 'https://media.example/l.png'}, earlier)
            steps, blocked = [0], []

            def tick():
                steps[0] += 1
                if steps[0] <= 80:  # all through the read
                    other = sqlite3.connect(self.store.path, timeout=0)
                    try:
                        other.execute('INSERT INTO probe VALUES(1)'); other.commit()
                    except sqlite3.OperationalError as error:
                        blocked.append(str(error))
                    finally:
                        other.close()
            with self.store.connect() as db:
                db.set_progress_handler(tick, 100)
                due = enrichment.country_rechecks_due(db, now, 5)
                db.set_progress_handler(None, 0)
            self.assertEqual((len(due), blocked), (5, []))  # other writers go on while it reads
            with self.store.connect() as db:
                self.assertEqual(enrichment.pref(db, 'country_recheck'), now)  # the start is still kept
            return steps[0]
        few, many = work(10), work(1000)
        self.assertLess(many, few * 3, (few, many))

    def test_a_logo_is_kept_only_as_a_plain_https_address(self):
        logo = 'https://media.licdn.com/dms/image/v2/C4D0BAQF/company-logo_200_200/0/1?e=2147483647&v=beta&t=abc'
        self.assertEqual(enrichment.normalise({'name': 'Attio', 'image_url': logo})['logo'], logo)
        self.assertEqual(enrichment.normalise({'organization': {'name': 'Initech', 'logo_url': ' https://cdn.example/i.png '}})['logo'], 'https://cdn.example/i.png')
        for bad in ('http://cdn.example/i.png', 'javascript:alert(1)', 'https://cdn.example/a b.png', 'https://cdn.example/"><script>',
                    'data:image/png;base64,AAAA', '//cdn.example/i.png', ['https://cdn.example/i.png'], 'https://' + 'a' * 600 + '.example/i.png'):
            self.assertNotIn('logo', enrichment.normalise({'name': 'Acme', 'logo': bad}), bad)
        self.assertIsNone(enrichment.normalise({'image_url': logo}))  # a logo alone is not a profile

    def test_an_answer_about_another_company_counts_as_not_found(self):
        other = enrichment.another_company
        # Real shapes: a one-person page that lists a blog post on the domain, a site on a hosting subdomain, a booking page.
        self.assertTrue(other({'name': 'Srsr company', 'website': 'https://expandi.io/blog/manage-multiple-linkedin-accounts/#:~:text=x'}, 'expandi.io'))
        self.assertTrue(other({'name': 'River-End Trading Est.', 'website': 'https://3rdmhldg.softr.io/subsdiaries'}, 'softr.io'))
        self.assertTrue(other({'name': 'HERMANN STITZ & CO. KG', 'website': 'https://zeeg.me/hermannstitz'}, 'zeeg.me'))
        # The company itself: its home page (with tracking or a language), or a page while the name matches the domain.
        for profile, domain in (({'name': 'Zapier', 'website': 'https://zapier.com/?utm_source=linkedin'}, 'zapier.com'),
                                ({'name': 'Bloomreach', 'website': 'https://www.bloomreach.com/en'}, 'bloomreach.com'),
                                ({'name': 'Lyvia', 'website': 'lyviagroup.com'}, 'lyviagroup.com'),
                                ({'name': 'Apple', 'website': 'http://www.apple.com/careers'}, 'apple.com'),
                                ({'name': 'Qatalog (Acquired by ClickUp)', 'website': 'https://clickup.com/brain'}, 'clickup.com'),
                                ({'name': 'Renamed Co', 'website': 'https://www.oldname.com/'}, 'oldname.com'),
                                ({'name': 'No Site'}, 'nosite.com')):
            self.assertFalse(other(profile, domain), domain)

    def test_a_shared_host_is_no_companys_domain_or_website(self):
        # Seen on a hosted Machine: Gemini's meeting notes (gemini-notes@google.com) made google.com an organization, and
        # the lead API, matching google.com by a company's sites.google.com page, answered with that company.
        jsm = {'name': 'JSMNet', 'industry': 'Computer Networking Products', 'size': '2-10', 'location': 'Salvador, BA',
               'linkedin_url': 'https://www.linkedin.com/company/jsmnet', 'website': 'https://sites.google.com/view/jsmnet/home'}
        for domain in ('google.com', 'sites.google.com', 'gmail.com', 'googlemail.com', 'outlook.com', 'acme.notion.site', 'acme.github.io'):
            self.assertTrue(enrichment.shared_host(domain), domain)
            self.assertIsNone(enrichment.usable(domain, {**jsm, 'name': 'Google Sites Fans', 'website': 'https://google.com'}), domain)
            self.assertEqual(enrichment.worth(domain, [{'identifiers': ['email:kim@' + domain], 'wrote': 3, 'heard': 3}]), 0)
        for domain in ('globex.com', 'apple.com', 'jsmnet.com.br'):
            self.assertFalse(enrichment.shared_host(domain), domain)
        self.assertTrue(enrichment.another_company(jsm, 'google.com'))
        # Its own domain keeps the facts, but a page on a shared host is not its website: the domain's own shows instead
        self.assertEqual(enrichment.usable('jsmnet.com.br', jsm), {k: v for k, v in jsm.items() if k != 'website'})
        # Saved answers are checked too, also one the hosting agent brings from the control plane's cache
        with self.store.connect() as db:
            enrichment.save(db, 'google.com', 'found', jsm, tg.NOW.isoformat())
            self.assertEqual(tuple(db.execute("SELECT status,profile FROM org_profiles WHERE domain='google.com'").fetchone()), ('none', None))
        # The graph: Gemini is no person with an organization; a Googler's google.com shows no other company's facts,
        # also not from a row saved before this check
        self.add(tg.mail(3, 'Gemini <gemini-notes@google.com>', 'sam@acme.com', title='Notes: weekly'),
                 tg.mail(3, 'Pat Lee <pat@google.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Pat Lee <pat@google.com>', ('SENT',)))
        with self.store.connect() as db:
            db.execute("UPDATE org_profiles SET status='found',profile=? WHERE domain='google.com'", (json.dumps(jsm),))
        self.build()
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM graph_nodes WHERE info LIKE '%gemini-notes@%' OR name='Gemini'").fetchone())
        org = self.node('org:google.com')
        self.assertEqual((org['name'], org['profile']), ('Google', {'website': 'https://google.com'}))
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT status FROM org_profiles WHERE domain='google.com'").fetchone()[0], 'none')
            self.assertEqual(enrichment.due(db, tg.NOW.isoformat(), 10), [])
            # Added by hand with a Google Sites page: an organization by its name, not google.com
            made = graph.create_record(db, 'org', {'name': 'JSMNet', 'website': 'https://sites.google.com/view/jsmnet/home'}, tg.NOW.isoformat())
            self.assertEqual(made['node_id'], 'org:named:jsmnet')

    def test_fetch_sends_the_key_and_never_shows_it(self):
        cfg = enrichment.settings(self.config)
        self.assertEqual(enrichment.fetch(cfg, 'globex.com')['size'], '51-200')
        self.assertEqual(Service.seen[-1], ('/enrich/companies?domain=globex.com', 'Bearer ' + KEY))
        self.assertIsNone(enrichment.fetch(cfg, 'unknown.example'))
        self.assertIsNone(enrichment.fetch(cfg, 'mismatch.example'))
        self.key.write_text('wrong')
        with self.assertRaises(enrichment.EnrichmentError) as caught:
            enrichment.fetch(cfg, 'globex.com')
        self.assertEqual(str(caught.exception), 'the service rejected the key')
        self.assertNotIn('wrong', str(caught.exception))

    def test_the_graph_looks_up_its_organisations_a_few_a_day_and_shows_them(self):
        self.add(tg.mail(3, 'Lee <lee@globex.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Lee <lee@globex.com>', ('SENT',)),
                 tg.mail(3, 'Kim <kim@initech.example>', 'sam@acme.com'), tg.mail(3, 'Bo <bo@gmail.com>', 'sam@acme.com'))
        self.build()
        now = tg.NOW.isoformat()
        self.assertEqual(enrichment.step(self.store.connect, self.config, now), 1)
        # Never free mail; Kim, who only wrote in, comes after Globex, whose people the owner deals with.
        self.assertEqual([p for p, _ in Service.seen], ['/enrich/companies?domain=globex.com', '/enrich/companies?domain=initech.example'])
        self.assertEqual(enrichment.step(self.store.connect, self.config, now), 0)  # done until it's due again
        self.assertEqual(len(Service.seen), 2)
        with self.store.connect() as db:
            self.assertEqual(enrichment.status(db, self.config)['found'], 1)
            db.execute('DELETE FROM org_profiles')
        self.assertEqual(enrichment.step(self.store.connect, {'enrichment': {**self.config['enrichment'], 'per_day': 1}}, now), 1)
        self.assertEqual(enrichment.step(self.store.connect, {'enrichment': {**self.config['enrichment'], 'per_day': 1}}, now), 0)  # the daily cap
        self.build()
        org = self.node('org:globex.com')
        self.assertEqual((org['name'], org['about']), ('Globex', 'Manufacturing, 51-200 people, Springfield, founded 1989'))
        self.assertEqual(org['profile']['about'], 'Globex makes everything.')
        with self.store.connect() as db:
            lines = graph.context_lines(db, [r[0] for r in db.execute("SELECT event_id FROM graph_events WHERE node_id='email:lee@globex.com'")])
        self.assertIn('at Globex (Manufacturing, 51-200 people, Springfield, founded 1989)', lines)
        # The CLI's one-domain lookup and status, through the app.
        self.app.config = {**tg.CONFIG, **self.config}
        self.app.graph_dirty = threading.Event()
        self.assertEqual(self.app.action('enrich', {'domain': 'https://www.Globex.com/about'})['profile']['name'], 'Globex')
        self.assertEqual(self.app.action('enrich', {})['service'], '127.0.0.1')
        with self.assertRaisesRegex(ValueError, 'Give a domain'):
            self.app.action('enrich', {'domain': 'not a domain'})

    def test_an_organisation_from_an_email_domain_has_that_website_and_a_readable_name(self):
        self.assertEqual([enrichment.readable_name(d) for d in ('remy.be', 'blue-fox.io', 'kbc.be', 'mail.remy.be', 'acme.co.uk')],
                         ['Remy', 'Blue Fox', 'KBC', 'Remy', 'Acme'])
        self.assertEqual(enrichment.website('mail.remy.be'), 'https://remy.be')
        crm = tg.mail(3, 'Ann <ann@remy.be>', 'sam@acme.com')
        crm['metadata']['crm_account'] = {'domain': 'remy.be', 'name': 'remy.be'}  # a CRM name that is only the domain says nothing
        self.add(crm, tg.mail(2, 'Sam <sam@acme.com>', 'Ann <ann@remy.be>', ('SENT',)),
                 tg.mail(3, 'Lee <lee@globex.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Lee <lee@globex.com>', ('SENT',)))
        self.build()
        remy = self.node('org:remy.be')  # not looked up yet, or the service doesn't know it
        self.assertEqual((remy['name'], remy['profile']), ('Remy', {'website': 'https://remy.be'}))
        enrichment.step(self.store.connect, self.config, tg.NOW.isoformat())
        self.build()
        self.assertEqual(self.node('org:remy.be')['profile'], {'website': 'https://remy.be'})  # the service didn't know it: the domain stays the website
        globex = self.node('org:globex.com')
        self.assertEqual((globex['name'], globex['profile']['industry']), ('Globex', 'Manufacturing'))  # a looked-up name wins
        with self.store.connect() as db:
            graph.org_edit(db, 'org:remy.be', {'website': 'remy-accountants.be', 'name': ''}, tg.NOW.isoformat())
        self.build()
        self.assertEqual(self.node('org:remy.be')['profile']['website'], 'https://remy-accountants.be')  # the owner's own wins

    def test_a_senders_name_gives_the_organisation_its_real_name_and_an_address_reads_as_a_name(self):
        self.assertEqual(graph.org_from_name('Robin from Blue Harbor', 'getblueharbor.com'), 'Blue Harbor')
        self.assertEqual(graph.org_from_name('Bo | Northwind Robotics Inc.', 'northwindrobotics.com'), 'Northwind Robotics')
        self.assertEqual(graph.org_from_name('Kim Lee (Initech)', 'initech.com'), 'Initech')
        self.assertEqual(graph.org_from_name('Saltmarsh Media', 'saltmarshmedia.com'), 'Saltmarsh Media')  # the company sends as itself
        self.assertEqual(graph.org_from_name('Brightpath Logistics Ltd', 'brightpathlogistics.com'), 'Brightpath Logistics')
        for name, domain in (('Sam via LinkedIn', 'linkedin.com'), ('Bob from Google', 'gmail.com'), ('Dana - Sales', 'acme.com'), ('Robin', 'getblueharbor.com')):
            self.assertIsNone(graph.org_from_name(name, domain), name)
        self.assertEqual([graph.address_shown('email:' + x) for x in ('kim.lv@initech.example', 'jane.doe@x.example', 'john_smith+news@x.example',
                                                                      'info@x.example', 'x123@x.example', 'j@x.example')],
                         ['Kim', 'Jane Doe', 'John Smith', None, None, None])
        self.add(tg.mail(3, 'Robin from Blue Harbor <robin@getblueharbor.example>', 'sam@acme.com'),
                 tg.mail(2, 'Sam <sam@acme.com>', 'Robin <robin@getblueharbor.example>', ('SENT',)),
                 tg.mail(3, 'kim.lv@initech.example', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'kim.lv@initech.example', ('SENT',)))
        self.build()
        self.assertEqual(self.node('org:getblueharbor.example')['name'], 'Blue Harbor')  # not "Getblueharbor"
        self.assertEqual(self.node('email:robin@getblueharbor.example')['name'], 'Robin')
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute("SELECT event_id FROM graph_events WHERE node_id='email:kim.lv@initech.example'")]
            people, _ = graph.card_people(db, ids)
        self.assertEqual([(p['name'], p['org']['name']) for p in people], [('Kim', 'Initech')])  # not the raw address

    def test_paired_with_the_network_organisations_get_hosteds_budget(self):
        self.add(*[m for n in range(8) for m in (tg.mail(3, f'P{n} <p{n}@org{n}.example>', 'sam@acme.com'),
                                                 tg.mail(2, 'Sam <sam@acme.com>', f'P{n} <p{n}@org{n}.example>', ('SENT',)))])
        self.build()
        now = tg.NOW.isoformat()
        enrichment.step(self.store.connect, self.config, now)
        self.assertEqual(len([p for p, _ in Service.seen if 'companies' in p]), enrichment.PER_PASS)
        enrichment.step(self.store.connect, self.config, now, paired=True)
        self.assertEqual(len([p for p, _ in Service.seen if 'companies' in p]), 8)  # the rest at once
        self.assertGreater(enrichment.PAIRED_PER_DAY, enrichment.PER_DAY)

    def test_look_ups_go_to_people_the_owner_deals_with_not_cold_outreach_or_bulk(self):
        meeting = {'account_id': 'work', 'source_id': 'meet-hooli', 'kind': 'calendar.event', 'occurred_at': tg.at(4), 'title': 'Call', 'body': '',
                   'deleted': False, 'metadata': {'attendees': [{'email': 'sam@acme.com', 'self': True}, {'email': 'gav@hooli.example'}]}}
        cold = [tg.mail(d, f'Rep {n} <rep{n}@leadgen.example>', 'sam@acme.com') for n in range(4) for d in (1, 2, 3, 5, 8)]  # strong, one way
        self.add(*cold, meeting,
                 tg.mail(9, 'Lee <lee@globex.com>', 'sam@acme.com'), tg.mail(8, 'Sam <sam@acme.com>', 'Lee <lee@globex.com>', ('SENT',)),  # a reply
                 tg.mail(3, 'Sam <sam@acme.com>', 'Ola <ola@prospect.example>', ('SENT',)),  # the owner wrote, no answer yet
                 tg.mail(2, 'Deals <deals@news.shop.example>', 'sam@acme.com'), tg.mail(1, 'Sam <sam@acme.com>', 'Deals <deals@news.shop.example>', ('SENT',)),
                 tg.mail(2, 'Bo <bo@yahoo.co.uk>', 'sam@acme.com'), tg.mail(1, 'Sam <sam@acme.com>', 'Bo <bo@yahoo.co.uk>', ('SENT',)))
        self.build()
        with self.store.connect() as db:
            strongest = db.execute("SELECT json_extract(info,'$.domain') FROM graph_nodes WHERE kind='org' ORDER BY strength DESC LIMIT 1").fetchone()[0]
            self.assertEqual(strongest, 'leadgen.example')  # what "strongest first" used to spend the day's look-ups on
            picked = enrichment.due(db, tg.NOW.isoformat(), 10)
        # Both ways and meetings first, then someone the owner wrote to, then one-way inbound (strongest first); never a
        # campaign sender or free mail.
        self.assertEqual(picked[2:], ['prospect.example', 'leadgen.example'])
        self.assertEqual(sorted(picked[:2]), ['globex.com', 'hooli.example'])
        with self.store.connect() as db:
            self.assertEqual(enrichment.due(db, tg.NOW.isoformat(), 1), picked[:1])
        self.assertEqual(enrichment.worth('acme-partner.example', [{'identifiers': ['email:noreply@acme-partner.example'], 'wrote': 2, 'heard': 3}]), 0.5)  # last, not never
        self.assertEqual(enrichment.worth('news.shop.example', [{'wrote': 2, 'heard': 3}]), 0)
        self.assertEqual(enrichment.worth('gmail.com', [{'wrote': 2, 'heard': 3}]), 0)

    def test_the_owner_edits_an_organisation_and_drops_a_wrong_match(self):
        self.add(tg.mail(3, 'Lee <lee@globex.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Lee <lee@globex.com>', ('SENT',)))
        self.build()
        now = tg.NOW.isoformat()
        enrichment.step(self.store.connect, self.config, now)
        edit = lambda args: self.app.action('graph_org_edit', {'node_id': 'org:globex.com', **args}, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app.action('graph_org_edit', {'node_id': 'org:globex.com', 'fields': {'industry': 'Toys'}})
        self.assertIn('graph_org_edit', machine_actions.OWNER_ACTIONS)
        with self.assertRaisesRegex(ValueError, 'Founded is a year'):
            edit({'fields': {'founded': 'long ago'}})
        edit({'fields': {'industry': 'Toys', 'website': 'globex.example', 'founded': '2001'}, 'name': 'Globex Toys'})
        org = self.node('org:globex.com')
        self.assertEqual((org['name'], org['profile']['industry'], org['profile']['website'], org['profile']['founded'], org['edited']),
                         ('Globex Toys', 'Toys', 'https://globex.example', 2001, ['founded', 'industry', 'website']))
        self.assertEqual(org['profile']['about'], 'Globex makes everything.')  # what the owner left alone stays looked up
        with self.store.connect() as db:  # a refresh never undoes the owner's details
            enrichment.save(db, 'globex.com', 'found', {'name': 'Globex', 'industry': 'Manufacturing'}, now)
        self.build()
        self.assertEqual(self.node('org:globex.com')['profile']['industry'], 'Toys')
        edit({'fields': {'industry': ''}})
        self.build()
        self.assertEqual(self.node('org:globex.com')['profile']['industry'], 'Manufacturing')  # an empty field gives it back
        # Wrong company: the looked-up details go and the domain isn't looked up again; the owner's stay.
        self.app.action('graph_org_wrong', {'node_id': 'org:globex.com', 'wrong': True}, owner_dashboard=True)
        org = self.node('org:globex.com')
        self.assertTrue(org['wrong'])
        self.assertEqual(org['profile'], {'website': 'https://globex.example', 'founded': 2001})
        with self.store.connect() as db:
            self.assertEqual(enrichment.due(db, '2030-01-01T00:00:00+00:00', 10), [])
            enrichment.save(db, 'globex.com', 'found', {'name': 'Globex'}, now)  # a late answer doesn't bring it back
            self.assertEqual(db.execute("SELECT status FROM org_profiles WHERE domain='globex.com'").fetchone()[0], 'wrong')
        self.app.action('graph_org_wrong', {'node_id': 'org:globex.com', 'wrong': False}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertEqual(enrichment.due(db, now, 10), ['globex.com'])
        with self.assertRaisesRegex(ValueError, 'organization'):
            self.app.action('graph_org_wrong', {'node_id': 'email:lee@globex.com', 'wrong': True}, owner_dashboard=True)


    def people_config(self, **extra):
        return {'accounts': [{'id': k, 'boundary': v} for k, v in WORK.items()],
                'enrichment': {**self.config['enrichment'], 'people_url': f'http://127.0.0.1:{self.server.server_port}/enrich/people?name={{name}}&domain={{domain}}', **extra}}

    def test_a_person_answer_is_cut_down_to_what_the_dashboard_shows(self):
        self.assertEqual(enrichment.normalise_person(LEE, 'Lee Parker', 'globex.com'),
                         {'title': 'Head of Sales', 'company': 'Globex', 'company_domain': 'globex.com', 'photo': 'https://media.example/lee.jpg',
                          'linkedin_url': 'https://www.linkedin.com/in/lee-parker-1', 'city': 'Springfield', 'country': 'US', 'about': 'I love selling.',
                          'org': {'name': 'Globex', 'employees': 120, 'website': 'globex.com'}})
        # Other services' shapes: People Data Labs, Hunter.
        pdl = enrichment.normalise_person({'data': {'full_name': 'lee parker', 'job_title': 'head of sales', 'job_company_name': 'globex',
                                                    'job_company_website': 'globex.com', 'linkedin_url': 'linkedin.com/in/leeparker',
                                                    'location_locality': 'springfield', 'location_country': 'united states', 'personal_emails': ['x@y.z']}},
                                          'Lee Parker', 'globex.com')
        self.assertEqual(pdl, {'title': 'head of sales', 'company': 'globex', 'company_domain': 'globex.com',
                               'linkedin_url': 'https://www.linkedin.com/in/leeparker', 'city': 'springfield', 'country': 'united states'})
        hunter = enrichment.normalise_person({'data': {'name': {'fullName': 'Lee Parker'}, 'employment': {'domain': 'globex.com', 'name': 'Globex', 'title': 'CFO'},
                                                       'geo': {'city': 'Springfield', 'countryCode': 'US'}, 'linkedin': {'handle': 'leeparker'}}}, 'Lee Parker', 'globex.com')
        self.assertEqual((hunter['title'], hunter['linkedin_url'], hunter['country']), ('CFO', 'https://www.linkedin.com/in/leeparker', 'US'))
        # A photo only as a plain https address; a LinkedIn address only to a profile.
        for bad in ('http://media.example/a.jpg', 'javascript:alert(1)', 'data:image/png;base64,AAAA', 'https://media.example/"><b>'):
            self.assertNotIn('photo', enrichment.normalise_person({'name': 'Lee Parker', 'position': 'CFO', 'image_url': bad}, 'Lee Parker', 'globex.com'), bad)
        self.assertNotIn('linkedin_url', enrichment.normalise_person({'name': 'Lee Parker', 'position': 'CFO', 'linkedin_url': 'https://evil.example/in/lee'}, 'Lee Parker', 'globex.com'))
        # Someone else: another name, or the same name at another company. Nothing worth showing is nothing.
        self.assertIsNone(enrichment.normalise_person(PEOPLE[('Kai Novak', 'hooli.example')], 'Kai Novak', 'hooli.example'))
        self.assertIsNone(enrichment.normalise_person(PEOPLE[('Rae Quinn', 'initech.example')], 'Rae Quinn', 'initech.example'))
        self.assertIsNone(enrichment.normalise_person({'name': 'Lee Parker', 'linkedin_url': 'https://www.linkedin.com/in/lee'}, 'Lee Parker', 'globex.com'))
        self.assertIsNone(enrichment.normalise_person({'success': False}, 'Lee Parker', 'globex.com'))
        self.assertEqual(enrichment.settings({'enrichment': {'url': 'https://leadapi.salesflare.com/enrich/companies?domain={domain}'}})['people_url'],
                         'https://leadapi.salesflare.com/enrich/people?name={name}&domain={domain}')

    def test_only_the_technical_skips(self):
        info = {'org': 'org:globex.com', 'org_by': 'email', 'identifiers': ['email:lee@globex.com']}
        ok = lambda name='Lee Parker', **changes: enrichment.work_contact({**info, **changes}, name)
        self.assertEqual(ok(), ('lee@globex.com', 'globex.com'))
        # Who they are to the owner doesn't matter: a colleague, family, only wrote in, only on a personal account.
        self.assertEqual(ok(colleague=True, seen_only=True, wrote=0, met=0, accounts=['chat'], hints=["shares the owner's surname"]), ('lee@globex.com', 'globex.com'))
        self.assertEqual(ok(org=None, org_by=None, identifiers=['email:lee@acme.com']), ('lee@acme.com', 'acme.com'))  # the owner's own domain
        self.assertEqual(ok(identifiers=['email:lee@gmail.com', 'email:lee@globex.com']), ('lee@globex.com', 'globex.com'))
        # Where a look-up can't work or would be wrong.
        self.assertIsNone(ok('lee'))                                # no full name to look up by
        self.assertIsNone(ok(org='org:gmail.com', identifiers=['email:lee@gmail.com']))  # free mail: no company to look in
        self.assertIsNone(ok(identifiers=['email:info@globex.com']))
        self.assertIsNone(ok(identifiers=['email:noreply@globex.com']))
        self.assertIsNone(ok(identifiers=['wa:3212345678']))

    def test_work_contacts_are_looked_up_on_their_own_budget_and_shown(self):
        def home(event):
            return {**event, 'account_id': 'home'}
        self.add(tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Lee Parker <lee@globex.com>', ('SENT',)),
                 tg.mail(3, 'Kim Ray <kim@initech.example>', 'sam@acme.com'),                                        # only wrote in: looked up too
                 tg.mail(3, 'Bo Smith <bo@gmail.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Bo Smith <bo@gmail.com>', ('SENT',)),
                 home(tg.mail(3, 'Max Field <max@umbrella.example>', 'sam@acme.com')), home(tg.mail(2, 'Sam <sam@acme.com>', 'Max Field <max@umbrella.example>', ('SENT',))))
        self.build()
        config, now = self.people_config(), tg.NOW.isoformat()
        with self.store.connect() as db:  # everyone with a full name and a company address; Bo has only free mail
            self.assertEqual([p['identifier'] for p in enrichment.people_due(db, now, 10)], ['email:lee@globex.com', 'email:max@umbrella.example', 'email:kim@initech.example'])
        self.assertEqual(enrichment.people_step(self.store.connect, config, now, per_pass=1), 1)
        people = [p for p, _ in Service.seen if p.startswith('/enrich/people')]
        self.assertEqual(people, ['/enrich/people?name=Lee%20Parker&domain=globex.com'])  # name and domain only, never the address
        self.assertEqual(enrichment.people_step(self.store.connect, config, now), 0)  # the others aren't known; done until due again
        with self.store.connect() as db:
            self.assertEqual(enrichment.people_status(db)['found'], 1)
            self.assertEqual(enrichment.status(db, config)['found'], 1)  # Globex, filled in from Lee's answer ...
            self.assertEqual(sorted(enrichment.due(db, now, 10)), ['initech.example', 'umbrella.example'])
        with patch.object(enrichment, 'fetch', return_value=None) as fetch:  # ... outside the organizations' budget
            enrichment.step(self.store.connect, {**config, 'enrichment': {**config['enrichment'], 'per_day': 2}}, now)
        self.assertEqual(fetch.call_count, 2)
        with self.store.connect() as db:
            db.execute('DELETE FROM person_profiles')
            enrichment.save_person(db, 'email:someone@else.example', 'none', None, now)  # today's one look-up
        capped = self.people_config(people_per_day=1)
        self.assertEqual(enrichment.people_step(self.store.connect, capped, now), 0)
        self.assertEqual(enrichment.people_step(self.store.connect, config, now), 1)
        self.build()
        lee = self.node('email:lee@globex.com')
        self.assertEqual((lee['profile']['title'], lee['profile']['company_domain'], lee['org']), ('Head of Sales', 'globex.com', 'org:globex.com'))
        self.assertNotIn('about_me', json.dumps(lee))
        with self.store.connect() as db:
            lines = graph.context_lines(db, [r[0] for r in db.execute("SELECT event_id FROM graph_events WHERE node_id='email:lee@globex.com'")])
        self.assertIn('job title Head of Sales', lines)
        self.app.config = {**tg.CONFIG, **config}
        self.assertTrue({'graph_person_delete', 'set_people_lookup'} <= machine_actions.OWNER_ACTIONS and 'graph_person_lookup' not in machine_actions.OWNER_ACTIONS)
        # Settings, Look up work contacts: off means nobody is looked up.
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app.action('set_people_lookup', {'on': False})
        self.assertEqual(self.app.action('set_people_lookup', {'on': False}, owner_dashboard=True), {'people_available': True, 'people': False})
        with self.store.connect() as db:
            self.assertEqual(enrichment.people_due(db, now, 10), [])
        self.assertEqual(enrichment.people_step(self.store.connect, config, now), 0)
        self.app.action('set_people_lookup', {'on': True}, owner_dashboard=True)
        self.assertEqual(self.app.lookups_view(), {'people_available': True, 'people': True})
        self.app.config = {**tg.CONFIG, 'enrichment': {'enabled': False, 'by': 'hosting'}}  # hosted: the hosting agent looks them up
        self.assertTrue(self.app.lookups_view()['people_available'])
        self.app.config = {**tg.CONFIG, 'enrichment': {**self.config['enrichment']}}  # a service without a people address
        self.assertFalse(self.app.lookups_view()['people_available'])


    def test_a_photo_is_saved_once_here_and_shown_from_here(self):
        JPEG = b'\xff\xd8\xff\xe0' + b'0' * 100
        self.add(tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Lee Parker <lee@globex.com>', ('SENT',)))
        self.build()
        now, asked = tg.NOW.isoformat(), []
        fetch = lambda url: asked.append(url) or (JPEG, 'image/jpeg')
        self.assertEqual(enrichment.people_step(self.store.connect, self.people_config(), now), 1)
        self.assertEqual(enrichment.photos_step(self.store.connect, now, fetch=fetch), 1)
        self.assertEqual(asked, ['https://media.example/lee.jpg'])
        self.assertEqual(enrichment.photos_step(self.store.connect, now, fetch=fetch), 0)  # once: never asked again
        self.assertEqual(len(asked), 1)
        self.build()
        key = enrichment.photo_key('email:lee@globex.com')
        self.assertEqual(self.node('email:lee@globex.com')['profile']['photo'], 'api/person-photo?p=' + key)  # from here, not the service
        with self.store.connect() as db:
            self.assertEqual(enrichment.photo(db, key), (JPEG, 'image/jpeg'))
            self.assertIsNone(enrichment.photo(db, '../' + key))
            self.assertNotIn('media.example', db.execute('SELECT profile FROM person_profiles').fetchone()[0])
            # Looked up again with a link that has expired by then: the saved photo stays, and no 30-day look-up.
            enrichment.save_person(db, 'email:lee@globex.com', 'found', {'title': 'Head of Sales', 'photo': 'https://media.example/lee.jpg?e=1700000000&t=x'}, now)
            self.assertEqual(enrichment.people_due(db, (tg.NOW + tg.dt.timedelta(days=40)).isoformat(), 10), [])
        self.assertEqual(enrichment.photos_step(self.store.connect, now, fetch=fetch), 0)
        self.assertEqual(len(asked), 1)
        self.build()
        self.assertEqual(self.node('email:lee@globex.com')['profile']['photo'], 'api/person-photo?p=' + key)
        # Delete permanently takes the photo too.
        with self.store.connect() as db:
            graph.delete_person(db, 'email:lee@globex.com', tg.CONFIG, now)
            self.assertEqual(db.execute('SELECT count(*) FROM person_photos').fetchone()[0], 0)

    def test_an_expired_or_broken_photo_link_is_skipped_and_looked_up_again_in_30_days(self):
        self.add(tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Lee Parker <lee@globex.com>', ('SENT',)),
                 tg.mail(3, 'Rae Quinn <rae@initech.example>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Rae Quinn <rae@initech.example>', ('SENT',)))
        self.build()
        now, asked = tg.NOW.isoformat(), []
        expired = 'https://media.licdn.com/dms/image/v2/x/profile-displayphoto-shrink_200_200/0?e=1700000000&v=beta&t=abc'
        later = str(int(tg.NOW.timestamp()) + 86400)
        self.assertTrue(enrichment.link_expired(expired, now))
        self.assertFalse(enrichment.link_expired(expired.replace('1700000000', later), now))
        self.assertTrue(enrichment.link_expired('https://s3.example/p.jpg?X-Amz-Date=20261001T000000Z&X-Amz-Expires=3600', now))
        self.assertFalse(enrichment.link_expired('https://media.example/lee.jpg', now))
        with self.store.connect() as db:
            enrichment.people_due(db, now, 10)  # the backfill starts (and ends: nobody was looked up before)
            enrichment.save_person(db, 'email:lee@globex.com', 'found', {'title': 'Head of Sales', 'photo': expired}, now)
            enrichment.save_person(db, 'email:rae@initech.example', 'found', {'title': 'CTO', 'photo': 'https://media.example/gone.jpg'}, now)
            self.assertNotIn('photo"', db.execute("SELECT profile FROM person_profiles WHERE identifier='email:lee@globex.com'").fetchone()[0])
        self.assertEqual(enrichment.photos_step(self.store.connect, now, fetch=lambda url: asked.append(url)), 0)  # Rae's: a 404, no Gravatars
        self.assertEqual(sorted(asked), sorted(['https://media.example/gone.jpg', enrichment.gravatar('email:lee@globex.com'), enrichment.gravatar('email:rae@initech.example')]))
        self.assertNotIn(expired, asked)  # the expired one is never asked for
        self.assertEqual(enrichment.photos_step(self.store.connect, now, fetch=lambda url: asked.append(url)), 0)
        self.assertEqual(len(asked), 3)  # one try per lookup
        self.build()
        self.assertNotIn('photo', self.node('email:lee@globex.com')['profile'])  # initials show
        with self.store.connect() as db:
            day = lambda n: (tg.NOW + tg.dt.timedelta(days=n)).isoformat()
            self.assertEqual(enrichment.people_due(db, day(29), 10), [])
            self.assertEqual({p['identifier'] for p in enrichment.people_due(db, day(37), 10)}, {'email:lee@globex.com', 'email:rae@initech.example'})

    def test_a_photo_retry_that_brings_an_expired_link_again_waits_for_the_usual_refresh(self):
        self.add(tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Lee Parker <lee@globex.com>', ('SENT',)))
        self.build()
        now, lee = tg.NOW.isoformat(), 'email:lee@globex.com'
        day = lambda n: (tg.NOW + tg.dt.timedelta(days=n)).isoformat()
        expired = 'https://media.licdn.com/dms/image/v2/x/profile-displayphoto-shrink_200_200/0?e=1700000000&v=beta&t=abc'
        due = lambda db, at: [p['identifier'] for p in enrichment.people_due(db, at, 10)]
        spread = enrichment.photo_retry_spread(lee)
        self.assertIn(spread, range(enrichment.PHOTO_RETRY_SPREAD))
        with self.store.connect() as db:
            enrichment.people_due(db, now, 10)  # the backfill starts (and ends: nobody was looked up before)
            enrichment.save_person(db, lee, 'found', {'title': 'Head of Sales', 'photo': expired}, now)
            self.assertEqual(due(db, day(30 + spread - 1)), [])
            self.assertEqual(due(db, day(30 + spread + 1)), [lee])  # the one photo retry, on this person's own day
            enrichment.save_person(db, lee, 'found', {'title': 'Head of Sales', 'photo': expired}, day(30 + spread + 1))
            self.assertIn('"photo_gone": "again"', db.execute('SELECT profile FROM person_profiles WHERE identifier=?', (lee,)).fetchone()[0])
            self.assertEqual(due(db, day(2 * (30 + spread) + 2)), [])  # no second photo retry
            self.assertEqual(due(db, day(30 + spread + 1 + enrichment.REFRESH_DAYS + 1)), [lee])  # the usual refresh
        spreads = {enrichment.photo_retry_spread(f'email:p{i}@globex.com') for i in range(50)}
        self.assertGreater(len(spreads), 3)  # one batch comes due over several days

    def test_a_photo_download_takes_only_a_small_image_from_a_public_address(self):
        import socket
        self.assertEqual(enrichment.image_type(b'\x89PNG\r\n\x1a\n' + b'0' * 10), 'image/png')
        self.assertEqual(enrichment.image_type(b'RIFF\x00\x00\x00\x00WEBPVP8 '), 'image/webp')
        self.assertIsNone(enrichment.image_type(b'<svg xmlns="http://www.w3.org/2000/svg"/>'))
        self.assertIsNone(enrichment.image_type(b'<html>'))
        resolve = socket.getaddrinfo
        self.addCleanup(setattr, socket, 'getaddrinfo', resolve)
        for address in ('127.0.0.1', '10.0.0.8', '169.254.169.254', '::1'):
            socket.getaddrinfo = lambda *args, address=address, **kwargs: [(socket.AF_INET, socket.SOCK_STREAM, 6, '', (address, 443))]
            self.assertIsNone(enrichment.download_photo('https://photos.example/me.jpg'))  # never to this Machine or its network
        self.assertIsNone(enrichment.download_photo('http://photos.example/me.jpg'))

    def test_a_photo_download_tries_the_next_address_when_one_is_unreachable(self):
        import socket
        resolve = socket.getaddrinfo
        self.addCleanup(setattr, socket, 'getaddrinfo', resolve)
        socket.getaddrinfo = lambda *args, **kwargs: [(socket.AF_INET6, socket.SOCK_STREAM, 6, '', ('2a03:2880:f000::1', 443, 0, 0)),
                                                      (socket.AF_INET, socket.SOCK_STREAM, 6, '', ('57.144.0.32', 443))]
        tried = []
        jpeg = b'\xff\xd8\xff' + b'0' * 20

        class Response:
            status = 200
            def getheader(self, name):
                return {'Content-Type': 'image/jpeg'}.get(name)
            def read(self, n):
                return jpeg

        class Pinned:
            def __init__(self, host, address, **kwargs):
                self.address = address
            def connect(self):
                tried.append(self.address)
                if ':' in self.address:
                    raise OSError('Network is unreachable')
            def request(self, *args, **kwargs):
                pass
            def getresponse(self):
                return Response()
            def close(self):
                pass
        pinned = enrichment._Pinned
        self.addCleanup(setattr, enrichment, '_Pinned', pinned)
        enrichment._Pinned = Pinned
        self.assertEqual(enrichment.download_photo('https://pps.whatsapp.net/v/t61/p.jpg?oe=1'), (jpeg, 'image/jpeg'))
        self.assertEqual(tried, ['57.144.0.32'])  # IPv4 first
        Pinned.connect = lambda self: tried.append(self.address) or (_ for _ in ()).throw(OSError('down'))
        self.assertIsNone(enrichment.download_photo('https://pps.whatsapp.net/v/t61/p.jpg?oe=1'))
        self.assertEqual(tried[1:], ['57.144.0.32', '2a03:2880:f000::1'])  # each address once, then none

    def test_an_organization_without_a_looked_up_logo_shows_the_one_from_its_own_site(self):
        # The lookup knows Globex but brought no logo (as cached before the lead API's logo was passed on); Initech is
        # unknown to it. Both get the icon their own site names, saved here; a logo from the lookup or the owner wins.
        PNG, ICO = b'\x89PNG\r\n\x1a\n' + b'0' * 40, b'\x00\x00\x01\x00' + b'1' * 40
        self.add(tg.mail(3, 'Lee <lee@globex.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Lee <lee@globex.com>', ('SENT',)),
                 tg.mail(3, 'Kim <kim@initech.example>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Kim <kim@initech.example>', ('SENT',)),
                 tg.mail(3, 'Rae <rae@hooli.example>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Rae <rae@hooli.example>', ('SENT',)))
        now, asked = tg.NOW.isoformat(), []
        with self.store.connect() as db:
            enrichment.save(db, 'globex.com', 'found', {'name': 'Globex', 'industry': 'Manufacturing'}, now)
            enrichment.save(db, 'hooli.example', 'found', {'name': 'Hooli', 'logo': 'https://media.example/hooli.png'}, now)
        self.build()
        icons = {'globex.com': (PNG, 'image/png'), 'initech.example': (ICO, 'image/x-icon')}
        fetch = lambda domain: asked.append(domain) or icons.get(domain)
        self.assertEqual(enrichment.site_logos_step(self.store.connect, now, fetch=fetch), 2)
        self.assertEqual(sorted(asked), ['globex.com', 'initech.example'])  # Hooli has its looked-up logo
        self.build()
        for domain, data in (('globex.com', PNG), ('initech.example', ICO)):
            key = enrichment.photo_key('logo:' + domain)
            self.assertEqual(self.node('org:' + domain)['profile']['logo'], 'api/person-photo?p=' + key)  # from here, not the site
            with self.store.connect() as db:
                self.assertEqual(enrichment.photo(db, key)[0], data)
                self.assertEqual(graph.org_card(db, domain)['logo'], 'api/person-photo?p=' + key)  # a project's tile too
        self.assertEqual(self.node('org:hooli.example')['profile']['logo'], 'https://media.example/hooli.png')
        self.assertEqual(enrichment.site_logos_step(self.store.connect, now, fetch=fetch), 0)  # once
        self.assertEqual(len(asked), 2)
        # The owner takes Globex's picture off: no logo, also not the site's; a site without one is asked again in 30 days.
        with self.store.connect() as db:
            graph.set_picture(db, 'org:globex.com', None, now)
            db.execute("DELETE FROM person_photos WHERE identifier='logo:initech.example'")
            db.execute("DELETE FROM org_logo_tries WHERE domain='initech.example'")
        self.build()
        self.assertNotIn('logo', {k: v for k, v in self.node('org:globex.com')['profile'].items() if v})
        icons.clear()
        self.assertEqual(enrichment.site_logos_step(self.store.connect, now, fetch=fetch), 0)
        self.assertEqual(asked[2:], ['initech.example'])
        day = lambda n: (tg.NOW + tg.dt.timedelta(days=n)).isoformat()
        self.assertEqual(enrichment.site_logos_step(self.store.connect, day(29), fetch=fetch), 0)
        self.assertEqual(len(asked), 3)
        enrichment.site_logos_step(self.store.connect, day(31), fetch=fetch)
        self.assertEqual(asked[3:], ['initech.example'])

    def test_a_lookup_without_a_logo_is_asked_once_more_after_a_week_and_its_logo_wins(self):
        # Hosted lookups from before the control plane passed logos on came back without one; each gets one more ask a
        # week later, a few per pass after what is due anyway. A logo found then wins over the site's own icon.
        PNG = b'\x89PNG\r\n\x1a\n' + b'0' * 40
        orgs = ('globex.com', 'hooli.example', 'initech.example', 'umbrella.example', 'vandelay.example', 'wonka.example', 'stark.example')
        self.add(*[m for n, d in enumerate(orgs) for m in (tg.mail(3, f'P{n} <p{n}@{d}>', 'sam@acme.com'),
                                                             tg.mail(2, 'Sam <sam@acme.com>', f'P{n} <p{n}@{d}>', ('SENT',)))],
                 tg.mail(1, 'New <new@newco.example>', 'sam@acme.com'), tg.mail(1, 'Sam <sam@acme.com>', 'New <new@newco.example>', ('SENT',)))
        day = lambda n: (tg.NOW + tg.dt.timedelta(days=n)).isoformat()
        with self.store.connect() as db:
            for d in orgs:
                enrichment.save(db, d, 'found', {'name': d.split('.')[0].title()}, day(-8))
            enrichment.save(db, 'stark.example', 'found', {'name': 'Stark', 'logo': 'https://media.example/stark.png'}, day(-8))
            enrichment.save(db, 'wonka.example', 'found', {'name': 'Wonka'}, day(-3))  # not a week yet
        self.build()
        with self.store.connect() as db:
            graph.set_picture(db, 'org:vandelay.example', None, day(0))  # the owner took the picture off: left alone
        enrichment.site_logos_step(self.store.connect, day(0), fetch=lambda domain: (PNG, 'image/png'))
        self.build()
        self.assertTrue(self.node('org:globex.com')['profile']['logo'].startswith('api/person-photo?p='))  # the site's, for now
        with self.store.connect() as db:
            due = enrichment.due(db, day(0), 25)
            self.assertEqual(due[0], 'newco.example')  # never looked up: first
            self.assertEqual(sorted(due[1:]), ['globex.com', 'hooli.example', 'initech.example', 'umbrella.example'])
            self.assertEqual(len(enrichment.due(db, day(0), 3)), 3)  # within the pass's limit
            enrichment.save(db, 'newco.example', 'none', None, day(0))
            enrichment.save(db, 'globex.com', 'found', {'name': 'Globex', 'logo': 'https://media.example/globex.png'}, day(0))
            enrichment.save(db, 'hooli.example', 'found', {'name': 'Hooli'}, day(0))  # still none: asked once, not again
            enrichment.save(db, 'initech.example', 'error', None, day(0))             # an error: tried again as usual
            self.assertEqual(enrichment.due(db, day(0), 25), ['umbrella.example'])
            self.assertEqual(enrichment.due(db, day(30), 25), ['initech.example', 'umbrella.example', 'wonka.example'])
            enrichment.save(db, 'initech.example', 'found', {'name': 'Initech'}, day(30))
            self.assertNotIn('hooli.example', enrichment.due(db, day(60), 25))
        self.build()
        self.assertEqual(self.node('org:globex.com')['profile']['logo'], 'https://media.example/globex.png')  # the lookup's wins
        icon = self.node('org:globex.com')['profile']['icon']  # the site's square icon stays for small sizes
        self.assertTrue(icon.startswith('api/person-photo?p='))
        with self.store.connect() as db:
            info = db.execute("SELECT info FROM graph_nodes WHERE id='org:globex.com'").fetchone()[0]
        self.assertEqual(enrichment.node_picture(info, 'logo'), icon)  # a to-do's chip shows the icon
        self.assertNotIn('icon', self.node('org:hooli.example')['profile'])
        self.assertTrue(self.node('org:hooli.example')['profile']['logo'].startswith('api/person-photo?p='))

    def test_linkedins_stock_company_logo_counts_as_none(self):
        stock = 'https://static.licdn.com/aero-v1/sc/h/abc123'
        self.assertNotIn('logo', enrichment.usable('globex.com', {'name': 'Globex', 'logo': stock}))
        self.assertEqual(enrichment.usable('globex.com', {'name': 'Globex', 'logo': 'https://media.licdn.com/dms/image/x'})['logo'],
                         'https://media.licdn.com/dms/image/x')
        self.assertIsNone(enrichment.node_picture(json.dumps({'profile': {'logo': stock}}), 'logo'))

    def test_a_site_logo_is_the_icon_its_home_page_names_never_an_svg(self):
        page = """<html><head><link rel="icon" href="/dark.png" sizes="192x192" media="(prefers-color-scheme: dark)">
            <link rel="icon" type="image/svg+xml" href="/logo.svg"><link rel="shortcut icon" href="/small.png">
            <link rel="icon" href="https://cdn.example/big.png" sizes="512x512"><link rel="apple-touch-icon" href="touch.png">
            <link rel="icon" href="data:image/png;base64,AAAA"><link rel="icon" href="http://plain.example/x.png" sizes="128x128"></head></html>"""
        self.assertEqual(enrichment.site_icons(page, 'https://www.globex.com/en/'),
                         ['https://www.globex.com/en/touch.png', 'https://cdn.example/big.png', 'https://www.globex.com/small.png',
                          'https://www.globex.com/favicon.ico'])
        self.assertEqual(enrichment.logo_type(b'\x00\x00\x01\x00abc'), 'image/x-icon')
        self.assertIsNone(enrichment.logo_type(b'<svg xmlns="http://www.w3.org/2000/svg"><script/></svg>'))
        # The home page redirects to www; its icon is asked from there. A redirect to this Machine's network is refused.
        import socket
        resolve = socket.getaddrinfo
        self.addCleanup(setattr, socket, 'getaddrinfo', resolve)
        hosts = {'globex.com': '93.184.215.14', 'www.globex.com': '93.184.215.14', 'cdn.example': '93.184.215.15', 'inside.example': '10.0.0.8'}
        socket.getaddrinfo = lambda host, *args, **kwargs: [(socket.AF_INET, socket.SOCK_STREAM, 6, '', (hosts[host], 443))]
        PNG = b'\x89PNG\r\n\x1a\n' + b'0' * 40
        site = {('globex.com', '/'): (301, {'Location': 'https://www.globex.com/'}, b''),
                ('www.globex.com', '/'): (200, {'Content-Type': 'text/html; charset=utf-8'}, b'<link rel="apple-touch-icon" href="https://cdn.example/t.png">'),
                ('cdn.example', '/t.png'): (200, {'Content-Type': 'image/png'}, PNG),
                ('inside.example', '/'): (200, {'Content-Type': 'text/html'}, b'')}
        asked = []

        class Pinned:
            def __init__(self, host, address, **kwargs):
                self.host = host
            def connect(self):
                pass
            def request(self, method, path, headers=None):
                asked.append((self.host, path))
                self.answer = site.get((self.host, path), (404, {}, b''))
            def getresponse(self):
                status, headers, body = self.answer
                return type('R', (), {'status': status, 'getheader': lambda _, name: headers.get(name), 'read': lambda _, n: body[:n]})()
            def close(self):
                pass
        pinned = enrichment._Pinned
        self.addCleanup(setattr, enrichment, '_Pinned', pinned)
        enrichment._Pinned = Pinned
        self.assertEqual(enrichment.site_logo('globex.com'), (PNG, 'image/png'))
        self.assertEqual(asked, [('globex.com', '/'), ('www.globex.com', '/'), ('cdn.example', '/t.png')])
        site[('globex.com', '/')] = (302, {'Location': 'https://inside.example/'}, b'')
        asked.clear()
        self.assertIsNone(enrichment._download('https://globex.com/', 'text/html', 1000, redirects=3))
        self.assertEqual(asked, [('globex.com', '/')])  # never on to the private address

    def test_the_one_time_backfill_looks_everyone_up_once_closest_first(self):
        self.add(tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Lee Parker <lee@globex.com>', ('SENT',)),
                 tg.mail(3, 'Kai Novak <kai@hooli.example>', 'sam@acme.com'), tg.mail(3, 'Rae Quinn <rae@initech.example>', 'sam@acme.com'))
        self.build()
        before, now = (tg.NOW - tg.dt.timedelta(days=10)).isoformat(), tg.NOW.isoformat()
        with self.store.connect() as db:  # looked up by the old code, ten days ago: not due by the normal interval
            enrichment.save_person(db, 'email:lee@globex.com', 'found', {'title': 'Head of Sales'}, before)
            enrichment.save_person(db, 'email:kai@hooli.example', 'none', None, before)
            enrichment.save_person(db, 'email:rae@initech.example', 'none', None, before)
        capped = self.people_config(people_per_day=2)
        self.assertEqual(enrichment.people_step(self.store.connect, capped, now, per_pass=5), 1)  # the day's limit: two of three
        asked = [urllib.parse.parse_qs(urllib.parse.urlsplit(p).query)['name'][0] for p, _ in Service.seen if p.startswith('/enrich/people')]
        self.assertEqual(asked[0], 'Lee Parker')  # closest first (wrote both ways)
        self.assertEqual(len(asked), 2)
        with self.store.connect() as db:
            self.assertFalse(db.execute("SELECT value FROM enrich_prefs WHERE key='people_backfill'").fetchone()[0].startswith('done'))
        tomorrow = (tg.NOW + tg.dt.timedelta(days=1)).isoformat()
        enrichment.people_step(self.store.connect, capped, tomorrow)
        self.assertEqual(len([p for p, _ in Service.seen if p.startswith('/enrich/people')]), 3)  # the rest the next day
        with self.store.connect() as db:
            self.assertEqual(enrichment.people_due(db, tomorrow, 10), [])
            self.assertTrue(db.execute("SELECT value FROM enrich_prefs WHERE key='people_backfill'").fetchone()[0].startswith('done'))
            enrichment.save_person(db, 'email:kai@hooli.example', 'none', None, before)  # an old row again: no second backfill
            self.assertEqual(enrichment.people_due(db, tomorrow, 10), [])  # no match: the normal 90 days

    def test_the_dashboard_serves_a_saved_photo_to_the_owner_only_as_an_image(self):
        JPEG = b'\xff\xd8\xff\xe0' + b'1' * 50
        with self.store.connect() as db:
            enrichment.save_person(db, 'email:lee@globex.com', 'found', {'title': 'Head of Sales', 'photo': 'https://media.example/lee.jpg'}, tg.NOW.isoformat())
        enrichment.photos_step(self.store.connect, tg.NOW.isoformat(), fetch=lambda url: (JPEG, 'image/jpeg'))
        app = object.__new__(machine_main.App)
        app.store, app.token, app.stop, app.graph_dirty, app.owner_token = self.store, 'test-token', threading.Event(), threading.Event(), 'owner-key'
        app.config = {'accounts': [], 'tailscale_owner': 'owner@example.com', 'dashboard_host': 'machine.example:8443', 'port': 0, 'http_timeout': 1}
        self.app = app
        port = served.serve(self)  # workers stubbed, every thread joined before the folder goes
        sent = {}
        def get(path, owner=True, etag=None):
            conn = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
            conn.request('GET', path, headers={'Host': 'machine.example:8443', **({'Tailscale-User-Login': 'owner@example.com'} if owner else {}),
                                               **({'If-None-Match': etag} if etag else {})})
            r = conn.getresponse()
            body = r.read()
            conn.close()
            sent.update(etag=r.getheader('ETag'), cache=r.getheader('Cache-Control'))
            return r.status, r.getheader('Content-Type'), r.getheader('X-Content-Type-Options'), body
        key = enrichment.photo_key('email:lee@globex.com')
        self.assertEqual(get('/api/person-photo?p=' + key), (200, 'image/jpeg', 'nosniff', JPEG))
        etag = sent['etag']
        self.assertTrue(etag)
        self.assertIn('stale-while-revalidate', sent['cache'])  # kept long, asked again on the side
        self.assertEqual(get('/api/person-photo?p=' + key, etag=etag)[0], 304)  # the same photo: nothing sent again
        self.assertEqual(sent['etag'], etag)
        self.assertEqual(get('/api/person-photo?p=' + key, owner=False, etag=etag)[0], 403)  # owner only, also for a 304
        with self.store.connect() as db:  # a new photo under the same address shows: a new ETag, the new picture
            db.execute('UPDATE person_photos SET data=? WHERE key=?', (JPEG + b'2', key))
        self.assertEqual(get('/api/person-photo?p=' + key, etag=etag), (200, 'image/jpeg', 'nosniff', JPEG + b'2'))
        self.assertNotEqual(sent['etag'], etag)
        self.assertEqual(get('/api/person-photo?p=' + key, owner=False)[0], 403)
        self.assertEqual(get('/api/person-photo?p=' + 'f' * 32)[0], 404)
        self.assertEqual(get('/api/person-photo?p=email:lee@globex.com')[0], 404)

    def test_a_paired_self_hosted_machine_gets_the_hosted_budget(self):
        asked = []
        real = enrichment.people_due
        def due(db, now, limit):
            asked.append(limit)
            return real(db, now, limit)
        now = tg.NOW.isoformat()
        with patch.object(enrichment, 'people_due', side_effect=due):
            enrichment.people_step(self.store.connect, self.people_config(), now)
            enrichment.people_step(self.store.connect, self.people_config(), now, paired=True)
            with self.store.connect() as db:
                db.executemany('INSERT INTO person_profiles(identifier,status,profile,fetched_at) VALUES(?,?,?,?)',
                               [(f'email:p{n}@x.example', 'none', None, now) for n in range(2990)])
            enrichment.people_step(self.store.connect, self.people_config(), now, paired=True)  # 10 left of today's 3,000
            enrichment.people_step(self.store.connect, self.people_config(people_per_day=100), now, paired=True)  # the owner's own cap wins
        self.assertEqual(asked, [5, 200, 10, 0])
        self.assertEqual(enrichment.PAIRED_PEOPLE_PER_DAY, 3000)

    def test_without_a_working_link_their_gravatar_is_saved_once_per_lookup(self):
        PNG = b'\x89PNG\r\n\x1a\n' + b'2' * 40
        now, asked = tg.NOW.isoformat(), []
        lee, kim, bo = 'email:lee@globex.com', 'email:kim@initech.example', 'email:bo@hooli.example'
        self.assertEqual(enrichment.gravatar(lee), 'https://gravatar.com/avatar/' + __import__('hashlib').sha256(b'lee@globex.com').hexdigest() + '?s=160&d=404')
        self.assertIsNone(enrichment.gravatar('slack:U123'))
        with self.store.connect() as db:
            enrichment.save_person(db, lee, 'found', {'title': 'Head of Sales'}, now)  # no photo from the lookup
            enrichment.save_person(db, kim, 'none', {'why': 'unknown'}, now)          # not known to the service at all
            enrichment.save_person(db, bo, 'found', {'title': 'CTO', 'photo': 'https://static.licdn.com/aero-v1/sc/h/ghost'}, now)
        grav = {enrichment.gravatar(lee): (PNG, 'image/png'), enrichment.gravatar(kim): (PNG, 'image/png')}
        fetch = lambda url: asked.append(url) or grav.get(url)
        self.assertEqual(enrichment.photos_step(self.store.connect, now, fetch=fetch), 2)
        self.assertNotIn('https://static.licdn.com/aero-v1/sc/h/ghost', asked)  # LinkedIn's stock silhouette is no photo
        self.assertEqual(len(asked), 3)
        self.assertEqual(enrichment.photos_step(self.store.connect, now, fetch=fetch), 0)
        self.assertEqual(len(asked), 3)  # once per lookup: Bo's Gravatar isn't asked again until he's looked up again
        later = (tg.NOW + tg.dt.timedelta(days=90)).isoformat()
        with self.store.connect() as db:
            self.assertEqual({r[0] for r in db.execute('SELECT identifier FROM person_photos')}, {lee, kim})
            enrichment.save_person(db, bo, 'found', {'title': 'CTO'}, later)
            db.execute("INSERT INTO enrich_prefs(key,value) VALUES('people','off') ON CONFLICT(key) DO UPDATE SET value='off'")
        self.assertEqual(enrichment.photos_step(self.store.connect, later, fetch=fetch), 0)  # Look up work contacts off: no Gravatar either
        self.assertEqual(len(asked), 3)
        with self.store.connect() as db:
            db.execute("UPDATE enrich_prefs SET value='on' WHERE key='people'")
        enrichment.photos_step(self.store.connect, later, fetch=fetch)
        self.assertEqual(asked[-1], enrichment.gravatar(bo))

    def test_photos_from_the_owners_own_contacts_fill_in_people_without_one_and_stay_local(self):
        PNG = b'\x89PNG\r\n\x1a\n' + b'3' * 40
        now, asked = tg.NOW.isoformat(), []
        self.add(tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com'), tg.mail(2, 'Kim Day <kim@family.example>', 'sam@acme.com'),
                 tg.mail(1, 'Bo Ng <bo@hooli.example>', 'sam@acme.com'))
        self.build()
        profile = lambda kind: {'source': {'type': kind}}
        contacts = {'connections': [
            # Kim, a personal contact: the photo Kim chose wins over the one the owner set on the contact.
            {'emailAddresses': [{'value': 'Kim@Family.example'}], 'phoneNumbers': [{'value': '0470', 'canonicalForm': '+32470000001'}],
             'photos': [{'url': 'https://lh3.googleusercontent.com/cm/kim-set=s100', 'metadata': profile('CONTACT')},
                        {'url': 'https://lh3.googleusercontent.com/a/kim-own=s100', 'metadata': profile('PROFILE')}]},
            # Bo: only Google's generated letter, which is no photo.
            {'emailAddresses': [{'value': 'bo@hooli.example'}], 'photos': [{'url': 'https://lh3.googleusercontent.com/cm/letter', 'default': True}]},
            # Someone the Machine doesn't know: not kept.
            {'emailAddresses': [{'value': 'stranger@else.example'}], 'photos': [{'url': 'https://lh3.googleusercontent.com/a/x=s100'}]},
            # Not a Google photo host: not kept.
            {'emailAddresses': [{'value': 'lee@globex.com'}], 'photos': [{'url': 'https://evil.example/lee.png'}]}],
            'nextPageToken': 'p2'}
        pages = []
        def read(config, account, api, version, method, params, scope):
            pages.append((method, params.get('pageToken'), scope))
            if method == 'people.connections.list':
                return contacts if not params.get('pageToken') else {'connections': []}
            raise sources.SourceError('people', 403)  # a list this sign-in can't read is skipped
        offers = machine_app_workers.google_photo_offers({'detail_sources': False}, {'email': 'sam@acme.com'}, read=read)
        self.assertEqual(pages[:2], [('people.connections.list', None, 'https://www.googleapis.com/auth/contacts'), ('people.connections.list', 'p2', 'https://www.googleapis.com/auth/contacts')])
        self.assertTrue(all('write' not in s and 'gmail' not in s for _, _, s in pages))  # only the contact scopes the sign-in has
        self.assertIn((['email:kim@family.example', 'wa:32470000001'], 'https://lh3.googleusercontent.com/a/kim-own=s160-c', True), offers)
        self.assertEqual(len(offers), 2)  # Kim and the stranger; Bo's letter and the off-host link are skipped
        self.assertEqual(machine_app_workers.google_photo_accounts({'accounts': [
            {'id': 'g', 'service': 'gmail', 'transport': 'gog', 'email': 'Sam@acme.com'}, {'id': 'c', 'service': 'calendar', 'transport': 'gog', 'email': 'sam@acme.com'},
            {'id': 'h', 'service': 'gmail', 'transport': 'broker', 'email': 'h@acme.com'}, {'id': 's', 'service': 'gmail', 'transport': 'gog', 'email': 'x@y.example', 'shared': True}]}),
            [{'id': 'g', 'service': 'gmail', 'transport': 'gog', 'email': 'Sam@acme.com'}])  # once per address, own gog sign-ins only
        with self.store.connect() as db:
            self.assertTrue(enrichment.contact_run_due(db, 'google:sam@acme.com', now))
            self.assertEqual(enrichment.offer_photos(db, offers, 'google', now), 1)  # Kim's address; the stranger isn't kept
            enrichment.contact_run_done(db, 'google:sam@acme.com', now)
            self.assertFalse(enrichment.contact_run_due(db, 'google:sam@acme.com', now))  # once a day
            # Slack: a picture of their own, not Slack's generated one, nor a bot's.
            slack = [enrichment.slack_photo({'id': 'U1', 'profile': {'is_custom_image': True, 'image_192': 'https://avatars.slack-edge.com/u1_192.png'}}),
                     enrichment.slack_photo({'id': 'U2', 'profile': {'is_custom_image': False, 'image_192': 'https://secure.gravatar.com/avatar/x.png'}}),
                     enrichment.slack_photo({'id': 'U3', 'is_bot': True, 'profile': {'is_custom_image': True, 'image_192': 'https://avatars.slack-edge.com/b.png'}})]
            self.assertEqual(slack, [(['slack:U1'], 'https://avatars.slack-edge.com/u1_192.png', True), None, None])
            # Lee already has a photo: a contact photo doesn't replace it.
            db.execute("INSERT INTO person_photos(identifier,key,type,data,saved_at) VALUES('email:lee@globex.com',?,?,?,?)",
                       (enrichment.photo_key('email:lee@globex.com'), 'image/png', PNG, now))
            enrichment.offer_photos(db, [(['email:lee@globex.com'], 'https://lh3.googleusercontent.com/a/lee=s160-c', True)], 'google', now)
        fetch = lambda url: asked.append(url) or ((PNG, 'image/png') if 'kim-own' in url else None)
        self.assertEqual(enrichment.contact_photos_step(self.store.connect, now, fetch=fetch), 1)
        self.assertEqual(asked, ['https://lh3.googleusercontent.com/a/kim-own=s160-c'])
        self.assertEqual(enrichment.contact_photos_step(self.store.connect, now, fetch=fetch), 0)
        self.assertEqual(len(asked), 1)  # saved once, never asked again
        self.build()
        key = enrichment.photo_key('email:kim@family.example')
        self.assertEqual(self.node('email:kim@family.example')['profile']['photo'], 'api/person-photo?p=' + key)
        with self.store.connect() as db:
            graph.delete_person(db, 'email:kim@family.example', tg.CONFIG, now)
            self.assertEqual(db.execute("SELECT count(*) FROM contact_photo_links WHERE identifier LIKE '%kim%'").fetchone()[0], 0)
            self.assertEqual(db.execute("SELECT count(*) FROM person_photos WHERE identifier LIKE '%kim%'").fetchone()[0], 0)

    def test_a_services_stand_in_for_no_photo_is_no_photo(self):
        # Salesflare's generated letter tile (one big letter on gray, a real link's shape) and LinkedIn's silhouette are
        # no photo: never kept, and one saved before this knew them goes at the next pass, so the initials show
        PNG = b'\x89PNG\r\n\x1a\n' + b'4' * 40
        now, before = tg.NOW.isoformat(), (tg.NOW - tg.dt.timedelta(days=15)).isoformat()
        self.add(tg.mail(2, 'Thomas Sand <thomas@client.example>', 'sam@acme.com'), tg.mail(1, 'Bo Ng <bo@hooli.example>', 'sam@acme.com'))
        self.build()
        tile = 'https://lib.salesflare.com/avatars/avatar_tile_t_80.png'
        for url in (tile, 'https://static.licdn.com/aero-v1/sc/h/9c8pery4andzj6ohjkjp54ma2'):
            self.assertTrue(enrichment.placeholder(url), url)
        for url in ('https://lib.salesflare.com/pictures/ann.png', 'https://media.licdn.com/dms/image/x', 'not a link', ''):
            self.assertFalse(enrichment.placeholder(url), url)
        with self.store.connect() as db:
            self.assertEqual(enrichment.offer_photos(db, [(['email:bo@hooli.example'], tile, False)], 'salesflare', now, known_only=False), 0)
            # Thomas: the tile saved weeks ago, in the pass that tried its link
            db.execute("INSERT INTO contact_photo_links(identifier,url,chosen,source,seen_at,tried_at) VALUES('email:thomas@client.example',?,0,'salesflare',?,?)",
                       (tile, before, before))
            db.execute("INSERT INTO person_photos(identifier,key,type,data,saved_at) VALUES('email:thomas@client.example',?,?,?,?)",
                       (enrichment.photo_key('email:thomas@client.example'), 'image/png', PNG, before))
        self.build()
        self.assertIn('photo', self.node('email:thomas@client.example')['profile'])
        asked = []
        self.assertEqual(enrichment.contact_photos_step(self.store.connect, now, fetch=lambda url: asked.append(url)), 0)
        self.assertEqual(asked, [])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM contact_photo_links').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM person_photos').fetchone()[0], 0)
        self.build()
        self.assertNotIn('photo', self.node('email:thomas@client.example').get('profile') or {})

    def test_people_are_asked_by_their_company_domain_and_a_miss_says_why(self):
        self.assertEqual([enrichment.registrable(d) for d in ('eu.umbrella.example', 'team.globex.com', 'globex.co.uk', 'mail.globex.co.uk', 'globex.com')],
                         ['umbrella.example', 'globex.com', 'globex.co.uk', 'globex.co.uk', 'globex.com'])
        self.assertTrue(enrichment.same_company('globex.nl', 'globex.com'))      # the same company at another top-level domain
        self.assertTrue(enrichment.same_company('https://www.globex.com/', 'globex.com'))
        self.assertFalse(enrichment.same_company('initech.com', 'globex.com'))
        self.assertFalse(enrichment.same_company('ab.nl', 'ab.com'))             # too short a name to tell
        info = {'identifiers': ['email:lee@eu.globex.com']}
        self.assertEqual(enrichment.work_contact(info, 'Lee Parker'), ('lee@eu.globex.com', 'globex.com'))
        why = []
        self.assertIsNone(enrichment.normalise_person({'name': 'Lee Parker', 'title': 'CTO', 'company': {'domain': 'initech.com'}}, 'Lee Parker', 'globex.com', why=why))
        self.assertIsNone(enrichment.normalise_person({'name': 'Rae Quinn', 'title': 'CTO'}, 'Lee Parker', 'globex.com', why=why))
        self.assertIsNone(enrichment.normalise_person(None, 'Lee Parker', 'globex.com', why=why))
        self.assertIsNone(enrichment.normalise_person({'name': 'Lee Parker'}, 'Lee Parker', 'globex.com', why=why))
        self.assertEqual(why, ['another company', 'another person', 'unknown', 'nothing to show'])
        self.assertEqual(enrichment.normalise_person({'name': 'Lee Parker', 'title': 'CTO', 'company': {'domain': 'globex.nl'}}, 'Lee Parker', 'globex.com')['company_domain'], 'globex.com')
        self.add(tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Lee Parker <lee@globex.com>', ('SENT',)),
                 tg.mail(3, 'Kim Ray <kim@initech.example>', 'sam@acme.com'))
        self.build()
        enrichment.people_step(self.store.connect, self.people_config(), tg.NOW.isoformat())
        with self.store.connect() as db:
            self.assertEqual(tuple(db.execute("SELECT status,profile FROM person_profiles WHERE identifier='email:kim@initech.example'").fetchone()), ('none', '{"why": "unknown"}'))
        self.build()
        self.assertNotIn('profile', {k for k, v in self.node('email:kim@initech.example').items() if v})  # a miss shows nothing

    def test_the_lead_apis_fuller_answer_keeps_a_few_short_things_more(self):
        ari = enrichment.normalise_person(ARI, 'Ari Vance', 'initech.example')
        self.assertTrue(len(ari['about']) <= 300 and ari['about'].endswith('…'))
        # the current role's start; the two roles before it, not the board seat held alongside
        self.assertEqual((ari['since'], ari['before']), ('2021-02', [{'title': 'Engineering Manager', 'company': 'Hooli'},
                                                                    {'title': 'Software Engineer', 'company': 'Globex'}]))
        org = ari['org']  # their company's own profile, cut down like an organization look-up
        self.assertEqual(org['specialties'], ['Cloud Computing', 'TPS Reports', 'Payroll', 'Compliance', 'APIs'])
        self.assertEqual((org['name'], org['employees'], org['industry'], org['logo']), ('Initech', 640, 'Computer Software', 'https://media.example/initech.png'))
        self.assertFalse({'social_followers', 'crunchbase_url', 'education', 'duration'} & set(json.dumps(ari).replace('"', ' ').split()))
        self.assertEqual(enrichment.normalise({'name': 'Acme', 'specialties': 'Cloud, AI'}), {'name': 'Acme'})  # only a list
        for raw, want in (('Feb 2014', '2014-02'), ('September 2019', '2019-09'), ('2018', '2018'), ('2014-02-01', '2014-02'),
                          ({'year': 2014, 'month': 2}, '2014-02'), ('Present', None), ('Smarch 2014', None), ('1850', None), (None, None)):
            self.assertEqual(enrichment.started(raw), want, raw)
        # No roles list, or none still going: nothing made up.
        self.assertEqual(enrichment.career(None, 'CTO', 'Acme'), {})
        self.assertEqual(enrichment.career([{'position': 'CTO', 'company': {'name': 'Acme'}, 'start_time': '2019', 'end_time': '2022'}], 'CTO', 'Acme'),
                         {'before': [{'title': 'CTO', 'company': 'Acme'}]})
        # Other services' shapes work as before: none of the new fields, no organization.
        pdl = enrichment.normalise_person({'data': {'full_name': 'ari vance', 'job_title': 'vp', 'job_company_website': 'initech.example'}}, 'Ari Vance', 'initech.example')
        self.assertEqual(pdl, {'title': 'vp', 'company_domain': 'initech.example'})

    def test_a_person_look_up_fills_in_their_organization_unless_a_fresher_one_is_kept(self):
        now = tg.NOW.isoformat()
        ago = lambda days: (tg.NOW - enrichment.dt.timedelta(days=days)).isoformat()
        ari = enrichment.normalise_person(ARI, 'Ari Vance', 'initech.example')
        with self.store.connect() as db:
            enrichment.save_person(db, 'email:ari@initech.example', 'found', ari, now)
            kept = json.loads(db.execute("SELECT profile FROM person_profiles WHERE identifier='email:ari@initech.example'").fetchone()[0])
            org = db.execute("SELECT status,profile,fetched_at FROM org_profiles WHERE domain='initech.example'").fetchone()
            self.assertNotIn('org', kept)  # never kept on the person
            self.assertEqual((org[0], json.loads(org[1])['specialties'][0], org[2]), ('found', 'Cloud Computing', now))
            self.assertEqual(enrichment.due(db, now, 10), [])  # no look-up of its own needed
            for status, at, profile, replaced in (('found', ago(30), {'name': 'Initech Corp'}, False),   # fresher: stays
                                                  ('wrong', ago(200), None, False),                     # the owner's mark stays
                                                  ('found', ago(120), {'name': 'Initech Corp'}, True),  # due again: refreshed
                                                  ('none', ago(5), None, True), ('error', ago(1), None, True)):
                db.execute('DELETE FROM org_profiles')
                db.execute('INSERT INTO org_profiles(domain,status,profile,fetched_at) VALUES(?,?,?,?)',
                           ('initech.example', status, json.dumps(profile) if profile else None, at))
                self.assertEqual(enrichment.fill_org(db, 'initech.example', ari['org'], now), replaced, (status, at))
                self.assertEqual(db.execute("SELECT fetched_at FROM org_profiles WHERE domain='initech.example'").fetchone()[0], now if replaced else at)
            # Another company's profile, or a person found as no one, fills nothing in.
            db.execute('DELETE FROM org_profiles')
            self.assertFalse(enrichment.fill_org(db, 'initech.example', {**ari['org'], 'name': 'Zzz', 'website': 'https://other.example/x'}, now))
            enrichment.save_person(db, 'email:ari@initech.example', 'none', {**ari, 'company_domain': None}, now)
            self.assertIsNone(db.execute('SELECT 1 FROM org_profiles').fetchone())

    def test_their_page_and_preparations_show_about_and_role_history(self):
        self.add(tg.mail(3, 'Ari Vance <ari@initech.example>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Ari Vance <ari@initech.example>', ('SENT',)))
        self.build()
        now = tg.NOW.isoformat()
        self.assertEqual(enrichment.people_step(self.store.connect, self.people_config(), now), 1)
        self.build()
        node = self.node('email:ari@initech.example')
        self.assertFalse({'about', 'since', 'before', 'org'} & set(node['profile']))  # read at view time, never copied into the graph
        self.assertEqual(self.node('org:initech.example')['profile']['specialties'][:2], ['Cloud Computing', 'TPS Reports'])
        with self.store.connect() as db:
            page = graph.detail(db, 'email:ari@initech.example')
            self.assertEqual((page['since'], page['before'][0], page['about_me'][:10]), ('2021-02', {'title': 'Engineering Manager', 'company': 'Hooli'}, 'Building t'))
            events = [r[0] for r in db.execute("SELECT event_id FROM graph_events WHERE node_id='email:ari@initech.example'")]
            lines = graph.context_lines(db, events)
            self.assertIn('in this role since Feb 2021, before: Engineering Manager at Hooli, Software Engineer at Globex', lines)
            self.assertIn('about (looked up): Building teams', lines)
            self.assertLess(len(lines), 1500)
            # Their own bio (a connector's) wins: the looked-up about text stays out of preparations.
            enrichment.offer_facts(db, [(['email:ari@initech.example'], {'bio': 'Engineer and runner.'}, enrichment.STATED)], 'x', now)
            self.assertNotIn('about (looked up)', graph.context_lines(db, events))
            # Organizations filter by a specialty, as text.
            orgs = lambda **f: [i['id'] for i in graph.page(db, 'orgs', filters=f)['items']]
            self.assertEqual(orgs(specialty='tps'), ['org:initech.example'])
            self.assertEqual((orgs(specialty='blockchain'), orgs(specialty='%')), ([], []))


if __name__ == '__main__':
    unittest.main()
