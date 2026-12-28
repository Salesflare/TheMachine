import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFileSync} from 'node:fs';
import {dashboardPage} from './dashboard-page.mjs';
import {settled} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// Settings, General, Export, Backup (dashboard/settings-backup.js, machine/app/backup_settings.py): first in the Export
// section. Self-hosted: without restic it says so; Set up asks where, and Turn on
// shows the recovery key once with Print, Save as file and I saved it, after which the page holds it no more. On:
// the last backup, Back up now, and New key behind a short confirm. Hosted: the server backs up by itself, and Make a
// recovery key shows one made on the Machine the same way, then says it goes into tonight's backup. After a restore:
// each setting it kept or restricted by name, with Keep and Put back. At 1440x900 and 390x844, light and dark. A made-up
// key only. Set SHOTS=<dir> for screenshots.
const dashboard=await dashboardPage();
const FAKE_KEY=['K7QM','2XVP','RT4N','8WJD','L3HC','9FYB','PZ6E','MA5U','Q2TK'].join('-');  // made up: opens nothing
const hours={days:[0,1,2,3,4],start:'08:00',end:'18:00',morning:'09:00',digest_at:'08:30',timezone:'UTC'};
const off={hosted:false,on:false,restic:true,running:false,nightly:null,last_failure:null,recovery_key:null};
const on={...off,on:true,recovery_key:'a1b2c3d4',nightly:{kind:'nightly',ok:true,at:'2026-11-29T02:12:00+00:00'}};
const hostedNone={hosted:true,recovery_key:null,made_at:null,waiting:false},hostedMade={hosted:true,recovery_key:'a1b2c3d4',made_at:'2026-11-29T13:00:00+00:00',waiting:true};
const views={hostedNone,hostedMade,off,norestic:{...off,restic:false,install:'sudo apt install restic'},nomanager:{...off,restic:false,install:''},on,failed:{...on,last_failure:{kind:'nightly',ok:false,at:'2026-11-29T02:40:00+00:00',error:'restic backup failed (exit 1)'}}};
const review=[{id:2,why:'kept',setting:'rule',question:'relationships',asked:'Who knows someone',what:'Acme Rockets',who:'',now:'ask',back:'always',can_back:true},
 {id:1,why:'restricted',setting:'ai_level',question:'',what:'Robin Example',who:'',now:'off',back:'read',can_back:true},
 {id:3,why:'kept',setting:'agent',question:'',what:'',who:'',now:'set',back:null,can_back:false},
 {id:4,why:'kept',setting:'scope',question:'relationships',asked:'Who knows someone',what:'Acme Rockets',who:'',now:'only:0,never:1,work_only:on,lists:a1b2c3-0123456789abcdef',back:'only:0,never:1,work_only:on',can_back:false,unknown:true},
 {id:5,why:'kept',setting:'scope',question:'availability',asked:'When someone is free',what:'Acme Rockets',who:'',now:'only:0,never:1,work_only:off,lists:a1b2c3-0123456789abcdef',back:'only:0,never:1,work_only:on,lists:a1b2c3-0123456789abcdef',can_back:false,unknown:false,work_only:true},
 {id:6,why:'kept',setting:'scope',question:'availability',asked:'When someone is free',what:'Initech',who:'',now:'only:0,never:1,work_only:on,lists:a1b2c3-0123456789abcdef',back:'only:0,never:0,work_only:on',can_back:false,unknown:false,work_only:false}];
views.reviewed={...on,review};
views.full={...on,last_failure:{...views.failed.last_failure,error:'Not enough free disk space for this backup. It needs about 45.2 GB free.',needs:'45.2 GB'}};
// Two files a container left unreadable: said, with when it ran; an older snapshot's clean-up that failed that night is not a failed backup
views.unreadable={...on,nightly:{...on.nightly,unreadable:2},last_failure:{kind:'clean-up',ok:false,at:on.nightly.at,error:'restic forget failed (exit 11)'}};
let mode='off',hosted=false;const calls=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');let body='';
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 const brand={'/brand/avatar.png':'brand/app-icon-192.png','/brand/avatar-blink.png':'brand/avatar-blink.png'}[url.pathname];
 if(brand){res.setHeader('Content-Type','image/png');res.end(readFileSync(new URL('../'+brand,import.meta.url)));return}
 res.setHeader('Content-Type','application/json');
 if(url.pathname==='/api/action'){for await(const c of req)body+=c;const r=JSON.parse(body);calls.push([r.action,r.args]);
  if(r.action==='export_status'){res.end(JSON.stringify({hosted,export:null,import:null,commands:[],restored:mode==='reviewed'}));return}
  if(r.action==='backup_status'){res.end(JSON.stringify(views[mode]));return}
  if(r.action==='backup_key'&&hosted){mode='hostedMade';res.end(JSON.stringify({...hostedMade,new_key:FAKE_KEY}));return}
  if(r.action==='backup_setup'||r.action==='backup_key'){mode='on';res.end(JSON.stringify({...on,nightly:r.action==='backup_key'?on.nightly:null,running:true,new_key:FAKE_KEY}));return}
  if(r.action==='backup_review'){views.reviewed={...on,review:views.reviewed.review.filter(i=>i.id!==r.args.id)};res.end(JSON.stringify(views.reviewed));return}
  if(r.action==='backup_now'){res.end(JSON.stringify({...on,running:true}));return}
  res.end('{}');return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],hours,
  skills:{skills:[],waiting:0,targets:[],folder:'skills/the-machine'},model_usage:[],model_status:{model:'openai/example-model',provider:'openai',windows:[],checked_at:new Date().toISOString()},
  ...(hosted?{manage_url:'https://account.example/setup',account_url:'https://account.example/account'}:{})}));return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const errors=[];let browser;
const shot=async(page,name)=>{if(process.env.SHOTS)await page.locator('#settings-export').screenshot({path:`${process.env.SHOTS}/${name}.png`})};
const fits=page=>page.evaluate(()=>{const box=document.querySelector('#export-list').getBoundingClientRect();return document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('#settings-export :is(button,a,input,code)')].every(b=>{const x=b.getBoundingClientRect();return!x.width||x.right<=Math.min(innerWidth,box.right)+0.5&&x.left>=box.left-0.5})});
const row='[data-export-option="backup"]';
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[390,844]])for(const scheme of ['light','dark']){
  const tag=`${width}-${scheme}`;
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,acceptDownloads:true}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  await context.addInitScript(()=>{window.print=()=>{self.printed=document.querySelector('#backup-print')?.innerText||'';dispatchEvent(new Event('afterprint'))}});
  page.on('pageerror',e=>errors.push(e.message));
  const open=async m=>{mode=m;hosted=m.startsWith('hosted');await page.goto('about:blank');await page.goto(base+'/#settings/general');await page.locator(`#export-list ${row} small`).filter({hasNotText:'Checking'}).waitFor();
   await page.locator('#settings-export').scrollIntoViewIfNeeded()};
  // Its state can't be read (the connection broke): asked again after a moment, not over and over at once
  if(tag==='1440-light'){let asked=[];await page.route('**/api/action',route=>{if(route.request().postDataJSON().action!=='backup_status')return route.fallback();asked.push(Date.now());return route.abort()});
   await page.goto(base+'/#settings/general');await page.locator(row).waitFor();await settled(()=>asked.length>1,true,'it asks again');assert.ok(asked[1]-asked[0]>4000,'after a few seconds');await page.unroute('**/api/action')}
  // Off, without restic: no Set up, it says what is missing
  await open('norestic');
  assert.equal(await page.locator('#export-list [data-export-option]').first().getAttribute('data-export-option'),'backup');
  assert.equal(await page.locator(`${row} small`).first().innerText(),'Backups need a small program called restic. Install it with: sudo apt install restic');assert.ok(await fits(page),tag);await shot(page,`backup-norestic-${tag}`);
  assert.equal(await page.locator(`${row} button`).count(),0);
  await open('nomanager');assert.equal(await page.locator(`${row} a[href="https://restic.net"]`).count(),1);
  // Off: Set up asks where; Turn on sends it and shows the key once
  await open('off');
  assert.ok((await page.locator(`${row} small`).first().innerText()).startsWith('Every night, encrypted'));
  await page.locator('[data-export-go="backup:form"]').click();
  await page.locator('#backup-where').fill('/media/backup-disk/machine');
  assert.ok(await fits(page),tag);await shot(page,`backup-off-${tag}`);
  await page.locator('[data-export-go="backup:setup"]').click();
  await page.locator('.backup-key code').waitFor();
  assert.deepEqual(calls.findLast(c=>c[0]==='backup_setup')[1],{repository:'/media/backup-disk/machine'});
  assert.equal(await page.locator('.backup-key code').innerText(),FAKE_KEY);
  // it wraps between its groups only: each group stays on one line
  assert.ok(await page.$$eval('.backup-key code span',s=>s.length===9&&s.every(g=>g.getClientRects().length===1&&g.getBoundingClientRect().height<40)),tag);
  assert.ok(await fits(page),tag);await shot(page,`backup-key-${tag}`);
  // Print: a page of its own with the key; Save as file: a text file with it
  await page.locator('[data-export-go="backup:print"]').click();
  assert.ok((await page.evaluate(()=>self.printed)).includes(FAKE_KEY));
  const [file]=await Promise.all([page.waitForEvent('download'),page.locator('[data-export-go="backup:save"]').click()]);
  assert.equal(file.suggestedFilename(),'the-machine-recovery-key.txt');
  assert.ok(readFileSync(await file.path(),'utf8').includes(FAKE_KEY));
  // I saved it: gone from the page and from its memory
  await page.locator('[data-export-go="backup:done"]').click();
  assert.equal(await page.locator('.backup-key').count(),0);
  assert.equal(await page.evaluate(()=>bk.key),null);
  assert.ok(!(await page.content()).includes(FAKE_KEY));
  // On: the last backup, Back up now, and New key behind a confirm
  await open('on');
  assert.ok((await page.locator(`${row} small`).first().innerText()).startsWith('Last backup'));
  assert.ok(await fits(page),tag);await shot(page,`backup-on-${tag}`);
  await page.locator('[data-export-go="backup:now"]').click();
  await page.locator(row,{hasText:'Backing up…'}).waitFor();
  await open('on');
  await page.locator('[data-export-go="backup:ask"]').click();
  await page.locator('[data-export-go="backup:key"]').waitFor();
  assert.ok(await fits(page),tag);await shot(page,`backup-newkey-${tag}`);
  await page.locator('[data-export-go="backup:key"]').click();
  await page.locator('.backup-key code').waitFor();
  assert.equal(calls.filter(c=>c[0]==='backup_key').length>0,true);
  // After a restore: each setting by name, what it is now and what it was; Keep and Put back settle one at a time
  views.reviewed={...on,review};await open('reviewed');
  const items=page.locator('.backup-review .export-opt');
  assert.equal(await items.count(),6);
  assert.equal(await items.nth(0).locator('strong').innerText(),'Acme Rockets: Who knows someone');
  assert.equal(await items.nth(0).locator('small').innerText(),'Now: Ask first. Before the restore: Always.');
  assert.equal(await items.nth(1).locator('strong').innerText(),'Robin Example: Access');
  assert.equal(await items.nth(1).locator('small').innerText(),'Restricted: Off. Before: Read.');
  assert.equal(await items.nth(2).locator('[data-export-go^="backup:back"]').count(),0);  // only Keep: changed in its own Settings
  assert.equal(await items.nth(3).locator('small').innerText(),"Can't tell if its lists changed.");  // an older journal: never 'Set'
  assert.equal(await items.nth(3).locator('[data-export-go^="backup:back"]').count(),0);
  assert.equal(await items.nth(4).locator('small').innerText(),'Its Work-only setting changed since the backup.');
  assert.equal(await items.nth(5).locator('small').innerText(),'Its lists changed since the backup.');
  assert.ok(!/ai_level|relationships|\brestricted\b|\bkept\b|_/.test(await page.locator('.backup-review').innerText()));
  assert.ok(await fits(page),tag);await shot(page,`backup-review-${tag}`);
  await page.locator('[data-export-go="backup:back-1"]').click();
  await items.nth(1).locator('strong',{hasText:'Robin'}).waitFor({state:'detached'});
  assert.deepEqual(calls.findLast(c=>c[0]==='backup_review')[1],{id:1,choice:'back'});
  await page.locator('[data-export-go="backup:keep-2"]').click();
  await page.locator('[data-export-go="backup:keep-2"]').waitFor({state:'detached'});
  assert.deepEqual(calls.findLast(c=>c[0]==='backup_review')[1],{id:2,choice:'keep'});
  // A failed night says so, without what restic printed
  await open('failed');
  assert.equal(await page.locator(`${row} small`).first().innerText(),'The last backup didn’t finish. It tries again tonight.');
  await open('full');
  assert.equal(await page.locator(`${row} small`).first().innerText(),'Not enough free disk space for this backup. It needs about 45.2 GB free.');
  assert.ok(await fits(page),tag);await shot(page,`backup-full-${tag}`);
  await open('unreadable');
  const said=await page.locator(`${row} small`).first().innerText();
  assert.match(said,/^Last backup .+\. 2 unreadable files left out\.$/);
  assert.ok(await fits(page),tag);await shot(page,`backup-unreadable-${tag}`);
  // Hosted: the server backs it up; the key is made on the Machine and shown once the same way
  await open('hostedNone');
  assert.ok((await page.locator(`${row} small`).first().innerText()).startsWith('Your server backs up every night.'));
  assert.equal(await page.locator('[data-export-go="backup:form"],[data-export-go="backup:now"]').count(),0);
  assert.ok(await fits(page),tag);await shot(page,`backup-hosted-${tag}`);
  await page.locator('[data-export-go="backup:key"]').click();
  assert.equal(await page.locator('.backup-key code').innerText(),FAKE_KEY);
  await page.locator('[data-export-go="backup:done"]').click();
  assert.ok((await page.locator(`${row} small`).first().innerText()).endsWith('It goes into tonight’s backup.'));
  assert.ok(await fits(page),tag);await shot(page,`backup-hosted-made-${tag}`);
  await page.locator('[data-export-go="backup:ask"]').click();
  assert.equal(await page.locator('.export-ask small').innerText(),'The current key stops opening your backup.');
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('backup dashboard ok');
}finally{await browser?.close();server.close()}
