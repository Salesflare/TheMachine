import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Settings (the gear in the header): Work hours show the saved hours, toggle work days and save through
// set_work_hours; the device's theme and notifications sit there too. On a phone it fits the screen.
const dashboard=await dashboardPage();
let hours={days:[1,2,3,4,5],start:'08:00',end:'23:00',morning:'09:00',timezone:'Europe/Amsterdam',digest_at:'08:30',evening_time:'22:45',saveable:true};
// as hours() answers: the evening digest's time in effect, its own or 15 minutes before Until
const evening=a=>a.evening_at||(([h,m])=>{const x=(h*60+ +m+1425)%1440;return String(x/60|0).padStart(2,'0')+':'+String(x%60).padStart(2,'0')})(a.end.split(':'));
const saved=[],pairing=[];let locale=null;
const server=createServer((req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],connectors:[],hours,...(locale?{locale}:{})}));return}
 if(url.pathname==='/pair/fixture'){res.setHeader('Content-Type','text/html');res.end('<title>Pair</title>');return}
 if(url.pathname==='/api/action'){let body='';req.on('data',c=>body+=c);req.on('end',()=>{const {action,args}=JSON.parse(body);
   if(action==='ai_pair_start'){pairing.push(action);res.end(JSON.stringify({url:'http://127.0.0.1:'+server.address().port+'/pair/fixture',code:'ABCD-EFGH',state:'waiting'}));return}
   if(action==='ai_pair_state'){pairing.push(action);res.end(JSON.stringify({state:'paired',reach:{paired:true}}));return}
   if(action!=='set_work_hours'){res.end('{}');return}saved.push({action,args});
   if(!args.days.length){res.statusCode=400;res.end(JSON.stringify({error:'Pick at least one work day'}));return}
   hours={...args,evening_time:evening(args),saveable:true};res.end(JSON.stringify(hours))});return}
 if(url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')){res.statusCode=404;res.end();return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[];let browser;
// Save, and wait for this save itself: the last one's "Work hours saved." can still be showing (4.5 s)
const save=async page=>{const n=saved.length;await page.locator('#hours-save').click();
 for(const end=Date.now()+15000;saved.length===n;){assert.ok(Date.now()<end,'the save was never sent');await new Promise(r=>setTimeout(r,20))}
 await page.locator('#notice,#toast',{hasText:'Work hours saved.'}).first().waitFor()};
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const context=await browser.newContext({viewport:{width:390,height:844},timezoneId:'America/New_York'}),page=await context.newPage();
 await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:'+server.address().port);
 assert.equal(await page.locator('#health #hours').count(),0);  // not on Connections any more
 await navClick(page.locator('#open-settings'));
 await page.locator('#theme-toggle').waitFor();  // General first
 assert.equal(await page.locator('#open-settings').getAttribute('aria-current'),'page');
 assert.equal(await page.locator('#inbox').isHidden(),true);
 assert.equal(await page.locator('#open-settings .lbl').isHidden(),true);  // just the gear on a phone
 assert.equal(await page.locator('#settings #theme-toggle').isVisible(),true);
 assert.equal(await page.locator('#settings-fleet').isHidden(),true);  // no Fleet here
 assert.match(await page.locator('#settings-more').textContent(),/More settings live on this Machine\. Learn more/);
 // self-hosted, not paired: a way onto The Machine Network (Friends, free) or a Fleet, marked Beta
 assert.match(await page.locator('#settings-more').textContent(),/The Machine Network/);
 assert.equal(await page.locator('#settings-more .alpha').textContent(),'Beta');
 assert.equal(await page.locator('#settings-more a:not([href*="/help/"])').count(),0);  // a button, not an inline link (only Learn more)
 assert.equal(await page.locator('#settings-cloud').textContent(),'Join the Network');
 assert.equal(await page.locator('#settings-cloud').getAttribute('href'),'https://app.themachine.computer/start');  // the Network or a Fleet, kept through sign-in
 assert.equal(await page.locator('#settings-cloud').getAttribute('target'),'_blank');
 // ...which pairs in one click: the account's pair page in a new tab, then this Machine picks the pairing up by itself
 // (no code to copy, no restart), and says so
 assert.match(await page.locator('#settings-more').textContent(),/One click pairs this Machine with your account\./);
 {const [tab]=await Promise.all([context.waitForEvent('page'),page.locator('#settings-cloud').click()]);
  await tab.waitForURL(/\/pair\/fixture$/);await tab.close()}
 await page.locator('#notice',{hasText:'Paired with your account'}).waitFor({timeout:8000});
 assert.deepEqual([...new Set(pairing)],['ai_pair_start','ai_pair_state']);
 {const r=await page.evaluate(()=>{const t=document.querySelector('#settings-more').getBoundingClientRect(),b=document.querySelector('#settings-cloud').getBoundingClientRect();return b.left>=t.right-1&&b.right<=innerWidth});assert.equal(r,true)}  // right of the text on a phone too, as every setting row
 // section notes sit under their titles, not off to the right
 const head=await page.locator('#settings .section-head:visible').first().evaluate(e=>{const h=e.querySelector('h2').getBoundingClientRect(),p=e.querySelector('p').getBoundingClientRect();return {below:p.top>=h.bottom-1,left:Math.abs(p.left-h.left)<2}});
 assert.deepEqual(head,{below:true,left:true});
 await page.locator('#settings-tabs [data-settings-tab="notify"]').click();await page.locator('#hours').waitFor();
 assert.deepEqual(await page.locator('#hours-days [aria-pressed="true"]').allTextContents(),['Mon','Tue','Wed','Thu','Fri']);
 assert.equal(await page.locator('#hours-start').inputValue(),'08:00');
 assert.equal(await page.locator('#hours-end').inputValue(),'23:00');
 assert.equal(await page.locator('#hours-morning').inputValue(),'09:00');
 assert.equal(await page.locator('#hours-digest').inputValue(),'08:30');
 assert.equal(await page.locator('#hours-evening').inputValue(),'22:45');  // a quarter of an hour before Until
 assert.equal(await page.locator('#hours-zone').inputValue(),'Europe/Amsterdam');
 // Fits a phone: nothing wider than the screen.
 assert.ok(await page.evaluate(()=>document.querySelector('#hours').getBoundingClientRect().right<=innerWidth));
 // This device is elsewhere: one tap takes its zone.
 assert.match(await page.locator('#hours-detect').textContent(),/America\/New_York/);
 await page.locator('#hours-detect').click();
 assert.equal(await page.locator('#hours-zone').inputValue(),'America/New_York');
 await page.locator('#hours-days [data-day="5"]').click();
 await page.locator('#hours-days [data-day="7"]').click();
 await page.locator('#hours-start').fill('09:00');
 await page.locator('#hours-end').fill('17:30');
 await page.locator('#hours-morning').fill('08:15');
 // The evening digest's time, like the morning's: while untouched it follows Until, and then saves as none (Until's)
 assert.equal(await page.locator('#hours-evening').inputValue(),'17:15');
 assert.equal(await page.locator('#hours-preview, [data-evening-preview], [data-evening-copy]').count(),0);  // no preview here
 await save(page);
 assert.deepEqual(saved.at(-1),{action:'set_work_hours',args:{days:[1,2,3,4,7],start:'09:00',end:'17:30',morning:'08:15',digest_at:'08:30',evening_at:null,timezone:'America/New_York'}});
 // a time of its own stays when Until changes
 await page.locator('#hours-evening').fill('16:30');
 await page.locator('#hours-end').fill('18:00');
 assert.equal(await page.locator('#hours-evening').inputValue(),'16:30');
 await save(page);
 assert.equal(saved.at(-1).args.evening_at,'16:30');
 assert.equal(await page.locator('#hours-evening').inputValue(),'16:30');  // kept after the save
 // A refresh keeps what was saved.
 await page.evaluate(()=>refresh());
 assert.deepEqual(await page.locator('#hours-days [aria-pressed="true"]').allTextContents(),['Mon','Tue','Wed','Thu','Sun']);
 assert.equal(await page.locator('#hours-detect').isHidden(),true);
 // No work day at all is refused before it is sent.
 const before=saved.length;
 for(const day of [1,2,3,4,7])await page.locator(`#hours-days [data-day="${day}"]`).click();
 await page.locator('#hours-save').click();
 assert.match(await page.locator('#hours-error').textContent(),/at least one work day/);
 assert.equal(saved.length,before);
 // A refresh while editing does not undo the edit.
 await page.evaluate(()=>refresh());
 assert.equal(await page.locator('#hours-days [aria-pressed="true"]').count(),0);
 // The morning digest follows Snoozes land at (timeutil.digest_floor): moved later, the snoozes take it along with its
 // gap; earlier, it stays; a digest set before the snoozes moves to 5 minutes after them, and says so.
 hours={days:[1,2,3,4,5],start:'08:00',end:'23:00',morning:'08:00',timezone:'America/New_York',digest_at:'08:30',saveable:true};
 await page.reload();await navClick(page.locator('#open-settings'));await page.locator('#settings-tabs [data-settings-tab="notify"]').click();
 await page.locator('#hours-morning').fill('08:45');
 assert.equal(await page.locator('#hours-digest').inputValue(),'09:15');
 assert.equal(await page.locator('#hours-digest-note').textContent(),'Morning digest moved to 09:15, after snoozes land.');  // a 24-hour clock
 assert.equal(await page.locator('#hours-error').textContent(),'');  // a note under the field, not an error
 // A 12-hour clock reads the note's time the way the dashboard writes every other time (fmtHM).
 locale={locale:'en-US',region:'US',language:'en',language_set:true,clock:'auto',hour12:true,auto_hour12:true,date_locale:'en-US',languages:{en:'English'}};
 await page.reload();await navClick(page.locator('#open-settings'));await page.locator('#settings-tabs [data-settings-tab="notify"]').click();
 await page.locator('#hours-morning').fill('08:45');
 assert.match(await page.locator('#hours-digest-note').textContent(),/^Morning digest moved to 9:15\sAM, after snoozes land\.$/);
 // Typed digit by digit the field passes through 01:00 on the way to 10:00: the digest keeps its half hour after the
 // snoozes, and goes back with them
 locale=null;
 await page.reload();await navClick(page.locator('#open-settings'));await page.locator('#settings-tabs [data-settings-tab="notify"]').click();
 {const box=page.locator('#hours-morning'),times=()=>page.evaluate(()=>[document.querySelector('#hours-morning').value,document.querySelector('#hours-digest').value,document.querySelector('#hours-digest-note').textContent]);
  await box.focus();await page.keyboard.press('1');assert.deepEqual(await times(),['01:00','08:30','']);
  await page.keyboard.press('0');assert.deepEqual(await times(),['10:00','10:30','Morning digest moved to 10:30, after snoozes land.']);
  await box.fill('08:00');assert.deepEqual(await times(),['08:00','08:30','']);await box.blur()}
 await page.locator('#hours-morning').fill('08:45');await page.locator('#hours-morning').blur();
 await page.locator('#hours-morning').fill('08:15');
 assert.equal(await page.locator('#hours-digest').inputValue(),'09:15');
 await page.locator('#hours-digest').fill('08:00');
 assert.equal(await page.locator('#hours-digest').inputValue(),'08:20');
 assert.equal(await page.locator('#hours-digest').getAttribute('min'),'08:20');
 await save(page);
 assert.equal(saved.at(-1).args.morning+' '+saved.at(-1).args.digest_at,'08:15 08:20');
 assert.deepEqual(await page.evaluate(()=>[digestFloor('08:30',{morning:'17:58',start:'08:00',end:'18:00'}),digestFloor('08:30',{morning:'23:58',start:'00:00',end:'00:00'}),digestFloor('10:00',{morning:'09:00',start:'08:00',end:'23:00'})]),['08:30','08:30','10:00']);
 // Not saveable here (no config file): shown, read-only, in plain words; the file and its key under Show more.
 hours={...hours,saveable:false};
 await page.reload();await navClick(page.locator('#open-settings'));
 assert.equal(await page.locator('#hours-save').isDisabled(),true);
 assert.equal(await page.locator('#hours-error').textContent(),'This can’t be changed on this Machine.');
 assert.equal(await page.locator('#hours-more details.cant-save[open]').count(),0);
 await page.locator('#hours-more summary').click();
 assert.equal(await page.locator('#hours-more p').textContent(),'Set in config.json (work_hours) on this computer.');
 // Another tab clears the gear; the gear brings Settings back. Light mode reads well too.
 await navClick(page.locator('nav [data-tab="feedback"]'));
 assert.equal(await page.locator('#open-settings').getAttribute('aria-current'),'false');
 assert.equal(await page.locator('#settings').isHidden(),true);
 await navClick(page.locator('#open-settings'));await page.locator('#settings-tabs [data-settings-tab="general"]').click();const was=await page.evaluate(()=>document.documentElement.dataset.theme);
 await page.locator('#theme-toggle').click();
 assert.notEqual(await page.evaluate(()=>document.documentElement.dataset.theme),was);
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 await page.setViewportSize({width:1100,height:900});
 assert.equal(await page.locator('#open-settings .lbl').isVisible(),true);
 assert.deepEqual(errors,[]);
 console.log('hours dashboard ok');
}finally{await browser?.close();server.close()}
