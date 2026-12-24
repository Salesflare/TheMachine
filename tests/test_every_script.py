"""Names in every script (machine/folding.py): organizations known only by a name in Cyrillic, Japanese, Korean or Chinese
are each their own, the ones that shared one id come apart with the owner's edits, and family is recognized in every
language the dashboard speaks. Made-up people at made-up addresses."""
import datetime as dt
import json
import re
import tempfile
import unicodedata
import unittest
from pathlib import Path
from unittest import mock

from machine.sources import enrichment
from machine.graph import core as graph
from machine.graph import join_keys as graph_joins
from machine.sending import slack_send
from machine import folding
from machine.fleet import core as fleet, learnings
from machine.graph import organizations
import machine.main as machine_main

NOW = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
CONFIG = {'accounts': [{'id': 'work', 'email': 'sam@acme.example', 'service': 'gmail', 'boundary': 'work:Acme'}]}


def before(text):
    """graph.folded_words as it was: every letter outside ASCII dropped."""
    return ' '.join(re.findall(r'\w+', unicodedata.normalize('NFKD', str(text or '')).encode('ascii', 'ignore').decode().casefold()))


class Folding(unittest.TestCase):
    def test_letters_of_every_script_count_and_accents_fold(self):
        self.assertEqual(folding.fold('Café ZÜRICH Ørsted Straße'), 'cafe zurich orsted strasse')
        self.assertEqual(folding.fold('Ёлка ΑΘΉΝΑ'), 'елка αθηνα')
        self.assertEqual(folding.fold('ガス'), 'ガス')
        self.assertNotEqual(folding.fold('ガス'), folding.fold('カス'))  # a voicing mark is another sound, not an accent
        self.assertEqual(folding.words('한빛 상사, 2026'), ['한빛', '상사', '2026'])
        self.assertEqual((folding.latin('Ørsted A/S'), folding.latin('Ромашка'), folding.latin('東京 Trading')), (True, False, False))

    def test_an_organizations_id_is_its_own_and_a_latin_ones_stays_as_it_was(self):
        names = ['Ромашка', 'Василек', 'さくら商事', '한빛상사', '星河科技', 'Γαλάζια', 'שמש כחולה', 'النجمة']
        self.assertEqual(len({graph.named_org(n) for n in names}), len(names))
        for name in ('Corner Bakery', 'Café Ørsted', 'Harbor Battery'):
            self.assertEqual(graph.named_org(name), 'org:named:' + '-'.join(before(name).split()))
        self.assertEqual((graph.named_org('★★'), graph.named_org('')), ('', ''))

    def test_people_and_words_in_other_scripts(self):
        self.assertEqual(graph.plain_name('Иван Петров'), 'иван петров')
        self.assertEqual(graph.name_words('Анна Smith Jones'), ['анна', 'smith', 'jones'])
        self.assertEqual(graph.name_words('Søren Ørsted'), re.findall('[a-z]+', before('Søren Ørsted')))  # what is kept under it is still found
        self.assertTrue(graph.name_keys('Иван Петров'))  # deleted for good stays out by name too
        self.assertTrue(slack_send.names_agree('Петров', 'Иван Петров'))
        self.assertFalse(slack_send.names_agree('Сидоров', 'Иван Петров'))
        self.assertFalse(enrichment.same_person_name('Иван Петров', 'Анна Петрова'))
        self.assertTrue(enrichment.same_person_name('Иван Петров', 'ИВАН ПЕТРОВ'))
        self.assertNotEqual(learnings.fingerprint('Клиенты просят счет заранее'), learnings.fingerprint('Отвечать до обеда'))
        self.assertFalse(learnings.similar('Клиенты просят счет заранее', 'Отвечать до обеда'))

    def test_family_and_friends_in_every_language_of_the_dashboard(self):
        for role in ('wife', 'vrouw', 'épouse', 'Ehefrau', 'Großmutter', 'esposa', 'moglie', 'mãe', 'жена', 'Мой брат', 'друг', 'друг из университета', 'дядя',
                     '妻', '私の兄', '友人', '아내', '제 친구', '어머니', '妻子', '我的朋友', '妈妈'):
            self.assertTrue(graph.personal_relation(role), role)
        for role in ('sister company', 'Бухгалтер', 'сестра компания', '母公司', '営業', '이사', '经理', '', '★'):
            self.assertFalse(graph.personal_relation(role), role)


class Organizations(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.people = {}
        for n, (key, name) in enumerate((('anna', 'Anna Bell'), ('boris', 'Boris Lane'), ('carl', 'Carl Moss'), ('dina', 'Dina Fox'))):
            address = f'{key}@gmail.com'
            self.people[key] = 'email:' + address
            for sender, to in ((f'{name} <{address}>', 'sam@acme.example'), ('sam@acme.example', address)):
                self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'{key}-{sender[:3]}', 'kind': 'gmail.message', 'body': 'Hello',
                                                     'occurred_at': (NOW - dt.timedelta(days=n + 1)).isoformat(), 'title': 'Hello', 'deleted': False,
                                                     'metadata': {'from': sender, 'to': to, 'labels': ['INBOX'], 'thread_id': 't-' + key}}])

    def build(self):
        with self.store.connect() as db:
            db.isolation_level = None
            graph.build(db, CONFIG, NOW.isoformat())

    def work_at(self, **orgs):
        self.build()
        with self.store.connect() as db:
            for key, org in orgs.items():
                graph.set_org(db, self.people[key], org, 'owner', NOW.isoformat())

    def orgs(self):
        """{person: (the organization's id, its name)}, and every organization's name by id."""
        with self.store.connect() as db:
            names = {r['id']: r['name'] for r in db.execute("SELECT id,name FROM graph_nodes WHERE kind='org'")}
            return {k: names.get(json.loads(db.execute('SELECT info FROM graph_nodes WHERE id=?', (i,)).fetchone()[0]).get('org')) for k, i in self.people.items()}, names

    def as_it_was(self):
        """A build from before: one id for every name without an ASCII letter."""
        old = lambda name: 'org:named:' + '-'.join(before(name).split())[:80]  # noqa: E731
        with mock.patch.object(organizations, 'named_org', old), mock.patch.object(organizations, 'folded_words', before), \
                mock.patch.object(organizations, 'misfiled', lambda db: {}):
            self.build()

    def test_each_is_its_own_and_joins_no_other(self):
        self.work_at(anna='Ромашка', boris='Василек', carl='ромашка', dina='さくら商事')
        self.build()
        people, names = self.orgs()
        self.assertEqual({k: v and v.casefold() for k, v in people.items()}, {'anna': 'ромашка', 'boris': 'василек', 'carl': 'ромашка', 'dina': 'さくら商事'})
        self.assertNotIn('org:named:', names)
        with self.store.connect() as db:
            found = fleet.relationships(db, 'Василек', ['work'], True)
            self.assertEqual((found['knows'], found['people']), (True, 1))
            joins = graph_joins.Keys({}, None, None, None, set())
            known = joins.known(db)['orgs']
        self.assertFalse(known[self.people['anna']] & known[self.people['boris']])  # two companies never "agree"

    def test_the_owner_can_add_one(self):
        self.build()
        with self.store.connect() as db:
            made = graph.create_record(db, 'org', {'name': 'Маяк'}, NOW.isoformat())
            self.assertEqual((made['name'], made['created']), ('Маяк', True))
            with self.assertRaisesRegex(ValueError, 'letters or digits'):
                graph.create_record(db, 'org', {'name': '★★'}, NOW.isoformat())
        self.build()
        self.assertEqual(self.orgs()[1][made['node_id']], 'Маяк')

    def test_merged_ones_come_apart_at_the_next_build_and_keep_the_owners_edits(self):
        self.work_at(anna='Ромашка', boris='Василек', carl='Василек')
        self.as_it_was()
        people, names = self.orgs()
        self.assertEqual((set(people.values()) - {None}, len(names)), ({names['org:named:']}, 1))
        shown = names['org:named:']
        with self.store.connect() as db:
            graph.org_edit(db, 'org:named:', {'notes': 'Call before noon', 'industry': 'Energy'}, NOW.isoformat())
            db.execute("INSERT INTO crm_tags(node_id,tag,at) VALUES('org:named:','vip',?)", (NOW.isoformat(),))
            db.execute("INSERT INTO projects(name,org,org_by,created_at) VALUES('Pipeline','named:','owner',?)", (NOW.isoformat(),))
        self.build()
        people, names = self.orgs()
        self.assertEqual({k: people[k] for k in ('anna', 'boris', 'carl')}, {'anna': 'Ромашка', 'boris': 'Василек', 'carl': 'Василек'})
        kept = graph.named_org(shown)
        with self.store.connect() as db:
            self.assertEqual(json.loads(db.execute('SELECT fields FROM org_edits WHERE domain=?', (kept,)).fetchone()[0]),
                             {'notes': 'Call before noon', 'industry': 'Energy'})
            self.assertEqual([r[0] for r in db.execute('SELECT node_id FROM crm_tags')], [kept])
            self.assertEqual(db.execute("SELECT org FROM projects WHERE name='Pipeline'").fetchone()[0], kept[4:])
            self.assertEqual(organizations.misfiled(db), {})
            self.assertFalse(db.execute("SELECT 1 FROM graph_nodes WHERE id='org:named:'").fetchone())

    def test_one_the_owner_renamed_goes_where_most_people_are_and_a_latin_namesake_keeps_its_own(self):
        self.work_at(anna='Ромашка', boris='Василек', carl='Василек')
        self.as_it_was()
        with self.store.connect() as db:
            graph.rename(db, 'org:named:', 'Our bank', NOW.isoformat())
        self.build()
        self.assertEqual(self.orgs()[0]['boris'], 'Our bank')
        self.assertEqual(self.orgs()[0]['anna'], 'Ромашка')
        # "Ромашка Marketing" shared its id with "Marketing": what is on that id stays with the one it is named for
        self.work_at(anna='Ромашка Marketing', dina='Marketing')
        self.as_it_was()
        with self.store.connect() as db:
            graph.org_edit(db, 'org:named:marketing', {'notes': 'Theirs'}, NOW.isoformat())
        self.build()
        people, _ = self.orgs()
        self.assertEqual((people['anna'], people['dina']), ('Ромашка Marketing', 'Marketing'))
        with self.store.connect() as db:
            self.assertTrue(db.execute("SELECT 1 FROM org_edits WHERE domain='org:named:marketing'").fetchone())


if __name__ == '__main__':
    unittest.main()
