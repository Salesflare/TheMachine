import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Settings, Account: the first tab on a Machine linked to a control plane account. Hosted, the control plane answers on
// the dashboard's own host (/_machine/account, the owner's sign-in there) and each button is a POST to
// /_machine/account-hop in this same tab, which opens that part of the account signed in, as a focused step that leads
// back here (a hosted Machine has no account dashboard besides this tab). Self-hosted and paired, this
// Machine asks (api/account) and the buttons are links. Sign out stays (hosted). Not linked: no Account tab, and General
// keeps "Join the Network". Self-hosted and paired, Unpair this Machine is the first quiet way out (ai_unpair; it was a
// section of its own in Settings, Apps). Hosted, the address, sign-in and export change right here
// (settings-account-security.js, the control plane's /_machine/username and /_machine/security on this host): Manage
// lists the passkeys, the app's sign-ins and the phones; adding a passkey and new recovery codes stay a hop. Made-up
// data only. Set SHOTS=<dir> for screenshots.
const dashboard=await dashboardPage();
// The page's clock is pinned: dates read as "Today"/"Tomorrow" when near, and with the year when not this one, so the
// invoice on Fri, Nov 20 read "Tomorrow" when the suite ran on Nov 19 from the real clock
const NOW=new Date('2026-11-10T12:00:00Z');
const hours={days:[0,1,2,3,4],start:'08:00',end:'18:00',morning:'09:00',digest_at:'08:30',timezone:'UTC'};
const CP='https://account.example';
const hostedSummary={email:'alex@example.org',hop:true,
 plan:{name:'Standard',price:'€10 a month, excl. VAT, early adopter price (was €25)',status:'active',status_text:'Active',trial_end:null,cancel_at:null},
 next_invoice:{date:'2026-11-20',amount:'€10, excl. VAT'},
 server:{size:'4 GB memory',region:'Europe, the Netherlands',status:'Running'},
 connections:[{service:'Google',email:'alex@example.org'},{service:'Microsoft',email:'alex@work.example'}],
 fleets:[{name:'Example Co',kind:'work',role:'owner',people:4,seats:3}],
 actions:['account','fleet','plan','portal','cancel','connections','overview','username','security','data','delete','support','friends'],
 name:'alex.themachine.example',security:{recovery:9,passkeys:2,phones:1},friends:{on:true,waiting:1},export:{ready:false,until:null},
 links:{account:CP+'/account',fleet:CP+'/account?tab=fleet',plan:CP+'/account?tab=overview#status',portal:CP+'/account?tab=billing',cancel:CP+'/account/cancel',connections:CP+'/setup#sources'}};
// Its billing lines: a payment that failed (Pay now, a hop), a plan that ends (Keep plan, right here: /_machine/billing),
// last night's backup and the email sign-in data (a hop that downloads it)
const billingSummary={...hostedSummary,next_invoice:null,plan:{...hostedSummary.plan,status:'past_due',status_text:'Payment overdue',cancel_at:'2026-11-30',resumable:true},
 overdue:{since:'2026-11-05',pause:'2026-11-19',wipe:'2026-12-19'},backup:{last:'2026-11-10T02:10:00Z'},trial:null,
 actions:[...hostedSummary.actions.filter(a=>a!=='cancel'),'pay','signin_data']};
const APP='https://app.themachine.computer';
const pairedSummary={on:true,email:'sam@example.org',hop:false,plan:null,next_invoice:null,server:null,connections:[],
 fleets:[{name:'Family',kind:'family',role:'member',people:3}],actions:['account','fleet','security','friends','delete','network'],
 security:{recovery:10,passkeys:1,phones:0},friends:{on:true,waiting:2},username:'sam-k',
 network:{on:true,status:'active',until:null,price:'€4/month, excl. VAT'},
 links:{account:APP+'/account',fleet:APP+'/account?tab=fleet&focus=1',security:APP+'/account?tab=security&focus=1',
  friends:APP+'/account?tab=friends&focus=1',delete:APP+'/account?tab=data&focus=1#wipe',network:APP+'/account?tab=billing&focus=1#network-sub'}};
let mode='hosted',fail=false,kept=false;const hops=[],posts=[],asked=[],actions=[],changes=[],billing=[];
const keysStart=()=>({passkeys:[{id:'cred-a',name:'MacBook',device:null,added:'2026-10-01',used:'2026-11-09'},{id:'cred-b',name:'iCloud Keychain',device:'iPhone',added:'2026-10-20',used:null}],
 sessions:[{id:'0123456789abcdef',kind:'phone',name:'iPhone',since:'2026-11-02'},{id:'fedcba9876543210',kind:'computer',name:'macOS',since:'2026-11-05'}],
 phones:[{id:'ap_0123456789abcdef',name:'Work iPhone',added:'2026-11-02'}],authenticator:false,session_days:30});
let sec=keysStart(),user={name:'alex',address:'alex.themachine.example',moving_to:null,domain:'themachine.example',wait:null};
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');
 if(url.pathname==='/_machine/logout'){posts.push(req.method);res.writeHead(303,{Location:'/bye'});res.end();return}
 if(url.pathname==='/_machine/account-hop'){let body='';for await(const c of req)body+=c;hops.push([req.method,body]);res.setHeader('Content-Type','text/html');res.end('<p>Account page</p>');return}
 if(url.pathname.startsWith('/brand/')){res.setHeader('Content-Type','image/png');res.end(await readFile(new URL('../brand/app-icon-192.png',import.meta.url)));return}  // as the app serves them (assistant.BRAND_ASSETS)
 if(url.pathname==='/bye'){res.setHeader('Content-Type','text/html');res.end('<p>Signed out</p>');return}
 res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 // Sign-in and the address, as the control plane answers them on this host (cloud/web/machine_security.py)
 if(url.pathname==='/_machine/security'||url.pathname==='/_machine/username'){let body='';for await(const c of req)body+=c;const b=body?JSON.parse(body):null;
  if(b)changes.push([url.pathname.slice(10),b,req.headers.origin||null]);
  if(url.pathname==='/_machine/username'){if(b?.name==='taken'){res.writeHead(400);res.end(JSON.stringify({error:'That name is taken.',...user}));return}
   if(b)user={...user,name:b.name,moving_to:b.name+'.themachine.example'};res.end(JSON.stringify(user));return}
  if(b?.action==='remove'&&sec.passkeys.length===1){res.writeHead(409);res.end(JSON.stringify({error:'Add another passkey first, then remove this one.'}));return}
  if(b?.action==='rename')sec.passkeys=sec.passkeys.map(k=>k.id===b.id?{...k,name:b.name}:k);
  if(b?.action==='remove')sec.passkeys=sec.passkeys.filter(k=>k.id!==b.id);
  if(b?.action==='signout')sec.sessions=sec.sessions.filter(x=>x.id!==b.id);
  if(b?.action==='phone_remove')sec.phones=sec.phones.filter(x=>x.id!==b.id);
  res.end(JSON.stringify(sec));return}
 if(url.pathname==='/_machine/account'){asked.push('cp');if(fail){res.writeHead(401);res.end('{"error":"signed out"}');return}res.end(JSON.stringify(mode==='billing'?(kept?{...billingSummary,plan:{...billingSummary.plan,cancel_at:null,resumable:false}}:billingSummary):hostedSummary));return}
 if(url.pathname==='/_machine/billing'){let body='';for await(const c of req)body+=c;billing.push([req.method,req.headers['content-type'],body]);kept=true;
  res.end(JSON.stringify({...billingSummary,plan:{...billingSummary.plan,cancel_at:null,resumable:false}}));return}
 if(url.pathname==='/api/action'){let body='';for await(const c of req)body+=c;const {action}=JSON.parse(body);actions.push(action);
  if(action==='ai_unpair')mode='none';res.end(JSON.stringify({connections:[],areas:['work'],reach:{hosted:false,paired:false}}));return}
 if(url.pathname==='/api/account'){asked.push('machine');res.end(JSON.stringify(mode==='paired'?pairedSummary:{on:false}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],hours,
  skills:{skills:[],waiting:0,targets:[],folder:'skills/the-machine'},model_usage:[],model_status:{model:'openai/example-model',provider:'openai',windows:[],checked_at:NOW.toISOString()},
  signatures:[{account_id:'mail',email:'alex@example.org',service:'gmail',html:'<b>Alex</b>',source:'detected',saveable:true}],
  ...(mode==='hosted'||mode==='billing'?{manage_url:CP+'/setup',account_url:CP+'/account'}:{}),...(mode==='paired'?{fleet:{on:true,waiting:0},account_url:'https://app.themachine.computer/account'}:{})}));return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const errors=[];let browser;
const text=(page,sel)=>page.locator(sel).innerText();
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const width of [390,1440])for(const scheme of ['light','dark']){
  mode='hosted';fail=false;
  const context=await browser.newContext({viewport:{width,height:900},colorScheme:scheme});await context.clock.setFixedTime(NOW);const page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(base);await page.locator('#updated',{hasText:/\d/}).waitFor({state:'attached'});
  await navClick(page.locator('#open-settings'));await page.locator('#acct-list [data-acct-go="plan"]').waitFor();
  // A normal tab, the first one, and open by default
  assert.deepEqual((await page.locator('#settings-tabs>:not([hidden])').allInnerTexts())[0],'Account');
  assert.equal(await page.locator('#settings-tabs [aria-selected="true"]').innerText(),'Account');
  assert.equal(await page.locator('#settings-tabs a').count(),0);  // no link out any more
  assert.equal(await text(page,'#acct-email'),'alex@example.org');
  const list=await text(page,'#acct-list');
  for(const bit of ['Standard','Active','€10 a month, excl. VAT, early adopter price (was €25)','Next invoice','Fri, Nov 20','€10, excl. VAT','4 GB memory · Europe, the Netherlands','Google: alex@example.org','Microsoft: alex@work.example','Example Co','Owner · 4 people · 3 seats',
   'alex.themachine.example','1 friend request waiting','Two-factor on · 9 recovery codes left · 2 passkeys · 1 phone signed in','Export everything to run it on your own computer.'])
   assert.ok(list.includes(bit),bit);
  assert.ok(!/—/.test(list));
  // Every part of the account is here, each change a POST to the hop in this same tab (a focused step that comes back);
  // no Open account: there is no account dashboard to open. Sign out stays
  const forms=await page.locator(':is(#settings-acct,#settings-acct-end) form[action="/_machine/account-hop"]').evaluateAll(fs=>fs.map(f=>[f.method,f.target,f.querySelector('[name=to]').value]));
  assert.deepEqual(forms.map(f=>f[2]).sort(),['cancel','connections','delete','fleet','friends','overview','plan','portal']);
  // The address, sign-in and export change here: buttons that open their part, no hop
  assert.deepEqual(await page.locator('#acct-list [data-acct-in]').evaluateAll(bs=>bs.map(b=>[b.dataset.acctIn,b.innerText])),[['username','Change'],['security','Manage'],['data','Export']]);
  assert.ok(forms.every(f=>f[0]==='post'&&f[1]===''));
  assert.equal(await page.locator('#settings-acct [data-acct-go="account"]').count(),0);
  assert.equal(await page.locator('#settings-acct form[action="/_machine/logout"]').count(),1);
  // Sign out at the account's head; Cancel and Delete are quiet text links at the very end of the tab, after Your
  // addresses: easy to find, not equal-weight buttons. Reporting a problem is Help's, not here
  assert.equal(await page.locator('#acct-out form[action="/_machine/logout"]').count(),1);
  assert.equal(await page.locator('#acct-danger .acct-quiet[data-acct-go="cancel"]').count(),1);
  assert.equal(await page.locator('#acct-danger .acct-quiet[data-acct-go="delete"]').count(),1);
  assert.equal(await page.locator('#settings [data-acct-unpair]').count(),0);  // a hosted Machine stays on the account
  assert.equal(await page.locator('#settings-acct-end').isVisible(),true);
  assert.equal(await page.evaluate(()=>[...document.querySelectorAll('#settings>:not([hidden])')].filter(x=>x.dataset.stab==='account').at(-1).id),'settings-acct-end');
  assert.equal(await page.locator('#settings [data-acct-report]').count(),0);
  // No Security tab here: this Machine sends no security levels, and support access shows only while it's on
  assert.deepEqual((await page.locator('#settings-tabs>:not([hidden])').allInnerTexts()),['Account','General','Activity','Notifications','Writing','Apps','Model']);
  assert.equal(await page.locator('#settings-account-block').isHidden(),true);  // General no longer says "on your account page"
  const fits=await page.evaluate(()=>{const r=document.querySelector('#acct-list').getBoundingClientRect();
   return document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll(':is(#settings-acct,#settings-acct-end) :is(button,a)')].every(b=>{const x=b.getBoundingClientRect();return x.right<=innerWidth&&x.left>=0})});
  assert.equal(fits,true);
  if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/account-hosted-${width}-${scheme}.png`,fullPage:true});
  // Manage: the passkeys, the app's sign-ins and the phones, each with its own change; adding a passkey and new
  // recovery codes stay on the account's page (a hop, as text links)
  sec=keysStart();await page.locator('#acct-list [data-acct-in="security"]').click();await page.locator('#acct-list .acct-body .acct-item').first().waitFor();
  const body=await text(page,'#acct-list .acct-body');
  for(const bit of ['Passkeys','MacBook','Added Thu, Oct 1 · Last used Yesterday','iCloud Keychain','Added Tue, Oct 20 · iPhone','Signed in to the app','Computer (macOS)','Phones with notifications','Work iPhone','Add a passkey','New recovery codes'])
   assert.ok(body.includes(bit),bit+' in '+body);
  assert.equal(await page.locator('#acct-list [data-acct-in="security"]').innerText(),'Done');
  assert.deepEqual(await page.locator('#acct-list .acct-body form[action="/_machine/account-hop"] [name=to]').evaluateAll(xs=>xs.map(x=>x.value)),['security','security']);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('#acct-list .acct-body :is(button,a,input)')].every(b=>{const x=b.getBoundingClientRect();return x.right<=innerWidth&&x.left>=0})),`${width}: Manage fits`);
  if(process.env.SHOTS)await page.locator('#settings-acct').screenshot({path:`${process.env.SHOTS}/account-signin-${width}-${scheme}.png`});
  await page.locator('[data-sec="rename:cred-a"]').click();await page.locator('[data-sec-rename] input').fill('Desk MacBook');await page.locator('[data-sec-rename] button.head-link').click();
  await page.locator('#acct-list .acct-body',{hasText:'Desk MacBook'}).waitFor();
  page.once('dialog',d=>{assert.equal(d.message(),'Remove this passkey? It stops working here.');d.accept()});await page.locator('[data-sec="remove:cred-b"]').click();
  await page.locator('#acct-list .acct-body:not(:has-text("iCloud Keychain"))').waitFor();
  page.once('dialog',d=>d.accept());await page.locator('[data-sec="remove:cred-a"]').click();
  await page.locator('#acct-list .acct-error',{hasText:'Add another passkey first, then remove this one.'}).waitFor();
  page.once('dialog',d=>{assert.equal(d.message(),'Sign out of the app on this device?');d.accept()});await page.locator('[data-sec="signout:fedcba9876543210"]').click();
  await page.locator('#acct-list .acct-body:not(:has-text("Computer (macOS)"))').waitFor();
  page.once('dialog',d=>d.dismiss());await page.locator('[data-sec="phone_remove:ap_0123456789abcdef"]').click();
  assert.ok((await text(page,'#acct-list .acct-body')).includes('Work iPhone'),'nothing without OK');
  assert.deepEqual(changes.filter(c=>c[0]==='security').slice(-4).map(c=>c[1].action),['rename','remove','remove','signout']);
  assert.ok(changes.every(c=>c[2]===base));
  if(process.env.SHOTS&&width===390)await page.locator('#settings-acct').screenshot({path:`${process.env.SHOTS}/account-signin-changed-${width}-${scheme}.png`});
  await page.locator('#acct-list [data-acct-in="security"]').click();assert.equal(await page.locator('#acct-list .acct-body').count(),0);
  // Change: the name before the Machines' domain; why not, from the control plane; then where it moves
  user={name:'alex',address:'alex.themachine.example',moving_to:null,domain:'themachine.example',wait:null};
  await page.locator('#acct-list [data-acct-in="username"]').click();await page.locator('[data-acct-name] input').waitFor();
  assert.equal(await page.locator('[data-acct-name] input').inputValue(),'alex');
  assert.ok((await text(page,'#acct-list .acct-body')).includes('Your old address forwards for 30 days.'));
  if(process.env.SHOTS)await page.locator('#settings-acct').screenshot({path:`${process.env.SHOTS}/account-address-${width}-${scheme}.png`});
  await page.locator('[data-acct-name] input').fill('taken');await page.locator('[data-acct-name] button').click();
  await page.locator('#acct-list .acct-error',{hasText:'That name is taken.'}).waitFor();
  assert.equal(await page.locator('[data-acct-name] input').inputValue(),'taken','what was typed stays, to change it');
  await page.locator('[data-acct-name] input').fill('Robin');await page.locator('[data-acct-name] button').click();
  await page.locator('#acct-list .acct-body',{hasText:'Moving to robin.themachine.example in a minute or so.'}).waitFor();
  assert.deepEqual(changes.filter(c=>c[0]==='username').at(-1)[1],{name:'robin'});
  await page.locator('#acct-list [data-acct-in="username"]').click();
  // Export: General's Export, where Everything packs on the owner's server
  await page.locator('#acct-list [data-acct-in="data"]').click();await page.locator('#settings-tabs [aria-selected="true"]',{hasText:'General'}).waitFor();
  await page.locator('#settings-tabs [data-settings-tab="account"]').click();
  if(width===390&&scheme==='light'){
   await Promise.all([page.waitForURL(base+'/_machine/account-hop'),page.locator('#acct-list [data-acct-go="portal"]').click()]);
   assert.equal(hops.at(-1)[0],'POST');assert.equal(hops.at(-1)[1],'to=portal');
   await page.goto(base);await navClick(page.locator('#open-settings'));await page.locator('#acct-list [data-acct-go="plan"]').waitFor();
   // Read once a minute, not on every look
   const before=asked.length;await page.locator('#settings-tabs [data-settings-tab="general"]').click();await page.locator('#settings-tabs [data-settings-tab="account"]').click();
   assert.equal(asked.length,before);
   await page.locator('#settings-acct form[action="/_machine/logout"] button').click();await page.waitForURL(base+'/bye');assert.deepEqual(posts,['POST']);
   // Signed out at the control plane: a short note and the account link, nothing broken
   fail=true;await page.goto(base);await navClick(page.locator('#open-settings'));await page.locator('#acct-list',{hasText:'Can’t reach your account'}).waitFor();
   assert.equal(await page.locator('#acct-foot a[href="https://account.example/account"]').count(),0);  // no account dashboard to send them to
   // Self-hosted and paired: this Machine asks, links instead of hops, no Sign out
   mode='paired';fail=false;await page.goto('about:blank');await page.goto(base+'/#settings/account');await page.locator('#acct-list',{hasText:'Family'}).waitFor();
   assert.equal(asked.at(-1),'machine');
   assert.equal(await page.locator(':is(#settings-acct,#settings-acct-end) form[action="/_machine/account-hop"]').count(),0);
   // The account's own parts too (counts only), each a link to that part of the account, a focused step there
   assert.deepEqual(await page.locator('#settings-acct a[data-acct-go]').evaluateAll(as=>as.map(a=>[a.dataset.acctGo,a.getAttribute('href'),a.target])),
    [['network',APP+'/account?tab=billing&focus=1#network-sub','_blank'],['fleet',APP+'/account?tab=fleet&focus=1','_blank'],['friends',APP+'/account?tab=friends&focus=1','_blank'],
     ['security',APP+'/account?tab=security&focus=1','_blank'],['account',APP+'/account','_blank']]);
   // Network for Friends (an older paid one): its state in short; stopping it and the card are on the account's Billing part
   assert.ok((await text(page,'#acct-list')).includes('Network for Friends\n€4/month, excl. VAT · The Network is free now, so you can stop this'));
   pairedSummary.network={on:true,status:'past_due',until:'2026-11-30',price:'€4/month, excl. VAT'};
   await page.goto('about:blank');await page.goto(base+'/#settings/account');await page.locator('#acct-list',{hasText:'Stops on'}).waitFor();
   assert.ok((await text(page,'#acct-list')).includes('Payment is being retried · Stops on Mon, Nov 30'));
   pairedSummary.network={on:true,status:'active',until:null,price:'€4/month, excl. VAT'};
   assert.equal(await page.locator('#settings-acct form[action="/_machine/logout"]').count(),0);
   const paired=await text(page,'#acct-list');
   for(const bit of ['Member · 3 people','Username','sam-k','2 friend requests waiting','Two-factor on · 10 recovery codes left · 1 passkey'])
    assert.ok(paired.includes(bit),bit);
   assert.ok(!/Address|Your data|phone signed in/.test(paired));
   // No recovery codes (sign-up no longer makes them): no "0 recovery codes left", the rest of the line stays
   pairedSummary.security.recovery=0;
   await page.goto('about:blank');await page.goto(base+'/#settings/account');await page.locator('#acct-list',{hasText:'Family'}).waitFor();
   const none=await text(page,'#acct-list');
   assert.ok(none.includes('Two-factor on · 1 passkey'),none);assert.ok(!/recovery code/.test(none),none);
   pairedSummary.security.recovery=10;
   // Delete account is the quiet way out at the very end, a link too (the Machine on this computer stays)
   assert.deepEqual(await page.locator('#acct-danger a[data-acct-go]').evaluateAll(as=>as.map(a=>[a.dataset.acctGo,a.getAttribute('href'),a.target])),
    [['delete',APP+'/account?tab=data&focus=1#wipe','_blank']]);
   // Unpair this Machine: the first quiet way out, a button here (it works without the account); asks first, then the
   // Machine is off the account and General offers Join the Network again
   assert.deepEqual(await page.locator('#acct-danger>*').evaluateAll(xs=>xs.map(x=>x.dataset.acctUnpair!==undefined?'unpair':x.dataset.acctGo)),['unpair','delete']);
   const unpair=page.locator('#acct-danger button.acct-quiet[data-acct-unpair]');assert.equal(await unpair.innerText(),'Unpair this Machine');
   page.once('dialog',d=>d.dismiss());await unpair.click();await page.waitForTimeout(100);assert.ok(!actions.includes('ai_unpair'),'nothing without OK');
   page.once('dialog',d=>{assert.match(d.message(),/^Unpair this Machine\?/);d.accept()});await unpair.click();
   await page.locator('#settings-cloud:not([hidden])',{hasText:'Join the Network'}).waitFor();assert.deepEqual(actions.filter(a=>a==='ai_unpair'),['ai_unpair']);
   // Not linked: no Account tab; General keeps the Network card
   mode='none';await page.goto('about:blank');await page.goto(base+'/#settings');await page.locator('#settings-cloud:not([hidden])').waitFor();
   assert.equal(await page.locator('#settings-tabs [data-settings-tab="account"]').isHidden(),true);
   assert.equal(await page.locator('#settings-tabs [aria-selected="true"]').innerText(),'General');
  }
  // Self-hosted and paired, at every size: Unpair this Machine fits next to Delete account
  mode='paired';await page.goto('about:blank');await page.goto(base+'/#settings/account');await page.locator('#acct-danger [data-acct-unpair]').waitFor();
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('#acct-danger>*')].every(b=>{const x=b.getBoundingClientRect();return x.right<=innerWidth&&x.left>=0})),`${width}: fits`);
  if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/account-paired-${width}-${scheme}.png`,fullPage:true});
  await context.close();
 }
 // Hosted, its billing lines: each with its one way out, all fitting at every size
 for(const width of [390,1440])for(const scheme of ['light','dark']){
  mode='billing';kept=false;
  const context=await browser.newContext({viewport:{width,height:900},colorScheme:scheme});await context.clock.setFixedTime(NOW);const page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(base+'/#settings/account');await page.locator('#acct-list [data-acct-resume]').waitFor();
  const list=await text(page,'#acct-list');
  for(const bit of ['Payment failed\nOn Thu, Nov 5. Your Machine pauses on Thu, Nov 19.','Ends\nMon, Nov 30','Backups\nEach night, encrypted, kept in the EU · Last: Today','Email sign-in data\nWhen we sent you sign-in codes.'])
   assert.ok(list.includes(bit),bit+'\n'+list);
  assert.equal(await page.locator('#acct-list [data-acct-go="pay"]').innerText(),'Pay now');
  assert.equal(await page.locator('#acct-list [data-acct-go="signin_data"]').innerText(),'Download');
  assert.equal(await page.locator('#acct-list form:has([data-acct-go="pay"])').getAttribute('data-buy'),'');  // not in a store's app
  assert.equal(await page.locator('#acct-list [data-acct-resume]').getAttribute('data-buy'),'');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('#acct-list :is(button,a)')].every(b=>{const x=b.getBoundingClientRect();return x.right<=innerWidth&&x.left>=0})),`${width}: fits`);
  // The plan row: its badge on the title's line, never wrapped; on a phone its two buttons drop under the text, which
  // keeps the full width, all lined up with the rows below
  const plan=await page.evaluate(()=>{const row=document.querySelector('#acct-list>div'),r=e=>e.getBoundingClientRect(),
   title=r(row.querySelector('strong')),badge=r(row.querySelector('.acct-status')),grow=r(row.querySelector('.grow')),forms=[...row.querySelectorAll(':scope>form')].map(r),
   below=[...document.querySelectorAll('#acct-list>div:not(:first-child)>.grow')].map(r);
   return{badgeLines:Math.round(badge.height/parseFloat(getComputedStyle(row.querySelector('.acct-status')).lineHeight)),sameLine:Math.abs((badge.top+badge.bottom)/2-(title.top+title.bottom)/2)<4,
    growLeft:grow.left,belowLeft:[...new Set(below.map(b=>b.left))],formsUnder:forms.every(f=>f.top>=grow.bottom),formLeft:forms[0]?.left,growWidth:grow.width,rowWidth:r(row).width}});
  assert.equal(plan.badgeLines,1,JSON.stringify(plan));assert.ok(plan.sameLine,JSON.stringify(plan));
  assert.deepEqual(plan.belowLeft,[plan.growLeft],JSON.stringify(plan));
  if(width===390){assert.ok(plan.formsUnder,JSON.stringify(plan));assert.equal(plan.formLeft,plan.growLeft,JSON.stringify(plan));assert.ok(plan.growWidth>plan.rowWidth-40,JSON.stringify(plan))}
  else assert.ok(!plan.formsUnder,JSON.stringify(plan));
  if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/account-billing-${width}-${scheme}.png`,fullPage:true});
  if(width===390&&scheme==='light'){
   // Keep plan: a JSON POST here, then the plan simply runs on
   await page.locator('#acct-list [data-acct-resume]').click();await page.locator('#acct-list [data-acct-resume]').waitFor({state:'detached'});
   assert.deepEqual(billing,[['POST','application/json','{"action":"resume"}']]);
   assert.ok(!(await text(page,'#acct-list')).includes('Ends'));
   // A trial without a card: its line with Add a card (a hop to the card step), instead of a payment
   billingSummary.trial={state:'trial',card:false,trial_ends:'2026-11-20',offline_on:'2026-11-27',delete_on:'2026-12-27',days_left:10};billingSummary.overdue=null;
   billingSummary.actions=billingSummary.actions.filter(a=>a!=='pay').concat('card');
   await page.goto('about:blank');await page.goto(base+'/#settings/account');await page.locator('#acct-list [data-acct-go="card"]').waitFor();
   assert.ok((await text(page,'#acct-list')).includes('Free trial\nUntil Fri, Nov 20'));
   assert.equal(await page.locator('#acct-list [data-acct-go="card"]').innerText(),'Add a card');
   await Promise.all([page.waitForURL(base+'/_machine/account-hop'),page.locator('#acct-list [data-acct-go="card"]').click()]);
   assert.equal(hops.at(-1)[1],'to=card');
   billingSummary.trial={...billingSummary.trial,state:'grace'};
   await page.goto('about:blank');await page.goto(base+'/#settings/account');await page.locator('#acct-list [data-acct-go="card"]').waitFor();
   assert.ok((await text(page,'#acct-list')).includes('Free trial\nEnded. Your Machine goes offline on Fri, Nov 27.'));
   if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/account-trial-${width}-${scheme}.png`,fullPage:true});
   billingSummary.trial=null;billingSummary.overdue={since:'2026-11-05',pause:'2026-11-19',wipe:'2026-12-19'};billingSummary.actions=billingSummary.actions.filter(a=>a!=='card').concat('pay');
  }
  await context.close();
 }
 // In the phone app a self-hosted Machine's links to the account say so (from=app), as the phone's browser opens them;
 // in a browser, or the desktop robot's window, they are as they were. Other links, and other sites', never change.
 const IPHONE='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148';
 for(const [name,ua,app] of [['iphone app',IPHONE+' TheMachineApp/1',true],['android app','Mozilla/5.0 (Linux; Android 15; Pixel 8) Chrome/130.0 Mobile Safari/537.36 TheMachineApp/12',true],
   ['iphone browser',IPHONE+' Safari/604.1',false],['robot','Mozilla/5.0 (X11; Linux x86_64) Safari/605.1.15 TheMachineDesktop/0.1.0 (linux)',false],['computer',null,false]]){
  mode='paired';
  const context=await browser.newContext({viewport:{width:390,height:900},...(ua?{userAgent:ua}:{})});await context.clock.setFixedTime(NOW);const page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(base+'/#settings/account');await page.locator('#acct-danger a[data-acct-go="delete"]').waitFor();
  // added last, so it sees the address the click opens, and keeps the page here
  await page.evaluate(()=>{window.went=null;addEventListener('click',e=>{const a=e.target.closest('a');if(a){window.went=a.href;e.preventDefault()}})});
  const opens=async sel=>{await page.locator(sel).click();return page.evaluate(()=>window.went)};
  const account='#settings-acct a[data-acct-go="account"]',security='#settings-acct a[data-acct-go="security"]',out='#acct-danger a[data-acct-go="delete"]';
  assert.equal(await opens(account),APP+'/account'+(app?'?from=app':''),name);
  assert.equal(await opens(security),APP+'/account?tab=security&focus=1'+(app?'&from=app':''),name);
  assert.equal(await opens(security),APP+'/account?tab=security&focus=1'+(app?'&from=app':''),name+': once');
  assert.equal(await opens(out),APP+'/account?tab=data&focus=1'+(app?'&from=app':'')+'#wipe',name);
  for(const path of ['/support','/connectors'])assert.equal(await page.evaluate(u=>acctUrl(u),APP+path),APP+path+(app?'?from=app':''),name);
  for(const other of [APP+'/setup#google',APP+'/connect/start/'+'x'.repeat(32),APP+'/accounts','https://elsewhere.example/account','https://app.themachine.computer:8443/account'])
   assert.equal(await page.evaluate(u=>acctUrl(u),other),other,name);
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('account dashboard ok');
}finally{await browser?.close();server.close()}
