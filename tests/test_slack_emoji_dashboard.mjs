import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
import {quiet} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// A Slack workspace's own emojis as pictures (dashboard/events-own-emoji.js): in Chat, the Inbox and the message viewer with
// its reactions. The name stays in the text: a copy has it, code and times keep it, and it is back when a picture doesn't
// come. The pictures and their addresses come from the real module (dump() in tests/test_slack_emoji.py). Made-up data.
// SLACK_EMOJI_SHOTS=dir saves screenshots at 390 and 1440, light and dark, at 3x.
const {emoji,pictures}=JSON.parse(execFileSync(process.env.PYTHON||'python3',['-c','import sys;sys.path[:0]=[".","tests"];import test_slack_emoji as t;print(t.dump())'],
 {cwd:fileURLToPath(new URL('..',import.meta.url)),encoding:'utf8',maxBuffer:1<<24}));
const raw=await dashboardPage(process.env.PAGE),SCOPE='a1'.repeat(16),shots=process.env.SLACK_EMOJI_SHOTS,at=new Date().toISOString();
const SAID='Ship it :sus: at 10:30:45, `:sus:` in code, a:sus:b, :nobody: and :yes:';
const only=(...names)=>Object.fromEntries(names.map(n=>[n,emoji[n]]));
const lines=[{who:'owner',via:'slack',text:':sus:',emoji:only('sus')},{who:'machine',via:'slack',text:'That one again :party-blob: fine by me.',emoji:only('party-blob')},
 {who:'owner',via:'slack',text:SAID,emoji:only('sus','yes')},{who:'owner',via:'app',text:'typed in the app :sus:'},{who:'machine',via:'slack',text:'And :gone: it is',emoji:only('gone')},
 {who:'machine',via:'slack',text:'The lamps are in.',react:[':sus:',at],emoji:only('sus')},{who:'machine',via:'slack',text:'And the chairs.',react:[':nobody:',at]}]
 .map((l,i)=>({id:i+1,ident:'line-'+i,at,...l}));
const row=(id,what,more)=>({id,thread:'thread'+id,kind:'slack.message',account:'work-slack',channel:'slack',who:'Avery Stone',what,at,state:'unchecked',conversation_state:'open',waits:[],...more});
const rows=[row(1,'Looks :sus: to me',{emoji:only('sus')}),row(2,':party-blob: see you there',{mine:true,emoji:only('party-blob')}),
 row(3,'plain :sus: text',{kind:'whatsapp.message',channel:'whatsapp',account:'wa',who:'Milo Grant'})];
const turn=(id,from,body,more)=>({event_id:id,kind:'slack',view:'chat',chat:'#studio',from,body,occurred_at:at,...more});
const original=turn(1,'Avery Stone','Looks :sus: to me',{emoji:only('sus','party-blob'),reactMode:'multiple',rxCounts:[[':party-blob:',2,true],['🎉',1,false],[':nobody:',1,false]]});
const around={before:[turn(91,'Milo Grant',':sus: :party-blob: 🎉',{occurred_at:new Date(Date.parse(at)-9e5).toISOString(),emoji:only('sus','party-blob')}),turn(92,'Milo Grant',SAID,{occurred_at:new Date(Date.parse(at)-6e5).toISOString(),emoji:only('sus','yes')})],after:[]};
const asked=[];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid'),p=url.pathname;
 const json=x=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(x))};
 if(p==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(p==='/api/slack-emoji'){asked.push(p+url.search);const found=pictures[p+url.search];if(!found){res.statusCode=404;return json({error:'Not available'})}res.setHeader('Content-Type',found[1]);res.end(Buffer.from(found[0],'base64'));return}
 if(p==='/api/session')return json({csrf:'c'.repeat(64),cache_scope:SCOPE});
 if(p==='/api/status')return json({main_chat:true,inbox:true,robot_at_work:true,first_name:'Pat',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
 if(p==='/api/inbox')return json(url.searchParams.has('event')?{row:rows.find(r=>r.id===+url.searchParams.get('event'))}:{items:rows,next:null,channels:[['slack','Slack'],['whatsapp','WhatsApp']],counts:{me:0,them:0,snoozed:0}});
 if(p==='/api/originals')return json(url.searchParams.has('after')?{after:[]}:{originals:[original],around});
 if(p==='/api/events')return json([]);
 if(p==='/api/action'){const r=JSON.parse(body||'{}');if(r.action==='main_chat_view')return json(r.args?.mark==='m1'?{same:true,mark:'m1'}:{lines,older:false,todos:{},thinking:false,working:null,mark:'m1'})}
 if(p.startsWith('/brand/')){const file=await readFile(brandFile(p)).catch(()=>null);if(!file)res.statusCode=404;if(p.endsWith('.svg'))res.setHeader('Content-Type','image/svg+xml');res.end(file||'');return}
 json({})});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[],outside=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
// What a selection of this element copies, and its pictures as [name, drawn]
const copied=(page,q)=>page.$eval(q,e=>{const s=getSelection();s.selectAllChildren(e);const text=s.toString();s.removeAllRanges();return text.trim()});
const drawn=(page,q)=>page.$$eval(q+' .emo-own',x=>x.map(e=>[e.getAttribute('aria-label'),e.title===e.getAttribute('aria-label')&&e.querySelector('img').naturalWidth>0]));
try{for(const [width,scheme] of shots?[[390,'light'],[390,'dark'],[1440,'light'],[1440,'dark']]:[[390,'dark'],[1440,'light']]){
 const phone=width<600,context=await browser.newContext({viewport:{width,height:844},isMobile:phone,hasTouch:phone,colorScheme:scheme,locale:'en-US',serviceWorkers:'block',deviceScaleFactor:shots?3:1});
 await context.route('**/*',r=>{const to=new URL(r.request().url());if(to.hostname==='127.0.0.1'||to.protocol==='data:')return r.continue();outside.push(to.href);return r.abort()});
 const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-${width}-${scheme}.png`})};
 const loaded=q=>page.waitForFunction(q=>{const x=[...document.querySelectorAll(q+' .emo-own img')];return x.length&&x.every(i=>i.complete&&i.naturalWidth)},q);
 const inbox=async()=>{await page.goto('about:blank');await page.goto(base);await page.waitForSelector('#tab-inbox:not([hidden])',{state:'attached'});await page.$eval('#tab-inbox',e=>e.click());
  await page.waitForSelector('[data-ib-event="3"]');await loaded('#ib-list')};
 // Chat: the owner's own line from Slack and the answers; not what was typed in the app
 await page.goto(base+'#chat');await page.waitForSelector('#mc-log [data-line="4"]');await page.waitForFunction(()=>!document.querySelector('#mc-log [data-emo]')&&!document.querySelector('#mc-log [data-line="5"] .emo-own'));
 await loaded('#mc-log');
 const say=n=>`#mc-log [data-line="${n}"] ${n===2||n===5?'.bubble':'.say'}`;
 assert.deepEqual(await drawn(page,say(1)),[[':sus:',true]]);assert.deepEqual(await drawn(page,say(2)),[[':party-blob:',true]]);
 assert.deepEqual(await drawn(page,say(3)),[[':sus:',true]],'not in code, a time or a word');assert.deepEqual(await drawn(page,say(4)),[]);
 const words='Ship it :sus: at 10:30:45, :sus: in code, a:sus:b, :nobody: and 👍';
 assert.equal((await page.textContent(say(3))).trim(),words);assert.equal(await copied(page,say(3)),words,'a copy has the name');
 assert.equal((await page.textContent(say(5))).trim(),'And :gone: it is','a picture that doesn’t come is its name again');
 // A reaction with the workspace's own: its picture, else its name
 const badge=n=>`#mc-log [data-line="${n}"] [data-rx-badge] summary`;await page.waitForSelector(badge(6)+' .emo-own');assert.deepEqual(await drawn(page,badge(6)),[[':sus:',true]]);
 assert.equal((await page.textContent(badge(7))).trim(),'nobody');assert.equal(await page.getAttribute(badge(6),'title'),'You sus');
 const size=q=>page.$eval(q+' .emo-own img',e=>e.getBoundingClientRect().height),line=q=>page.$eval(q,e=>e.getBoundingClientRect().height);
 assert.ok(await size(say(1))>1.5*await size(say(2)),'larger on its own');
 const without=await page.$eval(say(2),e=>{const c=e.cloneNode(true);c.querySelector('.emo-own').replaceWith('x');e.after(c);const h=c.getBoundingClientRect().height;c.remove();return h});
 assert.ok(Math.abs(await line(say(2))-without)<.6,'a line keeps its height');
 await shot('chat');
 // the same line is not drawn anew when the chat is read again
 assert.equal(await page.evaluate(async()=>{const e=document.querySelector('#mc-log .emo-own');await mcPoll();return e===document.querySelector('#mc-log .emo-own')}),true);
 // The Inbox's rows, and a WhatsApp message's own text
 await inbox();
 assert.deepEqual(await drawn(page,'[data-ib-event="1"]'),[[':sus:',true]]);assert.deepEqual(await drawn(page,'[data-ib-event="2"]'),[[':party-blob:',true]]);assert.deepEqual(await drawn(page,'[data-ib-event="3"]'),[]);
 assert.equal((await page.textContent('[data-ib-event="2"] .ib-what')).trim(),'You: :party-blob: see you there');
 const heights=await page.$$eval('.ib-what',x=>x.map(e=>e.getBoundingClientRect().height));assert.ok(heights.every(h=>h===heights[2]),'every row’s line is as high: '+heights);
 await shot('inbox');
 // The message viewer: words, a message of only emojis, the reactions
 await page.evaluate(()=>openEvent('1','x'));const box='#email-content';await page.waitForSelector(box+' .msg-rx .emo-own');await loaded(box);
 const said=await page.$$eval(box+' .convo-say',x=>x.map(say=>{const e=say.cloneNode(true);for(const r of e.querySelectorAll('.msg-rx,.rx-open,.rx-menu,time,.convo-time'))r.remove();return e})
  .map(e=>[e.textContent.trim(),[...e.querySelectorAll('.emo-own')].map(i=>i.title),e.querySelectorAll('.emo-big').length]));
 assert.deepEqual(said,[[':sus: :party-blob: 🎉',[':sus:',':party-blob:'],3],[words,[':sus:'],0],['Looks :sus: to me',[':sus:'],0]]);
 assert.match(await page.textContent(box+' .msg-rx summary'),/:party-blob: 2 🎉 1 nobody 1/);assert.deepEqual(await drawn(page,box+' .msg-rx summary'),[[':party-blob:',true]]);
 await quiet(page);
 const [pill,pic]=await page.$eval(box+' .msg-rx summary',e=>[e,e.querySelector('img')].map(x=>{const r=x.getBoundingClientRect();return [r.top,r.bottom]}));
 assert.ok(pic[0]-pill[0]>=1&&pill[1]-pic[1]>=1&&Math.abs(pic[0]-pill[0]-pill[1]+pic[1])<2.1,'in the middle of its badge: '+[pill,pic]);
 await shot('viewer');
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'nothing is wider than the screen');
 // A reaction put or taken back here keeps the picture
 await page.evaluate(()=>{const b=document.querySelector('#email-content .rx-open');rxUpdate(b,JSON.parse(b.dataset.rx))});
 assert.equal(await page.locator(box+' .msg-rx summary .emo-own').count(),1);
 // Less motion asked for: the picture that stands still
 asked.length=0;await page.emulateMedia({reducedMotion:'reduce'});await inbox();
 assert.ok(asked.length&&asked.every(a=>a.endsWith('&still=1')),String(asked));
 await context.close();
}
 assert.deepEqual(errors,[]);assert.deepEqual(outside,[],'nothing is asked of Slack');
 console.log('slack own emojis ok');
}finally{await browser.close();server.close()}
