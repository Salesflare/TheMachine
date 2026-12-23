import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A card added to the to-do list restyles that card, not every other one. A rule whose last part is any element behind a
// sibling or a :has() (.xp-text>*+*, #send-dialog:has(#send-ctx)>*) makes Chrome look at the whole list's style again on
// each card that comes or goes, wherever in the page the rule itself applies: with 142 to-dos that was 9,300 elements a
// time on a phone. Name what the rule is for instead: a class, a tag, or :where(:not(:first-child)) for *+*.
const dashboard=await dashboardPage(),now=new Date().toISOString(),OPEN=60;
const cards=Array.from({length:OPEN},(_,i)=>({id:(i+1).toString(16).padStart(16,'0'),title:'To-do number '+i,body:'Something to look at.',status:'pending',scope:'work',created_at:now,event_ids:[i+1]}));
const state={suggestions:cards,promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}};
const server=createServer((req,res)=>{const path=new URL(req.url,'http://fixture.invalid').pathname;res.setHeader('Content-Type',path==='/'?'text/html':'application/json');
 if(path.startsWith('/brand/'))res.statusCode=404;res.end(path==='/'?dashboard:path==='/api/status'?JSON.stringify(state):'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 const context=await browser.newContext({viewport:{width:390,height:844},locale:'en-US'});await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
 const page=await context.newPage();await page.goto('http://127.0.0.1:'+server.address().port+'/');
 await page.waitForFunction(n=>document.querySelectorAll('#suggestions article.card').length===n,OPEN);
 await page.waitForFunction(()=>typeof drawnWhole!=='undefined'&&drawnWhole);
 const cdp=await context.newCDPSession(page),events=[];cdp.on('Tracing.dataCollected',e=>events.push(...e.value));
 const ended=new Promise(r=>cdp.once('Tracing.tracingComplete',r));
 await cdp.send('Tracing.start',{transferMode:'ReportEvents',traceConfig:{includedCategories:['devtools.timeline','blink.user_timing']}});
 const own=await page.evaluate(()=>{const all=document.querySelectorAll('#suggestions article.card'),card=all[all.length-1],more=card.cloneNode(true);more.id='probe';
  getComputedStyle(card).color;document.body.offsetHeight;performance.mark('probe-start');card.after(more);document.body.offsetHeight;performance.mark('probe-end');
  // the mark at the end of a list that is drawn in parts goes (listPart): what waited behind it shows, and only that restyles
  const rest=document.createElement('i'),after=document.createElement('details');rest.id='list-rest';rest.hidden=true;more.after(rest,after);listWait();document.body.offsetHeight;
  const hid=getComputedStyle(after).display;performance.mark('rest-start');rest.remove();listWait();document.body.offsetHeight;performance.mark('rest-end');
  if(hid!=='none'||getComputedStyle(after).display==='none')throw Error('what follows the list waits for its end');return more.querySelectorAll('*').length+1});
 await cdp.send('Tracing.end');await ended;
 const at=name=>events.find(e=>e.name===name).ts,between=(a,b)=>events.filter(e=>e.name==='UpdateLayoutTree'&&e.ts>=at(a)&&e.ts<=at(b)),passes=between('probe-start','probe-end');
 const restyled=passes.reduce((n,e)=>n+(e.args.elementCount||0),0);
 assert.ok(passes.length,'the pass was seen');
 // a few rules on a bare tag still look at each button or label of the list (.card .actions button:first-child): well under a third of it
 assert.ok(restyled>=own*.5&&restyled<=own*OPEN/3,`one more card of ${own} elements restyled ${restyled}, of ${own*OPEN} in the list`);
 const end=between('rest-start','rest-end').reduce((n,e)=>n+(e.args.elementCount||0),0);assert.ok(end>0&&end<=own*OPEN/3,`the end of the list restyled ${end}`);
 console.log('restyled',restyled,'of a card with',own,'and at the end',end);
}finally{await browser.close();server.close()}
