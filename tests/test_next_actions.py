import datetime as dt
import json
import subprocess
import threading
import time
import unittest
from unittest.mock import patch
import next_actions as n
import test_ux as ux
from seams import patch_everywhere  # noqa: E402
from machine import timeutil
import machine.actions as machine_actions
import machine.cards as machine_cards
import machine.config as machine_config
import machine.delivery.deliver as machine_delivery_deliver
import machine.delivery.telegram as machine_delivery_telegram
import machine.main as machine_main
from machine import step_labels


def setUpModule():  # these read snoozes landing at 09:00, the old default (now 08:00, before the 08:30 digest)
    timeutil.set_work_hours({'morning': '09:00'})


def tearDownModule():
    timeutil.set_work_hours(None)


class LinkedInPreview(unittest.TestCase):
    def test_profile_links_keep_the_target_without_printing_member_ids(self):
        from machine.linkedin_profile import draft_link

        for slug, handle in [('ACoAAExample_ID-for-test', ''), ('riley-example', 'riley-example'), ('riley-d%C3%ADaz', 'riley-díaz')]:
            with self.subTest(slug=slug):
                draft = {'kind': 'linkedin', 'profile': slug, 'to_name': 'Riley Example', 'body': 'About the workshop.'}
                self.assertEqual(draft_link(draft), {'href': 'https://www.linkedin.com/in/' + slug, 'handle': handle})
                self.assertEqual(n.preview(draft), f"LinkedIn message to Riley Example ({handle or 'LinkedIn profile'})\n\nAbout the workshop.")


class NextActions(unittest.TestCase):
    setUp=ux.UX.setUp
    row=ux.UX.row
    job=ux.UX.job
    decide=ux.UX.decide

    def app(self):
        app=object.__new__(machine_main.App);app.store=self.store
        app.config={'accounts':[{'id':'work','email':'owner@example.com','client':'existing','service':'gmail','transport':'gog'}]}
        return app

    def draft(self,**extra):
        return {'kind':'email','account_id':'work','to':['recipient@example.com'],'subject':'Verified subject','body':'Exact approved draft.',**extra}

    def ready(self,**extra):
        self.decide('accept');app=self.app()
        app.action('prepare',{'suggestion_id':self.sid,'body':'The reply is ready.','next_action':self.draft(**extra)})
        return self.row()['next_action']

    def confirm(self,revision=None,key='owner-approval'):
        action=self.row()['next_action']
        return self.app().action('confirm_action',{'suggestion_id':self.sid,'revision':revision or action['revision'],'approval_id':key},owner_dashboard=True)

    def action_job(self):
        with self.store.connect() as db:return dict(db.execute('SELECT * FROM action_jobs ORDER BY created_at DESC LIMIT 1').fetchone())

    def transport(self,send=None,preflight=None,reconcile=None):
        class Transport:
            def preflight(self,action):return preflight(action) if preflight else None
            def send(self,action,job):return send(action,job) if send else {'message_id':'accepted'}
            def reconcile(self,action,job):return reconcile(action,job) if reconcile else {}
        return Transport()

    def test_prepare_adds_send_but_never_sends_or_approves(self):
        self.ready();self.assertEqual(machine_cards.controls(self.row())['blocks'][0]['buttons'][0]['label'],'Send')
        with self.store.connect() as db:self.assertEqual(db.execute('SELECT count(*) FROM action_jobs').fetchone()[0],0)
        self.app().action_step(self.transport(send=lambda *_:self.fail('Preparation cannot send')))

    def test_send_now_when_owner_asked_goes_through_the_send_route_once(self):
        self.decide('accept');sent=[]
        # A draft without recipients still needs the owner to pick them.
        with self.assertRaises(ValueError):
            self.app().action('prepare',{'suggestion_id':self.sid,'body':'x','next_action':{**self.draft(),'to':[]},'send_now':True})
        with self.assertRaisesRegex(ValueError,'Not sent'):  # a draft they haven't seen yet is shown first
            self.app().action('prepare',{'suggestion_id':self.sid,'body':'Sent the reply.','next_action':self.draft(),'send_now':True})
        self.app().action('prepare',{'suggestion_id':self.sid,'body':'The reply is ready.','next_action':self.draft()})
        self.decide('other','send-it','Send it')
        with self.assertRaisesRegex(ValueError,'no message from the owner'):  # a turn the owner didn't just write to (a heartbeat)
            self.app().action('prepare',{'suggestion_id':self.sid,'body':'Sent the reply.','next_action':self.draft(),'send_now':True})
        app=self.app();app.owner_said_last=('telegram-said:1',time.time())  # the owner just wrote in their own chat
        saved=app.action('prepare',{'suggestion_id':self.sid,'body':'Sent the reply.','next_action':self.draft(),'send_now':True})
        self.assertEqual(saved['send'],{'status':'queued'})
        app=self.app();app.action_step(self.transport(send=lambda action,job:(sent.append(action),{'message_id':'sent'})[1]))
        app.action_step(self.transport(send=lambda *_:self.fail('Duplicate send')))
        self.assertEqual([s['body'] for s in sent],['Exact approved draft.'])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT source FROM decisions WHERE choice='send'").fetchone()[0],'assistant')

    def test_exact_owner_approval_replay_and_send_once(self):
        self.ready();self.confirm();self.confirm(key='another-click');calls=[]
        app=self.app();app.action_step(self.transport(send=lambda action,job:(calls.append(action),{'message_id':'accepted'})[1]))
        app.action_step(self.transport(send=lambda *_:self.fail('Duplicate send')))
        self.assertEqual(len(calls),1);self.assertEqual(calls[0]['body'],'Exact approved draft.')
        self.assertEqual(self.action_job()['status'],'sent');self.assertEqual(self.row()['status'],'completed')
        self.assertNotIn('Send',[b['label'] for b in machine_cards.controls(self.row())['blocks'][0]['buttons']])

    def test_owner_edit_sends_exactly_the_edited_draft_and_is_remembered(self):
        old=self.ready();app=self.app()
        with self.assertRaises(ValueError):  # only the owner in the dashboard edits drafts
            app.action('revise_draft',{'suggestion_id':self.sid,'revision':old['revision'],'body':'x'})
        same=app.action('revise_draft',{'suggestion_id':self.sid,'revision':old['revision'],'body':old['body']},owner_dashboard=True)
        self.assertEqual(same,{'status':'unchanged','revision':old['revision']})
        r=app.action('revise_draft',{'suggestion_id':self.sid,'revision':old['revision'],'subject':'Shorter subject','body':'My own words.\n\nCheers,\nAlex'},owner_dashboard=True)
        self.assertNotEqual(r['revision'],old['revision']);row=self.row()['next_action']
        self.assertEqual((row['subject'],row['to'],row['from'],row['revision']),('Shorter subject',['recipient@example.com'],'owner@example.com',r['revision']))
        with self.assertRaises(ValueError):self.confirm(old['revision'])
        self.confirm(r['revision']);sent=[]
        app.action_step(self.transport(send=lambda action,job:(sent.append(action),{'message_id':'ok'})[1]))
        self.assertEqual([s['body'] for s in sent],['My own words.\n\nCheers,\n\nAlex'])
        with self.store.connect() as db:
            edit=dict(db.execute('SELECT * FROM draft_edits').fetchone())
        self.assertEqual((edit['before_body'],edit['after_subject'],edit['source']),('Exact approved draft.','Shorter subject','dashboard'))
        with self.assertRaises(ValueError):  # sent drafts stay as sent
            app.action('revise_draft',{'suggestion_id':self.sid,'revision':r['revision'],'body':'Later change'},owner_dashboard=True)

    def test_answers_to_a_card_send_are_flagged_for_the_review(self):
        self.ready(thread_id='abc123',in_reply_to='<orig@x>');self.confirm();app=self.app()
        app.action_step(self.transport(send=lambda *_:{'message_id':'gm1'}))
        rfc=self.action_job()['rfc_message_id']
        later=(dt.datetime.fromisoformat(timeutil.now())+dt.timedelta(minutes=5)).isoformat()
        mail=lambda sid,meta:{'account_id':'work','source_id':sid,'kind':'gmail.message','occurred_at':later,'title':'Re: Verified subject','body':'Sounds good, but Tuesday?','metadata':meta,'deleted':False}
        self.store.commit_page('work',{},[mail('r1',{'in-reply-to':rfc,'labels':['INBOX']}),mail('r2',{'thread_id':'abc123','labels':['INBOX']}),
                                          mail('r3',{'thread_id':'abc123','labels':['SENT']}),mail('r4',{'thread_id':'other','labels':['INBOX']})])
        events=self.store.begin_analysis(['work'],limit=40)['events']
        with self.store.connect() as db:ids=dict(db.execute("SELECT source_id,id FROM events").fetchall())
        got={sid for sid in ('r1','r2','r3','r4') if any(e['id']==ids[sid] and e.get('answers_your_card',{}).get('suggestion_id')==self.sid for e in events)}
        self.assertEqual(got,{'r1','r2'})  # the owner's own sent copy and other threads are not answers

    def test_old_draft_confirmation_rejected_and_queue_cancelled(self):
        old=self.ready();self.confirm()
        self.app().action('prepare',{'suggestion_id':self.sid,'body':'Revised reply','next_action':self.draft(body='New exact body')})
        with self.assertRaises(ValueError):self.confirm(old['revision'])
        self.assertEqual(self.action_job()['status'],'cancelled')
        self.app().action_step(self.transport(send=lambda *_:self.fail('Old approval must not send new draft')))

    def test_done_or_snooze_before_send_cancels_and_cannot_revive(self):
        self.ready();self.confirm();self.decide('snooze')
        self.app().action_step(self.transport(send=lambda *_:self.fail('Send after snooze')))
        self.assertEqual(self.action_job()['status'],'cancelled')

    def test_cancellation_during_preflight_wins(self):
        self.ready();self.confirm()
        self.app().action_step(self.transport(preflight=lambda _:self.decide('complete'),send=lambda *_:self.fail('Send after cancellation')))
        self.assertEqual(self.action_job()['status'],'cancelled')

    def test_concurrent_workers_admit_only_once(self):
        self.ready();self.confirm();barrier=threading.Barrier(2);sent=[]
        transport=self.transport(preflight=lambda _:barrier.wait(timeout=3),send=lambda *_:(sent.append(1),{'message_id':'accepted'})[1])
        threads=[threading.Thread(target=self.app().action_step,args=(transport,)) for _ in range(2)]
        for t in threads:t.start()
        for t in threads:t.join(timeout=4)
        self.assertEqual(sent,[1])

    def test_unknown_send_and_restart_only_reconcile_positive_identity(self):
        self.ready();self.confirm();self.app().action_step(self.transport(send=lambda *_:{}))
        with self.store.connect() as db:db.execute('UPDATE action_jobs SET retry_at=NULL')
        self.app().action_step(self.transport(send=lambda *_:self.fail('Blind resend')))
        self.assertEqual(self.action_job()['status'],'uncertain')
        with self.store.connect() as db:db.execute('UPDATE action_jobs SET retry_at=NULL')
        self.app().action_step(self.transport(reconcile=lambda *_:{'message_id':'exact-sent-id'},send=lambda *_:self.fail('Resend')))
        self.assertEqual(self.action_job()['status'],'sent')

    def test_readonly_permission_failure_never_admits_send(self):
        self.ready();self.confirm()
        def deny(_):raise ValueError('Gmail is connected read-only. Nothing was sent.')
        self.app().action_step(self.transport(preflight=deny,send=lambda *_:self.fail('Unapproved permission')))
        self.assertEqual(self.action_job()['status'],'blocked')

    def test_a_calendar_task_sends_from_its_companys_gmail_but_not_another_companys(self):
        config={'accounts':[{'id':'cal','service':'calendar','email':'owner@acme.test','boundary':'work:Acme'},
                            {'id':'acme-mail','service':'gmail','email':'owner@acme.test','boundary':'work:Acme','transport':'broker'},
                            {'id':'side-mail','service':'gmail','email':'me@side.test','boundary':'work:Side','transport':'gog'}]}
        self.assertEqual(n.validate(self.draft(account_id='acme-mail'),config,['cal'])['from'],'owner@acme.test')
        with self.assertRaises(ValueError):n.validate(self.draft(account_id='side-mail'),config,['cal'])

    def test_account_isolation_header_injection_arbitrary_actions_rejected(self):
        for invalid in [self.draft(account_id='personal'),self.draft(subject='Hi\nBcc: thief@example.com'),
                        self.draft(to=['"Bob" <b@example.com>']),self.draft(attach=['/private']),{'kind':'command','cmd':'do anything'}]:
            with self.assertRaises(ValueError):n.validate(invalid,self.app().config,['work'])
        with self.assertRaises(ValueError):n.validate(self.draft(),self.app().config,['other'])

    def test_confirmation_refused_from_agent_cli_and_unscoped_input(self):
        self.ready();self.assertIn('confirm_action',machine_actions.OWNER_ACTIONS)
        with self.assertRaises(ValueError):self.app().action('confirm_action',{'suggestion_id':self.sid,'revision':self.row()['next_action']['revision'],'approval_id':'agent-generated'})

    def test_exact_mime_sender_recipients_reply_and_unique_identity(self):
        self.ready(cc=['cc@example.com'],in_reply_to='<original@example.com>',thread_id='abcdef')
        self.confirm();msg=n.mime_bytes(self.row()['next_action'],self.action_job()).decode()
        self.assertIn('From: owner@example.com',msg);self.assertIn('To: recipient@example.com',msg)
        self.assertIn('In-Reply-To: <original@example.com>',msg);self.assertIn(self.action_job()['rfc_message_id'],msg)
        self.assertIn('Exact approved draft.',msg)

    def attach_setup(self):
        src=self.root/'job-files';src.mkdir();store=self.root/'attachment-store'
        app=self.app();app.config.update(attachment_sources=[str(src)],attachment_dir=str(store))
        self.app=lambda:app
        return src,store

    def test_attachments_from_allowed_folder_are_stored_bound_to_revision_and_sent(self):
        src,store=self.attach_setup();(src/'credit note.pdf').write_bytes(b'%PDF-1 credit')
        action=self.ready(attachments=[str(src/'credit note.pdf')])
        record=action['attachments'][0];self.assertEqual(record['name'],'credit note.pdf');self.assertEqual(record['type'],'application/pdf')
        self.assertEqual((store/record['sha256']).read_bytes(),b'%PDF-1 credit')
        self.assertIn('Attachments: credit note.pdf (13 B)',n.preview(action))
        (src/'credit note.pdf').write_bytes(b'%PDF-1 other')  # the reviewed bytes are kept, not the live file
        other=self.ready(attachments=[str(src/'credit note.pdf')])
        self.assertNotEqual(action['revision'],other['revision'])
        self.confirm();msg=n.mime_bytes(self.row()['next_action'],self.action_job(),config=self.app().config).decode()
        self.assertIn('filename="credit note.pdf"',msg);self.assertIn('Content-Type: application/pdf',msg)
        app=self.app();app.config.setdefault('accounts',[])
        self.assertEqual(machine_main.App.draft_attachment(app,self.sid,other['attachments'][0]['sha256'])[1:],('application/pdf','credit note.pdf'))
        with self.assertRaises(ValueError):machine_main.App.draft_attachment(app,self.sid,'0'*64)  # only this card's own draft files

    def test_attachments_outside_allowed_folders_or_oversized_are_refused(self):
        src,_=self.attach_setup();outside=self.root/'secret.txt';outside.write_text('token')
        (src/'link.txt').symlink_to(outside);(src/'empty.pdf').write_bytes(b'');(src/'a.pdf').write_bytes(b'x')
        for paths in ([str(outside)],[str(src/'link.txt')],[str(src/'missing.pdf')],[str(src/'empty.pdf')],[],[str(src/'a.pdf')]*11,'a.pdf'):
            with self.assertRaises(ValueError,msg=paths):n.store_attachments(paths,self.app().config)
        with patch.object(n,'MAX_ATTACHMENT_BYTES',1),self.assertRaises(ValueError):
            (src/'b.pdf').write_bytes(b'yy');n.store_attachments([str(src/'b.pdf')],self.app().config)
        self.decide('accept')
        with self.assertRaises(ValueError):
            self.app().action('prepare',{'suggestion_id':self.sid,'body':'x','next_action':self.draft(attachments=[str(outside)])})

    def test_missing_or_changed_attachment_blocks_send(self):
        src,store=self.attach_setup();(src/'invoice.pdf').write_bytes(b'invoice')
        record=self.ready(attachments=[str(src/'invoice.pdf')])['attachments'][0]
        (store/record['sha256']).write_bytes(b'tampered')
        with self.assertRaisesRegex(ValueError,'changed'):n.attachment_bytes(record,self.app().config)
        (store/record['sha256']).unlink()
        with self.assertRaises(OSError):n.attachment_bytes(record,self.app().config)

    def test_unverified_recipient_offers_thread_addresses_and_owner_picks(self):
        self.decide('accept')
        with self.store.connect() as db:
            db.execute("UPDATE events SET kind='gmail.message',metadata=?",(json.dumps({'from':'"\'Will\' via info" <info@example.com>','reply-to':'Will <Will@Vendor.example>',
                       'to':'Owner <owner@example.com>','cc':'noreply@example.com, Ann <ann@example.com>'}),))
        app=self.app()
        with self.assertRaises(ValueError):  # The model cannot widen the choice.
            app.action('prepare',{'suggestion_id':self.sid,'body':'Ready.','next_action':self.draft(to=[],cc=['x@example.com'])|{'to_options':['evil@example.com']}})
        app.action('prepare',{'suggestion_id':self.sid,'body':'Ready.','next_action':self.draft(to=[])})
        action=self.row()['next_action']
        self.assertEqual(action['to_options'],['will@vendor.example','ann@example.com'])
        self.assertIn('you choose: will@vendor.example',n.preview(action))
        for wrong in (None,[],['evil@example.com'],['ann@example.com','ann@example.com']):
            with self.assertRaises(ValueError):
                app.action('confirm_action',{'suggestion_id':self.sid,'revision':action['revision'],'approval_id':'pick','recipients':wrong},owner_dashboard=True)
        app.action('confirm_action',{'suggestion_id':self.sid,'revision':action['revision'],'approval_id':'pick','recipients':['ann@example.com']},owner_dashboard=True)
        payload=json.loads(self.action_job()['payload'])
        self.assertEqual(payload['to'],['ann@example.com']);self.assertNotIn('to_options',payload)

    def test_no_thread_address_still_needs_a_recipient(self):
        self.decide('accept')
        with self.assertRaises(ValueError):
            self.app().action('prepare',{'suggestion_id':self.sid,'body':'Ready.','next_action':self.draft(to=[])})

    def test_verified_recipient_cannot_be_overridden(self):
        action=self.ready()
        with self.assertRaises(ValueError):
            self.app().action('confirm_action',{'suggestion_id':self.sid,'revision':action['revision'],'approval_id':'x','recipients':['other@example.com']},owner_dashboard=True)

    def test_open_link_has_no_execution_approval(self):
        self.decide('accept');self.app().action('prepare',{'suggestion_id':self.sid,'body':'Changes ready','next_action':{'kind':'open','label':'Open changes','url':'https://example.com/editor'}})
        with self.assertRaises(ValueError):self.confirm()

    def test_preflight_does_not_hold_database_transaction(self):
        self.ready();self.confirm()
        def check(_):
            with self.store.connect() as db:db.execute('UPDATE deliveries SET needs_edit=1')
        self.app().action_step(self.transport(preflight=check))
        self.assertEqual(self.action_job()['status'],'sent')

    def test_cancelled_approval_requires_fresh_click_even_after_reopen(self):
        self.ready();self.confirm();self.decide('complete');self.decide('undo')
        self.confirm();self.assertEqual(self.action_job()['status'],'cancelled')
        self.confirm(key='fresh-owner-approval');self.assertEqual(self.action_job()['status'],'queued')

    def test_gmail_refusal_is_failed_not_uncertain_and_send_can_be_tapped_again(self):
        self.ready();self.confirm();self.app().action_step(self.transport(send=lambda *_:{'rejected':400}))
        job=self.action_job();self.assertEqual(job['status'],'failed');self.assertIn('Nothing was sent',job['error'])
        self.assertIn('Gmail refused this email',machine_cards.card(self.row()))
        self.assertIn('Send',[b['label'] for b in machine_cards.controls(self.row())['blocks'][0]['buttons']])
        self.app().action_step(self.transport(send=lambda *_:self.fail('No automatic retry after a refusal')))
        self.confirm(key='second-tap');self.assertEqual(self.action_job()['status'],'queued')
        self.app().action_step(self.transport());self.assertEqual(self.action_job()['status'],'sent')

    def test_gog_errors_only_count_as_refused_for_clear_client_errors(self):
        self.ready();self.confirm();action=self.row()['next_action'];job=self.action_job()
        transport=n.EmailTransport({**self.app().config,'gog':'gog'},lambda *_:'synthetic-secret',lambda *_:{})
        def failing(stdout):return patch.object(n.subprocess,'run',return_value=subprocess.CompletedProcess([],5,stdout,''))
        google=lambda code:json.dumps({'error':{'class':'api','code':5,'message':'gmail.users.messages.send: {"error": {"code": %d, "message": "x"}}'%code}})
        for stdout,expected in [(google(400),{'rejected':400}),(google(403),{'rejected':403}),(google(429),{}),(google(500),{}),
                                ('',{}),('not json',{}),(json.dumps({'error':{'message':'timeout'}}),{})]:
            with failing(stdout):self.assertEqual(transport.send(action,job),expected,stdout)

    def test_gog_transport_uses_exact_private_request_and_readonly_gate(self):
        self.ready();self.confirm();action=self.row()['next_action'];job=self.action_job()
        config={**self.app().config,'gog':'gog'}
        transport=n.EmailTransport(config,lambda *_:'synthetic-secret',lambda *_:{'emailAddress':'owner@example.com'})
        with patch.object(n.subprocess,'run',return_value=subprocess.CompletedProcess([],0,json.dumps({'accounts':[{'email':'owner@example.com','client':'existing','scopes':['https://www.googleapis.com/auth/gmail.readonly']}]}),'')):
            with self.assertRaises(ValueError):transport.preflight(action)
        def send(command,**kwargs):
            from pathlib import Path
            payload=json.loads(Path(command[command.index('--body')+1][1:]).read_text())
            raw=n.base64.urlsafe_b64decode(payload['raw']+'='*(-len(payload['raw'])%4)).decode()
            self.assertIn(job['rfc_message_id'],raw);self.assertIn('Exact approved draft.',raw)
            self.assertIn('--allow-write',command);self.assertIn('owner@example.com',command)
            self.assertNotIn('Exact approved draft.',str(command))
            return subprocess.CompletedProcess(command,0,'{"id":"exact-receipt"}','')
        with patch.object(n.subprocess,'run',side_effect=send):self.assertEqual(transport.send(action,job),{'message_id':'exact-receipt'})

    def menu(self,with_email=True):
        self.decide('accept')
        self.app().action('prepare',{'suggestion_id':self.sid,'body':'The fix proposal is ready.','next_actions':([self.draft(label='Send reply',in_reply_to='<m1@example.com>')] if with_email else [])+[
            {'kind':'prepare','label':'Draft support email','instructions':'Draft an email about the exact field-mapping error; do not send it.'},
            {'kind':'open','label':'Open the Zap','url':'https://example.com/zap'}]})
        return self.row()['next_actions']

    def test_smart_menu_labels_owner_selected_preparation_and_replay(self):
        choices=self.menu(with_email=False);buttons=[b['label'] for block in machine_cards.controls(self.row())['blocks'] for b in block['buttons']]
        for label in ('Draft support email','Open the Zap'):self.assertIn(label,buttons)
        self.confirm(choices[0]['revision']);job=self.job()
        self.assertEqual(self.row()['status'],'accepted');self.assertEqual(job['status'],'queued')
        self.assertEqual(self.action_job()['status'],'local_preparation')
        with self.assertRaises(ValueError):self.confirm(choices[0]['revision'])
        requests=[];self.app().preparation_step(lambda request:(requests.append(request),{'status':'admitted'})[1])
        self.assertIn(choices[0]['instructions'],requests[0]['message'])
        self.app().action_step(self.transport(send=lambda *_:self.fail('A preparation cannot send')))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM action_jobs').fetchone()[0],1)
            decision=db.execute("SELECT choice,feedback FROM decisions WHERE choice='prepare_next'").fetchone()
            self.assertEqual(tuple(decision),('prepare_next',''))
        # The step finishes; when a later result offers the same step, it works again.
        self.app().action('prepare',{'suggestion_id':self.sid,'job_id':self.job()['job_id'],'body':'Support email drafted.','outcome':'done','next_actions':[
            {'kind':'prepare','label':'Draft support email','instructions':'Draft an email about the exact field-mapping error; do not send it.'}]})
        self.assertEqual(self.action_job()['status'],'done')
        again=self.row()['next_actions'][0];self.assertEqual(again['revision'],choices[0]['revision'])
        self.assertIn('Draft support email',[b['label'] for block in machine_cards.controls(self.row())['blocks'] for b in block['buttons']])
        self.confirm(again['revision'],key='second-step');self.assertEqual(self.action_job()['status'],'local_preparation')
        self.assertEqual(self.row()['status'],'accepted')

    def test_menu_email_approval_uses_selected_payload_and_renders_outcome(self):
        choices=self.menu();self.confirm(choices[0]['revision']);sent=[]
        self.app().action_step(self.transport(send=lambda action,job:(sent.append(action),{'message_id':'approved'})[1]))
        self.assertEqual(sent[0]['body'],choices[0]['body']);self.assertEqual(self.row()['next_actions'][0]['state']['status'],'sent')
        self.assertIn('✓ Email sent to recipient@example.com at ',machine_cards.card(self.row()))
        self.assertNotIn('Send reply',[b['label'] for block in machine_cards.controls(self.row())['blocks'] for b in block['buttons']])

    def test_menu_cannot_start_new_preparation_while_send_is_unknown(self):
        choices=self.menu();self.confirm(choices[0]['revision']);self.app().action_step(self.transport(send=lambda *_:{}))
        hidden=self.row()['next_action']['actions'][1]
        with self.assertRaises(ValueError):self.confirm(hidden['revision'],key='new-owner-click')
        self.assertEqual(self.row()['status'],'prepared')

    def test_smart_labels_and_choices_do_not_fake_execution_or_confuse_owner_status(self):
        config=self.app().config
        self.assertIsNone(n.validate([],config,['work']))  # no buttons, as PREPARATION.md allows ("usually zero or one")
        for invalid in [[self.draft()]*4,[[self.draft()]],
                        [self.draft(),self.draft(body='Different body')],
                        {'kind':'prepare','label':'Pay invoice','instructions':'Pay it'},
                        {'kind':'prepare','label':'Create event','instructions':'Add it'},
                        {'kind':'open','label':'Send email','url':'https://example.com'},
                        {'kind':'prepare','label':'Change','instructions':'Anything'}]:
            with self.assertRaises(ValueError):n.validate(invalid,config,['work'])

    def test_a_sending_button_always_says_send(self):
        """In the run's own words (the owner's language, or no name for a send) it is renamed, not refused: a refusal cost a Dutch owner a model call on every draft."""
        config=self.app().config
        for given,shown in {'Versturen':'Send','Antwort senden':'Send','送信':'Send','Verstuur het antwoord naar mevrouw Claes':'Send','Draft reply':'Send','Sender':'Send',
                            'Reply':'Send','Send':'Send','Send reply':'Send reply','Send to Sam':'Send to Sam'}.items():
            self.assertEqual(n.label(n.validate(self.draft(label=given),config,['work'])),shown,given)
        self.assertEqual([step_labels.send_label(kind,'Reply on X') for kind in ('x','intercom','whatsapp')],['Reply on X','Reply on X','Send'])
        self.assertEqual([step_labels.send_label('doc_reply',label) for label in ('Plaatsen','Reply')],['Post reply','Reply'])

    def test_a_last_step_says_what_it_does_and_what_goes_out(self):
        config=self.app().config
        step={'kind':'finish','label':'Pay invoice 2026-114','instructions':'In the bank app pay 1,210.00 EUR to BE68 5390 0754 7034, reference +++090/9337/55493+++.',
              'preview':'1,210.00 EUR to Globex BV (BE68 5390 0754 7034), reference +++090/9337/55493+++, from the acme business account.'}
        result=n.validate(step,config,['work'])
        self.assertEqual((n.label(result),n.preview(result)),('Pay invoice 2026-114',step['preview']))
        for invalid in [{**step,'label':'Handle invoice'},{**step,'label':None},{**step,'preview':''},{**step,'instructions':'x'*2001},
                        {**step,'url':'http://bank.example.com'},{**step,'url':'https://user@bank.example.com'},{**step,'amount':12}]:
            with self.assertRaises(ValueError):n.validate(invalid,config,['work'])
        menu=n.validate([step,{'kind':'prepare','label':'Check the amount','instructions':'Compare with the order'}],config,['work'])
        self.assertEqual([a['kind'] for a in n.visible_actions(menu)],['finish'])  # the confirm is the next step

    def test_menu_old_revision_cannot_approve_new_result(self):
        choices=self.menu()
        self.app().action('prepare',{'suggestion_id':self.sid,'body':'Updated proposal','next_actions':[self.draft(label='Send follow-up',body='Changed full draft')]})
        with self.assertRaises(ValueError):self.confirm(choices[0]['revision'])

    def test_finished_email_uses_send_and_change_not_more_drafting(self):
        self.menu();row=self.row()
        labels=[b['label'] for block in machine_cards.controls(row)['blocks'] for b in block['buttons']]
        self.assertEqual(labels,['Send reply','Open the Zap','Mark done','Snooze','Ask for changes','Not needed'])
        hidden=row['next_action']['actions'][1]
        with self.assertRaises(ValueError):self.confirm(hidden['revision'])
        self.assertNotIn('Draft support email',[x['label'] for x in row['next_actions']])
        self.assertEqual(n.validate(self.draft(label='Send'),self.app().config,['work'])['label'],'Send')

    def test_rewrite_shortcuts_are_hidden_even_without_email(self):
        self.decide('accept');self.app().action('prepare',{'suggestion_id':self.sid,'body':'Finished draft','next_actions':[
            {'kind':'prepare','label':'Draft shorter reply','instructions':'Shorten this'},
            {'kind':'prepare','label':'Draft follow-up','instructions':'Rewrite it'}]})
        self.assertEqual(self.row()['next_actions'],[])
        self.assertEqual([b['label'] for block in machine_cards.controls(self.row())['blocks'] for b in block['buttons']],['Mark done','Snooze','Ask for changes','Not needed'])

    def test_demo_preview_cannot_send_or_approve_and_requires_test_evidence(self):
        self.decide('accept');demo={'kind':'email_demo','label':'Send','subject':'Demo supplier reply','body':'Thanks for the proposal.'}
        with self.assertRaises(ValueError):self.app().action('prepare',{'suggestion_id':self.sid,'body':'Demo reply','next_action':demo})
        with self.store.connect() as db:db.execute("UPDATE events SET kind='assistant.test',metadata=?",(json.dumps({'test':True}),))
        self.app().action('prepare',{'suggestion_id':self.sid,'body':'Demo reply','next_action':demo})
        self.assertEqual(self.row()['next_action']['to'],['alex@example.invalid'])
        with self.assertRaises(ValueError):self.confirm()
        self.app().action_step(self.transport(send=lambda *_:self.fail('Demo cannot send')))
        with self.store.connect() as db:self.assertEqual(db.execute('SELECT count(*) FROM action_jobs').fetchone()[0],0)


class ThreadSnoozes(unittest.TestCase):
    setUp=ux.UX.setUp
    row=ux.UX.row
    decide=ux.UX.decide
    def app(self):
        app=NextActions.app(self)
        if getattr(self,'outlook',False):
            app.config['accounts'][0].update(service='outlook',transport='graph')
            self.store.accounts=app.config['accounts']
        return app
    draft=NextActions.draft
    ready=NextActions.ready
    confirm=NextActions.confirm
    action_job=NextActions.action_job
    transport=NextActions.transport
    reply={'thread_id':'abc123','in_reply_to':'<orig@example.com>'}

    def snoozes(self):
        with self.store.connect() as db:return [dict(r) for r in db.execute('SELECT * FROM thread_snoozes')]

    def test_replies_default_to_three_days_and_new_emails_never_snooze(self):
        config=self.app().config
        self.assertEqual(n.validate(self.draft(**self.reply),config,['work'])['snooze_days'],3)
        self.assertNotIn('snooze_days',n.validate(self.draft(**self.reply,snooze_days=0),config,['work']))
        self.assertNotIn('snooze_days',n.validate(self.draft(),config,['work']))
        for bad in (dict(snooze_days=2),{**self.reply,'snooze_days':15},{**self.reply,'snooze_days':True},{**self.reply,'snooze_days':'3'}):
            with self.assertRaises(ValueError):n.validate(self.draft(**bad),config,['work'])
        self.assertIn('Leaves your inbox for 5 days',n.email_preview(n.validate(self.draft(**self.reply,snooze_days=5),config,['work'])))

    def test_return_time_is_nine_on_a_weekday(self):
        with patch_everywhere(timeutil,'now',return_value='2026-10-12T08:00:00+00:00'):  # Monday
            self.assertEqual(machine_cards.thread_return_time(3),'2026-10-15T07:00:00+00:00')  # Thursday 09:00 local
            self.assertEqual(machine_cards.thread_return_time(5),'2026-10-19T07:00:00+00:00')  # Saturday -> Monday
        with patch_everywhere(timeutil,'now',return_value='2026-10-23T08:00:00+00:00'):  # Friday, across the DST change
            self.assertEqual(machine_cards.thread_return_time(2),'2026-10-26T08:00:00+00:00')

    def test_a_thread_is_never_hidden_past_a_deadline(self):
        with patch_everywhere(timeutil,'now',return_value='2026-10-12T08:00:00+00:00'):  # Monday 10:00 local
            usual=machine_cards.thread_return_time(3)
            for due,until in ((None,usual),('2026-11-30',usual),('2026-10-16',usual),        # Friday: back Thursday anyway
                              ('2026-10-15','2026-10-14T07:00:00+00:00'),                    # Thursday: the morning before it
                              ('2026-10-13',  '2026-10-13T07:00:00+00:00'),                  # tomorrow: its own morning
                              ('2026-10-12',None),                                           # today: nothing left, it stays in the inbox
                              ('2026-10-01',usual),('soon',usual)):                          # passed, or no day
                self.assertEqual(machine_cards.hide_until(3,due),until,due)
            self.assertEqual(machine_cards.hide_until(14,'2026-10-19'),'2026-10-16T07:00:00+00:00')  # due Monday: the work day before
            self.assertIsNone(machine_cards.hide_until(3,'2026-10-13','2026-10-13T06:00:00+00:00'))  # due tomorrow 8:00, before the morning

    def after_send(self,due,at=None,**extra):
        self.ready(**self.reply,**extra)
        with self.store.connect() as db:db.execute('UPDATE suggestions SET due=?,due_at=?',(due,at))
        with patch_everywhere(timeutil,'now',return_value='2026-10-12T08:00:00+00:00'):
            shown=self.row()['next_actions'][0].get('snooze_days')
            self.confirm();self.app().action_step(self.transport())
        rows=self.snoozes();return shown,rows[0]['until'] if rows else None

    def test_a_sent_reply_comes_back_before_the_to_dos_deadline_and_the_review_says_so(self):
        self.assertEqual(self.after_send('2026-10-15'),(2,'2026-10-14T07:00:00+00:00'))

    def test_a_sent_reply_due_today_stays_in_the_inbox(self):
        self.assertEqual(self.after_send('2026-10-12'),(None,None))

    def test_the_day_a_holding_reply_promises_is_the_deadline(self):
        self.assertEqual(self.after_send('2026-10-12',still_owed={'what':'send the quote','due':'2026-10-15'}),(2,'2026-10-14T07:00:00+00:00'))

    def test_a_holding_reply_for_work_that_is_overdue_stays_in_the_inbox(self):
        self.assertEqual(self.after_send('2026-10-08',still_owed={'what':'send the quote'}),(None,None))

    def test_a_reply_without_a_deadline_waits_as_usual(self):
        self.assertEqual(self.after_send(None),(3,'2026-10-15T07:00:00+00:00'))

    def test_a_later_replys_snooze_never_keeps_the_thread_past_the_deadline(self):
        calls=[]
        class Gmail:
            def snooze(self,*_):return 'snoozed'
            def wake(self,*_):calls.append('wake');return 'returned'
        self.after_send('2026-10-15')
        with self.store.connect() as db:
            db.execute("UPDATE thread_snoozes SET status='snoozed'")
            db.execute("INSERT INTO thread_snoozes(job_id,account_id,thread_id,until,status,created_at,updated_at) SELECT 'later',account_id,thread_id,'2026-10-19T07:00:00+00:00','snoozed',created_at,updated_at FROM thread_snoozes")
        with patch_everywhere(timeutil,'now',return_value='2026-10-14T07:05:00+00:00'):self.app().thread_snooze_step(Gmail())
        self.assertEqual(calls,['wake'])
        # without a deadline in between, the later one keeps it away as before
        with self.store.connect() as db:db.execute("UPDATE suggestions SET due=NULL");db.execute("UPDATE thread_snoozes SET status='snoozed'")
        with patch_everywhere(timeutil,'now',return_value='2026-10-14T07:05:00+00:00'):self.app().thread_snooze_step(Gmail())
        self.assertEqual((calls,{r['until'] for r in self.snoozes()}),(['wake'],{'2026-10-19T07:00:00+00:00'}))

    def test_sent_reply_is_archived_then_returned_and_shown_on_the_card(self):
        self.ready(**self.reply);self.confirm();self.app().action_step(self.transport())
        [row]=self.snoozes();self.assertEqual((row['thread_id'],row['status']),('abc123','queued'))
        self.assertEqual(self.row()['status'],'completed')
        self.assertIn('Thread out of your inbox until',machine_cards.card(self.row()))
        calls=[]
        class Gmail:
            def snooze(self,account,thread,sent):calls.append(('snooze',account,thread));return 'snoozed'
            def wake(self,account,thread):calls.append(('wake',account,thread));return 'returned'
        app=self.app();app.thread_snooze_step(Gmail());app.thread_snooze_step(Gmail())
        self.assertEqual(calls,[('snooze','work','abc123')]);self.assertEqual(self.snoozes()[0]['status'],'snoozed')
        with self.store.connect() as db:db.execute("UPDATE thread_snoozes SET until='2000-01-01T00:00:00+00:00'")
        app.thread_snooze_step(Gmail());self.assertEqual(calls[-1],('wake','work','abc123'))
        self.assertEqual(self.snoozes()[0]['status'],'returned');self.assertNotIn('Thread out',machine_cards.card(self.row()))

    def test_a_reply_outlook_is_still_sending_is_asked_again_soon_without_an_error(self):
        self.outlook=True
        self.ready(**self.reply);self.confirm();self.app().action_step(self.transport())
        self.assertEqual(self.row()['status'],'prepared')
        self.assertEqual(self.row()['action_status']['snooze_status'],'confirming')
        self.assertIn('Checking it went out',machine_cards.card(self.row()))
        answers=['sending','snoozed']
        class Outlook:
            def snooze(self,*_):return answers.pop(0)
        with self.assertNoLogs(machine_config.LOG,'ERROR'):self.app().thread_snooze_step(Outlook())
        row=self.snoozes()[0]
        self.assertEqual((row['status'],row['attempts'],row['error']),('queued',0,None))
        self.assertLessEqual(row['retry_at'],(dt.datetime.fromisoformat(timeutil.now())+dt.timedelta(minutes=2)).isoformat())
        with self.store.connect() as db:db.execute('UPDATE thread_snoozes SET retry_at=NULL')
        self.app().thread_snooze_step(Outlook());self.assertEqual(self.snoozes()[0]['status'],'snoozed')
        self.assertEqual(self.row()['status'],'completed')
        self.assertIn('Thread out of your inbox until',machine_cards.card(self.row()))

    def test_an_unconfirmed_outlook_reply_leaves_the_thread_alone_and_explains_why(self):
        self.outlook=True
        self.after_send(None)
        app=self.app()
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET message_id='123',needs_edit=0 WHERE suggestion_id=?",(self.sid,))
        calls=[]
        class Outlook:
            def snooze(self,*args):calls.append(args);return 'sending'
        with patch_everywhere(timeutil,'now',return_value='2026-10-12T08:15:00+00:00'),self.assertNoLogs(machine_config.LOG,'ERROR'):
            app.thread_snooze_step(Outlook());app.thread_snooze_step(Outlook())
        self.assertEqual(calls,[('work','abc123','accepted')])
        row=self.snoozes()[0]
        self.assertEqual((row['status'],row['attempts'],row['retry_at']),('send_unconfirmed',0,None))
        self.assertEqual(self.action_job()['status'],'sent')  # keep the approval and receipt, never reopen sending
        self.assertEqual(self.row()['status'],'prepared')
        note=machine_cards.card(self.row())
        self.assertIn('Outlook couldn’t confirm the reply. The thread wasn’t snoozed. Check Outlook before sending again.',note)
        self.assertNotIn('Email sent',note)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT needs_edit FROM deliveries WHERE suggestion_id=?',(self.sid,)).fetchone()[0],1)
        self.decide('complete')
        self.assertEqual(self.row()['status'],'completed')
        self.assertEqual(self.row()['action_status']['snooze_status'],'send_unconfirmed')

    def test_an_unknown_send_names_its_own_channel(self):
        self.ready(**self.reply);self.confirm()
        class T:
            def reconcile(self,action,job):return {}
        for kind,name in (('imessage','this iMessage'),('teams','this Teams message'),('email','this email')):
            with self.store.connect() as db:
                db.execute("UPDATE action_jobs SET status='uncertain',retry_at=NULL,error=NULL,payload=json_set(payload,'$.kind',?)",(kind,))
            self.app().action_step(T())
            self.assertIn(name+' was sent',self.action_job()['error'])

    def test_missing_permission_and_errors_are_reported_not_hidden(self):
        self.ready(**self.reply);self.confirm();self.app().action_step(self.transport())
        class Gmail:
            def snooze(self,*_):return 'no_permission'
        self.app().thread_snooze_step(Gmail())
        self.assertEqual(self.snoozes()[0]['status'],'failed');self.assertIn('modify permission',machine_cards.card(self.row()))
        with self.store.connect() as db:db.execute("UPDATE thread_snoozes SET status='snoozed',until='2000-01-01T00:00:00+00:00',error=NULL")
        class Down:
            def wake(self,*_):raise RuntimeError('down')
        with self.assertLogs(machine_config.LOG,'ERROR'):self.app().thread_snooze_step(Down())
        row=self.snoozes()[0];self.assertEqual(row['status'],'snoozed');self.assertIsNotNone(row['retry_at'])

    def test_a_snooze_for_a_removed_account_closes_and_the_next_one_still_wakes(self):
        self.ready(**self.reply);self.confirm();self.app().action_step(self.transport())
        with self.store.connect() as db:
            db.execute("UPDATE thread_snoozes SET status='snoozed',until='2000-01-01T00:00:00+00:00',created_at='2000-01-01T00:00:00+00:00'")
            db.execute("INSERT INTO thread_snoozes(job_id,account_id,thread_id,until,status,created_at,updated_at) VALUES('gone','removed','old1','1999-01-01T00:00:00+00:00','snoozed','1999-01-01T00:00:00+00:00','1999-01-01T00:00:00+00:00')")
        calls=[]
        class Gmail:
            def wake(self,account,thread):calls.append((account,thread));return 'returned'
        app=self.app()
        with self.assertNoLogs(machine_config.LOG,'ERROR'):app.thread_snooze_step(Gmail());app.thread_snooze_step(Gmail())
        rows={r['job_id']:r for r in self.snoozes()}
        self.assertEqual((rows['gone']['status'],rows['gone']['retry_at']),('account_removed',None))
        self.assertEqual(calls,[('work','abc123')])  # never a call for the removed account's thread
        self.assertEqual(sum(r['status']=='returned' for r in rows.values()),1)

    def test_outlook_down_for_a_moment_retries_without_an_error_report(self):
        # Graph answered 502 while a snoozed thread was due back: retried later, a warning, not a bug in the error reports.
        import urllib.error
        self.ready(**self.reply);self.confirm();self.app().action_step(self.transport())
        with self.store.connect() as db:db.execute("UPDATE thread_snoozes SET status='snoozed',until='2000-01-01T00:00:00+00:00'")
        def bad_gateway(*_,**__):
            try:raise urllib.error.HTTPError('https://graph.microsoft.com/v1.0/me/mailFolders',502,'Bad Gateway',{},None)
            except urllib.error.HTTPError as error:raise n.ms_graph.GraphError('outlook',502) from error
        class Outlook:
            def wake(self,*_):return n.OutlookSnooze({},None).folder({'id':'work'})
        with patch.object(n.ms_graph,'call',bad_gateway),self.assertNoLogs(machine_config.LOG,'ERROR'),self.assertLogs(machine_config.LOG,'WARNING'):
            self.app().thread_snooze_step(Outlook())
        row=self.snoozes()[0]
        self.assertEqual((row['status'],row['attempts'],row['error']),('snoozed',1,'RuntimeError'));self.assertIsNotNone(row['retry_at'])
        # A snooze still failing after its last try gave up: that one is an error.
        with self.store.connect() as db:db.execute("UPDATE thread_snoozes SET status='queued',attempts=11,retry_at=NULL,until='2999-01-01T00:00:00+00:00'")
        class Snooze:
            def snooze(self,*_):return n.OutlookSnooze({},None).folder({'id':'work'})
        with patch.object(n.ms_graph,'call',bad_gateway),self.assertLogs(machine_config.LOG,'ERROR'):self.app().thread_snooze_step(Snooze())
        self.assertEqual(self.snoozes()[0]['status'],'failed')

    def test_a_send_nobody_takes_ends_after_an_hour_with_one_notice_and_send_again_works(self):
        self.ready();self.confirm()
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET status='sent',message_id='123',needs_edit=0,reminder=0 WHERE suggestion_id=?",(self.sid,))
        start=dt.datetime.fromisoformat(timeutil.now());tries=[]
        def put_off(action,job):tries.append(job['id']);return {'not_sent':True}
        def at(minutes,send=put_off):
            with patch_everywhere(timeutil,'now',return_value=(start+dt.timedelta(minutes=minutes)).isoformat()):return self.app().action_step(self.transport(send=send))
        def notices():
            with self.store.connect() as db:return db.execute("SELECT count(*) FROM deliveries WHERE suggestion_id=? AND status='queued' AND reminder=1",(self.sid,)).fetchone()[0]
        self.assertEqual([at(m) for m in range(1,60,3)],['waiting']*20)
        self.assertEqual((self.action_job()['status'],notices()),('queued',0))
        self.assertEqual(at(62),'blocked')
        self.assertEqual((self.action_job()['status'],notices()),('blocked',1))
        self.assertEqual(self.action_job()['error'],'Gmail isn’t taking it right now. Nothing was sent; tap Send again later.')
        count=len(tries);self.assertIsNone(at(70));self.assertEqual(len(tries),count)
        with patch_everywhere(timeutil,'now',return_value=(start+dt.timedelta(hours=5)).isoformat()):self.confirm(key='second-tap')
        self.assertEqual(at(301),'waiting')  # a new Send gets its own hour
        self.assertEqual(at(304,lambda *_:{'message_id':'accepted'}),'sent')

    def test_a_refused_recipient_is_named_on_the_to_do(self):
        self.ready();self.confirm()
        self.app().action_step(self.transport(send=lambda *_:{'rejected':550,'refused':['recipient@example.com']}))
        self.assertEqual((self.action_job()['status'],self.action_job()['error']),
                         ('failed','Last attempt failed: your mail server refused recipient@example.com. Nothing was sent; change the recipients or try again.'))

    def test_the_message_id_a_send_goes_out_with_is_on_the_job_before_it_goes(self):
        self.ready();self.confirm()
        class Outlook(n.EmailTransport):
            def preflight(self,action,**_):pass
            def send(self,action,job,keep_id=None):keep_id('<own@outlook.test>');raise TimeoutError
            def reconcile(self,action,job):return {'message_id':'found'} if job['rfc_message_id']=='<own@outlook.test>' else {}
        transport=n.ActionTransport(Outlook({},None,None),None)
        self.assertEqual(self.app().action_step(transport),'uncertain')
        with self.store.connect() as db:db.execute('UPDATE action_jobs SET retry_at=NULL')
        self.app().action_step(transport)
        self.assertEqual((self.action_job()['status'],self.action_job()['message_id']),('sent','found'))

    def test_gmail_wake_respects_a_reply_or_owner_move(self):
        config={'accounts':[{'id':'work','email':'owner@example.com','client':'existing'}],'gog':'gog'}
        gmail=n.ThreadSnooze(config,lambda *_:'secret',None);writes=[]
        gmail.label=lambda account:'Label_9'
        gmail.write=lambda account,method,params,body:writes.append(body)
        for labels,expected in [({'Label_9'},{'addLabelIds':['INBOX','UNREAD'],'removeLabelIds':['Label_9']}),
                                ({'Label_9','INBOX'},{'addLabelIds':[],'removeLabelIds':['Label_9']}),(set(),None)]:
            writes.clear();gmail.thread_labels=lambda account,thread,labels=labels:labels
            self.assertEqual(gmail.wake('work','t1'),'returned');self.assertEqual(writes[-1] if writes else None,expected)
        gmail.allowed=lambda account:True
        gmail.thread=lambda *_:{'messages':[{'id':'sent1','labelIds':['SENT'],'internalDate':'100'}]}
        self.assertEqual(gmail.snooze('work','t1','sent1'),'snoozed');self.assertEqual(writes[-1],{'addLabelIds':['Label_9'],'removeLabelIds':['INBOX']})
        gmail.allowed=lambda account:False;writes.clear()
        self.assertEqual(gmail.snooze('work','t1','sent1'),'no_permission');self.assertEqual(writes,[])

    def test_gmail_inbox_choices_use_existing_permission_and_preserve_new_replies(self):
        gmail = n.ThreadSnooze({'accounts': [{'id': 'work'}]}, None, None)
        writes = []
        gmail.write = lambda account, method, params, body: writes.append(body)
        gmail.label = lambda account: 'Label_9'
        gmail.allowed = lambda account: False
        self.assertEqual(gmail.inbox_move('work', 't1', 'seen', 'done'), 'no_permission')
        self.assertEqual(writes, [])
        gmail.allowed = lambda account: True
        messages = [{'id': 'seen', 'internalDate': '100', 'labelIds': ['INBOX']}]
        gmail.thread = lambda *_: {'messages': messages}
        self.assertEqual(gmail.inbox_move('work', 't1', 'seen', 'snoozed'), 'snoozed')
        self.assertEqual(writes.pop(), {'addLabelIds': ['Label_9'], 'removeLabelIds': ['INBOX']})
        self.assertEqual(gmail.inbox_move('work', 't1', 'seen', 'done'), 'archived')
        self.assertEqual(writes.pop(), {'addLabelIds': [], 'removeLabelIds': ['INBOX']})
        messages.append({'id': 'new', 'internalDate': '110', 'labelIds': ['INBOX']})
        self.assertEqual(gmail.inbox_move('work', 't1', 'seen', 'done'), 'returned')
        self.assertEqual(writes, [])


class EmailFormat(unittest.TestCase):
    config={'accounts':[{'id':'work','email':'owner@example.com','service':'gmail','transport':'gog','client':'existing'}]}
    def email(self,**extra):
        return n.validate({'kind':'email','account_id':'work','to':['r@example.com'],'subject':'S',
                           'body':'Hi Anna,\n\nBook [a slot](https://example.com/book).\n\nCheers,\nAlex',**extra},self.config,['work'])
    def parts(self,action,signature):
        import email,email.policy
        message=email.message_from_bytes(n.mime_bytes(action,{'rfc_message_id':'<id@x>'},signature),policy=email.policy.default)
        return {p.get_content_type():p.get_content().replace('\r\n','\n') for p in message.walk() if p.get_content_maintype()=='text'}
    def test_blank_line_before_name_and_signature_on_by_default(self):
        action=self.email()
        self.assertTrue(action['body'].endswith('Cheers,\n\nAlex'));self.assertTrue(action['signature'])
        self.assertTrue(n.email_preview(action).endswith('Alex\n\n+ your signature'))
        self.assertEqual(self.email(body='Cheers,\n\nAlex')['body'],'Cheers,\n\nAlex')
        self.assertEqual(self.email(body='Thanks, see you.\nAnyway this is long')['body'],'Thanks, see you.\nAnyway this is long')
        with self.assertRaises(ValueError):self.email(signature='yes')
    def test_html_links_behind_text_then_blank_line_and_real_signature(self):
        parts=self.parts(self.email(),'<div dir="ltr">Alex Owner<div><a href="https://example.com">example.com</a></div></div>')
        html,text=parts['text/html'],parts['text/plain']
        self.assertIn('<a href="https://example.com/book">a slot</a>',html);self.assertNotIn('](',html)
        self.assertIn('<div>Alex</div>\n<br>\n<div class="gmail_signature"><div dir="ltr">Alex Owner',html)
        self.assertIn('a slot (https://example.com/book)',text);self.assertIn('Alex\n\nAlex Owner\nexample.com',text)
        self.assertNotIn('<b>',text)
    def test_no_signature_when_turned_off_or_on_old_approved_drafts(self):
        action=self.email(signature=False)
        self.assertNotIn('gmail_signature',self.parts(action,'<b>sig</b>')['text/html'])
        old={k:v for k,v in self.email().items() if k!='signature'}
        self.assertNotIn('sig',self.parts(old,'<b>sig</b>')['text/plain'])
    def test_preflight_loads_signature_read_only_and_blocks_on_failure(self):
        calls=[]
        def read(config,account,api,version,method,params,scope):
            calls.append((method,scope))
            if method.endswith('getProfile'):return {'emailAddress':'owner@example.com'}
            return {'signature':'<b>Sig</b>'}
        auth=json.dumps({'accounts':[{'email':'owner@example.com','client':'existing','scopes':['https://www.googleapis.com/auth/gmail.send']}]})
        transport=n.EmailTransport({**self.config,'gog':'gog'},lambda *_:'secret',read)
        with patch.object(n.subprocess,'run',return_value=subprocess.CompletedProcess([],0,auth,'')):transport.preflight(self.email())
        self.assertEqual(calls[-1],('gmail.users.settings.sendAs.get','https://www.googleapis.com/auth/gmail.readonly'))
        self.assertEqual(transport.signatures,{'owner@example.com':'<b>Sig</b>'})
        def broken(*args):
            if args[4].endswith('getProfile'):return {'emailAddress':'owner@example.com'}
            raise RuntimeError('down')
        transport=n.EmailTransport({**self.config,'gog':'gog'},lambda *_:'secret',broken)
        with patch.object(n.subprocess,'run',return_value=subprocess.CompletedProcess([],0,auth,'')):
            with self.assertRaisesRegex(ValueError,'Nothing was sent'):transport.preflight(self.email())

if __name__=='__main__':unittest.main()


class CardDraft(unittest.TestCase):
    """Telegram shows the draft on the card, so Send there sends exactly what the owner read."""
    setUp=ux.UX.setUp
    row=ux.UX.row
    decide=ux.UX.decide
    app=NextActions.app
    draft=NextActions.draft
    ready=NextActions.ready
    CONFIG={'dashboard_host':'machine.example','dashboard_path':'/','telegram_owner':'owner'}

    def send(self):
        with patch_everywhere(machine_delivery_telegram,'telegram_request',side_effect=lambda config,args:args):
            return machine_delivery_telegram.telegram(self.CONFIG,self.row(),'send')

    def buttons(self,payload):
        return [(b['label'],b['action'].get('value') or b['action'].get('url')) for block in payload['presentation']['blocks'] for b in block['buttons']]

    def test_card_shows_the_draft_and_send_confirms_that_revision(self):
        revision=self.ready(cc=['cc@example.com'],body='Hi Ada,\n\nThanks! See you on the 3rd.')['revision']
        payload=self.send()
        for text in ('To: recipient@example\\.com','Cc: cc@example\\.com','Subject: Verified subject','Thanks\\! See you on the 3rd\\.'):
            self.assertIn(text,payload['message'])
        self.assertEqual(self.buttons(payload)[:2],[('Send',f'assistant:{self.sid}:confirm_{revision}'),
                         ('Edit',f'https://machine.example/#send={self.sid}&revision={revision}&edit=1')])
        self.assertNotIn('card_send',self.row())  # a plugin from before 2026-12-23 would put a Send at once under any text with it
        with self.store.connect() as db:self.assertEqual(db.execute('SELECT count(*) FROM action_jobs').fetchone()[0],0)

    def test_a_trimmed_draft_opens_the_review_first(self):
        revision=self.ready(body='Long line. '*600)['revision']
        payload=self.send()
        self.assertIn('Full draft in the dashboard\\.',payload['message']);self.assertLess(len(payload['message']),4096)
        self.assertEqual(self.buttons(payload)[0],('Send',f'assistant:{self.sid}:send_{revision}'))
        self.assertNotIn('card_send',self.row())

    def test_multibyte_and_markdown_heavy_drafts_do_not_overflow_the_card(self):
        for text in ('😀' * 2300, '*_' * 1150):
            revision = self.ready(body=text)['revision']
            payload = self.send()
            self.assertLess(len(payload['message'].encode('utf-16-le')) // 2, 4096)
            self.assertEqual(self.buttons(payload)[0], ('Send', f'assistant:{self.sid}:send_{revision}'))
            self.assertNotIn('card_send', self.row())

    def test_long_feedback_shares_the_draft_budget(self):
        self.ready(body='*_' * 1150)
        row = {**self.row(), 'requested_feedback': '*_' * 250}
        with patch_everywhere(machine_delivery_telegram, 'telegram_request', side_effect=lambda config, args: args):
            payload = machine_delivery_telegram.telegram(self.CONFIG, row, 'send')
        self.assertLess(len(payload['message'].encode('utf-16-le')) // 2, 4096)

    def test_a_recipient_still_to_choose_keeps_the_review(self):
        revision=self.ready()['revision'];row=self.row()
        row['next_actions']=[{**row['next_actions'][0],'to':[],'to_options':['a@example.com','b@example.com']}]  # set by the service
        with patch_everywhere(machine_delivery_telegram,'telegram_request',side_effect=lambda config,args:args):
            payload=machine_delivery_telegram.telegram(self.CONFIG,row,'send')
        self.assertNotIn('**Draft**',payload['message'])
        self.assertEqual(self.buttons(payload)[0],('Send',f'assistant:{self.sid}:send_{revision}'))

    def test_an_older_card_send_after_the_draft_changed_sends_nothing(self):
        old=self.ready()['revision'];self.ready(body='A newer draft.')
        with self.assertRaises(ValueError):
            self.app().action('confirm_action',{'suggestion_id':self.sid,'revision':old,'approval_id':'telegram:1'},owner_dashboard=True)
        with self.store.connect() as db:self.assertEqual(db.execute('SELECT count(*) FROM action_jobs').fetchone()[0],0)

    def edited(self,fails=False):
        """The app edits the to-do's Telegram message (100) to what the to-do says now."""
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET status='sent',message_id='100',needs_edit=1,edit_retry_at=NULL WHERE suggestion_id=?",(self.sid,))
        with patch_everywhere(machine_delivery_telegram,'telegram_request',side_effect=ValueError('Delivery not confirmed') if fails else lambda config,args:{'messageId':'100'}), \
                patch.object(machine_delivery_deliver,'in_hours',return_value=False):
            machine_delivery_deliver.deliver_one(self.store,self.CONFIG)

    def tap(self,revision,at='1',**more):
        return self.app().action('confirm_action',{'suggestion_id':self.sid,'revision':revision,'approval_id':'telegram:'+at,**more})

    def test_telegram_sends_only_the_draft_its_message_shows(self):
        shown=self.ready()['revision'];self.edited()
        newer=self.ready(body='A newer draft.')['revision'];self.assertNotEqual(shown,newer)
        with self.assertRaisesRegex(ValueError,'earlier version of the draft'):self.tap(newer,message_id='100',review=False)
        self.edited(fails=True)
        with self.assertRaisesRegex(ValueError,'earlier version of the draft'):self.tap(newer,message_id='100',review=False)
        with self.store.connect() as db:self.assertEqual(db.execute('SELECT count(*) FROM action_jobs').fetchone()[0],0)
        self.app().action('refresh_card',{'suggestion_id':self.sid})  # the plugin asks for the edit: now, not after the wait of the one that failed
        with self.store.connect() as db:self.assertEqual(tuple(db.execute('SELECT needs_edit,edit_retry_at FROM deliveries').fetchone()),(1,None))
        self.edited()  # now it shows the newer one
        self.assertEqual(self.tap(newer,message_id='100',review=False)['status'],'queued')

    def test_an_earlier_copy_in_telegram_sends_only_what_it_shows(self):
        self.ready();self.edited();newer=self.ready(body='A newer draft.')['revision']
        with self.store.connect() as db:  # a reminder with the newer draft, as deliver_one keeps it
            db.execute("UPDATE deliveries SET message_id='200',previous_message_ids='[\"100\"]',needs_edit=0 WHERE suggestion_id=?",(self.sid,))
            machine_delivery_deliver.keep_shown(db,self.CONFIG,self.row(),'200')
        with self.assertRaisesRegex(ValueError,'earlier version of the draft'):self.tap(newer,message_id='100',review=False)
        self.assertEqual(self.tap(newer,message_id='200',review=False)['status'],'queued')

    def test_a_draft_reviewed_in_telegram_goes_out_while_the_message_waits_for_its_edit(self):
        self.ready();self.edited();newer=self.ready(body='A newer draft.')['revision']
        self.assertEqual(self.tap(newer,message_id='100',review=True)['status'],'queued')

    def test_a_next_step_without_a_draft_starts_from_telegram(self):
        self.ready();self.edited()
        step={'kind':'prepare','label':'Look further','instructions':'Check the exact mapping','revision':'fedcba654321'}
        with self.store.connect() as db:db.execute('UPDATE suggestions SET next_action=? WHERE id=?',(json.dumps(step),self.sid))
        self.assertEqual(self.tap(step['revision'],message_id='100',review=False)['status'],'queued')

    def test_an_edit_while_telegram_is_off_changes_nothing_of_what_the_message_shows(self):
        shown=self.ready()['revision'];self.edited();self.ready(body='A newer draft.')
        with self.store.connect() as db:db.execute('UPDATE deliveries SET needs_edit=1')
        with patch.object(machine_delivery_deliver,'in_hours',return_value=False):
            machine_delivery_deliver.deliver_one(self.store,{**self.CONFIG,'telegram_enabled':False,'telegram_owner':''})
        with self.store.connect() as db:row=db.execute('SELECT needs_edit,shown_drafts FROM deliveries').fetchone()
        self.assertEqual((row['needs_edit'],json.loads(row['shown_drafts'])),(0,{'100':shown}))

    def test_without_the_dashboards_address_send_opens_the_review(self):
        revision=self.ready()['revision'];config={'telegram_owner':'owner'}
        with patch_everywhere(machine_delivery_telegram,'telegram_request',side_effect=lambda config,args:args):
            payload=machine_delivery_telegram.telegram(config,self.row(),'send')
        self.assertNotIn('Verified subject',payload['message'])
        self.assertEqual(self.buttons(payload)[0],('Send',f'assistant:{self.sid}:send_{revision}'))

    def test_a_telegram_message_from_before_the_shown_draft_was_kept(self):
        revision=self.ready()['revision']
        with self.store.connect() as db:db.execute("UPDATE deliveries SET status='sent',message_id='100',needs_edit=1 WHERE suggestion_id=?",(self.sid,))
        with self.assertRaisesRegex(ValueError,'earlier version of the draft'):self.tap(revision,message_id='100',review=False)
        with self.store.connect() as db:db.execute('UPDATE deliveries SET needs_edit=0 WHERE suggestion_id=?',(self.sid,))
        self.assertEqual(self.tap(revision,message_id='100',review=False)['status'],'queued')

    def test_sent_card_says_to_whom_and_when(self):
        self.ready();action=self.row()['next_action']
        self.app().action('confirm_action',{'suggestion_id':self.sid,'revision':action['revision'],'approval_id':'telegram:1'},owner_dashboard=True)
        self.app().action_step(NextActions.transport(self,send=lambda *_:{'message_id':'sent'}))
        self.assertRegex(machine_cards.card(self.row()),r'✓ Email sent to recipient@example\.com at \d\d:\d\d\.')
        self.assertNotIn('**Draft**',self.send()['message'])
