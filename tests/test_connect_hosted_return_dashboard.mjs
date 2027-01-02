import assert from 'node:assert/strict';
import {readFile,mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Connections on a hosted Machine, each source in its kind (the status's groups): a sign-in started here comes back here (the control plane's /open to=connect)
// and the form says how it went: connected, or why the provider's answer was refused (#connect=<provider>/f_..., the
// reason asked from /_machine/connect-state, never read from the address). GitHub and WhatsApp sign in right here: their
// code shows in the form; the phone points to The Machine app on it, or the OpenClaw app's setup code. Every provider's way back is followed, and Reconnect on a card or in Needs you
// opens the same form, never the account page. SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage();
const MANAGE='https://app.example.org/setup',PLAY='https://play.google.com/store/apps/details?id=computer.themachine.app';
let known='Acme';  // the company the Machine knows, in a Work Fleet; '' for none
let states={},asked=[],posted=[],approved=[],ended=[],deletes=[],refuse='',connectors=[],needsYou=[],started=[],statuses=0;
const PROVIDERS=['google','microsoft','microsoft_docs','zoom','stripe','intercom','github','whatsapp','android'];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 // the robot and the services' logos, as the Machine serves them (machine/config.py), so screenshots show them
 const logo=url.pathname==='/brand/avatar.png'?'brand/app-icon-192.png':url.pathname.match(/^\/brand\/(logos\/(?:mono\/)?[a-z_]+\.(?:svg|png))$/)?.[1];
 if(logo){try{const file=await readFile(new URL('../'+(logo.startsWith('logos/')?'dashboard/':'')+logo,import.meta.url));
  res.setHeader('Content-Type',logo.endsWith('.svg')?'image/svg+xml':'image/png');res.end(file)}catch{res.statusCode=404;res.end()}return}
 if(url.pathname==='/api/status'){statuses++;res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],manage_url:MANAGE,connectors,needs_you:needsYou,phone_app_store:{android:PLAY}}));return}
 if(url.pathname==='/_machine/connect-qr'){res.setHeader('Content-Type','image/svg+xml');res.end('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 21 21"><rect width="21" height="21" fill="#fff"/><path d="M0 0h7v7H0zM14 0h7v7h-7zM0 14h7v7H0zM9 9h3v3H9z"/></svg>');return}
 if(url.pathname==='/_machine/connect-approve'){let body='';for await(const b of req)body+=b;approved.push(Object.fromEntries(new URLSearchParams(body)));res.end('{"ok":true}');return}
 if(url.pathname==='/_machine/disconnect'){let body='';for await(const b of req)body+=b;ended.push(Object.fromEntries(new URLSearchParams(body)));
  if(refuse){res.statusCode=refuse==='unknown'?404:409;res.end(JSON.stringify({error:refuse}));return}res.end('{"ok":true}');return}
 if(url.pathname==='/_machine/connect'){let body='';for await(const b of req)body+=b;const form=Object.fromEntries(new URLSearchParams(body));posted.push(form);
  res.statusCode=303;res.setHeader('Location','/#connect='+form.source+'/c_00000000000000cc');res.end();return}
 if(url.pathname==='/_machine/connect-state'){const key=url.searchParams.get('s')+'/'+url.searchParams.get('c');asked.push(key);
  const next=states[key];if(!next){res.statusCode=404;res.end('{"error":"unknown"}');return}res.end(JSON.stringify(Array.isArray(next)?next.length>1?next.shift():next[0]:next));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args}=JSON.parse(body);
  if(action==='connection_data'){res.end(JSON.stringify({messages:3,todos:1,kept:0,learned:0}));return}
  if(action==='connection_delete_data'){deletes.push(args);res.end(JSON.stringify({removed:args.account,live:true,restarting:false,state:'deleting'}));return}
  if(action==='connect_start'){started.push(args);res.end(JSON.stringify({session:'s1',source:'imap',label:'IMAP mail',group:'mail',state:'running',lines:[],question:{id:'q1',kind:'text',prompt:'App password for sam@example.org'}}));return}
  if(action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:MANAGE,sources:[
   {name:'gmail',service:'gmail',group:'mail',label:'Gmail',connected:0,broker:true,hosted_signin:'google'},
   {name:'outlook',service:'outlook',group:'mail',label:'Outlook',connected:1,broker:true,hosted_signin:'microsoft'},
   {name:'imap',service:'imap',group:'mail',label:'IMAP mail',connected:1,broker:false,form:{}},
   {name:'docs',service:'docs',group:'docs',label:'Microsoft OneDrive',connected:0,broker:false,account_page:'docs',hosted_signin:'microsoft_docs'},
   {name:'github',service:'github',group:'code',label:'GitHub',what:'Review requests, mentions and failed CI runs.',connected:0,broker:false,hosted_signin:'github'},
   {name:'zoom',service:'zoom',group:'meetings',label:'Zoom',what:'Your meetings.',connected:0,broker:true,hosted_signin:'zoom'},
   {name:'stripe',service:'stripe',group:'customers',label:'Stripe',what:'Payments.',connected:0,broker:false,hosted_signin:'stripe'},
   {name:'intercom',service:'intercom',group:'customers',label:'Intercom',connected:0,broker:false,account_page:'source-intercom',hosted_signin:'intercom'},
   {name:'whatsapp',service:'whatsapp',group:'chat',label:'WhatsApp',connected:0,broker:false,hosted_signin:'whatsapp',form:{ask:[],secret:null,scope:true,ask_company:true,personal:true,company:known,...(known?{team:true}:{})}},
   {name:'android',service:'android',group:'other',label:'Android notifications',connected:0,broker:false,hosted_signin:'android',phone_app:true},
   {name:'android_calls',service:'android',group:'other',label:'Android calls',connected:0,broker:false,phone_app:true},
   {name:'slack',service:'slack',group:'chat',label:'Slack',connected:0,broker:false,hosted_signin:'slack'},
   {name:'google_tasks',service:'google_tasks',group:'work',label:'Google Tasks',connected:1,broker:true,hosted_signin:'google_tasks'}]}));return}
  res.end('{}');return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
const shot=async(page,name)=>{if(shots)await page.screenshot({path:`${shots}/${name}.png`})};
const box=page=>page.locator('#connect-add');
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 // every size and theme for screenshots; a desktop and a phone otherwise (the waits are the form's own polling)
 const runs=shots?[['light',1440,900],['light',1440,700],['light',390,844],['dark',1440,900],['dark',390,844]]:[['light',1440,900],['dark',390,844]];
 for(const [scheme,width,height] of runs){const first=scheme==='light'&&width===1440&&height===900;
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  const tag=`${width}x${height}-${scheme}`;
  // Refused at the provider: the reason, asked from the account for this very form, and Try again
  states={'zoom/f_0123456789abcdef':{state:'failed',error:'Zoom did not accept the sign-in. Connect again.'}};asked=[];
  await page.goto(base+'/#connect=zoom/f_0123456789abcdef');
  await box(page).getByText('Zoom did not accept the sign-in. Connect again.').waitFor({timeout:8000});
  assert.equal(await box(page).locator('h3').innerText(),'Zoom');
  await box(page).getByRole('button',{name:'Try again'}).waitFor();
  assert.ok(asked.includes('zoom/f_0123456789abcdef'));
  assert.equal(new URL(page.url()).hash,'','the address is cleaned up');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  await shot(page,`return-failed-${tag}`);
  // Connected: the short note, in the form it was started from
  states={'stripe/c_0123456789abcdef':[{state:'connecting'},{state:'done'}]};
  await page.goto('about:blank');await page.goto(base+'/#connect=stripe/c_0123456789abcdef');
  await box(page).getByText('Connected.').waitFor({timeout:10000});
  assert.equal(await box(page).locator('h3').innerText(),'Stripe');
  await shot(page,`return-connected-${tag}`);
  // Stopped at the provider
  await page.goto('about:blank');await page.goto(base+'/#connect=stripe/stopped');
  await box(page).getByText('That sign-in didn’t finish.').waitFor();
  // Sign in with Slack: back from Slack to its own form, which follows the connecting
  states={'slack/c_0123456789abcdef':[{state:'connecting'},{state:'done'}]};
  await page.goto('about:blank');await page.goto(base+'/#connect=slack/c_0123456789abcdef');
  await box(page).getByText('Connected.').waitFor({timeout:10000});
  assert.equal(await box(page).locator('h3').innerText(),'Slack');
  // GitHub: started on the dashboard, its code right here
  states={'github/c_00000000000000aa':[{state:'starting'},{state:'code',code:'ABCD-1234',url:'https://github.com/login/device'},{state:'code',code:'ABCD-1234',url:'https://github.com/login/device'},
   {state:'connecting'},{state:'done'}]};
  await page.goto('about:blank');await page.goto(base+'/#connect=github/c_00000000000000aa');
  await box(page).getByText('ABCD-1234').waitFor({timeout:10000});
  const open=box(page).getByRole('link',{name:'Open GitHub ↗'});
  assert.equal(await open.getAttribute('href'),'https://github.com/login/device');
  assert.equal(await open.getAttribute('target'),'_blank');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  await shot(page,`github-code-${tag}`);
  await box(page).getByText('Connected.').waitFor({timeout:15000});
  // A code with anything but GitHub's own device page: no link to it
  states={'github/c_00000000000000bb':{state:'code',code:'ABCD-1234',url:'https://evil.example/login/device'}};
  await page.goto('about:blank');await page.goto(base+'/#connect=github/c_00000000000000bb');
  await box(page).getByText('Signed in. Connecting it now.').waitFor({timeout:8000});
  assert.equal(await box(page).locator('a[href*="evil"]').count(),0);
  // Anything else in the address is not a sign-in to follow
  asked=[];
  for(const hash of ['#connect=zoom/f_0123456789abcdef/x','#connect=zoom/https://evil.example','#connect=evil/f_0123456789abcdef']){
   await page.goto('about:blank');await page.goto(base+'/'+hash);await page.waitForTimeout(300);
   assert.ok(!(await box(page).innerText()).includes('did not accept'),hash);
  }
  assert.deepEqual(asked,[]);
  // Every provider: back from its sign-in to its own form, connected or with the reason, never the account page
  if(first)for(const p of PROVIDERS){
   const ok='c_00000000000000d1',bad='f_00000000000000d2';
   states={[p+'/'+ok]:{state:'done'},[p+'/'+bad]:{state:'failed',error:'Not signed in: '+p}};
   await page.goto('about:blank');await page.goto(base+'/#connect='+p+'/'+ok);
   await box(page).getByText('Connected.').waitFor({timeout:8000});
   assert.ok(!page.url().includes('app.example.org'),p);
   await page.goto('about:blank');await page.goto(base+'/#connect='+p+'/'+bad);
   await box(page).getByText('Not signed in: '+p).waitFor({timeout:8000});
   await box(page).getByRole('button',{name:'Try again'}).waitFor();
  }
  // WhatsApp: Show the QR code posts to this dashboard only, and the QR code it shows is this command's own
  posted=[];
  await page.goto('about:blank');await page.goto(base+'/#connections=chat');
  await box(page).locator('[data-connect-signin="whatsapp"]').click();
  await box(page).getByRole('button',{name:'Show the QR code'}).waitFor();
  // Personal to start with, no company asked; Work shows the known one and what the team sees
  const side=v=>box(page).locator(`input[name="signin-scope"][value="${v}"]`),company=box(page).locator('input[name="company"]');
  assert.ok(await side('personal').isChecked());assert.ok(await company.isHidden());
  await shot(page,`whatsapp-intro-${tag}`);
  await side('work').check();
  assert.equal(await company.inputValue(),'Acme');
  assert.match(await box(page).innerText(),/In a Work Fleet, your team sees the client work you share\./);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  await shot(page,`whatsapp-work-${tag}`);
  await side('personal').check();
  const until=Math.floor(Date.now()/1000)+60;
  states={'whatsapp/c_00000000000000cc':[{state:'starting'},{state:'qr',until},{state:'qr',until},{state:'connecting'},{state:'done'}]};
  await box(page).getByRole('button',{name:'Show the QR code'}).click();
  await page.waitForURL(u=>!u.hash);
  assert.deepEqual([posted.at(-1).source,posted.at(-1).scope,posted.at(-1).boundary],['whatsapp','personal','']);
  const qr=box(page).locator('img.connect-qr');await qr.waitFor({timeout:10000});
  assert.match(await qr.getAttribute('src'),/^\/_machine\/connect-qr\?s=whatsapp&c=c_00000000000000cc&v=\d+$/);
  await page.waitForFunction(()=>document.querySelector('img.connect-qr')?.naturalWidth>0);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  await shot(page,`whatsapp-qr-${tag}`);
  await box(page).getByText('Connected.').waitFor({timeout:15000});
  // Work, picked, with no company known: asked right here, nothing starts without it, and it goes along
  known='';posted=[];states={'whatsapp/c_00000000000000cc':{state:'starting'}};
  await page.goto('about:blank');await page.goto(base+'/#connections=chat');
  await box(page).locator('[data-connect-signin="whatsapp"]').click();
  await side('work').check();
  assert.match(await box(page).innerText(),/Working for yourself\? Use your business name\./);
  await box(page).getByRole('button',{name:'Show the QR code'}).click();
  assert.equal(await box(page).locator('.error').innerText(),'Fill in Company.');
  await shot(page,`whatsapp-no-company-${tag}`);
  assert.equal(posted.length,0);
  await company.fill('Globex');
  await box(page).getByRole('button',{name:'Show the QR code'}).click();
  await box(page).getByText('Getting a code from WhatsApp…').waitFor();
  assert.deepEqual([posted.at(-1).scope,posted.at(-1).boundary],['work','Globex']);
  known='Acme';
  // The account refuses Work without a company (an older page): the form says so
  states={'whatsapp/f_00000000000000e1':{state:'failed',error:'Work needs a company. Fill it in, or pick Personal.'}};
  await page.goto('about:blank');await page.goto(base+'/#connect=whatsapp/f_00000000000000e1');
  await box(page).getByText('Work needs a company. Fill it in, or pick Personal.').waitFor({timeout:8000});
  // Google: which side its address made it, with Change, once its card is there
  connectors=[{id:'sam-gmail',service:'gmail',email:'sam@gmail.com',boundary:'personal:me',boundary_by:'guess',scope_options:[['personal:me','Personal']],scope_current:'personal:me'}];
  states={'google/c_00000000000000e2':{state:'done',account:'sam-gmail'}};
  await page.goto('about:blank');await page.goto(base+'/#connect=google/c_00000000000000e2');
  // no press: its card, with Work or Personal open to change, and the toast says which it is
  const landed=async(text,id)=>{await page.locator('#toast.show').getByText(text).waitFor({timeout:10000});await page.locator(`select[data-scope="${id}"]`).waitFor();assert.equal(await box(page).locator('.connect-signin').count(),0)};
  await landed('Connected. Set to Personal from its address.','sam-gmail');
  await shot(page,`google-guessed-${tag}`);
  // Slack goes by its workspace, not by an address
  connectors=[{id:'acme-slack',service:'slack',email:'sam@acme.example',boundary:'work:Acme',boundary_by:'guess',scope_options:[['work:Acme','Work']],scope_current:'work:Acme'}];
  states={'slack/c_00000000000000e3':{state:'done',account:'acme-slack'}};
  await page.goto('about:blank');await page.goto(base+'/#connect=slack/c_00000000000000e3');
  await landed(/^Connected\. Set to [^.]*Acme\.$/,'acme-slack');connectors=[];
  // What the address decides isn't asked first: no Work or Personal, and nothing about it goes along
  for(const [kind,p] of [['mail','google'],['mail','microsoft'],['meetings','zoom'],['customers','stripe'],['chat','slack']]){
   posted=[];states={[p+'/c_00000000000000cc']:{state:'connecting'}};
   await page.goto('about:blank');await page.goto(base+'/#connections='+kind);
   await box(page).locator(p==='google'?'[data-connect-signin="gmail"]':p==='microsoft'?'[data-connect-signin="outlook"]':`[data-connect-signin="${p}"]`).click();
   const go=box(page).locator('[data-signin-go]');await go.waitFor();
   assert.equal(await side('work').count()+await side('personal').count(),0,p);
   if(p==='google')await shot(page,`google-intro-${tag}`);
   await go.click();await box(page).getByText('Signed in. Connecting it now.').waitFor({timeout:8000});
   assert.deepEqual([posted.at(-1).source,'scope' in posted.at(-1),'boundary' in posted.at(-1)],[p,false,false]);
  }
  // Linking WhatsApp again fails or is stopped: Try again is for that same account, again and again, and asks no side
  connectors=[{id:'work-whatsapp',service:'whatsapp',transport:'wacli',boundary:'work:Acme',boundary_by:'owner',hosted_signin:'whatsapp',error:'whatsapp_unlinked',signed_out:true}];
  needsYou=[{key:'work-whatsapp',account:'work-whatsapp',title:'WhatsApp',hosted_signin:'whatsapp',text:'Not linked any more.'}];
  states={'whatsapp/c_00000000000000cc':{state:'failed',error:'WhatsApp was not linked. The code expired before it was used; press Show the QR code for a new one.'}};posted=[];
  await page.goto('about:blank');await page.goto(base+'/#connections=chat');
  await page.evaluate(()=>{const b=document.createElement('button');b.dataset.hostedReconnect='whatsapp';b.dataset.account='work-whatsapp';b.id='again';document.body.append(b)});
  await page.waitForFunction(()=>state?.manage_url);await page.locator('#again').click();
  for(let i=1;i<=3;i++){
   await box(page).getByRole('button',{name:'Show the QR code'}).waitFor();
   assert.equal(await side('personal').count(),0,'it keeps its side');
   await box(page).getByRole('button',{name:'Show the QR code'}).click();
   const retry=box(page).getByRole('button',{name:'Try again'});await retry.waitFor({timeout:8000});
   assert.deepEqual([posted.length,posted.at(-1).account_id,'scope' in posted.at(-1)],[i,'work-whatsapp',false]);
   await retry.click();
  }
  connectors=[];needsYou=[];
  // A new one that failed keeps the side that was picked; + Add afterwards starts afresh
  await page.goto('about:blank');await page.goto(base+'/#connections=chat');
  await box(page).locator('[data-connect-signin="whatsapp"]').click();
  await side('work').check();await company.fill('Globex');
  await box(page).getByRole('button',{name:'Show the QR code'}).click();
  await box(page).getByRole('button',{name:'Try again'}).click({timeout:8000});
  assert.ok(await side('work').isChecked());assert.equal(await company.inputValue(),'Globex');
  assert.ok(!('account_id' in posted.at(-1)));
  await page.goto('about:blank');await page.goto(base+'/#connections=chat');
  await box(page).locator('[data-connect-signin="whatsapp"]').click();
  assert.ok(await side('personal').isChecked());
  // On the phone itself: a code to type, for that number
  await page.goto('about:blank');await page.goto(base+'/#connections=chat');
  await box(page).locator('[data-connect-signin="whatsapp"]').click();
  await box(page).locator('summary').click();
  await box(page).locator('input[name="signin-phone"]').fill('+32 470 12 34 56');
  states={'whatsapp/c_00000000000000cc':{state:'pair',code:'WXYZ-1234'}};
  await box(page).getByRole('button',{name:'Get a code'}).click();
  await box(page).getByText('WXYZ-1234').waitFor({timeout:10000});
  assert.deepEqual([posted.at(-1).way,posted.at(-1).phone],['code','+32 470 12 34 56']);
  // The phone: The Machine app on it reads its notifications; no setup code, no sign-in away from here. A phone set up
  // for its calls alone (its notifications off) doesn't make this page Connected.
  connectors=[{id:'phone',service:'android',transport:'app-feed',display_name:'Android notifications',phones:[{id:'ph_00000000000000bb',label:'Pixel 9',last_seen:null,access_off:true}]}];
  await page.goto('about:blank');await page.goto(base+'/#connections=other');const sent=posted.length;
  await box(page).locator('[data-connect-signin="android"]').click();
  await box(page).getByText('Open The Machine app on your phone and allow notification access.').waitFor();
  assert.equal(await box(page).locator('input[name="signin-scope"], img.connect-qr, [data-signin-go]').count(),0,'no Work or Personal, code or sign-in for a phone');
  assert.equal(posted.length,sent);
  assert.equal(await box(page).locator('h3').innerText(),'Android notifications');
  assert.equal(await box(page).getByRole('link',{name:'Google Play'}).getAttribute('href'),PLAY);
  await shot(page,`android-phone-${tag}`);
  connectors=[];
  // The phone's calls: their own page beside it, The Machine app's only (no OpenClaw way)
  await box(page).getByRole('button',{name:'Back'}).click();
  await box(page).locator('[data-connect-signin="android_calls"]').click();
  await box(page).getByText('Open The Machine app on your phone and allow call log access.').waitFor();
  assert.equal(await box(page).locator('h3').innerText(),'Android calls');
  assert.equal(await box(page).getByRole('button',{name:'Use the OpenClaw app instead'}).count(),0);
  assert.equal(posted.length,sent);
  await shot(page,`android-calls-${tag}`);
  await box(page).getByRole('button',{name:'Back'}).click();
  await box(page).locator('[data-connect-signin="android"]').click();
  await box(page).getByText('Open The Machine app on your phone and allow notification access.').waitFor();
  // The OpenClaw app instead: its setup code, the pairing request to approve, and how the phone is
  await box(page).getByRole('button',{name:'Use the OpenClaw app instead'}).click();
  await box(page).getByRole('button',{name:'Show a setup code'}).waitFor();
  assert.equal(await box(page).locator('input[name="signin-scope"]').count(),0,'no Work or Personal for a phone');
  states={'android/c_00000000000000cc':{state:'phone',code:'setup-code-fixture',qr:true,until:Math.floor(Date.now()/1000)+600,
   pending:[{kind:'device',id:'req-000000001',name:'Pixel 9'}],phone:{name:'Pixel 9',connected:false,notifications:false}}};
  await box(page).getByRole('button',{name:'Show a setup code'}).click();
  await box(page).getByRole('button',{name:'Approve'}).waitFor({timeout:10000});
  assert.equal(posted.at(-1).source,'android');
  assert.equal(await box(page).locator('img.connect-qr').count(),1);
  await box(page).getByText('Pixel 9 is paired but not connected. Open the OpenClaw app on it.').waitFor();
  await shot(page,`android-openclaw-${tag}`);
  approved=[];await box(page).getByRole('button',{name:'Approve'}).click();
  await page.waitForFunction(()=>document.querySelector('#toast')?.textContent.includes('Approved'));
  assert.deepEqual(approved,[{kind:'device',request_id:'req-000000001'}]);
  // Reconnect on a card and in Needs you: the sign-in form here; Disconnect stays on the account page
  connectors=[{id:'acme-outlook',service:'outlook',display_name:'Work Outlook',email:'alex@acme.example',error:'microsoft_signin_expired',failures:3,
   account_page:MANAGE+'#microsoft',hosted_signin:'microsoft',last_success:'2026-10-20T08:00:00+00:00'}];
  await page.goto('about:blank');await page.goto(base+'/');
  const needs=page.locator('#needs-you [data-hosted-reconnect="microsoft"]');await needs.first().waitFor({timeout:10000});
  assert.equal(await page.locator(`#needs-you a[href^="${MANAGE}"]`).count(),0);
  await needs.first().click();
  await box(page).getByRole('button',{name:'Sign in with Microsoft'}).waitFor({timeout:10000});
  await shot(page,`reconnect-form-${tag}`);
  // Needs you, Reconnect on a source without a sign-in page of its own and Finish it on one not set up yet: that
  // connection's own step, never all of + Add. Without any step here (Docs before its consent is offered): its card
  const imap={id:'own-mail',service:'imap',group:'mail',display_name:'Own mail',email:'sam@example.org',connect_name:'imap',last_success:'2026-10-20T08:00:00+00:00'};
  const tasks={id:'own-tasks',service:'google_tasks',group:'work',display_name:'Google Tasks',email:'sam@example.org',account_page:MANAGE+'#source-google_tasks',hosted_signin:'google_tasks'};
  const notes={id:'own-docs',service:'docs',group:'docs',display_name:'Own docs'};
  const setup=c=>({id:'setup-'+c.id,text:c.display_name+' is not fully set up yet (not signed in yet).',url:'#connections=add',action:'Finish it'});
  const press=async(c,items,button)=>{connectors=[c];needsYou=items;started=[];await page.goto('about:blank');await page.goto(base+'/');
   const line=page.locator('#needs-you li',{hasText:c.display_name});await line.waitFor({timeout:10000});assert.equal(await page.locator('#needs-you li').count(),1,'one line');
   assert.equal(await line.locator('a').count(),0,'no link to the general page');await shot(page,`needs-${c.id}-${button.replace(' ','-')}-${tag}`);await line.getByRole('button',{name:button,exact:true}).click()};
  for(const [c,items,button] of [[{...imap,error:'imap:HTTP_401',failures:3},[],'Reconnect'],[imap,[setup(imap)],'Finish it']]){
   await press(c,items,button);await box(page).getByText('App password for sam@example.org').waitFor({timeout:10000});
   assert.deepEqual(started.map(a=>[a.name,a.account]),[['imap','own-mail']],button+': for that very account');
   await shot(page,`own-step-imap-${button.replace(' ','-')}-${tag}`)}
  await press(tasks,[setup(tasks)],'Finish it');await box(page).locator('h3',{hasText:'Google Tasks'}).waitFor({timeout:10000});
  assert.deepEqual(started,[],'nothing starts before its sign-in button');await shot(page,`own-step-tasks-${tag}`);
  await press(notes,[setup(notes)],'Show');await page.locator('[data-conn="own-docs"]').waitFor({timeout:10000});
  needsYou=[];
  // A sign-in the account page ended until now: asked and ended here, naming what goes with it; an account from before that
  // (404) is offered instead, never as the first thing
  for(const [service,label,part,w] of [['docs','Google Docs','#google-docs','own'],['outlook','Outlook','#microsoft','signin']]){
   connectors=[{id:'away',service,group:service==='docs'?'docs':'mail',display_name:label,email:'alex@acme.example',transport:'broker',account_page:MANAGE+part,
    hosted_signin:service==='docs'?'google_docs':'microsoft',last_success:'2026-10-20T08:00:00+00:00',disconnect_here:true,disconnect_with:w}];
   if(w==='signin')connectors.push({...connectors[0],id:'away-cal',service:'outlook_calendar',display_name:'Outlook Calendar'},{...connectors[0],id:'else',email:'alex@home.example'});ended=[];refuse='unknown';
   await page.goto('about:blank');await page.goto(base+'/');
   await page.evaluate(()=>{document.querySelector('nav [data-tab="health"]').click();cardShow('away')});
   const away=page.locator('[data-conn="away"]');await away.waitFor({timeout:10000});
   await away.evaluate(e=>{for(const d of [e,...e.querySelectorAll('details')])if('open' in d)d.open=true});
   assert.equal(await away.locator('.conn-actions a').count(),0,'no way out to the account page');
   const off=away.locator('[data-disconnect]');await off.click();const say=page.locator('#cd-body');await say.waitFor();
   assert.equal((await say.innerText()).includes('it’s the same sign-in: Outlook Calendar.'),w==='signin');await shot(page,`away-${service}-${tag}`);
   await page.locator('#cd-ok').click();await page.locator('#cd-ok',{hasText:'Open your account'}).waitFor();
   assert.ok((await say.innerText()).includes('on your account page'));await page.locator('#cd-dialog button[aria-label=Close]').click();
   refuse='';await off.click();await page.locator('#cd-ok').click();
   await page.waitForFunction(()=>document.querySelector('[data-conn="away"] [data-disconnect]')?.textContent==='Disconnecting…');
   assert.deepEqual(ended.at(-1),{account:'away',also:w==='signin'?'away-cal':''})}
  // Disconnect on a sign-in's own card: asked first, then ended right here, never on the account page; a refusal says why
  connectors=[{id:'billing',service:'stripe',group:'customers',display_name:'Stripe',transport:'broker',account_page:MANAGE+'#source-stripe',hosted_signin:'stripe',
   disconnect_here:true,last_success:'2026-10-20T08:00:00+00:00'}];ended=[];refuse='Stop sharing it with Acme first.';
  await page.goto('about:blank');await page.goto(base+'/');
  await page.evaluate(()=>{document.querySelector('nav [data-tab="health"]').click();cardShow('billing')});
  const billing=page.locator('[data-conn="billing"]');await billing.waitFor({timeout:10000});
  await billing.evaluate(e=>{for(const d of [e,...e.querySelectorAll('details')])if('open' in d)d.open=true});
  const off=billing.locator('[data-disconnect]');await off.waitFor();
  assert.equal(await billing.locator(`a[href^="${MANAGE}"]`).count(),0,'no way out to the account page');
  await shot(page,`disconnect-${tag}`);
  await off.click();await page.locator('#cd-dialog button',{hasText:'Cancel'}).or(page.locator('#cd-dialog button[aria-label=Close]')).first().click();assert.equal(ended.length,0,'not without a yes');
  await off.click();await page.locator('#cd-ok').click();
  await page.waitForFunction(()=>document.querySelector('#toast')?.textContent.includes('Stop sharing it with Acme first.'));
  assert.equal(await off.isEnabled(),true);
  refuse='';await off.click();await page.locator('#cd-ok').click();
  await page.waitForFunction(()=>document.querySelector('[data-disconnect]')?.textContent==='Disconnecting…');
  await page.evaluate(()=>refresh());assert.equal(await off.isDisabled(),true,'still going after a refresh');
  await shot(page,`disconnecting-${tag}`);
  assert.deepEqual(ended,[{account:'billing'},{account:'billing'}]);
  // Disconnect and delete its data: the account side is asked first, and only its yes reaches the Machine
  for(const [no,want] of [['Stop sharing it with Acme first.',0],['',1]]){refuse=no;deletes=[];ended=[];
   await page.goto('about:blank');await page.goto(base+'/');
   await page.evaluate(()=>{document.querySelector('nav [data-tab="health"]').click();cardShow('billing')});await billing.waitFor({timeout:10000});
   await billing.evaluate(e=>{for(const d of [e,...e.querySelectorAll('details')])if('open' in d)d.open=true});
   await off.click();await page.locator('#cd-dialog button[value=other]').click();await page.locator('#cd-ok:enabled').click();
   await page.waitForFunction(said=>document.querySelector('#toast')?.textContent.includes(said),no||'Deleting its data.');
   assert.deepEqual([ended.length,deletes],[1,want?[{account:'billing',hosted:true}]:[]])}
  connectors=[{id:'acme-outlook',service:'outlook',display_name:'Work Outlook',email:'alex@acme.example',error:'microsoft_signin_expired',failures:3,
   account_page:MANAGE+'#microsoft',hosted_signin:'microsoft',last_success:'2026-10-20T08:00:00+00:00'}];
  await page.goto('about:blank');await page.goto(base+'/');await needs.first().click();
  await box(page).getByRole('button',{name:'Sign in with Microsoft'}).waitFor({timeout:10000});
  // Another Reconnect while that form is open (a banner's): its form opens in its own source's category, never the one before
  const picked=()=>page.locator('#health .conn-cat[aria-selected="true"]').getAttribute('data-health-pane');
  assert.equal(await picked(),'mail');
  await page.evaluate(()=>{const b=document.createElement('button');b.dataset.hostedReconnect='google_tasks';document.body.append(b);b.click();b.remove()});
  await box(page).locator('h3',{hasText:'Google Tasks'}).waitFor({timeout:10000});
  await page.waitForFunction(()=>document.querySelector('#health .conn-cat[aria-selected="true"]')?.dataset.healthPane==='work',null,{timeout:5000});
  assert.equal(await picked(),'work');
  // Kept out by the organization's own rules: one line for mail and calendar, who can fix it, and no Reconnect anywhere
  connectors=['outlook','outlook_calendar'].map(service=>({id:'acme-'+service,service,group:'mail',display_name:'Work',email:'alex@acme.example',error:'microsoft_signin_blocked',failures:3,
   account_page:MANAGE+'#microsoft',hosted_signin:'microsoft',last_success:'2026-10-20T08:00:00+00:00'}));
  await page.goto('about:blank');await page.goto(base+'/');
  const kept=page.locator('#needs-you li',{hasText:'Your organization blocks alex@acme.example. Ask your admin to allow The Machine.'});
  await kept.first().waitFor({timeout:10000});
  assert.equal(await page.locator('#needs-you li').count(),1);
  assert.equal(await page.locator('#needs-you [data-hosted-reconnect]').count(),0);
  await shot(page,`blocked-needs-you-${tag}`);
  await kept.getByText('Show').click();await page.evaluate(()=>showHealthPane('mail'));
  await page.locator('[data-conn="acme-outlook"]').waitFor({state:'attached',timeout:10000});
  const card=page.locator('[data-conn="acme-outlook"]');
  await card.getByText('Blocked by your organization').waitFor({timeout:10000});
  await card.locator('p.alert',{hasText:'Ask your admin to allow The Machine. It starts again by itself.'}).waitFor();
  assert.equal(await card.locator('p.alert a.learn').getAttribute('href'),'https://themachine.computer/help/microsoft#if-your-organization-blocks-it');
  assert.equal(await card.locator('p.alert [data-hosted-reconnect]').count(),0);
  await shot(page,`blocked-card-${tag}`);
  connectors=[];
  // GitHub in Code: its own form here, never a link to the account page
  await page.goto('about:blank');await page.goto(base+'/#connections=code');
  await box(page).locator('[data-connect-signin="github"]').click();
  await box(page).getByRole('button',{name:'Sign in with GitHub'}).waitFor();
  assert.equal(await box(page).locator(`a[href^="${MANAGE}"]`).count(),0);
  await shot(page,`github-intro-${tag}`);
  await box(page).getByRole('button',{name:'Back'}).click();
  // Back in Code; in no kind does a source link away to the account page any more
  await box(page).locator('[data-connect-signin="github"]').waitFor();
  for(const k of ['mail','chat','meetings','docs','customers','code','other']){await page.evaluate(k=>showHealthPane(k),k);await box(page).locator('.connect-source').first().waitFor();
   assert.equal(await box(page).locator(`a[href^="${MANAGE}"]`).count(),0,k)}
  if(first)await shot(page,`add-list-${tag}`);
  await context.close();
 }
 // In The Machine app on the phone: each page asks only for its own access, and is Connected by its own state from the
 // phone. Back from Android's settings it shows Connected, or says what to do next; back in front it asks again.
 const callsOnly={id:'phone',service:'android',transport:'app-feed',display_name:'Android notifications',phones:[{id:'ph_00000000000000bb',label:'Pixel 9',last_seen:null,access_off:true}]};
 for(const [width,height] of shots?[[390,844],[1440,900]]:[[390,844]]){
  const context=await browser.newContext({viewport:{width,height},userAgent:'Mozilla/5.0 (Linux; Android 15; Pixel 9) Mobile TheMachineApp/15',isMobile:true,hasTouch:true}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  await context.addInitScript(()=>{if(location.protocol!=='http:')return;  // not about:blank
   window.asks=[];const said={notes:'off',calls:'off',...JSON.parse(sessionStorage.said||'{}')};  // the phone's, across loads
   window.answer=(k,v)=>{said[k]=v;sessionStorage.said=JSON.stringify(said)};
   window.machinePhone={settings:async()=>{window.asks.push('settings');return {state:'ok'}},callState:async()=>said.calls==='on'?'on':'off',
    noteState:async()=>said.notes==='on'?'on':'off',
    notificationAccess:async()=>{window.asks.push('notes');return {state:said.notes}},callAccess:async()=>{window.asks.push('calls');return {state:said.calls}}}});
  // gone, and done fading out (its transition), before a screenshot
  const toastShown=async()=>{const shown=await page.evaluate(()=>document.querySelector('#toast')?.classList.contains('show'));
   if(!shown)await page.waitForFunction(()=>getComputedStyle(document.querySelector('#toast')).visibility==='hidden');return shown};
  connectors=[];
  await page.goto(base+'/#connections=other');
  await box(page).locator('[data-connect-signin="android_calls"] img[src="brand/logos/mono/phone.svg"]').waitFor();
  await box(page).locator('[data-connect-signin="android_calls"]').click();
  await box(page).getByText('Reads the calls on this phone.').waitFor();
  await page.evaluate(()=>window.answer('calls','blocked'));
  await box(page).getByRole('button',{name:'Allow call log access'}).click();
  await page.waitForFunction(()=>document.querySelector('#toast')?.textContent.includes('Not on yet'));
  assert.deepEqual(await page.evaluate(()=>window.asks),['calls','settings'],'blocked: the app\'s settings page');
  // allowed: the phone registers for its calls alone, so the Machine has it with its notifications off
  connectors=[callsOnly];
  await page.evaluate(()=>window.answer('calls','on'));
  await box(page).getByRole('button',{name:'Allow call log access'}).click();
  await box(page).getByText('Connected: Pixel 9').waitFor({timeout:10000});
  await box(page).getByRole('button',{name:'Open its card'}).waitFor();
  assert.equal(await toastShown(),false,'no "Not on yet" left beside Connected');
  await shot(page,`android-calls-on-${width}x${height}`);
  assert.deepEqual(await page.evaluate(()=>window.asks),['calls','settings','calls'],'never notification access from the calls page');
  // back in front after its access went off in Android's settings: the page asks the phone again
  await page.evaluate(()=>{window.answer('calls','off');dispatchEvent(new Event('focus'))});
  await box(page).getByRole('button',{name:'Allow call log access'}).waitFor();
  await page.evaluate(()=>window.answer('calls','on'));
  // after a reload, calls on: the notifications page is still not connected (the phone says they are off)
  await page.goto('about:blank');await page.goto(base+'/#connections=other');
  await box(page).locator('[data-connect-signin="android"]').click();
  await box(page).getByText('Reads the notifications on this phone.').waitFor();
  await box(page).getByRole('button',{name:'Allow notification access'}).waitFor();
  assert.equal(await box(page).getByText(/^Connected/).count(),0);
  await shot(page,`android-notes-after-calls-${width}x${height}`);
  await box(page).getByRole('button',{name:'Allow notification access'}).click();
  await page.waitForFunction(()=>document.querySelector('#toast')?.textContent.includes('Not on yet'));
  // allowed: waiting until the phone first sends (phone_app.waiting), then Connected once the Machine's card has the
  // phone heard from with its notifications on
  connectors=[{...callsOnly,phone_waiting:true,phones:[{...callsOnly.phones[0],access_off:false}]}];
  await page.evaluate(()=>window.answer('notes','on'));
  await box(page).getByRole('button',{name:'Allow notification access'}).click();
  await box(page).getByText('Waiting for the phone').waitFor({timeout:10000});
  assert.equal(await box(page).getByText(/^Connected/).count(),0,'not Connected before the phone sent anything');
  // the earlier "Not on yet" fades by itself: the picture waits for that
  if(shots)await page.waitForFunction(()=>getComputedStyle(document.querySelector('#toast')).visibility==='hidden',null,{timeout:15000});
  await shot(page,`android-notes-waiting-${width}x${height}`);
  connectors=[{...callsOnly,phones:[{...callsOnly.phones[0],access_off:false,last_seen:new Date().toISOString()}]}];
  await box(page).getByText('Connected: Pixel 9').waitFor({timeout:25000});  // the page reads the Machine again (connectionsSettle)
  await box(page).getByRole('button',{name:'Open its card'}).waitFor();
  assert.equal(await toastShown(),false,'no "Not on yet" left beside Connected');
  await shot(page,`android-notes-on-${width}x${height}`);
  assert.deepEqual(await page.evaluate(()=>window.asks),['notes','notes'],'never the call log from the notifications page');
  // and the calls page, still on
  await box(page).getByRole('button',{name:'Back'}).click();
  await box(page).locator('[data-connect-signin="android_calls"]').click();
  await box(page).getByText('Connected: Pixel 9').waitFor();
  connectors=[];await context.close();
 }
 // Set up again after Remove on the Machine, notification access allowed long ago: the phone still says on (its old
 // token, until its next upload is turned away) while the Machine has no phone. The page waits, with Try again (the
 // app then gets a new token), never the Allow button again that did nothing. A first upload Android holds back past
 // 20 s still turns the page Connected: it reads the Machine again for two minutes.
 for(const [width,height] of shots?[[390,844],[1440,900]]:[[390,844]]){
  const context=await browser.newContext({viewport:{width,height},userAgent:'Mozilla/5.0 (Linux; Android 15; Pixel 9) Mobile TheMachineApp/15',isMobile:true,hasTouch:true}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  await context.addInitScript(()=>{if(location.protocol!=='http:')return;window.asks=[];
   window.machinePhone={settings:async()=>({state:'ok'}),callState:async()=>'off',noteState:async()=>'on',
    notificationAccess:async()=>{window.asks.push('notes');return {state:'on'}},callAccess:async()=>({state:'off'})}});
  connectors=[];
  await page.goto(base+'/#connections=other');
  await box(page).locator('[data-connect-signin="android"]').click();
  await box(page).getByText('Waiting for the phone').waitFor({timeout:10000});
  assert.equal(await box(page).getByRole('button',{name:'Allow notification access'}).count(),0,'not the button that did nothing');
  assert.equal(await box(page).getByText(/^Connected/).count(),0,'no phone on the Machine: not Connected');
  await shot(page,`android-notes-removed-${width}x${height}`);
  // its tile tapped while the list of sources reloads (a phone's yes and a Remove drop it): read again, never a TypeError
  await box(page).locator('[data-connect-back]').first().click();
  await box(page).locator('[data-connect-signin="android"]').waitFor();
  await page.evaluate(()=>{connectList=null});
  await box(page).locator('[data-connect-signin="android"]').click();
  await box(page).getByText('Waiting for the phone').waitFor({timeout:10000});
  // Try again: the app's new token makes the Machine's phone, which sends its first batch only after 20 s
  await page.clock.install();
  connectors=[{id:'phone',service:'android',transport:'app-feed',display_name:'Android notifications',phone_waiting:true,
   phones:[{id:'ph_00000000000000cc',label:'Pixel 9',last_seen:null,access_off:false}]}];
  await box(page).getByRole('button',{name:'Try again'}).click();
  assert.deepEqual(await page.evaluate(()=>window.asks),['notes']);
  const read=async ms=>{const n=statuses;await page.clock.runFor(ms);for(let i=0;i<200&&statuses===n;i++)await new Promise(r=>setTimeout(r,25))};
  await read(21000);
  await box(page).getByText('Waiting for the phone').waitFor();
  connectors=[{...connectors[0],phone_waiting:undefined,phones:[{...connectors[0].phones[0],last_seen:new Date().toISOString()}]}];
  await read(20000);
  await box(page).getByText('Connected: Pixel 9').waitFor({timeout:10000});
  await shot(page,`android-notes-again-on-${width}x${height}`);
  connectors=[];await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
console.log('ok');
