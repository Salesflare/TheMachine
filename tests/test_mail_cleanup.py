"""Routine templates and mail cleanup (machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, docs/help/routines.md
"Templates"): Newsletter cleanup and Spam cleanup are added with one tap, run without a turn when there is nothing to
read, make at most one quiet to-do with a choice per item, and change nothing until the owner confirms there. Each
item is done only with what the Machine may already do: never a new permission. Made-up mail only; nothing is sent."""
import datetime as dt
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('cleanup_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
from machine.routines import mail_cleanup as mc  # noqa: E402
from machine.app import mail_cleanup as mail_cleanup_app  # noqa: E402
from machine.routines import templates as routine_templates  # noqa: E402
from machine.routines import core as routines  # noqa: E402
from machine.store import event_versions  # noqa: E402
from machine.actions import DASHBOARD_ACTIONS, OWNER_ACTIONS  # noqa: E402
from machine.cards import controls  # noqa: E402

T = dt.datetime
ACCOUNTS = [{'id': 'w', 'email': 'owner@acme.example', 'boundary': 'work:acme.example'}]
SESSION = 'agent:main:assistant-review-routine-'


def stamp(hours_ago):
    return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=hours_ago)).isoformat()


class Headers(unittest.TestCase):
    def test_the_ways_a_list_offers(self):
        both = mc.unsubscribe_ways('<mailto:leave@news.example?subject=stop>, <https://news.example/u/abc>', 'List-Unsubscribe=One-Click')
        self.assertEqual(both['one_click'], 'https://news.example/u/abc')
        self.assertEqual(both['mailto'], {'to': 'leave@news.example', 'subject': 'stop', 'body': 'unsubscribe'})
        self.assertEqual(mc.unsubscribe_ways('<https://news.example/u/abc>'), {'link': 'https://news.example/u/abc'})  # no one-click without its header
        for bad in ('<http://news.example/u>', '<javascript:alert(1)>', '<https://user:pw@news.example/u>', 'https://news.example/u',
                    '<mailto:not-an-address>'):
            self.assertEqual(mc.unsubscribe_ways(bad, 'List-Unsubscribe=One-Click'), {}, bad)

    def test_one_click_goes_only_to_a_public_address(self):
        for address in ('127.0.0.1', '10.0.0.5', '169.254.169.254', '::1'):
            with patch('socket.getaddrinfo', return_value=[(None, None, None, None, (address, 443))]), \
                    patch.object(mail_cleanup_app, '_Pinned') as pinned:
                self.assertFalse(mail_cleanup_app.one_click('https://news.example/u'))
                pinned.assert_not_called()
        self.assertFalse(mail_cleanup_app.one_click('http://news.example/u'))


# A Google Group (made-up names): it rewrites From to the group's address and puts its own List-Id and List-Unsubscribe
# on the mail. That unsubscribe takes the owner, or the team, off the group: it is never used.
GROUP = {'from': "\"'Pat Shop' via hello@team.example readers\" <hello@team.example>",
         'x-original-from': 'Pat Shop <orders@shop.example>', 'x-original-sender': 'orders@shop.example',
         'reply-to': 'Pat Shop <orders@shop.example>', 'list-id': '<hello.team.example>',
         'list-unsubscribe': '<mailto:hello+unsubscribe@groups.example>, <https://groups.example/g/hello/unsubscribe>',
         'list-unsubscribe-post': 'List-Unsubscribe=One-Click'}


class Relayed(unittest.TestCase):
    def test_a_relayed_mail_is_its_original_senders(self):
        m = {'from': GROUP['from'], 'reply-to': GROUP['reply-to'], 'list_id': GROUP['list-id']}
        self.assertEqual(mc.relay_of(m), 'hello@team.example')  # mail stored before X-Original-From was kept
        self.assertEqual(mc.original_sender(m), ('Pat Shop', 'orders@shop.example'))
        self.assertEqual(mc.original_sender({'from': GROUP['from'], 'original_from': 'Pat Shop <orders@shop.example>'}), ('Pat Shop', 'orders@shop.example'))
        self.assertEqual(mc.original_sender({'from': GROUP['from']}), ('Pat Shop', ''))  # no address kept: nothing to unsubscribe from
        # not relayed: a newsletter, an announcement list sending its own mail, a site's "via" in a name
        for plain in ({'from': 'Weekly Digest <digest@blog.example>', 'list_id': '<digest.blog.example>'},
                      {'from': 'Jo via Network <invites@network.example>'},
                      {'from': 'Shop <news@shop.example>', 'reply-to': 'help@shop.example', 'list_id': '<abc.list-id.mailer.example>'}):
            self.assertEqual(mc.relay_of(plain), '', plain)

    def test_a_row_names_a_group_sender_as_people_say_it(self):
        # spam rows take the sender as the mail shows it: Google Groups' quotes and " readers" never reach the row
        row = {'account_id': 'w', 'id': 1, 'source_id': 'm1', 'kind': 'gmail.message', 'title': 'Hi'}
        name, address = mc.sender({'from': GROUP['from']})
        self.assertEqual(mc._item(row, {}, name, address)['from'], 'Pat Shop via hello@team.example')
        self.assertEqual(mc._item(row, {}, 'Pat Shop', 'orders@shop.example')['from'], 'Pat Shop')
        self.assertEqual(mc._item(row, {}, '', 'orders@shop.example')['from'], 'orders@shop.example')

    def test_a_groups_own_unsubscribe_is_never_chosen(self):
        self.assertEqual(mc.unsubscribe_ways_of(GROUP), {})
        # every way a relay shows itself, alone, with only the group's unsubscribe: still none
        shapes = [{'from': GROUP['from']},
                  {'from': 'Hello <hello@team.example>', 'x-original-from': 'Pat Shop <orders@shop.example>'},
                  {'from': 'Hello <hello@team.example>', 'x-original-sender': 'orders@shop.example'},
                  {'from': "'Pat Shop' via Hello <hello@team.example>", 'list-id': '<hello.team.example>', 'reply-to': 'orders@shop.example'}]
        for shape in shapes:
            ways = mc.unsubscribe_ways_of({**shape, 'list-unsubscribe': GROUP['list-unsubscribe'], 'list-unsubscribe-post': GROUP['list-unsubscribe-post']})
            self.assertEqual(ways, {}, shape)
        # an item that came through the group: its ways are filtered by it, whatever the headers read now say
        group_ways = mc.unsubscribe_ways(GROUP['list-unsubscribe'], GROUP['list-unsubscribe-post'])
        self.assertEqual(set(group_ways), {'one_click', 'link', 'mailto'})
        self.assertEqual(mc.relay_ways(group_ways, 'orders@shop.example', 'hello@team.example'), {})
        self.assertEqual(mc.unsubscribe_ways_of({'list-unsubscribe': GROUP['list-unsubscribe']}, via='hello@team.example'), {})
        # the original sender's own unsubscribe, when the relayed mail carries it, is kept
        own = mc.unsubscribe_ways_of({**GROUP, 'list-unsubscribe': '<https://mail.shop.example/u/1>, <mailto:hello+unsubscribe@groups.example>'})
        self.assertEqual(own, {'one_click': 'https://mail.shop.example/u/1', 'link': 'https://mail.shop.example/u/1'})
        # mail the group did not relay keeps its list's ways
        self.assertEqual(mc.unsubscribe_ways_of({'from': 'Weekly Digest <digest@blog.example>', 'list-id': '<digest.blog.example>',
                                                 'list-unsubscribe': '<mailto:leave@blog.example>'})['mailto']['to'], 'leave@blog.example')


# Lists that keep the sender's From (made-up names): only their headers say they relayed the mail
KEPT_GROUP = {  # a Google Workspace group, as the mail reaches a member
    'from': '"Tina, Helpers" <tina@helpers.example>', 'to': '"hello@team.example" <hello@team.example>',
    'list-id': '<hello.team.example>', 'x-google-group-id': '312525710270',
    'mailing-list': 'list hello@team.example; contact hello+owners@team.example',
    'list-unsubscribe': '<mailto:googlegroups-manage+312525710270+unsubscribe@googlegroups.com>, <https://groups.google.com/a/team.example/group/hello/subscribe>',
    'list-unsubscribe-post': 'List-Unsubscribe=One-Click'}
M365_GROUP = {  # a Microsoft 365 group
    'from': 'Vendor News <news@vendor.example>', 'to': 'Sales <sales@team.example>', 'sender': 'Sales <sales@team.example>',
    'list-unsubscribe': '<https://outlook.office365.com/owa/sales@team.example/groupsubscription.ashx?action=unsubscribe>'}
MAILMAN = {  # a Mailman list
    'from': 'Ann <ann@uni.example>', 'to': 'dev@lists.project.example', 'list-id': 'Developers <dev.lists.project.example>',
    'x-mailman-version': '3.3.8',
    'list-unsubscribe': '<https://lists.project.example/mailman3/lists/dev.lists.project.example/>, <mailto:dev-leave@lists.project.example>'}
DIRECT = {  # a newsletter sent straight to the owner through a mail service
    'from': 'Shop <news@shop.example>', 'to': 'owner@acme.example', 'sender': 'bounce-7@esp.example',
    'list-id': '<1234.list-id.esp.example>', 'list-unsubscribe': '<mailto:u-1@esp.example>, <https://esp.example/u/1>',
    'list-unsubscribe-post': 'List-Unsubscribe=One-Click'}
GROUP_FOOTER = ('<p>To unsubscribe from this group and stop receiving emails from it, send an email to '
                '<a href="mailto:hello+unsubscribe@team.example">hello+unsubscribe@team.example</a>. '
                '<a href="https://groups.google.com/a/team.example/d/msgid/hello/1">View this discussion</a></p>')


class RelayHeaders(unittest.TestCase):
    def test_a_list_that_keeps_the_senders_from_is_still_a_relay(self):
        for fixture, relay, original in ((KEPT_GROUP, 'hello@team.example', 'tina@helpers.example'),
                                         (M365_GROUP, 'sales@team.example', 'news@vendor.example'),
                                         (MAILMAN, 'dev@lists.project.example', 'ann@uni.example')):
            m = mc.header_meta(fixture)
            self.assertEqual(mc.relay_of(m), relay, fixture)
            self.assertEqual(mc.original_sender(m)[1], original, fixture)
            self.assertEqual(mc.unsubscribe_ways_of(fixture), {}, fixture)  # never the list's own way
        # mail as the sync keeps it (From, To and List-Id only): the group's address
        self.assertEqual(mc.relay_of({'from': KEPT_GROUP['from'], 'to': KEPT_GROUP['to'], 'list_id': KEPT_GROUP['list-id']}), 'hello@team.example')
        # one header alone is enough: the group's id, its Mailing-list, Mailman's version, or a list id at a group service
        for one in ({'x-google-group-id': '1'}, {'mailing-list': 'list hello@team.example'}, {'x-mailman-version': '3.3.8'},
                    {'list-id': '<hello.googlegroups.com>'}):
            fixture = {'from': KEPT_GROUP['from'], 'to': 'owner@acme.example', 'list-unsubscribe': KEPT_GROUP['list-unsubscribe'], **one}
            self.assertTrue(mc.relay_of(mc.header_meta(fixture)), one)
            self.assertEqual(mc.unsubscribe_ways_of(fixture), {}, one)
        # sent to the group as Bcc: the owner's own domain tells
        bcc = {**KEPT_GROUP, 'to': 'undisclosed-recipients:;'}
        bcc.pop('x-google-group-id'), bcc.pop('mailing-list')
        self.assertEqual(mc.relay_of(mc.header_meta(bcc), own={'team.example'}), 'hello.team.example')
        self.assertEqual(mc.unsubscribe_ways_of(bcc, own={'team.example'}), {})

    def test_a_direct_newsletter_keeps_its_own_ways(self):
        self.assertEqual(mc.relay_of(mc.header_meta(DIRECT)), '')  # a mail service's Sender is no list
        self.assertEqual(mc.unsubscribe_ways_of(DIRECT, own={'acme.example'}),
                         {'one_click': 'https://esp.example/u/1', 'link': 'https://esp.example/u/1',
                          'mailto': {'to': 'u-1@esp.example', 'subject': 'unsubscribe', 'body': 'unsubscribe'}})

    def test_never_a_group_service_or_the_owners_own_domain(self):
        # whatever the other headers say: an unsubscribe at a group service or at the owner's own domains is never used
        plain = {'from': 'Shop <news@shop.example>', 'list-unsubscribe': KEPT_GROUP['list-unsubscribe'], 'list-unsubscribe-post': 'List-Unsubscribe=One-Click'}
        self.assertEqual(mc.unsubscribe_ways_of(plain), {})
        own = {'from': 'Shop <news@shop.example>', 'list-unsubscribe': '<mailto:hello+unsubscribe@team.example>, <https://lists.team.example/leave>'}
        self.assertEqual(mc.unsubscribe_ways_of(own, own={'team.example'}), {})
        self.assertEqual(set(mc.unsubscribe_ways_of(own)), {'mailto', 'link'})

    def test_the_senders_own_unsubscribe_link_from_the_text(self):
        text = (GROUP_FOOTER + '<a href="https://www.helpers.example/news?id=1">Read more</a>'
                '<a href="https://track.helpers.example/c?u=9&amp;l=unsubscribe">Unsubscribe</a>')
        self.assertEqual(mc.body_link(text, 'tina@helpers.example', 'hello@team.example', {'team.example'}),
                         'https://track.helpers.example/c?u=9&l=unsubscribe')
        self.assertEqual(mc.body_link('<a href="https://www.helpers.example/afmelden">Afmelden</a>', 'tina@helpers.example', 'hello@team.example'),
                         'https://www.helpers.example/afmelden')
        # the group's footer, a link elsewhere, plain http, a link that isn't an unsubscribe: none
        for bad in (GROUP_FOOTER, '<a href="https://esp.example/unsubscribe">Unsubscribe</a>',
                    '<a href="http://helpers.example/unsubscribe">Unsubscribe</a>', '<a href="https://helpers.example/news">News</a>',
                    '<a href="https://groups.google.com/unsubscribe">Unsubscribe</a>'):
            self.assertEqual(mc.body_link(bad, 'tina@helpers.example', 'hello@team.example', {'team.example'}), '', bad)
        # a sender at the owner's own domain: never
        self.assertEqual(mc.body_link('<a href="https://team.example/unsubscribe">Unsubscribe</a>', 'news@team.example', 'hello@team.example',
                                      {'team.example'}), '')


class Cleanup(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(a.App); self.app.store = self.store
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'timezone': 'Europe/Brussels',
                           'openclaw_state': self.temp.name + '/none.sqlite'}
        self.store.accounts = self.app.config['accounts']
        self.app.cleanup_inline = True
        self.now = T(2026, 11, 9, 6, 0)
        self.ways, self.marks, self.clicked, self.moved, self.html = {}, False, [], [], {}
        self.pages, self.page = [], ('yours', 'login')  # the unsubscribe pages the Machine's browser opened, and how it went
        for name, value in (('routines_now', lambda s: self.now), ('background_pause', lambda s, **k: None),
                            ('background_spaced', lambda s: True), ('background_started', lambda s: None),
                            ('preparation_gateway', lambda s, request: self.gateway(request)),
                            ('routine_spawn', lambda s, target, run_id: target(run_id)),
                            ('cleanup_headers', lambda s, account, message: self.ways.get(message, {})),
                            ('cleanup_html', lambda s, account, message: self.html.get(message, '')),
                            ('cleanup_can_send', lambda s, account: False),
                            ('cleanup_can_mark', lambda s, account: self.marks),
                            ('cleanup_page', lambda s, url, sender='': self.pages.append(url) or self.page)):
            owner = a.CleanupTemplate if name in vars(a.CleanupTemplate) else a.App  # the template's own, else the App's
            p = patch.object(owner, name, value); p.start(); self.addCleanup(p.stop)
        p = patch.object(mail_cleanup_app, 'one_click', lambda url: self.clicked.append(url) or True); p.start(); self.addCleanup(p.stop)
        self.sent, self.n = [], 0
        self.asked, self.reply = [], '{"spam": []}'
        self.app.cleanup_spam_model = lambda prompt: self.asked.append(prompt) or self.reply  # the spam pass's one model call
        self.cleanup = self.app.template('newsletters')  # Newsletter and Spam cleanup's template (machine/app/mail_cleanup.py)

    def gateway(self, request):
        self.sent.append(request)
        return {'start': {'status': 'admitted'}}.get(request['action'], {'status': 'pending'})

    def act(self, name, owner=True, **args):
        return self.app.action(name, args, owner_dashboard=owner)

    def mail(self, sender, title, hours_ago=3, body='', account='w', synced=None, version=1, **metadata):
        """A made-up mail; synced: hours ago it came in (else when it was sent), version: 2 for one that changed since."""
        self.n += 1
        meta = {'from': sender, 'labels': ['INBOX'], 'thread_id': f't{self.n}',
                'source_url': f'https://mail.google.com/mail/u/?authuser=owner@acme.example#all/m{self.n}', **metadata}
        with self.store.connect() as db:
            db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at,version) VALUES(?,?,?,?,?,?,?,?,?,?)',
                       (account, f'm{self.n}', 'gmail.message', stamp(hours_ago), title, body, json.dumps(meta), 'h',
                        stamp(hours_ago if synced is None else synced), version))
        return f'm{self.n}'

    def todos(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT * FROM suggestions WHERE dedupe_key LIKE 'routine-cleanup:%' ORDER BY created_at")]

    def runs(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM routine_runs ORDER BY started_at')]

    def view(self, sid):
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())
            return row, self.store.suggestion_result(row, db)

    def add(self, key):
        out = self.act('routine_template', key=key)
        self.app.routines_step()
        return out

    def test_only_the_owner_adds_a_template_and_confirms(self):
        with self.assertRaises(ValueError):
            self.act('routine_template', owner=False, key='newsletters')
        with self.assertRaises(ValueError):
            self.act('routine_cleanup', owner=False, suggestion_id='x', picks={'0': 'go'})
        self.assertTrue({'routine_template', 'routine_cleanup'} <= OWNER_ACTIONS & DASHBOARD_ACTIONS)

    def test_newsletters_without_a_turn_one_todo_and_nothing_changes_before_the_confirm(self):
        first = self.mail('Daily Deals <deals@shop.example>', 'Flash sale on lamps', list_unsubscribe=True)
        self.mail('Daily Deals <deals@shop.example>', 'Last call on lamps', hours_ago=2, list_unsubscribe=True)
        self.ways[first] = {}  # its older one: not read
        second = self.mail('Weekly Digest <digest@blog.example>', 'Ten links for the weekend', list_id='digest.blog.example',
                           list_unsubscribe=True)
        self.mail('Sam Rivera <sam@partner.example>', 'Lunch Thursday?')  # a person, not a list
        self.mail('Page Only <hello@pageonly.example>', 'Spring news', list_unsubscribe=True)
        self.mail('Owner <owner@acme.example>', 'My own note', from_me=True, list_unsubscribe=True)
        self.ways.update({'m2': {'one_click': 'https://shop.example/u/1', 'link': 'https://shop.example/u/1'},
                          second: {'mailto': {'to': 'leave@blog.example', 'subject': 'unsubscribe', 'body': 'unsubscribe'}},
                          'm5': {'link': 'https://pageonly.example/leave'}})
        out = self.add('newsletters')
        self.assertEqual([t['added'] for t in out['templates'] if t['key'] == 'newsletters'], [True])
        self.assertEqual([s for s in self.sent if s['action'] == 'start'], [])  # plain code: no model turn
        todos = self.todos()
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0]['title'], '2 newsletters: keep or unsubscribe?')  # the mailto one needs sending: left out
        row, extra = self.view(todos[0]['id'])
        items = extra['cleanup']['items']
        self.assertEqual([(i['address'], i['count'], i['state']) for i in items],
                         [('deals@shop.example', 2, 'open'), ('hello@pageonly.example', 1, 'open')])  # newest first
        self.assertEqual(self.runs()[0]['state'], 'ready')
        self.assertEqual(self.clicked, [])  # nothing done yet
        # its buttons: no Do it; the picks and their confirm are on the to-do
        shown = json.dumps(controls({**row, **extra, 'next_action': None}))
        self.assertNotIn('Do it', shown)
        self.assertIn('Not needed', shown)
        with self.assertRaises(ValueError):
            self.act('decide', suggestion_id=row['id'], choice='accept', decision_id='d1')
        # quiet: no buzz and no push
        with self.store.connect() as db:
            self.assertTrue(mc.is_cleanup(db, row['id']))
        # the owner unsubscribes from the deals and keeps the page-only one
        self.act('routine_cleanup', suggestion_id=row['id'], picks={'0': 'go', '1': 'keep'})
        self.assertEqual(self.clicked, ['https://shop.example/u/1'])
        row, extra = self.view(row['id'])
        self.assertEqual([i['state'] for i in extra['cleanup']['items']], ['done', 'kept'])
        self.assertEqual(row['status'], 'completed')  # every item settled
        # a sender the owner decided on is never asked about again
        self.mail('Daily Deals <deals@shop.example>', 'Lamps are back', hours_ago=1, list_unsubscribe=True)
        self.mail('Page Only <hello@pageonly.example>', 'Summer news', hours_ago=1, list_unsubscribe=True)
        with self.store.connect() as db:
            self.assertEqual({i['address'] for i in mc.newsletters(db, ['w'], stamp(5))}, {'digest@blog.example'})  # never asked: still found


    def test_mail_through_a_group_is_its_original_senders_and_never_unsubscribes_the_group(self):
        group = "\"'Pat Shop' via hello@team.example readers\" <hello@team.example>"
        for n, title in enumerate(('Order summary 1', 'Order summary 2')):
            self.mail(group, title, hours_ago=3 - n, list_unsubscribe=True, list_id='<hello.team.example>', precedence='list',
                      **{'reply-to': 'Pat Shop <orders@shop.example>'})
        self.mail("\"'Lee Lamps' via hello@team.example readers\" <hello@team.example>", 'Lamp news', hours_ago=1, list_unsubscribe=True,
                  list_id='<hello.team.example>', original_from='Lee Lamps <news@lamps.example>')
        self.mail("\"'Someone' via hello@team.example readers\" <hello@team.example>", 'Hi all', hours_ago=1, list_unsubscribe=True,
                  list_id='<hello.team.example>')  # the group kept no address of theirs: nothing to unsubscribe but the group
        with self.store.connect() as db:
            found = mc.newsletters(db, ['w'], stamp(5))
        self.assertEqual([(i['from'], i['address'], i['count'], i['via']) for i in found],
                         [('Lee Lamps', 'news@lamps.example', 1, 'hello@team.example'), ('Pat Shop', 'orders@shop.example', 2, 'hello@team.example')])
        # the headers read now are the group's own: no way left, so no row offers Unsubscribe: each is by hand
        self.cleanup.cleanup_headers =lambda account, message: mc.unsubscribe_ways_of(GROUP)
        sends = []
        with patch.object(a.CleanupTemplate, 'cleanup_can_send', lambda s, account: True), \
                patch.object(a.CleanupTemplate, 'cleanup_mailto', lambda s, account, mailto: sends.append(mailto['to']) or 'done'):
            self.assertEqual([i['how'] for i in self.cleanup.cleanup_ways(found)], ['hand', 'hand'])
            # even if the group's ways got through the header read, an item that came through it never uses them
            self.cleanup.cleanup_headers =lambda account, message: mc.unsubscribe_ways(GROUP['list-unsubscribe'], GROUP['list-unsubscribe-post'])
            self.assertEqual([i['how'] for i in self.cleanup.cleanup_ways(found)], ['hand', 'hand'])
            self.assertEqual(self.cleanup.cleanup_unsubscribe(ACCOUNTS[0], found[1]), ('failed', None, None))
        self.assertEqual((self.clicked, sends, self.pages), ([], [], []))  # nor the group's unsubscribe page

    def test_a_todo_made_before_still_never_unsubscribes_the_group(self):
        # a row from before this fix: the group's address, the group's mailto planned; the confirm reads the headers again
        with patch.object(mail_cleanup_app.Gmail, 'get', lambda s, resource, params=None: {'payload': {'headers': [
                {'name': k.title(), 'value': v} for k, v in GROUP.items()]}}), \
                patch.object(a.CleanupTemplate, 'cleanup_headers', mail_cleanup_app.CleanupTemplate.cleanup_headers), \
                patch.object(a.CleanupTemplate, 'cleanup_can_send', lambda s, account: True), \
                patch.object(a.CleanupTemplate, 'cleanup_mailto', lambda s, account, mailto: self.fail('the group was asked to unsubscribe')):
            old = {'account': 'w', 'message': 'm9', 'address': 'hello@team.example', 'from': "'Pat Shop' via hello@team.example readers"}
            self.assertEqual(self.cleanup.cleanup_unsubscribe(ACCOUNTS[0], old), ('failed', None, None))
        self.assertEqual((self.clicked, self.pages), ([], []))

    def test_a_group_that_kept_the_senders_from_never_gets_the_unsubscribe(self):
        # the owner's team group relayed a newsletter with its From unchanged; its own unsubscribe is the group's
        self.mail(KEPT_GROUP['from'], 'Autumn news', hours_ago=1, list_unsubscribe=True, list_id=KEPT_GROUP['list-id'], to=KEPT_GROUP['to'])
        with self.store.connect() as db:
            found = mc.newsletters(db, ['w'], stamp(5), mc.own_sites(db, self.app.config))
        self.assertEqual([(i['address'], i['via']) for i in found], [('tina@helpers.example', 'hello@team.example')])
        sends = []
        with patch.object(mail_cleanup_app.Gmail, 'get', lambda s, resource, params=None: {'payload': {'headers': [
                {'name': k.title(), 'value': v} for k, v in KEPT_GROUP.items()]}}), \
                patch.object(a.CleanupTemplate, 'cleanup_headers', mail_cleanup_app.CleanupTemplate.cleanup_headers), \
                patch.object(a.CleanupTemplate, 'cleanup_can_send', lambda s, account: True), \
                patch.object(a.CleanupTemplate, 'cleanup_mailto', lambda s, account, mailto: sends.append(mailto['to']) or 'done'):
            self.assertEqual([i['how'] for i in self.cleanup.cleanup_ways(found)], ['hand'])  # nothing safe: by hand, said on its row
            self.assertEqual(self.cleanup.cleanup_unsubscribe(ACCOUNTS[0], found[0]), ('failed', None, None))
            # a row from before this fix (no via): the headers read at the confirm still tell
            old = {k: v for k, v in found[0].items() if k != 'via'}
            self.assertEqual(self.cleanup.cleanup_unsubscribe(ACCOUNTS[0], old), ('failed', None, None))
            # the sender's own unsubscribe page in the mail's text: the Machine's browser opens it, else the owner does
            self.html[found[0]['message']] = GROUP_FOOTER + '<a href="https://helpers.example/unsubscribe?u=1">Unsubscribe</a>'
            self.assertEqual([i['how'] for i in self.cleanup.cleanup_ways(found)], ['page'])
            self.assertEqual(self.cleanup.cleanup_unsubscribe(ACCOUNTS[0], found[0]), ('yours', 'login', 'https://helpers.example/unsubscribe?u=1'))
        self.assertEqual((self.clicked, sends, self.pages), ([], [], ['https://helpers.example/unsubscribe?u=1']))

    def test_a_group_newsletter_with_no_way_of_its_own_is_a_row_to_unsubscribe_by_hand(self):
        self.mail("\"'Lee Lamps' via hello@team.example readers\" <hello@team.example>", 'Lamp news', hours_ago=1, list_unsubscribe=True,
                  list_id='<hello.team.example>', original_from='Lee Lamps <news@lamps.example>')
        self.mail('Daily Deals <deals@shop.example>', 'Flash sale', hours_ago=2, list_unsubscribe=True)
        self.ways['m2'] = {'one_click': 'https://shop.example/u/1', 'link': 'https://shop.example/u/1'}
        self.add('newsletters')  # the group's mail has no way of its sender's own: none in its headers, none in its text
        sid = self.todos()[0]['id']
        _, extra = self.view(sid)
        self.assertEqual([(i['address'], i['state'], i['how'], i['link']) for i in extra['cleanup']['items']],
                         [('news@lamps.example', 'yours', 'group', None), ('deals@shop.example', 'open', None, None)])
        self.act('routine_cleanup', suggestion_id=sid, picks={'0': 'go', '1': 'go'})  # only an open row is done
        row, extra = self.view(sid)
        self.assertEqual([i['state'] for i in extra['cleanup']['items']], ['yours', 'done'])
        self.assertEqual((self.clicked, self.pages), (['https://shop.example/u/1'], []))
        self.assertNotEqual(row['status'], 'completed')  # the owner unsubscribes by hand, then marks it done
        with self.store.connect() as db:
            self.assertIn('news@lamps.example', mc.asked(db, 'newsletters'))  # told once: not asked about again

    def test_what_the_review_sorted_as_a_notification_is_no_newsletter(self):
        self.mail('Payments <noreply@pay.example>', 'Money received', list_unsubscribe=True)
        self.mail('Weekly Digest <digest@blog.example>', 'Ten links', list_unsubscribe=True)
        self.mail('Payments <noreply@pay.example>', 'Spring offers', hours_ago=4, list_unsubscribe=True)
        claim = self.store.begin_analysis(['w'], 40)
        with self.store.connect() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        self.assertTrue(next(v for v in claim['events'] if v['id'] == ids['m1']).get('list'))  # the review sees it is list mail
        self.store.finish_analysis(claim['analysis_id'], 'ok', reviewed_ids=list(ids.values()), read={'notifications': [ids['m1']]})
        with self.store.connect() as db:
            found = mc.newsletters(db, ['w'], stamp(5))
        # the receipt is left out; the same sender's promotion still counts, as its own newest mail
        self.assertEqual([(i['address'], i['title'], i['count']) for i in found],
                         [('digest@blog.example', 'Ten links', 1), ('noreply@pay.example', 'Spring offers', 1)])
        self.assertIn('{"notifications": [event_ids]}', a.review_prompt('r1', ['w']))  # asked of every batch, in the finish it makes anyway

    def test_a_page_only_unsubscribe_is_done_in_the_machines_browser_after_the_confirm(self):
        self.mail('Page Only <hello@pageonly.example>', 'Spring news', list_unsubscribe=True)
        self.ways['m1'] = {'link': 'https://pageonly.example/leave'}
        self.page = ('done', 'page')
        self.add('newsletters')
        sid = self.todos()[0]['id']
        self.assertEqual(self.pages, [])  # nothing opened before the confirm
        self.act('routine_cleanup', suggestion_id=sid, picks={'0': 'go'})
        self.assertEqual(self.pages, ['https://pageonly.example/leave'])
        row, extra = self.view(sid)
        item = extra['cleanup']['items'][0]
        self.assertEqual((item['state'], item['how'], item['link']), ('done', 'page', None))
        self.assertEqual(row['status'], 'completed')

    def test_a_page_the_machine_cant_finish_is_left_for_the_owner_with_why(self):
        self.mail('Page Only <hello@pageonly.example>', 'Spring news', list_unsubscribe=True)
        self.ways['m1'] = {'link': 'https://pageonly.example/leave'}
        self.add('newsletters')
        sid = self.todos()[0]['id']
        self.act('routine_cleanup', suggestion_id=sid, picks={'0': 'go'})
        row, extra = self.view(sid)
        item = extra['cleanup']['items'][0]
        self.assertEqual((item['state'], item['how'], item['link']), ('yours', 'login', 'https://pageonly.example/leave'))
        self.assertNotEqual(row['status'], 'completed')  # the owner opens the page, then marks it done

    def test_one_click_and_mail_go_before_the_page(self):
        self.mail('Daily Deals <deals@shop.example>', 'Flash sale', list_unsubscribe=True)
        self.ways['m1'] = {'one_click': 'https://shop.example/u/1', 'link': 'https://shop.example/u/1'}
        self.add('newsletters')
        self.act('routine_cleanup', suggestion_id=self.todos()[0]['id'], picks={'0': 'go'})
        self.assertEqual((self.clicked, self.pages), (['https://shop.example/u/1'], []))

    def test_no_newsletters_no_todo(self):
        self.mail('Sam Rivera <sam@partner.example>', 'Lunch Thursday?')
        self.add('newsletters')
        self.assertEqual(self.todos(), [])
        self.assertEqual(self.runs()[0]['state'], 'nothing')

    def test_the_result_counts_what_the_todos_list(self):
        # a long list in one area and a short one in another: each to-do saves, and the result adds up what they list
        self.app.config['accounts'].append({'id': 'p', 'email': 'owner@home.example', 'boundary': 'personal'})
        for n in range(21):
            self.mail(f'Sender Number {n} <news{n}@list{n}.example>', f'A rather long subject line for issue {n} of this list', account='p',
                      list_unsubscribe=True)
        for n in range(2):
            self.mail(f'Work List {n} <w{n}@work{n}.example>', f'Work digest {n}', list_unsubscribe=True)
        self.ways.update({f'm{n}': {'one_click': f'https://list.example/u/{n}'} for n in range(1, 24)})
        self.add('newsletters')
        todos = self.todos()
        self.assertEqual(sorted(t['title'] for t in todos), ['2 newsletters: keep or unsubscribe?', '21 newsletters: keep or unsubscribe?'])
        self.assertTrue(all(len(t['body']) <= mail_cleanup_app.BODY_MAX for t in todos))
        with self.store.connect() as db:
            self.assertEqual(sum(len(mc.items_of(db, t['id'])) for t in todos), 23)
        run = self.runs()[0]
        self.assertEqual((run['state'], run['result']), ('ready', 'Made 2 to-dos with 23 newsletters.'))

    def test_a_todo_that_doesnt_save_is_said_and_read_again(self):
        self.mail('Daily Deals <deals@shop.example>', 'Flash sale on lamps', list_unsubscribe=True)
        self.ways['m1'] = {'one_click': 'https://shop.example/u/1'}
        real = a.Store.suggest
        with patch.object(a.Store, 'suggest', lambda s, *x, **k: (_ for _ in ()).throw(ValueError('no'))):
            self.add('newsletters')
        self.assertEqual(self.todos(), [])
        run = self.runs()[0]
        self.assertEqual((run['state'], run['why']), ('failed', 'Couldn’t make the to-do. The next run tries again.'))
        with self.store.connect() as db:  # never "since" for the next run: it reads the same mail again
            self.assertIsNone(routines.last_run(db, run['routine_id']))
        self.assertEqual(a.Store.suggest, real)
        self.assertEqual(mail_cleanup_app.CleanupTemplate.cleanup_said('newsletters', 4, 1, 7),
                         'Made a to-do with 4 newsletters. Couldn’t put 7 more on a to-do. The next run tries again.')

    def test_adding_twice_keeps_one(self):
        self.marks = True
        rid = self.act('routine_template', key='spam')['made']
        self.assertEqual(self.act('routine_template', key='spam')['made'], rid)
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM routines WHERE origin='template:spam'").fetchone()[0], 1)
        view = self.app.routines_view()
        self.assertEqual([(r['template'], r['edited']) for r in view['routines']], [('spam', False)])
        self.assertEqual(view['routines'][0]['instructions'], routine_templates.TEMPLATES['spam']['words'])  # its words, not what it does
        with self.assertRaises(ValueError):
            self.act('routine_template', key='nope')

    def rid(self, key):
        with self.store.connect() as db:
            return db.execute('SELECT id FROM routines WHERE origin=?', ('template:' + key,)).fetchone()[0]

    def again(self, key):
        with self.store.connect() as db:
            routines.run_now(db, self.rid(key), self.app.routines_stamp())
        self.app.routines_step()

    def turns(self):
        return [s for s in self.sent if s['action'] == 'start']

    def test_a_rename_or_its_own_words_keep_the_templates_own_run(self):
        self.mail('Daily Deals <deals@shop.example>', 'Flash sale on lamps', list_unsubscribe=True)
        self.ways['m1'] = {'one_click': 'https://shop.example/u/1'}
        self.add('newsletters')
        rid = self.rid('newsletters')
        shown = self.app.routines_view()['routines'][0]['instructions']
        with patch.object(routine_templates.i18n, 't', lambda text, *a: 'NL ' + text if text in shown else text):  # as shown in Dutch
            dutch = routine_templates.words('newsletters')
            self.app.action('routine_edit', {'id': rid, 'words': '  ' + dutch + ' ', 'name': 'My newsletters'}, owner_dashboard=True)
        r = self.app.routines_view()['routines'][0]
        self.assertEqual((r['name'], r['edited'], r['instructions']), ('My newsletters', False, shown))
        self.again('newsletters')
        self.assertEqual(self.turns(), [])  # still plain code, no model
        # Try it of its own words: its own code, dry, what it would list
        self.mail('Weekly Digest <digest@blog.example>', 'Ten links', hours_ago=-0.01, list_id='digest.blog.example', list_unsubscribe=True)
        self.ways['m2'] = {'one_click': 'https://blog.example/u/2'}
        self.act('routine_try', id=rid, words=shown)
        self.app.routines_step()
        self.assertEqual(self.turns(), [])
        test = self.app.routines_view()['routines'][0]['test']
        self.assertEqual((test['state'], test['result']), ('ready', 'Found 1 newsletter.'))
        self.assertEqual(len(self.todos()), 1)  # only the first run's

    def test_new_words_run_as_a_routine_keep_the_cleanup_todo_and_go_back(self):
        self.add('newsletters')  # no mail yet: nothing
        rid = self.rid('newsletters')
        words = 'Find the newsletters since the last run, but never the ones about lamps. One to-do, Keep or Unsubscribe each.'
        self.act('routine_edit', id=rid, words=words)
        r = self.app.routines_view()
        self.assertEqual((r['routines'][0]['edited'], r['routines'][0]['instructions']), (True, words))
        self.assertEqual([t['added'] for t in r['templates'] if t['key'] == 'newsletters'], [True])  # still from the template
        self.mail('Daily Deals <deals@shop.example>', 'Flash sale on lamps', hours_ago=-0.01, list_unsubscribe=True)
        self.mail('Weekly Digest <digest@blog.example>', 'Ten links', hours_ago=-0.01, list_id='digest.blog.example', list_unsubscribe=True)
        self.ways.update({'m1': {'one_click': 'https://shop.example/u/1'}, 'm2': {'one_click': 'https://blog.example/u/2'}})
        self.again('newsletters')
        turn = self.turns()
        self.assertEqual(len(turn), 1)  # a normal routine's turn now, on its words, with the mail it may pick from
        self.assertIn(words, turn[0]['message'])
        self.assertIn('never send, post, reply, change or buy anything', turn[0]['message'])
        self.assertIn('digest@blog.example', turn[0]['message'])
        self.assertIn('cleanup: [{event_id', turn[0]['message'])
        with self.store.connect() as db:
            digest = db.execute("SELECT id FROM events WHERE source_id='m2'").fetchone()[0]
        run = next(r for r in self.runs() if r['state'] == 'running')
        self.act('routine_result', owner=False, _routine_session=SESSION + run['id'], text='One newsletter, lamps left out.',
                 cleanup=[{'event_id': digest, 'why': 'Weekly links'}, {'event_id': 999999, 'why': 'made up'}])
        todos = self.todos()
        self.assertEqual(len(todos), 1)
        row, extra = self.view(todos[0]['id'])
        self.assertEqual([(i['address'], i['state']) for i in extra['cleanup']['items']], [('digest@blog.example', 'open')])
        self.assertEqual(self.clicked, [])  # nothing done before the owner confirms
        self.assertEqual(self.runs()[-1]['result'], 'One newsletter, lamps left out.')
        # Back to the template: its words, no script steps, its own code again
        self.act('routine_edit', id=rid, words=words, steps={'check': {'command': 'true'}})
        self.act('routine_edit', id=rid, back=True)
        r = self.app.routines_view()['routines'][0]
        self.assertEqual((r['edited'], r['instructions'], r['steps']), (False, routine_templates.TEMPLATES['newsletters']['words'], {}))
        self.again('newsletters')
        self.assertEqual(len(self.turns()), 1)  # no new turn
        with self.assertRaisesRegex(ValueError, 'isn’t from a template'):
            self.act('routine_edit', id=self.act('routine_new', words='every day at 9, sum up my deals')['made'], back=True)

    def test_edited_spam_cleanup_picks_only_from_what_it_was_shown(self):
        self.marks = True
        self.add('spam')
        rid = self.rid('spam')
        self.act('routine_edit', id=rid, words='Find cold pitches about SEO only. One to-do, Spam or Not spam each.')
        self.mail('Growth Team <seo@ranks.example>', 'Page one on Google in 30 days', hours_ago=-0.01, body='We noticed your site...')
        self.mail('Owner <owner@acme.example>', 'The contract', hours_ago=1, from_me=True, labels=['SENT'], thread_id='contract', to='sam@partner.example')
        self.mail('Sam Rivera <sam@partner.example>', 'Re: the contract', hours_ago=-0.01, thread_id='contract', **{'in-reply-to': '<x@partner.example>'})
        self.again('spam')
        turn = self.turns()
        self.assertEqual(len(turn), 1)
        self.assertIn('Find cold pitches about SEO only', turn[0]['message'])
        self.assertIn('seo@ranks.example', turn[0]['message'])
        self.assertNotIn('sam@partner.example', turn[0]['message'])
        with self.store.connect() as db:
            seo, sam = [db.execute('SELECT id FROM events WHERE source_id=?', (m,)).fetchone()[0] for m in ('m1', 'm3')]
        run = next(r for r in self.runs() if r['state'] == 'running')
        self.act('routine_result', owner=False, _routine_session=SESSION + run['id'], text='One SEO pitch.',
                 cleanup=[{'event_id': seo, 'why': 'Cold SEO pitch'}, {'event_id': sam, 'why': 'not shown'}])
        row, extra = self.view(self.todos()[0]['id'])
        self.assertEqual([(i['address'], i['plan']) for i in extra['cleanup']['items']], [('seo@ranks.example', 'spam')])

    def test_every_template_can_be_added_spam_cleanup_too_on_read_only_gmail(self):
        # hosted Gmail reads only: Spam cleanup still adds, reads the mail, and Spam on its to-do is the owner's own step
        # in Gmail, with the mail's link; nothing is written to the mailbox and no permission is asked for
        templates = self.app.routines_view()['templates']
        self.assertEqual([x['key'] for x in templates], ['newsletters', 'spam', 'digest', 'birthdays', 'subscriptions', 'touch',
                                                         'secondhand', 'reorder', 'dots', 'discover'])  # What changed? only with its flag
        self.assertEqual([x.get('needs') for x in templates], [None] * len(templates))
        self.app.config['what_changed'] = True
        self.assertIn('revisit', [x['key'] for x in self.app.routines_view()['templates']])
        self.app.config.pop('what_changed')
        self.add('spam')
        self.mail('Growth Team <seo@ranks.example>', 'Page one on Google in 30 days', hours_ago=-0.01)
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='m1'").fetchone()[0]
        self.reply = json.dumps({'spam': [{'event_id': event, 'why': 'Cold SEO pitch'}]})
        self.again('spam')
        self.assertEqual(self.turns(), [])
        row, extra = self.view(self.todos()[0]['id'])
        self.assertEqual([(i['address'], i['plan']) for i in extra['cleanup']['items']], [('seo@ranks.example', 'in_mail')])
        with patch.object(a.next_actions.ThreadSnooze, 'write', lambda *x: self.fail('read-only Gmail is never written')):
            self.act('routine_cleanup', suggestion_id=row['id'], picks={'0': 'go'})
        row, extra = self.view(row['id'])
        item = extra['cleanup']['items'][0]
        self.assertEqual((item['state'], item['how'], item['link']),
                         ('yours', 'in_mail', 'https://mail.google.com/mail/u/?authuser=owner%40acme.example#all/m1'))
        self.assertNotEqual(row['status'], 'completed')  # the owner's step is left: they mark it done
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT account_id,choice FROM mail_cleanup_spam WHERE address='seo@ranks.example'").fetchone()[:], ('w', 'gone'))

    def test_spam_cleanup_with_no_mail_account_says_so_with_connect_mail(self):
        with patch.object(a.App, 'cleanup_accounts', lambda s: []):
            spam = next(x for x in self.app.routines_view()['templates'] if x['key'] == 'spam')
            self.assertEqual(spam['needs'], 'mail')
            with self.assertRaises(ValueError):
                self.act('routine_template', key='spam')
        self.assertEqual(self.app.cleanup_spam_needs(), None)

    def test_spam_reads_only_unknown_senders_and_takes_only_what_it_read(self):
        self.marks = True
        self.add('spam')  # nothing to read: no model at all
        self.assertEqual((self.turns(), self.asked), ([], []))
        self.assertEqual(self.runs()[0]['state'], 'nothing')
        self.mail('Growth Team <seo@ranks.example>', 'Page one on Google in 30 days', hours_ago=-0.01, body='We noticed your site...')
        self.mail('Owner <owner@acme.example>', 'The contract', hours_ago=1, from_me=True, labels=['SENT'], thread_id='contract', to='sam@partner.example')
        self.mail('Sam Rivera <sam@partner.example>', 'Re: the contract', hours_ago=-0.01, thread_id='contract', **{'in-reply-to': '<x@partner.example>'})
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='m1'").fetchone()[0]
        self.reply = 'Here you go:\n```json\n' + json.dumps({'spam': [{'event_id': event, 'why': 'Cold SEO pitch'}, {'event_id': 999999, 'why': 'made up'}]}) + '\n```'
        self.again('spam')
        self.assertEqual(self.turns(), [])  # one model call, never an agent turn
        self.assertEqual(len(self.asked), 1)
        self.assertIn('seo@ranks.example', self.asked[0])
        self.assertNotIn('sam@partner.example', self.asked[0])
        todos = self.todos()
        self.assertEqual(len(todos), 1)
        row, extra = self.view(todos[0]['id'])
        self.assertEqual([(i['address'], i['why'], i['plan']) for i in extra['cleanup']['items']], [('seo@ranks.example', 'Cold SEO pitch', 'spam')])
        # its mail opens in the viewer while it is kept; once gone, no link (and showing it changes nothing)
        self.assertEqual(extra['cleanup']['items'][0]['event'], event)
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (event,))
        self.assertIsNone(self.view(row['id'])[1]['cleanup']['items'][0]['event'])
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=0 WHERE id=?', (event,))
            self.assertEqual(db.execute("SELECT state FROM mail_cleanup_items WHERE suggestion_id=?", (row['id'],)).fetchone()[0], 'open')
        # the right taken away since: Spam is the owner's own step, with the mail's link in Gmail
        self.marks = False
        self.act('routine_cleanup', suggestion_id=row['id'], picks={'0': 'go'})
        row, extra = self.view(row['id'])
        self.assertEqual((extra['cleanup']['items'][0]['state'], extra['cleanup']['items'][0]['how']), ('yours', 'in_mail'))
        self.assertTrue(extra['cleanup']['items'][0]['link'].startswith('https://mail.google.com/mail/u/?authuser='))

    def at(self, hour, minute=0):
        """The owner's clock moves on, and the routines take a step."""
        self.now = T(2026, 11, 9, hour, minute)
        self.app.routines_step()

    def test_spam_cleanup_runs_every_hour_and_asks_the_model_only_about_new_mail_by_unknown_senders(self):
        self.marks = True
        self.add('spam')  # its first run now, at 6:00
        with self.store.connect() as db:
            row = routines.get(db, self.rid('spam'))
        self.assertEqual((json.loads(row['rule']), row['at'], row['next_due']), (routines.HOURLY, '07:30', '2026-11-09T06:30:00'))
        self.assertEqual(self.app.routines_view()['routines'][0]['rule'], {'unit': 'hour', 'n': 1})
        self.at(6, 20)
        self.assertEqual(len(self.runs()), 1)  # not before :30
        self.at(6, 30)
        self.assertEqual([(r['period'], r['state']) for r in self.runs()[1:]], [('2026-11-09T06:30', 'nothing')])
        self.at(6, 59)
        self.assertEqual(len(self.runs()), 2)  # once per hour
        self.mail('Sam Rivera <sam@partner.example>', 'Lunch Thursday?', hours_ago=0, from_me=True)  # the owner's own
        self.mail('Growth Team <seo@ranks.example>', 'Page one on Google in 30 days', hours_ago=0)
        self.at(7, 31)
        self.assertEqual(len(self.asked), 1)  # one small call, with only the new mail by an unknown sender
        self.assertIn('seo@ranks.example', self.asked[0])
        self.assertNotIn('sam@partner.example', self.asked[0])
        self.assertIn('Answer with JSON only', self.asked[0])
        self.at(8, 30)  # nothing new since: no model call
        self.at(9, 45)  # missed slots don't stack: the newest one runs, once
        self.assertEqual(len(self.asked), 1)
        self.assertEqual([r['period'] for r in self.runs()[2:]], ['2026-11-09T07:30', '2026-11-09T08:30', '2026-11-09T09:30'])
        self.assertEqual(self.turns(), [])  # never an agent turn
        # paused: no runs; resumed: from the next slot on, never what was missed
        self.act('routine_state', id=self.rid('spam'), to='pause')
        self.at(10, 30)
        self.assertEqual(len(self.runs()), 5)
        self.act('routine_state', id=self.rid('spam'), to='resume')
        self.at(11, 0)
        self.assertEqual(len(self.runs()), 5)
        self.at(11, 30)
        self.assertEqual(self.runs()[-1]['period'], '2026-11-09T11:30')

    def test_mail_that_synced_after_a_run_is_read_once_and_a_changed_one_is_not_read_again(self):
        self.marks = True
        self.add('spam')
        self.mail('Growth Team <seo@ranks.example>', 'Page one on Google in 30 days', hours_ago=0.1, synced=0)  # sent before that run, synced after
        self.mail('Lead Lists <sales@leads.example>', '10,000 verified leads', hours_ago=0.1, synced=0, version=2)  # seen then, only its labels changed
        self.mail('Old Pitch <hi@old.example>', 'Still interested?', hours_ago=2, synced=0)  # older than the sync lag
        self.at(6, 30)
        self.assertEqual(len(self.asked), 1)
        self.assertIn('seo@ranks.example', self.asked[0])
        self.assertNotIn('sales@leads.example', self.asked[0])
        self.assertNotIn('hi@old.example', self.asked[0])
        self.at(7, 30)
        self.assertEqual(len(self.asked), 1)  # read once

    def test_a_reply_that_is_no_answer_fails_and_the_next_run_reads_that_mail_again(self):
        self.marks = True
        self.add('spam')
        self.mail('Growth Team <seo@ranks.example>', 'Page one on Google in 30 days', hours_ago=0)
        self.reply = 'I could not decide.'
        self.at(6, 30)
        self.assertEqual((self.runs()[-1]['state'], self.runs()[-1]['error']), ('failed', 'no_result'))
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='m1'").fetchone()[0]
        self.reply = json.dumps({'spam': [{'event_id': event, 'why': 'Cold SEO pitch'}]})
        self.at(7, 30)
        self.assertEqual(len(self.asked), 2)
        self.assertIn('seo@ranks.example', self.asked[1])
        self.assertEqual(self.runs()[-1]['state'], 'ready')
        self.assertEqual(len(self.todos()), 1)
        # the usage budget holds the model call, never the plain-code check
        self.mail('Lead Lists <sales@leads.example>', '10,000 verified leads', hours_ago=0)
        with patch.object(a.App, 'background_pause', lambda s, **k: {'window': 'budget'}):
            self.at(8, 30)
            self.assertEqual(len(self.asked), 2)
            self.assertEqual(self.runs()[-1]['state'], 'running')
        self.at(8, 31)
        self.assertEqual(len(self.asked), 3)
        self.assertEqual(self.runs()[-1]['state'], 'nothing')

    def spam_reply(self, *sources):
        with self.store.connect() as db:
            self.reply = json.dumps({'spam': [db.execute('SELECT id FROM events WHERE source_id=?', (s,)).fetchone()[0] for s in sources]})

    def test_an_open_spam_todo_gets_the_next_runs_spam_and_a_settled_one_a_fresh_todo(self):
        self.marks = True
        self.add('spam')  # its first run at 6:00: nothing yet
        first = self.mail('Growth Team <seo@ranks.example>', 'Page one on Google in 30 days', hours_ago=0)
        self.spam_reply(first)
        self.at(6, 30)
        [todo] = self.todos()
        with self.store.connect() as db:
            sent = [dict(r) for r in db.execute('SELECT * FROM deliveries WHERE suggestion_id=?', (todo['id'],))]
        second = self.mail('Lead Lists <sales@leads.example>', '10,000 verified leads', hours_ago=0)
        self.spam_reply(second)
        self.at(7, 30)
        self.assertEqual(len(self.asked), 2)
        self.assertEqual([t['id'] for t in self.todos()], [todo['id']])  # one to-do, not one per hour
        row, extra = self.view(todo['id'])
        self.assertEqual([(i['n'], i['address'], i['state']) for i in extra['cleanup']['items']],
                         [(0, 'seo@ranks.example', 'open'), (1, 'sales@leads.example', 'open')])
        self.assertEqual(row['title'], '2 emails look like spam')
        self.assertIn('10,000 verified leads', row['body'])
        self.assertLessEqual(len(row['body']), mail_cleanup_app.BODY_MAX)
        self.assertEqual(self.runs()[-1]['result'], 'Added 1 email that looks like spam to the open to-do.')
        with self.store.connect() as db:  # no new notification or push for an add
            self.assertEqual([dict(r) for r in db.execute('SELECT * FROM deliveries WHERE suggestion_id=?', (todo['id'],))], sent)
        with patch.object(a.next_actions.ThreadSnooze, 'write', lambda s, account, method, params, body: {}):
            self.act('routine_cleanup', suggestion_id=todo['id'], picks={'0': 'go', '1': 'keep'})
        self.assertEqual(self.view(todo['id'])[0]['status'], 'completed')
        third = self.mail('Offshore Devs <hello@devs.example>', 'Your app built for half', hours_ago=0)
        self.spam_reply(third)
        self.at(8, 30)
        todos = self.todos()
        self.assertEqual(len(todos), 2)  # settled: the next spam makes a fresh one
        _, extra = self.view(todos[-1]['id'])
        self.assertEqual([i['address'] for i in extra['cleanup']['items']], ['hello@devs.example'])

    def test_a_daily_spam_cleanup_from_before_runs_hourly_unless_the_owner_changed_when(self):
        with self.store.connect() as db:
            old = routines.create(db, routine_templates.TEMPLATES['spam']['words'], 'daily', self.now.date(), '07:30', self.now,
                                  self.app.routines_stamp(), name='Spam cleanup', origin='template:spam')
            mine = routines.create(db, 'Sum up my deals', 'daily', self.now.date(), '08:00', self.now, self.app.routines_stamp())
        self.app._spam_hourly = False
        self.at(6, 0)
        with self.store.connect() as db:
            rules = {r['id']: json.loads(r['rule']) for r in db.execute('SELECT id,rule FROM routines')}
        self.assertEqual((rules[old], rules[mine]), (routines.HOURLY, {'unit': 'day', 'n': 1}))
        self.assertTrue(routine_templates.own('template:spam', routine_templates.TEMPLATES['spam']['was'][0]))  # one added before it had words
        with self.store.connect() as db:
            db.execute("UPDATE routines SET rule=?,at='06:15' WHERE id=?", ('{"unit": "day", "n": 1}', old))
        self.app._spam_hourly = False
        self.at(6, 5)
        with self.store.connect() as db:
            self.assertEqual(json.loads(db.execute('SELECT rule FROM routines WHERE id=?', (old,)).fetchone()[0]), {'unit': 'day', 'n': 1})

    def spam_run(self, picks=()):
        """Run the Spam cleanup now, its model answering with picks; what the model was asked, or None when it ran
        without it."""
        before, self.reply = len(self.asked), json.dumps({'spam': list(picks)})
        self.again('spam')
        return self.asked[-1] if len(self.asked) > before else None

    def event(self, source_id):
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (source_id,)).fetchone()[0]

    def test_a_made_up_re_from_a_stranger_is_read_and_a_reply_in_the_owners_thread_is_not(self):
        self.marks = True
        self.add('spam')
        self.mail('Owner <owner@acme.example>', 'Renewal', hours_ago=5, from_me=True, labels=['SENT'], thread_id='renewal', to='ana@client.example')
        self.mail('Ana Silva <ana@client.example>', 'Re: Renewal', hours_ago=-0.01, thread_id='renewal', **{'in-reply-to': '<a@acme.example>'})
        fake = self.mail('Mia Grant <mia@pay-now.example>', 'Re: your unpaid invoice', hours_ago=-0.01, thread_id='made-up',
                         **{'in-reply-to': '<never-sent@acme.example>'})
        message = self.spam_run([{'event_id': self.event(fake), 'why': 'Fake invoice reply'}])
        self.assertIn('mia@pay-now.example', message)
        self.assertIn('Re: without the owner', next(x for x in message.splitlines() if 'mia@pay-now.example' in x))
        self.assertNotIn('ana@client.example', message)
        _, extra = self.view(self.todos()[0]['id'])
        self.assertEqual([i['address'] for i in extra['cleanup']['items']], ['mia@pay-now.example'])

    def test_a_known_sender_is_one_the_owner_wrote_to_not_one_who_only_wrote_to_them(self):
        self.marks = True
        self.add('spam')
        # in the Graph from earlier mail: one the owner answered, one who only ever wrote to them
        self.mail('Lee Park <lee@vendor.example>', 'Intro', hours_ago=30, thread_id='intro')
        self.mail('Owner <owner@acme.example>', 'Re: Intro', hours_ago=29, from_me=True, labels=['SENT'], thread_id='intro', to='Lee Park <lee@vendor.example>')
        self.mail('Growth Team <seo@ranks.example>', 'Page one on Google', hours_ago=30, thread_id='seo-1')
        with self.store.connect() as db:
            a.graph.build(db, self.app.config, stamp(0))
            self.assertTrue(mc.People(db).person('seo@ranks.example'))  # the Graph has them...
            self.assertEqual(mc.known_senders(db, ['seo@ranks.example', 'lee@vendor.example']), {'lee@vendor.example'})  # ...not known
        self.mail('Lee Park <lee@vendor.example>', 'Next week', hours_ago=-0.01)
        self.mail('Growth Team <seo@ranks.example>', 'Still want page one?', hours_ago=-0.01)
        message = self.spam_run()
        self.assertIn('seo@ranks.example', message)
        self.assertNotIn('lee@vendor.example', message)

    def moved_to_spam(self, source_id, hours_ago=0):
        """The owner moves a mail to spam in their mailbox: the next sync brings its new labels (a changed row)."""
        with self.store.connect() as db:
            row = db.execute('SELECT id,metadata FROM events WHERE source_id=?', (source_id,)).fetchone()
            meta = json.loads(row[1]); meta['labels'] = ['SPAM']
            event_versions.keep(db, row[0], stamp(hours_ago))  # the sync keeps the reading it replaces, as in production
            db.execute('UPDATE events SET metadata=?,version=version+1,ingested_at=? WHERE source_id=?', (json.dumps(meta), stamp(hours_ago), source_id))

    def filter_touched(self, source_id, hours_ago=0):
        """A mail the filter put in spam when it came in changes later for another reason (read): a changed row in spam,
        whose earlier reading was in spam too."""
        with self.store.connect() as db:
            row = db.execute('SELECT id,metadata FROM events WHERE source_id=?', (source_id,)).fetchone()
            meta = json.loads(row[1]); meta['labels'] = ['SPAM', 'READ']
            event_versions.keep(db, row[0], stamp(hours_ago))
            db.execute('UPDATE events SET metadata=?,version=version+1,ingested_at=? WHERE source_id=?', (json.dumps(meta), stamp(hours_ago), source_id))

    def test_the_owners_own_spam_marks_are_learned_and_their_next_mail_is_caught(self):
        self.marks = True
        moved = self.mail('Lead Lists <sales@leads.example>', '10,000 verified leads for you', hours_ago=20)
        self.moved_to_spam(moved, hours_ago=17)
        self.mail('Filtered <x@junk.example>', 'You won', hours_ago=20, labels=['SPAM'])  # the mail filter's own: not the owner's mark
        self.mail('Owner <owner@acme.example>', 'Hello', hours_ago=40, from_me=True, labels=['SENT'], to='pat@friend.example')
        friend = self.mail('Pat Lee <pat@friend.example>', 'Photos', hours_ago=20)
        self.moved_to_spam(friend, hours_ago=16)  # someone the owner wrote to: never learned as spam
        with self.store.connect() as db:
            a.graph.build(db, self.app.config, stamp(0))
        self.add('spam')
        with self.store.connect() as db:
            self.assertEqual({r[0]: r[1] for r in db.execute("SELECT address,choice FROM mail_cleanup_spam WHERE account_id='w'")},
                             {'sales@leads.example': 'mark'})
        # their next mail that gets through: on the to-do without a model
        self.mail('Lead Lists <sales@leads.example>', 'Last chance: 10,000 leads', hours_ago=-0.01)
        self.assertIsNone(self.spam_run())
        row, extra = self.view(self.todos()[0]['id'])
        self.assertEqual([(i['address'], i['why']) for i in extra['cleanup']['items']], [('sales@leads.example', 'Marked as spam before')])
        # a new sender: the model reads only them, with the owner's own marks as examples
        new = self.mail('List Builders <hi@lists.example>', 'Verified leads in your niche', hours_ago=-0.01)
        message = self.spam_run([{'event_id': self.event(new), 'why': 'Lead list pitch'}])
        self.assertIn('hi@lists.example', message)
        self.assertIn('10,000 verified leads for you · leads.example', message)
        self.assertNotIn('Photos', message)
        self.assertEqual(len(self.todos()), 1)  # added to the open spam to-do
        # Not spam on the to-do wins over the earlier mark: not asked again
        self.act('routine_cleanup', suggestion_id=row['id'], picks={'0': 'keep'})
        self.mail('Lead Lists <sales@leads.example>', 'Hello again', hours_ago=-0.01)
        self.assertIsNone(self.spam_run())
        _, extra = self.view(row['id'])
        self.assertEqual([(i['address'], i['state']) for i in extra['cleanup']['items']],
                         [('sales@leads.example', 'kept'), ('hi@lists.example', 'open')])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT choice FROM mail_cleanup_spam WHERE address='sales@leads.example'").fetchone()[0], 'keep')

    def items(self, sid):
        return [(i['address'], i['why'], i['state']) for i in self.view(sid)[1]['cleanup']['items']]

    def picks_of(self, sid):
        return {i['address']: i['pick'] for i in self.view(sid)[1]['cleanup']['items']}

    def test_mail_a_group_relayed_is_its_writers_and_never_saves_a_pick(self):
        self.marks = True
        group = "\"'{}' via hello@team.example\" <hello@team.example>"
        alerts = self.mail(group.format('Build Alerts'), 'Build failed', hours_ago=-0.01, original_from='Build Alerts <alerts@ci.example>')
        pitch = self.mail(group.format('Growth Team'), 'Page one on Google', hours_ago=-0.01, **{'reply-to': 'Growth Team <seo@ranks.example>'})
        self.add('spam')
        self.spam_run([self.event(alerts), self.event(pitch)])
        [todo] = self.todos()
        shown = [i[0] for i in self.items(todo['id'])]
        self.assertEqual(sorted(shown), ['alerts@ci.example', 'seo@ranks.example'])  # never hello@team.example
        with patch.object(a.next_actions.ThreadSnooze, 'write', lambda s, account, method, params, body: {}):
            self.act('routine_cleanup', suggestion_id=todo['id'], picks={str(shown.index('alerts@ci.example')): 'keep', str(shown.index('seo@ranks.example')): 'go'})
        with self.store.connect() as db:  # who a list says wrote it can't be told for sure: no pick is saved
            self.assertEqual(db.execute("SELECT count(*) FROM mail_cleanup_spam").fetchone()[0], 0)
        # their next mail through the group: read like any mail, never "Marked as spam before"
        self.mail(group.format('Build Alerts'), 'Build failed again', hours_ago=-0.01, original_from='Build Alerts <alerts@ci.example>')
        self.mail(group.format('Growth Team'), 'Still want page one?', hours_ago=-0.01, **{'reply-to': 'Growth Team <seo@ranks.example>'})
        message = self.spam_run()
        self.assertIn('alerts@ci.example', message)
        self.assertIn('seo@ranks.example', message)
        # a group that kept no address, or a group's placeholder: never a key a pick can be saved under
        self.assertEqual(mc.spam_sender({'from': group.format('Someone')}), ('Someone', 'someone via hello@team.example', 'hello@team.example'))
        self.assertFalse(mc.exact('someone via hello@team.example', 'hello@team.example'))
        self.assertFalse(mc.exact('info@team.example', 'list.invalid'))

    def test_a_group_that_rewrites_its_from_is_known_from_raw_gmail_headers(self):
        """A Google Group (or a Mailman or other list) that puts its own address in the From, with no "via" and no
        original sender: its markers come through Gmail's sync, so the group's address never gets a saved pick."""
        headers = [{'name': 'From', 'value': 'Info <info@team.example>'}, {'name': 'To', 'value': 'owner@acme.example'},
                   {'name': 'Subject', 'value': 'Page one on Google'}]
        for marker in (('X-Google-Group-Id', '123456789'), ('Mailing-list', 'list info@team.example; contact info+owners@team.example'),
                       ('X-Mailman-Version', '2.1.39')):
            raw = {'id': 'g1', 'threadId': 'g1', 'labelIds': ['INBOX'], 'internalDate': '1762660800000', 'snippet': '',
                   'payload': {'mimeType': 'text/plain', 'headers': [*headers, {'name': marker[0], 'value': marker[1]}], 'body': {}}}
            meta = a.message_event({'id': 'w', 'service': 'gmail', 'email': 'owner@acme.example'}, raw)['metadata']
            _, key, via = mc.spam_sender(meta)
            self.assertTrue(via, marker)
            self.assertFalse(mc.exact(key, via), marker)
        self.marks = True
        meta = {k: v for k, v in meta.items() if k in ('from', 'to', 'mailman', 'mailing_list', 'google_group')}
        first = self.mail('Info <info@team.example>', 'Page one on Google', hours_ago=-0.01, **meta)
        self.add('spam')
        self.spam_run([self.event(first)])
        [todo] = self.todos()
        with patch.object(a.next_actions.ThreadSnooze, 'write', lambda s, account, method, params, body: {}):
            self.act('routine_cleanup', suggestion_id=todo['id'], picks={'0': 'go'})
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM mail_cleanup_spam").fetchone()[0], 0)
        self.mail('Info <info@team.example>', 'Our new office hours', hours_ago=-0.01, **meta)  # another member's mail
        message = self.spam_run()
        self.assertIn('Our new office hours', message)  # read like any mail: never "Marked as spam before"

    def test_a_spam_pick_comes_back_picked_and_nothing_moves_before_the_owner_confirms(self):
        self.marks = True
        writes = []
        with patch.object(a.next_actions.ThreadSnooze, 'write', lambda s, account, method, params, body: writes.append(params['id']) or {}):
            first = self.mail('Lead Lists <sales@leads.example>', '10,000 verified leads', hours_ago=-0.01)
            kept = self.mail('Kim Vale <kim@vale.example>', 'Quick question', hours_ago=-0.01)
            self.add('spam')
            self.spam_run([self.event(first), self.event(kept)])
            [todo] = self.todos()
            shown = [i[0] for i in self.items(todo['id'])]
            self.act('routine_cleanup', suggestion_id=todo['id'], picks={str(shown.index('sales@leads.example')): 'go', str(shown.index('kim@vale.example')): 'keep'})
            self.assertEqual(self.view(todo['id'])[0]['status'], 'completed')
            writes.clear()
            again = self.mail('Lead Lists <sales@leads.example>', 'Last chance: leads', hours_ago=-0.01)
            self.mail('Kim Vale <kim@vale.example>', 'Following up', hours_ago=-0.01)
            self.assertIsNone(self.spam_run())  # every mail decided by a past pick: no model
            self.assertEqual(writes, [])  # nothing moved by itself
            todo = self.todos()[-1]
            self.assertEqual(self.items(todo['id']), [('sales@leads.example', 'Marked as spam before', 'open')])  # Not spam: not asked
            self.assertEqual(self.picks_of(todo['id']), {'sales@leads.example': 'go'})  # Spam picked already: one tap confirms
            self.act('routine_cleanup', suggestion_id=todo['id'], picks={'0': 'go'})
        self.assertEqual(writes, [again])  # that mail only (messages.modify), never its thread
        self.assertEqual(self.picks_of(todo['id']), {'sales@leads.example': None})
        self.moved_to_spam(first)  # the next sync sees both in spam
        self.moved_to_spam(again)
        # a Spam pick from before picks were kept under exact senders: said, never picked
        with self.store.connect() as db:
            db.execute("INSERT INTO mail_cleanup_senders(kind,address,choice,at) VALUES('spam','old@pitch.example','gone',?)", (stamp(5),))
        self.mail('Old Pitch <old@pitch.example>', 'Still interested?', hours_ago=-0.01)
        self.assertIsNone(self.spam_run())
        todo = self.todos()[-1]
        self.assertEqual(self.items(todo['id']), [('old@pitch.example', 'Marked as spam before', 'open')])
        self.assertEqual(self.picks_of(todo['id']), {'old@pitch.example': None})

    def test_not_spam_holds_in_the_mailbox_it_was_picked_in(self):
        self.marks = True
        self.app.config['accounts'].append({'id': 'p', 'email': 'owner@home.example', 'boundary': 'personal'})
        kim = self.mail('Kim Vale <kim@vale.example>', 'Quick question', hours_ago=-0.01)
        self.add('spam')
        self.spam_run([self.event(kim)])
        self.act('routine_cleanup', suggestion_id=self.todos()[0]['id'], picks={'0': 'keep'})
        self.mail('Kim Vale <kim@vale.example>', 'Following up', hours_ago=-0.01)
        self.assertIsNone(self.spam_run())  # this mailbox: not asked again
        self.mail('Kim Vale <kim@vale.example>', 'Hello from me too', hours_ago=-0.01, account='p')
        self.assertIn('kim@vale.example', self.spam_run())  # another mailbox: judged on its own

    def test_a_spam_pick_in_one_mailbox_never_overrides_not_spam_in_another(self):
        self.marks = True
        self.app.config['accounts'].append({'id': 'p', 'email': 'owner@home.example', 'boundary': 'personal'})
        work = self.mail('Kim Vale <kim@vale.example>', 'Quick question', hours_ago=-0.01)
        self.add('spam')
        self.spam_run([self.event(work)])
        work_todo = self.todos()[-1]
        self.act('routine_cleanup', suggestion_id=work_todo['id'], picks={'0': 'keep'})  # Not spam at work
        home = self.mail('Kim Vale <kim@vale.example>', 'Hello from me too', hours_ago=-0.01, account='p')
        self.spam_run([self.event(home)])
        home_todo = self.todos()[-1]
        self.assertNotEqual(home_todo['id'], work_todo['id'])
        with patch.object(a.next_actions.ThreadSnooze, 'write', lambda s, account, method, params, body: {}):
            self.act('routine_cleanup', suggestion_id=home_todo['id'], picks={'0': 'go'})  # Spam at home, afterwards
        with self.store.connect() as db:
            self.assertEqual(dict(((r[0], r[1]), r[2]) for r in db.execute('SELECT account_id,address,choice FROM mail_cleanup_spam')),
                             {('w', 'kim@vale.example'): 'keep', ('p', 'kim@vale.example'): 'gone'})
        self.moved_to_spam(home)
        self.mail('Kim Vale <kim@vale.example>', 'Following up', hours_ago=-0.01)
        later = self.mail('Kim Vale <kim@vale.example>', 'One more thing', hours_ago=-0.01, account='p')
        self.assertIsNone(self.spam_run())
        todo = self.todos()[-1]  # only the home mailbox's mail, with Spam picked; work stays Not spam
        self.assertEqual([(i['address'], i['why'], i['pick']) for i in self.view(todo['id'])[1]['cleanup']['items']],
                         [('kim@vale.example', 'Marked as spam before', 'go')])
        self.assertEqual([i['event'] for i in self.view(todo['id'])[1]['cleanup']['items']], [self.event(later)])

    def test_mail_with_a_list_id_never_saves_or_inherits_a_pick(self):
        """A list's own mail (List-Id), even from the list's own address: it speaks for everyone writing through it."""
        self.marks = True
        listed = {'list_id': 'Deals <deals.offers.example>'}
        first = self.mail('Deals <deals@offers.example>', 'Half off today', hours_ago=-0.01, **listed)
        self.add('spam')
        self.spam_run([self.event(first)])
        with patch.object(a.next_actions.ThreadSnooze, 'write', lambda s, account, method, params, body: {}):
            self.act('routine_cleanup', suggestion_id=self.todos()[-1]['id'], picks={'0': 'go'})
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM mail_cleanup_spam').fetchone()[0], 0)  # never saved
            mc.remember(db, 'spam', 'deals@offers.example', 'keep', stamp(0), 1, 'w')  # a pick saved on their unlisted mail
        self.moved_to_spam(first)
        self.mail('Deals <deals@offers.example>', 'Last day: half off', hours_ago=-0.01, **listed)
        message = self.spam_run()
        self.assertIn('Last day: half off', message)  # never inherited: read like any mail
        self.assertFalse(mc.exact('deals@offers.example', '', listed=True))

    def test_only_the_owners_own_moves_to_spam_count_never_the_filters(self):
        self.marks = True
        filtered = self.mail('Kim Vale <kim@vale.example>', 'Quick question', hours_ago=20, labels=['SPAM'])
        self.filter_touched(filtered, hours_ago=10)  # in spam since it came in: the filter's guess
        moved = self.mail('Lead Lists <sales@leads.example>', '10,000 verified leads', hours_ago=20)
        self.moved_to_spam(moved, hours_ago=10)  # was in the inbox, then in spam: the owner's own move
        with self.store.connect() as db:
            mc.ensure(db)
            db.execute("INSERT INTO mail_cleanup_senders(kind,address,choice,at) VALUES('spam','old@guess.example','marked',?)", (stamp(30),))
        self.add('spam')
        with self.store.connect() as db:
            self.assertEqual(dict(db.execute("SELECT address,choice FROM mail_cleanup_spam").fetchall()), {'sales@leads.example': 'mark'})
            self.assertEqual(mc.marks_count(db, ['w'], 7), 1)
        self.mail('Kim Vale <kim@vale.example>', 'Following up', hours_ago=-0.01)
        self.mail('Old Guess <old@guess.example>', 'Hello', hours_ago=-0.01)
        leads = self.mail('Lead Lists <sales@leads.example>', 'More leads', hours_ago=-0.01)
        message = self.spam_run()
        self.assertIn('kim@vale.example', message)  # the filter's guess and an old unproven mark: read like any mail
        self.assertIn('old@guess.example', message)
        self.assertNotIn('sales@leads.example', message)
        self.assertEqual(self.items(self.todos()[0]['id']), [('sales@leads.example', 'Marked as spam before', 'open')])  # asked, not moved
        self.assertIn(self.event(leads), [i['event'] for i in self.view(self.todos()[0]['id'])[1]['cleanup']['items']])
        # a Not spam after the move wins over it
        with self.store.connect() as db:
            mc.remember(db, 'spam', 'sales@leads.example', 'keep', stamp(0), 1, 'w')
            self.assertEqual(mc.learn_marks(db, ['w'], stamp(0)), 0)
            self.assertEqual(db.execute("SELECT choice FROM mail_cleanup_spam WHERE address='sales@leads.example'").fetchone()[0], 'keep')

    def test_spam_is_marked_where_the_machine_may(self):
        self.marks = True
        self.mail('Invoices <billing@fake-invoice.example>', 'Overdue invoice 4471', thread_id='mixed')
        self.mail('Sam Rivera <sam@partner.example>', 'Re: Overdue invoice 4471', hours_ago=4, thread_id='mixed', labels=['INBOX'])  # a person's mail in the same thread
        writes = []
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='m1'").fetchone()[0]
        self.reply = json.dumps({'spam': [event]})
        with patch.object(a.next_actions.ThreadSnooze, 'write', lambda s, account, method, params, body: writes.append((method, params, body)) or {}):
            self.add('spam')
            sid = self.todos()[0]['id']
            self.act('routine_cleanup', suggestion_id=sid, picks={'0': 'go'})
        self.assertEqual(writes, [('gmail.users.messages.modify', {'userId': 'me', 'id': 'm1'}, {'addLabelIds': ['SPAM'], 'removeLabelIds': ['INBOX']})])
        row, extra = self.view(sid)
        self.assertEqual((extra['cleanup']['items'][0]['state'], row['status']), ('done', 'completed'))

    def test_an_unknown_send_is_never_sent_again(self):
        self.mail('Weekly Digest <digest@blog.example>', 'Ten links', list_unsubscribe=True)
        self.ways['m1'] = {'mailto': {'to': 'leave@blog.example', 'subject': 'unsubscribe', 'body': 'unsubscribe'}}
        sends = []
        with patch.object(a.CleanupTemplate, 'cleanup_can_send', lambda s, account: True), \
                patch.object(a.CleanupTemplate, 'cleanup_mailto', lambda s, account, mailto: sends.append(mailto['to']) or 'unknown'):
            self.add('newsletters')
            sid = self.todos()[0]['id']
            self.act('routine_cleanup', suggestion_id=sid, picks={'0': 'go'})
            with self.assertRaises(ValueError):  # a second tap: settled, the to-do is done
                self.act('routine_cleanup', suggestion_id=sid, picks={'0': 'go'})
        self.assertEqual(sends, ['leave@blog.example'])
        _, extra = self.view(sid)
        self.assertEqual(extra['cleanup']['items'][0]['state'], 'unknown')


class Catalog(unittest.TestCase):
    def test_every_template_has_its_words(self):
        for key, template in routine_templates.TEMPLATES.items():
            self.assertEqual(routine_templates.key_of('template:' + key), key)
            self.assertTrue(template['name'] and template['what'] and template['words'])
            self.assertTrue(routine_templates.is_own(key, template['what']))  # one added before it had words
        self.assertIsNone(routine_templates.key_of('openclaw:abc'))


if __name__ == '__main__':
    unittest.main()
