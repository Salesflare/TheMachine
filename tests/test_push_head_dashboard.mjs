import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet,trackRequests} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// On a phone a window that shows one thing is a pushed screen (events-pushed.css): Back on the left, ⋮ on the right, each
// in its own column, and a long title that wraps between them with every line starting after Back, never against it.
// The message viewer with a long subject and a to-do's result with a long title, at 390 in light and dark.
// SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage(),shots=process.env.SHOTS;
const now='2026-12-04T12:00:00Z';
const SUBJECT='Media opportunity with the company that built brands for well-known speakers and authors in three countries';
const card=(id,extra)=>({id:id.padEnd(16,'0'),title:SUBJECT,body:'',status:'pending',scope:'work',created_at:now,event_ids:[7],source_line:'Email from Sam Rivera',...extra});
const cards=[card('mail'),card('result',{status:'prepared',preparation_status:'done',result_files:[{name:'result.md',path:'result.md'}]})];
const original={kind:'email',view:'email',source:'gmail.message',event_id:7,from:'Sam Rivera <sam@media.example>',to:'reader@example.com',occurred_at:now,
 title:SUBJECT,body:'Hello,\n\nA short note about working together.\n\nSam',url:'https://mail.google.com/mail/u/#all/18c0ffee00000007'};
const server=createServer(async(req,res)=>{for await(const _ of req);const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/originals'){res.end(JSON.stringify({originals:[original]}));return}
 if(url.pathname==='/api/result'){res.end(JSON.stringify({text:'# What I found\n\nThe sender works with speakers and authors.'}));return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const GAP=4;
// Back, the title's lines and ⋮ as they are drawn
const head=(page,sel)=>page.evaluate(sel=>{const d=document.querySelector(sel),h=d.querySelector('.snooze-heading'),h2=h.querySelector('h2'),
  back=h.querySelector(':scope>button:last-child'),more=h.querySelector('.reply-kebab:not([hidden])'),r=e=>e.getBoundingClientRect().toJSON(),
  range=document.createRange();range.selectNodeContents(h2);const lines=[...range.getClientRects()].filter(x=>x.width>0);
 const b=r(back),x=b.left+b.width/2,tap=[b.top-6,b.bottom+3].every(y=>document.elementFromPoint(x,y)===back);
 return {pushed:d.classList.contains('push-screen'),label:back.ariaLabel,back:b,tap,more:more&&r(more),title:r(h2),
  lines:[...new Set(lines.map(x=>Math.round(x.top)))].length,left:Math.min(...lines.map(x=>x.left)),right:Math.max(...lines.map(x=>x.right))}},sel);
function check(m,name){
 assert.ok(m.pushed,name+': a pushed screen');assert.equal(m.label,'Back');
 assert.ok(m.back.width>=44&&m.tap,name+': Back is a 44px tap target, its ::after making it taller '+JSON.stringify(m.back));
 assert.ok(m.lines>=2,name+': the long title wraps '+m.lines);
 assert.ok(m.left>=m.back.right+GAP,`${name}: every line of the title starts after Back and a gap: ${m.left} ${m.back.right}`);
 assert.ok(Math.abs(m.left-m.title.left)<1,name+': the lines start at the title\'s own left edge');
 if(m.more){assert.ok(m.more.left>=m.right,`${name}: ⋮ keeps its own column: ${m.more.left} ${m.right}`);assert.ok(m.more.width>=34)}
 assert.ok(m.back.left>=0,name+': Back is on screen')}
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const scheme of ['light','dark']){
  const context=await browser.newContext({viewport:{width:390,height:844},deviceScaleFactor:shots?3:1,colorScheme:scheme,locale:'en-US',timezoneId:'Europe/Brussels',reducedMotion:'reduce'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();trackRequests(page);page.on('pageerror',e=>errors.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/`);await page.locator('#task-'+cards[0].id).waitFor();
  const shot=async name=>{if(shots)await page.evaluate(()=>document.activeElement?.blur()),await page.screenshot({path:`${shots}/${name}-390-${scheme}.png`})};
  await page.evaluate(id=>openEmail(id),cards[0].id);await page.locator('#email-dialog[open] .reply-kebab').waitFor();await quiet(page);
  const viewer=await head(page,'#email-dialog');assert.ok(viewer.more,'the viewer has its ⋮');await shot('viewer');check(viewer,'viewer');
  await page.keyboard.press('Escape');
  await page.evaluate(id=>openResult(id),cards[1].id);await page.locator('#result-dialog[open]').waitFor();await quiet(page);
  await shot('result');check(await head(page,'#result-dialog'),'result');
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('push head dashboard ok');
}finally{await browser?.close();server.close()}
