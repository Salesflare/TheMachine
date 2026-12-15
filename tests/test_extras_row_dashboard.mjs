import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {EXTRA_BLOCKS,NOW,STATES,base} from './head-states.mjs';
const {chromium}=await import('./browser.mjs');

// More than three extras over the to-dos fold into one row that names them (dashboard/todos-extras.js): three or fewer
// show as they are, a press on a name shows that one, All all of them, each works as it does alone, and what went wrong
// never folds. How every state looks and lines up: tests/test_head_states_dashboard.mjs.
const ROOT=new URL('..',import.meta.url),dashboard=await dashboardPage(),full=STATES['every extra, in the row'],E=full.is;
let status=base();const posts=[],errors=[];
const server=createServer(async(req,res)=>{const path=new URL(req.url,'http://fixture.invalid').pathname,send=(type,body)=>{res.setHeader('Content-Type',type);res.end(body)};
 if(path==='/')return send('text/html',dashboard);
 if(req.method==='POST'){let s='';for await(const c of req)s+=c;posts.push(JSON.parse(s||'{}'));return send('application/json','{}')}
 if(path==='/api/status')return send('application/json',JSON.stringify(status));
 if(/^\/brand\/[\w.-]+$/.test(path))try{return send(path.endsWith('webp')?'image/webp':'image/png',await readFile(new URL(path.slice(1),ROOT)))}catch{}
 send('application/json','{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const url='http://127.0.0.1:'+server.address().port+'/';
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const BLOCK={...EXTRA_BLOCKS,nudge:null,kept:null},KINDS=Object.keys(BLOCK).filter(k=>BLOCK[k]);
const find=n=>['setup-card','milestone','section-just-done'].includes(n)?'#'+n:'#suggestions>.'+n;
// what the owner sees: the extras on screen, and the row's names
const look=page=>page.evaluate(sel=>({shown:sel.filter(([,s])=>{const e=document.querySelector(s);return !!e&&!e.hidden&&e.getClientRects().length>0}).map(([k])=>k),
 just:!!document.querySelector('#section-just-done~#task-'+state.suggestions[0].id)?.getClientRects().length,row:[...document.querySelectorAll('.extras [data-extra]')].map(b=>b.dataset.extra),
 open:[...document.querySelectorAll('.extras .xr[aria-expanded=true]')].map(b=>b.dataset.extra),dots:[...document.querySelectorAll('.extras .xr-stopped')].map(b=>b.dataset.extra),focus:document.activeElement?.dataset?.extra}),KINDS.map(k=>[k,find(BLOCK[k])]));
try{
 for(const width of[390,1280]){
  const context=await browser.newContext({viewport:{width,height:900},hasTouch:width<500,timezoneId:'UTC',locale:'en-US',reducedMotion:'reduce'}),page=await context.newPage();
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());page.on('pageerror',e=>errors.push(e.message));
  await page.clock.setFixedTime(NOW);
  const press=k=>page.locator(`.extras [data-extra="${k}"]`).click(),open=async is=>{status={...base(),...is};await page.goto(url);await page.locator('#section-foryou').waitFor()};
  // three: as they are
  await open({done_milestone:E.done_milestone,digest_row:E.digest_row,recurring_offer:E.recurring_offer});
  let m=await look(page);assert.deepEqual([m.shown,m.row],[['milestone','offer','digest'],[]],`${width}: three show as they are`);
  // a fourth: the row
  status={...status,suggestions:E.suggestions};await page.evaluate(()=>refresh());
  m=await look(page);assert.deepEqual([m.shown,m.row,m.just],[[],['milestone','offer','just','digest','all'],false],`${width}: four fold into the row, Just done with its to-do too`);
  // closing one leaves the rest in the row: three others opening at once would push the to-dos down
  await press('milestone');await page.locator('#milestone [data-ms-close]').click();await page.waitForFunction(()=>!document.querySelector('#milestone'));
  status={...status,done_milestone:null};await page.evaluate(()=>refresh());
  m=await look(page);assert.deepEqual([m.shown,m.row],[[],['offer','just','digest','all']],`${width}: the rest stays folded`);
  await open(status);m=await look(page);assert.deepEqual([m.shown,m.row],[['offer','just','digest'],[]],`${width}: opened again, three show as they are`);

  // from the first drawing on
  await open({...E,connectors:STATES['needs you'].is.connectors,model_pause:STATES['usage limit'].is.model_pause});
  m=await look(page);assert.deepEqual([m.shown,m.row],[[],[...KINDS,'all']],`${width}: every kind has its name in the row`);
  assert.deepEqual(m.dots,['reset'],`${width}: a limit that stopped work keeps its dot`);
  for(const s of['#limit-banner','#needs-you'])assert.ok(await page.locator(s).isVisible(),`${width}: ${s} never folds`);
  assert.ok((await page.locator('.extras .xr').allTextContents()).every(t=>t.trim().length>2),`${width}: each has words`);
  for(const k of KINDS){await press(k);m=await look(page);assert.deepEqual([m.shown,m.open,m.just],[[k],[k],k==='just'],`${width}: ${k} opens alone`);
   // a redraw keeps it
   await page.evaluate(()=>render());assert.deepEqual((await look(page)).shown,[k],`${width}: ${k} stays open through a redraw`)}
  await press(KINDS.at(-1));assert.deepEqual((await look(page)).shown,[],`${width}: a second press closes it`);
  // what it offers works from there
  await press('offer');posts.length=0;await page.locator('[data-rp-offer=no]').click();await page.waitForFunction(()=>!document.querySelector('.repeat-offer'));assert.equal(posts.length,1);
  m=await look(page);assert.ok(!m.row.includes('offer')&&!m.shown.length,`${width}: answered, its name goes too`);
  // All, and back, from the keyboard
  await page.locator('.extras [data-extra=all]').focus();await page.keyboard.press('Enter');m=await look(page);
  assert.deepEqual([m.shown,m.just,m.row,m.focus],[KINDS.filter(k=>k!=='offer'),true,[''],''],`${width}: All shows them all`);
  await page.keyboard.press('Enter');m=await look(page);assert.deepEqual([m.shown,m.focus],[[],'all'],`${width}: Show less folds them, the focus stays on the row`);
  // a chat has the page to itself, and leaving it brings the row back as it was
  await page.evaluate(()=>{location.hash='#chat='+state.suggestions.find(s=>s.status==='prepared').id});await page.waitForFunction(()=>document.body.classList.contains('chat-open'));
  assert.equal(await page.locator('.extras').isVisible(),false);
  await page.goBack();await page.waitForFunction(()=>!document.body.classList.contains('chat-open'));await page.locator('.extras').waitFor();
  assert.deepEqual((await look(page)).shown,[]);
  // first mailbox first: that card never folds
  assert.ok(await page.evaluate(()=>{const e=document.querySelector('#setup-card');e.classList.add('mail-first');xrSync();const on=e.getClientRects().length>0;e.classList.remove('mail-first');xrSync();return on||document.querySelector('#inbox').dataset.extras}),`${width}`);
  await context.close()}
 assert.deepEqual(errors,[]);console.log('extras: three as they are, more in one row, each opens alone, all at once, and the notices stay');
}finally{await browser.close();server.close()}
