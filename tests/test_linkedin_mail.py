"""What LinkedIn's own mails say about people already known (machine/sources/linkedin_notice.py, machine/people/linkedin_mail.py):
the two layouts LinkedIn sends, in ten languages, and every way they must not count. Made-up people and mail only."""
import base64
import datetime as dt
import html
import importlib.util
import json
import tempfile
import unittest
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

from machine.app.history import HistoryApp
from machine.graph import core as graph
from machine.people import crm, linkedin_mail
from machine.sources import detail_rules, detail_sources, enrichment
from machine.sources.gmail import message_event

spec = importlib.util.spec_from_file_location('linkedin_mail_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)

ACCOUNT = {'id': 'work', 'email': 'me@one.example', 'service': 'gmail', 'transport': 'broker'}
CHECKED = 'mx.google.com; dkim=pass header.i=@linkedin.com header.s=x; dmarc=pass (p=REJECT) header.from=linkedin.com'
ADA = 'email:ada@globex.example'
# What the mail says around the name, and how the headline is written: it must make no difference
WORDS = {'en': ('You have 1 new message', 'View message', 'Head of Sales at Globex | Speaker'), 'nl': ('Je hebt 1 nieuw bericht', 'Bericht bekijken', 'Head of Sales bij Globex'),
         'de': ('Sie haben 1 neue Nachricht', 'Nachricht ansehen', 'Head of Sales bei Globex'), 'fr': ('Vous avez 1 nouveau message', 'Voir', 'Head of Sales chez Globex'),
         'es': ('Tienes 1 mensaje nuevo', 'Ver mensaje', 'Head of Sales en la Globex'), 'it': ('Hai 1 nuovo messaggio', 'Vedi', 'Head of Sales presso Globex'),
         'pt': ('Você tem 1 nova mensagem', 'Ver mensagem', 'Head of Sales na Globex'), 'ru': ('У вас 1 новое сообщение', 'Посмотреть', 'Head of Sales @ Globex'),
         'ja': ('新着メッセージが1件あります', '表示する', 'Head of Sales @Globex'), 'zh': ('您有 1 条新消息', '查看消息', 'Head of Sales @ Globex · 演讲者')}


def mail(kind='email_member_message_v2', name='Ada Quill', slug='ada-quill-1', headline='Head of Sales at Globex', words='en',
         sender=None, address='messages-noreply@linkedin.com', checked=CHECKED, number=1, day=10, others=()):
    title, button, _ = WORDS[words]
    link = f'https://www.linkedin.com/comm/in/{slug}?midToken=AQ&amp;trk=eml-{kind}-x'
    who = html.escape(name)
    head = f'<p data-test-id="sender-headline">{html.escape(headline)}</p>' if kind.endswith('message_v2') else f'<table><tr><td>{html.escape(headline)}</td></tr></table>'
    also = ''.join(f'<table><tr data-test-id="small-view-header"><td><a href="https://www.linkedin.com/comm/in/{s}"><p>{n}</p><p>{h}</p></a></td></tr></table>' for n, s, h in others)
    text = (f'<html><head><title>x</title><style>a{{}}</style></head><body><div style="display:none">{title}</div><a href="https://www.linkedin.com/comm/feed/?x=1"><img alt="LinkedIn"></a>'
            f'<table><tr><td><h2>{title}</h2><a href="{link}"><img alt="{who}"></a></td><td><a href="{link}">{who}</a>{head}</td></tr></table>'
            f'<a href="https://www.linkedin.com/comm/messaging/thread/2-x/"><span>{button}</span></a>{also}<p>&copy; LinkedIn</p></body></html>')
    headers = [('Authentication-Results', checked), ('From', f'{sender or name + " via LinkedIn"} <{address}>'), ('To', 'me@one.example'), ('Subject', title), ('X-LinkedIn-Template', kind)]
    at = dt.datetime(2026, 11, day, 9, tzinfo=dt.timezone.utc)
    return {'id': f'm{number}', 'threadId': f't{number}', 'internalDate': str(int(at.timestamp() * 1000)), 'labelIds': ['INBOX'],
            'payload': {'mimeType': 'text/html', 'headers': [{'name': k, 'value': v} for k, v in headers],
                        'body': {'data': base64.urlsafe_b64encode(text.encode()).decode()}}}


def person(raw):
    return message_event(ACCOUNT, raw, {})['metadata'].get('linkedin_person')


class Reading(unittest.TestCase):
    def test_both_kinds_in_every_language(self):
        for words, (_, _, headline) in WORDS.items():
            for kind, said in (('email_member_message_v2', 'message'), ('email_accept_invite_single_01', 'accepted')):
                got = person(mail(kind, words=words, headline=headline, others=[('Bo Tamsin', 'bo', 'CEO at Hooli')]))
                self.assertEqual(got, {'kind': said, 'name': 'Ada Quill', 'link': 'ada-quill-1', 'headline': headline}, words)

    def test_nothing_from_anyone_else_or_another_layout(self):
        for why, raw in {
                'no checked sender': mail(checked='mx.google.com; dkim=fail header.i=@linkedin.com; dmarc=fail header.from=linkedin.com'),
                'another service said so': mail(checked=CHECKED.replace('mx.google.com', 'mx.other.example')),
                'another domain': mail(address='x@linkedin.com.evil.example', checked='mx.google.com; dkim=pass header.i=@linkedin.com.evil.example'),
                'a kind that says nothing': mail('email_notification_digest_01'),
                'work anniversaries and the like': mail('email_anniversary_01'),
                'the first person is not the sender': mail(sender='Cy Marlowe via LinkedIn'),
                'LinkedIn itself as the name': mail(sender='LinkedIn')}.items():
            self.assertIsNone(person(raw), why)

    def test_no_headline_is_no_headline(self):
        self.assertEqual(person(mail(headline=''))['headline'], '')
        self.assertEqual(person(mail('email_accept_invite_single_01', headline=''))['headline'], '')


class World(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = a.Store(Path(temp.name) / 'events.sqlite')
        self.box, self.asked, self.live, self.size = {}, [], True, 2
        test = self

        class Box:
            def __init__(self, config, account): pass
            def profile(self): return {}
            def get(self, resource, params=None):
                test.asked.append((resource, params))
                if resource != 'messages':
                    return test.box[resource.split('/')[1]]
                after, before = (int(x.split(':')[1]) for x in params['q'].split()[:2])
                ids = [r['id'] for r in sorted(test.box.values(), key=lambda r: -int(r['internalDate'])) if after <= int(r['internalDate']) / 1000 < before]
                at = int(params.get('pageToken') or 0)
                return {'messages': [{'id': i} for i in ids[at:at + test.size]], **({'nextPageToken': str(at + test.size)} if len(ids) > at + test.size else {})}

        class App(HistoryApp):
            HISTORY_SOURCES = {'mail': (Box, message_event)}
            def __init__(self):
                self.config, self.store = {'linkedin_mail': True, 'detail_sources': True}, test.store
            def history_accounts(self): return [ACCOUNT]
            def history_depths(self): return {}
            @contextmanager
            def account_fence(self, account): yield test.live

        self.app = App()
        with self.store.connect() as db:
            graph.ensure(db)
            crm.ensure(db)
            enrichment.fact_tables(db)
            detail_sources.ensure(db)
            enrichment.set_pref(db, 'detail_sources', 'on')
            self.node(db, ADA, 'Ada Quill', 'Globex')
        patch('machine.app.history.history.get', return_value={'done_at': 'x', 'state': {'target': '2026-01-01T00:00:00+00:00'}}).start()
        self.addCleanup(patch.stopall)

    def node(self, db, node, name, company=None):
        db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)",
                   (node, name, json.dumps({'identifiers': [node], 'profile': {'company': company} if company else {}})))

    def put(self, *raws, held=True):
        for raw in raws:
            self.box[raw['id']] = raw
            if held:
                event = message_event(ACCOUNT, raw, {})
                with self.store.connect() as db:
                    db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,ingested_at) VALUES('work',?,'gmail.message',?,'','','{}',0,'x','x')",
                               (raw['id'], event['occurred_at']))

    def walk(self, stamp='2026-11-20T00:00:00+00:00', most=20):
        for _ in range(most):
            if not self.app.history_linkedin_mail(stamp):
                return
        self.fail('never done')

    def facts(self, node=ADA):
        with self.store.connect() as db:
            return {f: v[0] for f, v in (enrichment.people_facts(db, None, [node]).get(node) or {}).items()}


class Keeping(World):
    def test_a_known_person_gets_link_title_company_and_the_day(self):
        self.put(mail(number=1, day=3), mail('email_accept_invite_single_01', number=2, day=2))
        self.walk()
        self.assertEqual(self.facts(), {'linkedin_url': 'https://www.linkedin.com/in/ada-quill-1/', 'title': 'Head of Sales', 'company': 'Globex',
                                        'headline': 'Head of Sales at Globex', 'linkedin_since': '2026-11-02'})

    def test_never_by_name_alone_and_nobody_new(self):
        with self.store.connect() as db:
            self.node(db, 'email:bo@one.example', 'Bo Tamsin')
            self.node(db, 'email:cy@one.example', 'Cy Marlowe', 'Initech')
            before = db.execute('SELECT COUNT(*) FROM graph_nodes').fetchone()[0]
        self.put(mail(number=1, name='Bo Tamsin', slug='bo', headline='Designer at Hooli'), mail(number=2, name='Cy Marlowe', slug='cy', headline='CEO at Hooli'),
                 mail(number=3, name='Di Nobody', slug='di', headline='CEO at Globex'), mail(number=4, name='Ada', slug='ada', headline='CEO at Globex'))
        self.walk()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM detail_sources').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT COUNT(*) FROM graph_nodes').fetchone()[0], before)

    def test_two_people_with_that_name_at_that_company_get_nothing(self):
        with self.store.connect() as db:
            self.node(db, 'email:ada.q@globex.example', 'Ada Quill', 'Globex')
        self.put(mail())
        self.walk()
        self.assertEqual(self.facts(), {})

    def test_the_profile_link_finds_them_after_a_move(self):
        with self.store.connect() as db:
            enrichment.offer_facts(db, [([ADA], {'linkedin_url': 'https://www.linkedin.com/in/ada-quill-1/', 'company': 'Globex'}, enrichment.RECORD)], 'google', '2026-10-01T00:00:00+00:00')
        self.put(mail(headline='CTO at Initech'))
        self.walk()
        self.assertEqual((self.facts()['title'], self.facts()['company']), ('CTO', 'Initech'))

    def test_an_older_mail_never_beats_a_later_word(self):
        with self.store.connect() as db:
            enrichment.offer_facts(db, [([ADA], {'title': 'CEO', 'company': 'Hooli', 'linkedin_url': 'https://www.linkedin.com/in/ada-quill-1/'}, enrichment.STATED)], 'linkedin', '2026-11-15T00:00:00+00:00')
        self.put(mail(day=10), mail(number=2, day=5, headline='Intern at Globex'))
        self.walk()
        self.assertEqual((self.facts()['title'], self.facts()['company']), ('CEO', 'Hooli'))

    def test_the_latest_mail_counts_also_when_it_names_no_company(self):
        self.put(mail(number=1, day=9, headline='Head of Sales at Globex'), mail(number=2, day=4, headline='Intern at Globex'))
        self.walk()
        self.assertEqual(self.facts()['title'], 'Head of Sales')
        self.put(mail(number=3, day=21, headline='Founder'))
        self.walk('2026-11-22T00:00:00+00:00')
        self.assertEqual((self.facts()['title'], self.facts().get('company')), ('Founder', None))

    def test_only_held_mail_and_a_deleted_one_takes_its_details(self):
        self.put(mail(), held=False)
        self.walk()
        self.assertEqual(self.facts(), {})
        self.put(mail(number=2, day=21))
        self.walk('2026-11-22T00:00:00+00:00')
        self.assertTrue(self.facts())
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='m2'").fetchone()[0]
            enrichment.read_in_gone(db, [event])
        self.assertEqual(self.facts(), {})

    def test_a_page_a_step_then_once_a_day_only_the_new(self):
        self.put(*(mail(number=n, day=n) for n in range(1, 6)))
        self.assertTrue(self.app.history_linkedin_mail('2026-11-20T00:00:00+00:00'))
        self.assertEqual(sum(r.startswith('messages/') for r, _ in self.asked), 2)
        self.walk()
        self.asked.clear()
        self.assertFalse(self.app.history_linkedin_mail('2026-11-20T12:00:00+00:00'))
        self.assertEqual(self.asked, [])
        self.walk('2026-11-21T01:00:00+00:00')
        self.assertEqual([r for r, _ in self.asked], ['messages'])

    def test_off_or_disconnected_keeps_nothing(self):
        self.put(mail())
        self.live = False
        self.app.history_linkedin_mail('2026-11-20T00:00:00+00:00')
        self.assertEqual(self.facts(), {})
        self.live, self.app.config = True, {'linkedin_mail': True}
        self.assertFalse(self.app.history_linkedin_mail('2026-11-20T00:00:00+00:00'))


class Blind(World):
    """tests/linkedin_mail_blind.json: worlds written by someone who hadn't seen the code, in 14
    languages. 24 with common headlines, 12 with odd ones.
    The headline rules were finished with both at hand, so it only guards what works."""
    def test_nobody_wrong_and_nearly_all_right(self):
        wrong, missed, right, details = self.score()
        self.assertEqual(wrong, [])
        self.assertLessEqual(len(missed), 28)  # of 103: another spelling of the name (ü as ue, ł as l), or of the company, or a word before it we don't cut
        kept = [(n, p, f, got.get(f), want[k]) for n, p, got, want in details for f, k in (('title', 'title'), ('company', 'company'), ('linkedin_since', 'connected')) if got.get(f)]
        self.assertGreater(len(kept), 100)
        self.assertEqual(right + len(missed), 103)
        self.assertEqual([x for x in kept if not detail_rules.same(*x[2:])], [])  # what is kept is right: in doubt a title is left out

    def score(self):
        self.size, wrong, missed, right, details = linkedin_mail.PAGE, [], [], 0, []
        for number, world in enumerate(json.loads((Path(__file__).parent / 'linkedin_mail_blind.json').read_text(encoding='utf-8'))):
            with self.store.connect() as db:
                for table in ('graph_nodes', 'graph_identifiers', 'detail_sources', 'person_facts', 'events', 'enrich_prefs'):
                    db.execute(f'DELETE FROM {table}')
                enrichment.set_pref(db, 'detail_sources', 'on')
                for p in world['known']:
                    self.node(db, 'email:' + p['id'] + '@one.example', p['name'], p['company'])
                    if p['link']:
                        enrichment.offer_facts(db, [(['email:' + p['id'] + '@one.example'], {'linkedin_url': p['link']}, enrichment.RECORD)], 'google', '2026-01-02T00:00:00+00:00')
            self.box.clear()
            kinds = {'message': 'email_member_message_v2', 'accepted': 'email_accept_invite_single_01'}
            for n, m in enumerate(world['mails']):
                raw = mail(kinds[m['kind']], m['name'], m['link'], m['headline'], sender=m['from'], number=n, others=m.get('suggested') or ())
                raw['internalDate'] = str(int(dt.datetime.fromisoformat(m['day'] + 'T09:00:00+00:00').timestamp() * 1000))
                self.put(raw)
            self.walk('2027-01-20T00:00:00+00:00')
            for p in world['known']:
                got, want = self.facts('email:' + p['id'] + '@one.example'), world['expected'].get(p['id'])
                touched = bool(set(got) - {'linkedin_url'}) or bool(got.get('linkedin_url')) and not p['link']
                if touched and not want:
                    wrong.append((number, p, got))
                elif want and not touched and not (p['link'] and not (want['title'] or want['company'] or want['connected'])):
                    missed.append((number, p, want))
                elif want:
                    right += 1
                    details.append((number, p['id'], got, want))
        return wrong, missed, right, details


if __name__ == '__main__':
    unittest.main()
