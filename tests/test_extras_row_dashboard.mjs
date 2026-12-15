import assert from 'node:assert/strict';
import {mkdir,readFile,writeFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {EXTRA_BLOCKS,NOW,STATES,base} from './head-states.mjs';
const {chromium}=await import('./browser.mjs');

// More than three extras over the to-dos fold into one row that names them (dashboard/todos-extras.js): three or fewer
// show as they are, a press on a name shows that one, All all of them, each works as it does alone, and what went wrong
// never folds. How every state looks and lines up: tests/test_head_states_dashboard.mjs.
const ROOT=new URL('..',import.meta.url),dashboard=await dashboardPage(),full=STATES['every extra, in the row'],E=full.is,SHOTS=process.env.SHOTS;
const ASSET={'/brand/avatar.png':'brand/app-icon-192.png','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2'};
let status=base();const posts=[],errors=[];
const server=createServer(async(req,res)=>{const path=new URL(req.url,'http://fixture.invalid').pathname,send=(type,body)=>{res.setHeader('Content-Type',type);res.end(body)};
 if(path==='/')return send('text/html',dashboard);
 if(req.method==='POST'){let s='';for await(const c of req)s+=c;posts.push(JSON.parse(s||'{}'));return send('application/json','{}')}
 if(path==='/api/status')return send('application/json',JSON.stringify(status));
 if(ASSET[path])return send(path.endsWith('png')?'image/png':'font/woff2',await readFile(new URL(ASSET[path],ROOT)));
 const lang=path.match(/^\/i18n\/([\w-]+)\.json$/)?.[1];if(lang)return send('application/json',await readFile(new URL(`../i18n/${lang}.json`,import.meta.url)));
 if(/^\/brand\/[\w.-]+$/.test(path))try{return send(path.endsWith('webp')?'image/webp':'image/png',await readFile(new URL(path.slice(1),ROOT)))}catch{}
 send('application/json','{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const url='http://127.0.0.1:'+server.address().port+'/';
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const BLOCK={...EXTRA_BLOCKS,nudge:null,kept:null},KINDS=Object.keys(BLOCK).filter(k=>BLOCK[k]);
const find=n=>['setup-card','milestone','section-just-done'].includes(n)?'#'+n:'#suggestions>.'+n;
// what the owner sees: the extras on screen, and the row's names
const look=page=>page.evaluate(sel=>({shown:sel.filter(([,s])=>{const e=document.querySelector(s);return !!e&&!e.hidden&&e.getClientRects().length>0}).map(([k])=>k),
 just:!!document.querySelector('#section-just-done~#task-'+state.suggestions[0].id)?.getClientRects().length,row:[...document.querySelectorAll('.xr-row [data-extra]:not([hidden])')].map(b=>b.dataset.extra),all:document.querySelector('.xr-row .xr-all')?.textContent.replace(/\s+/g,' '),
 open:[...document.querySelectorAll('.xr-row .xr[aria-expanded=true]')].map(b=>b.dataset.extra),dots:[...document.querySelectorAll('.xr-row .xr-stopped')].map(b=>b.dataset.extra),focus:document.activeElement?.dataset?.extra}),KINDS.map(k=>[k,find(BLOCK[k])]));
try{
 for(const width of[390,1280]){
  const context=await browser.newContext({viewport:{width,height:900},hasTouch:width<500,timezoneId:'UTC',locale:'en-US',reducedMotion:'reduce'}),page=await context.newPage();
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());page.on('pageerror',e=>errors.push(e.message));
  await page.clock.setFixedTime(NOW);
  const press=k=>page.locator(`.xr-row [data-extra="${k}"]`).click(),open=async is=>{status={...base(),...is};await page.goto(url);await page.locator('#section-foryou').waitFor()};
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
  // those that need the owner most first (a limit that stopped work, setup), then as they are drawn; two lines at most,
  // the rest under All with how many there are
  const ORDER=['reset','setup','milestone','offer','just','digest','look'];
  m=await look(page);const seen=m.row.slice(0,-1);
  assert.deepEqual([m.shown,m.row,m.all.trim()],[[],[...ORDER.slice(0,seen.length),'all'],'All '+KINDS.length],`${width}: the row, in order`);
  assert.ok(seen.length>=(width<500?3:KINDS.length),`${width}: ${seen.length} names in sight`);
  // a narrower window fits them again, and back
  if(width>1000){const fit=hide=>page.waitForFunction(hide=>{const b=document.querySelector('.xr-row'),a=b.lastChild;return a.offsetTop-b.offsetTop<2*a.offsetHeight&&[...b.querySelectorAll('.xr')].some(n=>n.hidden)===hide},hide);
   await page.setViewportSize({width:340,height:900});await fit(true);await page.setViewportSize({width,height:900});await fit(false)}
  assert.deepEqual(m.dots,['reset'],`${width}: a limit that stopped work keeps its dot`);
  // the notices never fold
  for(const s of['#limit-banner','#needs-you'])await page.locator(s).waitFor({timeout:5000});
  assert.ok((await page.locator('.xr-row .xr').allTextContents()).every(t=>t.trim().length>2),`${width}: each has words`);
  for(const k of seen){await press(k);m=await look(page);assert.deepEqual([m.shown,m.open,m.just],[[k],[k],k==='just'],`${width}: ${k} opens alone`);
   // a redraw keeps it
   await page.evaluate(()=>render());assert.deepEqual((await look(page)).shown,[k],`${width}: ${k} stays open through a redraw`)}
  await press(seen.at(-1));assert.deepEqual((await look(page)).shown,[],`${width}: a second press closes it`);
  // what it offers works from there
  const under=!seen.includes('offer');await press(under?'all':'offer');posts.length=0;await page.locator('[data-rp-offer=no]').click();await page.waitForFunction(()=>!document.querySelector('.repeat-offer'));assert.equal(posts.length,1);
  if(under)await press('');
  m=await look(page);assert.ok(!m.row.includes('offer')&&!m.shown.length,`${width}: answered, its name goes too`);
  // All, and back, from the keyboard
  await page.locator('.xr-row [data-extra=all]').focus();await page.keyboard.press('Enter');m=await look(page);
  assert.deepEqual([m.shown,m.just,m.row,m.focus],[KINDS.filter(k=>k!=='offer'),true,[''],''],`${width}: All shows them all`);
  await page.keyboard.press('Enter');m=await look(page);assert.deepEqual([m.shown,m.focus],[[],'all'],`${width}: Show less folds them, the focus stays on the row`);
  // a chat has the page to itself, and leaving it brings the row back as it was
  await page.evaluate(()=>{location.hash='#chat='+state.suggestions.find(s=>s.status==='prepared').id});await page.waitForFunction(()=>document.body.classList.contains('chat-open'));
  assert.equal(await page.locator('.xr-row').isVisible(),false);
  await page.goBack();await page.waitForFunction(()=>!document.body.classList.contains('chat-open'));await page.locator('.xr-row').waitFor();
  assert.deepEqual((await look(page)).shown,[]);
  // the first step (connect mail, or the calendar alone) never folds, with the row there
  for(const [connectors,says] of [[[],'sf-mail'],[base().connectors,'sf-one']]){await open({...E,setup_card:{...E.setup_card,calendar:false,dismissed:[]},connectors});await page.locator('.xr-row').waitFor();m=await look(page);
   assert.ok(await page.locator('#setup-card.'+says).isVisible(),`${width}: ${says} stays in sight`);assert.ok(!m.row.includes('setup')&&m.row.at(-1)==='all',`${width}: ${says} has no name in the row`)}
  await context.close()}
 // Every kind at once, in long words and on narrow phones: two lines at most (one on a computer when they fit), All at
 // the right end of the last, and the chips one height, on one baseline, 6px apart, inside the list. SHOTS=<folder>
 // saves each, light and dark.
 const NEED=['kept','reset','nudge','setup','milestone','offer','just','digest','look'],fits=[];
 for(const[width,language]of[[390,'en'],[1280,'en'],[390,'de'],[320,'de'],[390,'ru'],[320,'ru'],[1280,'de'],[1280,'ru']])for(const colorScheme of['light','dark']){
  const context=await browser.newContext({viewport:{width,height:900},hasTouch:width<500,timezoneId:'UTC',locale:'en-US',reducedMotion:'reduce',colorScheme,deviceScaleFactor:SHOTS?2:1}),page=await context.newPage();
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());page.on('pageerror',e=>errors.push(e.message));
  await page.clock.setFixedTime(NOW);status={...base(),...E,locale:{locale:'en-US',region:'US',language,language_set:true,date_locale:language,languages:{en:'English',[language]:language},saveable:true}};
  await page.goto(url);await page.locator('#section-foryou').waitFor();await page.evaluate(async run=>{await document.fonts.ready;(0,eval)(run);await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))},full.run);
  const at=`${language} ${width} ${colorScheme}`,m=await page.evaluate(()=>{const box=document.querySelector('.xr-row'),b=box.getBoundingClientRect(),list=document.querySelector('#inbox').getBoundingClientRect();
   // where the words stand: a probe of no height on the text's baseline
   const base=e=>{const p=document.createElement('i');p.style.cssText='display:inline-block;height:0;width:0';const w=e.matches('.xr')?e.querySelector('span'):Object.assign(document.createElement('span'),{textContent:e.firstChild.textContent});
    if(w.parentNode!==e)e.firstChild.replaceWith(w);w.append(p);const y=p.getBoundingClientRect().bottom;p.remove();if(!e.matches('.xr'))w.replaceWith(w.textContent);return y};
   const chips=[...box.children].filter(c=>!c.hidden).map(c=>{const r=c.getBoundingClientRect(),s=c.querySelector('span');return {name:c.dataset.extra,top:r.top-b.top,left:r.left-b.left,right:r.right-b.left,h:r.height,base:base(c)-b.top,cut:s?s.scrollWidth>s.clientWidth+.5:false}});
   return {chips,width:b.width,inList:b.left>=list.left-.5&&b.right<=list.right+.5,wide:document.documentElement.scrollWidth-innerWidth,all:box.lastChild.textContent.trim()}});
  const bad=x=>assert.fail(`${at}: ${x}`),r=n=>Math.round(n*10)/10,names=m.chips.slice(0,-1),all=m.chips.at(-1),tops=[...new Set(m.chips.map(c=>r(c.top)))];
  fits.push({at,lines:tops.length,names:names.map(c=>c.name),all:m.all});
  if(!m.inList||m.wide>0)bad('runs past the list or the page');
  if(tops.length>2||width>1000&&tops.length>1&&m.chips.reduce((w,c)=>w+c.right-c.left+6,0)<=m.width)bad(`${tops.length} lines`);
  assert.deepEqual(names.map(c=>c.name),NEED.slice(0,names.length),`${at}: in order`);assert.match(m.all,/\s9$/,`${at}: All with the number`);
  if(all.name!=='all'||Math.abs(all.right-m.width)>.5||r(all.top)!==tops.at(-1))bad('All is not at the end of the last line');
  for(const c of m.chips){if(c.cut)bad(c.name+"'s words are cut");if(c.left<-.5||c.right>m.width+.5)bad(c.name+' runs past the row')}
  if(new Set(m.chips.map(c=>r(c.h))).size>1)bad('chips of other heights: '+m.chips.map(c=>c.h));
  for(const t of tops){const line=m.chips.filter(c=>r(c.top)===t);
   if(Math.max(...line.map(c=>c.base))-Math.min(...line.map(c=>c.base))>.5)bad(`baselines ${line.map(c=>r(c.base))}`);
   line.slice(1).forEach((c,i)=>{const gap=c.left-line[i].right;if(c.name!=='all'&&Math.abs(gap-6)>.5||gap<5.5)bad(`${r(gap)}px before ${c.name}`)})}
  if(tops.length>1&&Math.abs(tops[1]-tops[0]-m.chips[0].h-6)>.5)bad(`${r(tops[1]-tops[0]-m.chips[0].h)}px between the lines`);
  if(SHOTS){await mkdir(SHOTS,{recursive:true});await page.screenshot({path:`${SHOTS}/${language}-${width}-${colorScheme}.png`,clip:{x:0,y:0,width,height:520}})}
  await context.close()}
 if(SHOTS)await writeFile(SHOTS+'/fits.json',JSON.stringify(fits,null,1));
 assert.deepEqual(errors,[]);console.log('extras: three as they are, more in one row, each opens alone, all at once, and the notices stay');
}finally{await browser.close();server.close()}
