import datetime as dt,tempfile,unittest
from pathlib import Path
import machine.main as machine_main
import machine.sources.calendar as machine_sources_calendar
import machine.sources.exclusions as machine_sources_exclusions
def ev(sid,**metadata):return {'account_id':'acc','source_id':sid,'kind':'k','occurred_at':'2026-10-11T00:00:00+00:00','title':'t','body':'b','metadata':metadata,'deleted':False}
RULES=[{'channels':['development-log','error-log']},{'channels':['sales'],'bots_only':True},
       {'packages':['android','com.google.android.youtube']},{'senders':['product@analytics.example']},
       {'chats':['120363000000000001@g.us']}]

class Exclusions(unittest.TestCase):
    def test_rules(self):
        m=lambda **k:machine_sources_exclusions.excluded_by_rules(RULES,{'metadata':k})
        self.assertTrue(m(channel_name='error-log',user_id='U1'))
        self.assertTrue(m(channel_name='sales',bot_id='B1'))
        self.assertFalse(m(channel_name='sales',user_id='U1'))  # people in #sales stay
        self.assertFalse(m(channel_name='leads',bot_id='B1'))
        self.assertTrue(m(package_name='android'));self.assertFalse(m(package_name='com.whatsapp.w4b'))
        self.assertTrue(m(**{'from':'AnalyticsVendor <product@analytics.example>'}));self.assertFalse(m(**{'from':'alerts@seo-tool.example'}))
        self.assertFalse(machine_sources_exclusions.excluded_by_rules([],{'metadata':{'channel_name':'error-log'}}))
        self.assertTrue(m(chat_id='120363000000000001@g.us',chat_name='Family photo diary'))
        self.assertFalse(m(chat_id='other@g.us',chat_name='Family photo diary'))

    def test_routine_recurring_calendar_instances(self):
        rule=[{'routine_recurring':True}]
        def m(**k):return machine_sources_exclusions.excluded_by_rules(rule,{'metadata':k})
        same={'dateTime':'2026-10-14T09:00:00+02:00'};utc={'dateTime':'2026-10-14T07:00:00Z'}
        self.assertTrue(m(recurring_event_id='r',start=same,original_start=same,status='confirmed'))
        self.assertTrue(m(recurring_event_id='r',start=utc,original_start=same))  # same moment, other notation
        self.assertFalse(m(recurring_event_id='r',start={'dateTime':'2026-10-14T10:00:00+02:00'},original_start=same))  # moved
        self.assertFalse(m(recurring_event_id='r',start=same,original_start=same,status='cancelled'))
        self.assertFalse(m(start=same))  # one-off meeting
        self.assertTrue(m(recurring_event_id='r',start={'date':'2026-10-14'},original_start={'date':'2026-10-14'}))
        system=[{'packages':['android'],'text':['is displaying over other apps','charging this device via usb']}]
        overlay={'title':'Some App is displaying over other apps','body':'If you don’t want…','metadata':{'package_name':'android'}}
        self.assertTrue(machine_sources_exclusions.excluded_by_rules(system,overlay))
        self.assertFalse(machine_sources_exclusions.excluded_by_rules(system,{'title':'Storage space running out','body':'','metadata':{'package_name':'android'}}))
        self.assertFalse(machine_sources_exclusions.excluded_by_rules(system,{**overlay,'metadata':{'package_name':'com.other'}}))
        titled=[{'routine_recurring':True,'titles':['Lunch','Stand up']}]
        rec={'recurring_event_id':'r','start':same,'original_start':same}
        self.assertTrue(machine_sources_exclusions.excluded_by_rules(titled,{'title':'lunch','metadata':rec}))
        self.assertFalse(machine_sources_exclusions.excluded_by_rules(titled,{'title':'Growth meeting','metadata':rec}))
        self.assertFalse(machine_sources_exclusions.excluded_by_rules(titled,{'title':'Lunch','metadata':{'start':same}}))  # a one-off lunch stays

    def test_defaults_every_owner_gets(self):
        config={'accounts':[{'id':'g','service':'gmail'},{'id':'w','service':'whatsapp'},{'id':'c','service':'calendar'},
                            {'id':'p','service':'android'}]}
        phone,calendar=config['accounts'][3],config['accounts'][2]
        rules=machine_sources_exclusions.default_exclusions(config,phone)
        drop=lambda package,title='New message':machine_sources_exclusions.excluded_by_rules(rules,{'title':title,'body':'','metadata':{'package_name':package}})
        for app in ('com.google.android.gm','com.whatsapp','com.whatsapp.w4b','com.discord','com.example.bank'):
            self.assertFalse(drop(app),app)  # no rule of today hides an app: the connected apps are per page (commit_page)
        for notice in ('Chrome is displaying over other apps','Charging this device via USB','USB debugging connected',
                       'Wireless debugging connected','Serial console enabled'):
            self.assertTrue(drop('android',notice),notice)
        self.assertFalse(drop('android','Storage space running out'))
        same={'dateTime':'2026-10-14T12:00:00+02:00'}
        lunch={'title':'Lunch','metadata':{'recurring_event_id':'r','start':same,'original_start':same}}
        self.assertTrue(machine_sources_exclusions.excluded_by_rules(machine_sources_exclusions.default_exclusions(config,calendar),lunch))
        self.assertFalse(machine_sources_exclusions.excluded_by_rules(machine_sources_exclusions.default_exclusions(config,calendar),{**lunch,'title':'Lunch with Ann'}))
        self.assertEqual(machine_sources_exclusions.default_exclusions(config,{**phone,'default_exclude':False}),[])
        self.assertEqual(machine_sources_exclusions.default_exclusions(config,{**config['accounts'][0],'default_exclude':False}),[])
        self.assertEqual(machine_sources_exclusions.default_exclusions(config,config['accounts'][0]),[])

    def test_a_phone_app_stays_out_only_while_its_own_connection_reads_its_account(self):
        x=machine_sources_exclusions
        phone={'id':'acc','service':'android'}
        def repeats(package,*accounts,ok=None,title='Sam',body='Hi',line=None,category=''):
            apps=x.connected_apps({'accounts':[*accounts,phone]},phone,ok if ok is not None else {a['id'] for a in accounts})
            category=category or ('email' if '.gm' in package or 'outlook' in package else 'msg')  # what the connection reads, unless a test says otherwise
            meta={'package_name':package,'category':category,**({'account_line':line} if line is not None else {})}
            return x.connected_app(apps,{'title':title,'body':body,'metadata':meta})
        telegram={'id':'tg','service':'telegram','account_name':'Sam Work'}
        whatsapp,signal={'id':'wa','service':'whatsapp'},{'id':'sg','service':'signal'}
        self.assertEqual(repeats('org.thoughtcrime.securesms',signal),'sg')  # one account per app: the app says enough
        self.assertIsNone(repeats('org.thoughtcrime.securesms'))  # not set up: the phone brings it in
        self.assertIsNone(repeats('org.thoughtcrime.securesms',{**signal,'signals':False}))  # on but reads nothing
        self.assertIsNone(repeats('org.thoughtcrime.securesms',{**signal,'shared':True}))  # a teammate's, shared
        self.assertIsNone(repeats('org.thoughtcrime.securesms',signal,ok=set()))  # signed out, or failing: the phone's copy comes in
        # which number a WhatsApp connection reads is not recorded, and Business holds its own: both always come in
        self.assertIsNone(repeats('com.whatsapp',whatsapp))
        self.assertIsNone(repeats('com.whatsapp.w4b',whatsapp))
        # several calendars, Stripe accounts or Intercom workspaces, and an account line that doesn't tell which
        self.assertIsNone(repeats('com.google.android.calendar',{'id':'c','service':'calendar','email':'sam@acme.example'},line='sam@acme.example'))
        self.assertIsNone(repeats('com.stripe.android.dashboard',{'id':'st','service':'stripe','account_name':'Acme'},line='Acme'))
        self.assertIsNone(repeats('com.intercom.android',{'id':'ic','service':'intercom','workspace_name':'Acme'},line='Acme'))
        # an app with several accounts: only a notification whose account line names the connected one
        work={'id':'work','service':'gmail','email':'sam@acme.example'}
        self.assertEqual(repeats('com.google.android.gm',work,line='sam@acme.example'),'work')
        self.assertEqual(repeats('com.google.android.gm.lite',work,line='SAM@acme.example'),'work')  # Gmail Go
        self.assertIsNone(repeats('com.google.android.gm',work,line='sam.home@mail.example'))  # a mailbox nothing here reads
        self.assertIsNone(repeats('com.google.android.gm',work,line='sam@acme.example.org'))
        self.assertIsNone(repeats('com.google.android.gm',work))  # no account line: can't tell which mailbox, it comes in
        # the title and text never decide: a personal mail that mentions the work address comes in
        self.assertIsNone(repeats('com.google.android.gm',work,title='Party',body='write me at sam@acme.example',line='sam.home@mail.example'))
        self.assertIsNone(repeats('com.google.android.gm',work,title='sam@acme.example',body='sam@acme.example'))
        self.assertEqual(repeats('org.telegram.messenger',telegram,line='sam work'),'tg')
        self.assertIsNone(repeats('org.telegram.messenger',telegram,body='Hi Sam Work'))
        slack={'id':'sl','service':'slack','workspace_name':'Acme'}
        self.assertEqual(repeats('com.Slack',slack,title='#general',body='Kim: hi',line='Acme'),'sl')
        self.assertIsNone(repeats('com.Slack',slack,title='#general',body='Kim: hi',line='Other club'))  # a second workspace
        # a message in another workspace that mentions Acme comes in
        self.assertIsNone(repeats('com.Slack',slack,title='#general',body='Kim: Acme signed!',line='Other club'))
        self.assertIsNone(repeats('com.Slack',slack,title='Acme',body='Kim: Acme signed!'))
        # the whole account line is the name, never a part of it: another workspace or account that contains it comes in
        self.assertIsNone(repeats('com.Slack',slack,line='Acme Community'))
        self.assertIsNone(repeats('com.Slack',slack,line='Acme - Kim'))
        self.assertEqual(repeats('com.Slack',slack,line='  acme '),'sl')  # casefolded, spaces collapsed
        self.assertIsNone(repeats('com.google.android.gm',work,line='sam@acme.example, other@mail.example'))
        # a username or handle never names the account: it can be a first name, or another workspace's member
        for field in ('username','handle','login'):
            sam={'id':'ts','service':'telegram',field:'sam'}
            self.assertIsNone(repeats('org.telegram.messenger',sam,line='Sam'),field)
            self.assertIsNone(repeats('org.telegram.messenger',sam,line='@sam'),field)
            self.assertIsNone(repeats('com.Slack',{'id':'sl','service':'slack','workspace_name':'Acme',field:'kim'},line='Kim'),field)
        self.assertIsNone(repeats('com.Slack',{'id':'sl','service':'slack'},line='Acme'))  # no name to match: comes in
        outlook={'id':'m','transport':'msgraph','email':'sam@acme.example'}
        self.assertEqual(repeats('com.microsoft.office.outlook',outlook,line='sam@acme.example'),'m')  # by its transport
        self.assertIsNone(repeats('com.microsoft.office.outlook',{'id':'oc','service':'outlook_calendar','email':'sam@acme.example'},line='sam@acme.example'))
        # only what the connection brings in stays out (COVERS): everything else the app says comes in
        linkedin={'id':'li','service':'linkedin'}
        for category in ('msg','social',''):  # its messages can't be told from invites, comments and mentions
            self.assertIsNone(repeats('com.linkedin.android',linkedin,title='Kim invited you to connect',category=category or 'none'))
            self.assertIsNone(repeats('com.linkedin.android.lite',linkedin,category=category or 'none'))
        salesflare={'id':'sf','service':'salesflare'}
        self.assertIsNone(repeats('org.salesflare.app',salesflare,title='Reminder: call Kim',category='reminder'))
        self.assertIsNone(repeats('org.salesflare.app',salesflare,title='Task due: send the quote'))
        x_={'id':'xx','service':'x','handle':'acme'}
        for title in ('Kim liked your post','Kim followed you','Kim posted: launch day'):
            self.assertIsNone(repeats('com.twitter.android',x_,title=title,line='@acme',category='social'))
            self.assertIsNone(repeats('com.twitter.android',x_,title=title,line='@acme'))
        self.assertIsNone(repeats('com.github.android',{'id':'gh','service':'github','login':'acme'},line='acme'))
        self.assertIsNone(repeats('com.microsoft.office.outlook',outlook,title='Standup in 10 minutes',line='sam@acme.example',category='event'))
        self.assertIsNone(repeats('com.microsoft.office.outlook',outlook,title='Standup',line='sam@acme.example',category='reminder'))
        # Teams always comes in: its connection reads channel posts only with an admin's OK (connectors/teams.py
        # missing['channels']), and a channel post's notification is a `msg` with the owner's address like a chat's
        teams={'id':'tm','service':'teams','email':'me@corp.example'}
        self.assertIsNone(repeats('com.microsoft.teams',teams,title='Kim in General',body='Release is out',line='me@corp.example'))
        self.assertIsNone(repeats('com.microsoft.teams',teams,line='me@corp.example'))  # a chat too: it can't be told apart
        self.assertIsNone(repeats('com.microsoft.teams',teams,title='Kim is calling',line='me@corp.example',category='call'))
        self.assertIsNone(repeats('com.microsoft.teams',teams,title='Standup starts now',line='me@corp.example',category='event'))
        self.assertIsNone(repeats('com.Slack',slack,title='Reminder: send the deck',line='Acme',category='reminder'))
        self.assertIsNone(repeats('com.Slack',slack,title='Kim is calling',line='Acme',category='call'))
        self.assertIsNone(repeats('com.google.android.gm',work,line='sam@acme.example',category='event'))  # a Gmail event, not mail
        self.assertIsNone(repeats('org.thoughtcrime.securesms',signal,category='call'))
        self.assertIsNone(repeats('org.thoughtcrime.securesms',signal,category='none'))  # no category: can't tell, it comes in
        apps=x.connected_apps({'accounts':[signal,phone]},phone,{'sg'})
        self.assertIsNone(x.connected_app(apps,{'metadata':{'package_name':'org.thoughtcrime.securesms'}}))  # no category at all
        self.assertIsNone(x.connected_app(apps,{'metadata':{'package_name':'org.thoughtcrime.securesms','category':None}}))
        self.assertLessEqual(set(x.COVERS),set(__import__('machine.services',fromlist=['x']).android_apps()))

    def phone_store(self,*accounts):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup)
        store=machine_main.Store(Path(tmp.name)/'e.sqlite')
        store.config={'accounts':[{'id':'acc','service':'android'},*accounts]}
        return store

    def healthy(self,store,account,error=None,failures=0):
        with store.connect() as db:
            db.execute('INSERT OR REPLACE INTO checkpoints(account_id,state,last_success,error,failures) VALUES(?,?,?,?,?)',
                       (account,'{}',(dt.datetime.now(dt.timezone.utc)-dt.timedelta(minutes=5)).isoformat(),error,failures))

    def test_a_kept_notification_stays_when_its_connection_comes_later(self):
        """A notification kept while WhatsApp was not connected stays, takes its updates and its swipe, and is never
        hidden, after WhatsApp is connected; only new ones stay out then, each counted with its connection."""
        from machine.store import coverage_spans,events as store_events
        store=self.phone_store()
        note=lambda sid,**k:{**ev(sid,package_name='org.thoughtcrime.securesms',category='msg',notification_key_hash='k-'+sid,**k),'kind':'android.notification'}
        store.commit_page('acc',{'cursor':'1'},[note('old')])
        store.config['accounts'].append({'id':'sg','service':'signal'})  # connected now, and reading well
        self.healthy(store,'sg')
        store.commit_page('acc',{'cursor':'2'},[{**note('old',is_active=False),'body':'b2'},note('new')])
        kept=store.events(['acc'])
        self.assertEqual([e['source_id'] for e in kept],['old'])
        self.assertFalse(kept[0]['metadata']['is_active'])  # the swipe reached the kept row
        with store.connect() as db:
            self.assertIsNone(store_events.message_check(db,store.config)({'account_id':'acc','title':'t','body':'b',
                                                                            'metadata':kept[0]['metadata'],'id':1,'kind':'android.notification'}))
            counts={(c['kind'],c['ref_id'],c['version']):c['count'] for s in coverage_spans.spans(db,'acc') for c in s['counts']}
        self.assertEqual(counts,{('default_rule','android_connected_apps:sg',machine_sources_exclusions.CONNECTED_APPS_VERSION):1})

    def test_a_broken_connection_lets_the_phone_copy_in_and_a_mended_one_keeps_it_out(self):
        store=self.phone_store({'id':'sg','service':'signal'})
        note=lambda sid:{**ev(sid,package_name='org.thoughtcrime.securesms',category='msg',notification_key_hash='k-'+sid),'kind':'android.notification'}
        self.healthy(store,'sg',error='signal_signed_out',failures=9)
        store.commit_page('acc',{'cursor':'1'},[note('while-signed-out')])
        self.healthy(store,'sg',error='signal_read_failed',failures=1)  # any failing read: the phone's copy comes in
        store.commit_page('acc',{'cursor':'2'},[note('failing')])
        self.healthy(store,'sg')
        store.commit_page('acc',{'cursor':'3'},[note('mended')])
        self.assertEqual(sorted(e['source_id'] for e in store.events(['acc'])),['failing','while-signed-out'])
        x,at=machine_sources_exclusions,dt.datetime(2026,11,30,12,tzinfo=dt.timezone.utc)
        self.assertEqual(x.healthy_rows([('x','2026-11-30T11:00:00+00:00','x_read_timeout',1)],at),{'x'})  # an X blip still reads
        # no good read for over six hours (the sync stopped, with no error): the phone's copies come in
        self.assertEqual(x.healthy_rows([('a','2026-11-30T06:30:00+00:00',None,0),('b','2026-11-30T05:59:00+00:00',None,0),
                                         ('c','not a time',None,0),('d','2026-11-30T13:00:00+00:00',None,0)],at),{'a'})

    def test_a_connection_added_while_running_counts_on_the_next_page(self):
        """WorkersApp.adopt_accounts (machine/app/workers.py): a WhatsApp added without a restart; the phone's next
        page leaves its notifications out once it reads, with no rules to rebuild."""
        import types
        from machine.app.workers import WorkersApp
        store=self.phone_store()
        app=types.SimpleNamespace(config=store.config,store=store,note_connections=lambda:None,stop=None)
        note=lambda sid:{**ev(sid,package_name='org.thoughtcrime.securesms',category='msg',notification_key_hash='k-'+sid),'kind':'android.notification'}
        store.commit_page('acc',{'cursor':'1'},[note('before')])
        WorkersApp.adopt_accounts(app,[{'id':'sg','service':'signal'}],{},{})
        store.commit_page('acc',{'cursor':'2'},[note('first-sync-pending')])  # not read yet: comes in
        self.healthy(store,'sg')
        store.commit_page('acc',{'cursor':'3'},[note('after')])
        self.assertEqual(sorted(e['source_id'] for e in store.events(['acc'])),['before','first-sync-pending'])

    def test_every_service_with_an_android_app_names_it(self):
        """machine/services.py `android`: a service whose phone app repeats what it reads lists that app, so its
        notifications stay out while it is connected. A new service is listed here or gets its app."""
        import machine.services as services
        no_app = {'claude_code','codex_chat','chatgpt','claude','imap','icloud_calendar','caldav','proton_calendar','ics','exchange',  # no app of their own
                  'outlook_calendar',  # Outlook's app is mail first: a calendar connection never hides its mail
                  'android','gateway','rss','web_page','google_docs','browser',  # the phone itself, the Machine, the web
                  'obsidian',  # a vault on a computer, read by the desktop app: its phone app's notifications are not it
                  'imessage',  # Apple's Messages: there is no Android app of it
                  'salesforce','zoom','trello','shortcut','linear','docs','notion','google_meet','granola','fireflies','todoist','ticktick','ms_todo','google_tasks','leaddelta','shop','rankshift','search_console','trakkr'}  # their apps' notifications are not what they read
        listed = {k for k,row in services.SERVICES.items() if row['android']}
        self.assertEqual(set(services.SERVICES)-listed,no_app)
        for package,keys in services.android_apps().items():
            self.assertRegex(package,r'^[a-z][\w]*(\.[\w]+)+$')
            self.assertTrue(keys)
        self.assertEqual(services.android_apps()['com.microsoft.office.outlook'],('outlook',))  # mail only: never a calendar's
        for key,row in services.SERVICES.items():  # a calendar connection maps only to a calendar app
            if row['group']=='calendar':
                self.assertTrue(all('calendar' in p for p in row['android']),key)
        self.assertLessEqual(machine_sources_exclusions.SEVERAL_ACCOUNTS,set(machine_sources_exclusions.COVERS))

    def test_a_one_time_code_stays_out_even_from_an_app_without_a_connection(self):
        import machine.sources.android as android
        event=android.android_event({'id':'acc'},{'key':'k','packageName':'com.example.bank','postTimeMs':1_796_040_000_000,
                                                  'title':'Bank','text':'Your verification code is 482913'})
        self.assertEqual(event['body'],'[One-time security code omitted]')
        self.assertTrue(event['metadata']['security_code_omitted'])
        self.assertFalse(machine_sources_exclusions.excluded_by_rules(machine_sources_exclusions.default_exclusions({'accounts':[]},{'id':'acc','service':'android'}),event))

    def test_excluded_signals_are_never_stored_and_old_copies_are_removed(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup)
        store=machine_main.Store(Path(tmp.name)/'e.sqlite')
        store.commit_page('acc',{},[ev('1',channel_name='error-log'),ev('2',channel_name='leads')])
        self.assertEqual(len(store.events(['acc'])),2)
        self.assertEqual(store.purge_excluded('acc',RULES),1)
        store.exclusions={'acc':RULES}
        store.commit_page('acc',{'cursor':'next'},[ev('3',channel_name='development-log'),ev('4',channel_name='sales',user_id='U1')])
        self.assertEqual(sorted(e['source_id'] for e in store.events(['acc'])),['2','4'])
        self.assertEqual(store.checkpoint('acc'),{'cursor':'next'})

    def test_a_routine_stand_up_stays_on_the_calendar_without_a_review(self):
        # A daily stand-up with the team, an occurrence at its usual time: the default routine rule used to drop it,
        # so it never showed on the Calendar or in Talk. It is kept, already reviewed; a title-only rule still drops.
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup)
        store=machine_main.Store(Path(tmp.name)/'e.sqlite')
        account={'id':'cal','service':'calendar','email':'owner@acme.example'}
        store.exclusions={'cal':machine_sources_exclusions.default_exclusions({'accounts':[account]},account)+[{'titles':['Dentist']}]}
        at={'dateTime':'2026-10-30T09:30:00+01:00','timeZone':'Europe/Brussels'}
        def raw(i,title,**k):return {'id':i,'status':'confirmed','summary':title,'start':at,'end':{**at,'dateTime':'2026-10-30T09:45:00+01:00'},
            'htmlLink':'https://www.google.com/calendar/event?eid=x','attendees':[{'email':'owner@acme.example','self':True,'responseStatus':'accepted'},
            {'email':'kim@acme.example','responseStatus':'accepted'}],**k}
        series={'recurringEventId':'standup','originalStartTime':at}
        page=[machine_sources_calendar.calendar_event(account,raw('standup_20261030','Stand up',**series),'Europe/Brussels')]
        page.append(machine_sources_calendar.calendar_event(account,raw('roadmap','Roadmap review'),'Europe/Brussels'))
        page.append(machine_sources_calendar.calendar_event(account,raw('dentist_20261030','Dentist',recurringEventId='dentist',originalStartTime=at),'Europe/Brussels'))
        store.commit_page('cal',{'cursor':'next'},page)
        day=store.calendar(['cal'],'2026-10-30T00:00:00+01:00','2026-10-31T00:00:00+01:00',owner=['owner@acme.example'])
        self.assertEqual(sorted(r['title'] for r in day),['Roadmap review','Stand up'])
        self.assertEqual([e['title'] for e in store.events(['cal'],pending=True)],['Roadmap review'])  # no review, no to-do
        self.assertEqual(store.purge_excluded('cal',store.exclusions['cal']),0)
        moved=raw('standup_20261030','Stand up',recurringEventId='standup',originalStartTime={**at,'dateTime':'2026-10-30T08:30:00+01:00'})
        store.commit_page('cal',{'cursor':'later'},[machine_sources_calendar.calendar_event(account,moved,'Europe/Brussels')])
        self.assertIn('Stand up',[e['title'] for e in store.events(['cal'],pending=True)])  # moved: something new, reviewed

if __name__=='__main__':unittest.main()
