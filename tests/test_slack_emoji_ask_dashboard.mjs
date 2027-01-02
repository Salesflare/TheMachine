import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {brandFile,dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Allowing a Slack workspace's own emojis right at a message (dashboard/events-own-emoji.js emoAsk, machine/app/emoji_ask.py):
// one quiet line, once; Allow goes straight to Slack's page and comes back to the message, with the pictures, on a paired
// Machine and a hosted one. Made-up data; "Slack's page" is a page of this test. SLACK_EMOJI_SHOTS=dir saves screenshots.
const {emoji,pictures}=JSON.parse(execFileSync(process.env.PYTHON||'python3',['-c','import sys;sys.path[:0]=[".","tests"];import test_slack_emoji as t;print(t.dump())'],
 {cwd:fileURLToPath(new URL('..',import.meta.url)),encoding:'utf8',maxBuffer:1<<24}));
const raw=await dashboardPage(process.env.PAGE),SCOPE='a1'.repeat(16),shots=process.env.SLACK_EMOJI_SHOTS,at=new Date().toISOString();
let hosted=false,other=false,kept={},allowed=false,states=0,did=[];
const says=(id,from,body,more)=>{const o={event_id:id,kind:'slack',view:'chat',chat:'#studio',from,body,occurred_at:at,...more};
 if(allowed&&/:sus:/.test(body))o.emoji={sus:emoji.sus};else if(!['no','allow'].includes(kept.state)&&/:[a-z]/.test(body)&&(!kept.event||kept.event===id))o.emoji_ask='work-slack';return o};
const earlier=n=>new Date(Date.now()-n*6e5).toISOString();
const originals=()=>({originals:[says(1,'Avery Stone','Looks :sus: to me')],around:{event_id:1,before:[says(91,'Milo Grant','Done :tada:',{occurred_at:earlier(3)}),says(92,'Milo Grant','The new header :sus:',{occurred_at:earlier(2)})],after:[]}});
const row={id:1,thread:'thread1',kind:'slack.message',account:'work-slack',channel:'slack',who:'Avery Stone',what:'Looks :sus: to me',at,state:'unchecked',conversation_state:'open',waits:[]};
const act=a=>{did.push(a);if(a.do==='shown')kept.event??=a.event;if(a.do==='no')kept.state='no';
 if(a.do==='allow'){kept={...kept,state:'allow',back:a.event};return hosted?{hosted:true,team:'T0ACME0001'}:{url:base+'slack-page'}}
 if(a.do==='back'){const event=kept.back||null;delete kept.back;return event?{event,account:'work-slack'}:{event}}
 if(a.do==='state'&&other)return {emoji:{},missing:'Acme Slack'};
 if(a.do==='state'){if(++states>1)allowed=true;return {emoji:allowed&&a.names.includes(':sus:')?{sus:emoji.sus}:{}}}return {ok:true}};
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid'),p=url.pathname;
 const json=x=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(x))},to=x=>{res.writeHead(303,{Location:x});res.end()};
 if(p==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(p==='/slack-page'){res.setHeader('Content-Type','text/html');res.end(`<title>Slack</title><a href="/#${other?'connect=slack/f_0123456789abcdef':'signed-in=slack/again'}">Allow</a>`);return}
 if(p==='/_machine/connect'){did.push({form:body});return to('/#connect=slack/c_0123456789abcdef')}
 if(p==='/api/slack-emoji'){const found=pictures[p+url.search];if(!found){res.statusCode=404;return json({})}res.setHeader('Content-Type',found[1]);res.end(Buffer.from(found[0],'base64'));return}
 if(p==='/api/session')return json({csrf:'c'.repeat(64),cache_scope:SCOPE});
 if(p==='/api/status')return json({...hosted&&{manage_url:'https://cloud.example/manage'},main_chat:true,inbox:true,first_name:'Pat',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],accounts:[]});
 if(p==='/api/inbox')return json(url.searchParams.has('event')?{row}:{items:[row],next:null,channels:[['slack','Slack']],counts:{me:0,them:0,snoozed:0}});
 if(p==='/api/originals')return json(url.searchParams.has('after')?{after:[]}:originals());
 if(p==='/api/events')return json([]);
 if(p==='/api/action'){const r=JSON.parse(body||'{}');if(r.action==='connect_emoji')return json(act(r.args));return json({})}
 if(p.startsWith('/brand/')){const file=await readFile(brandFile(p)).catch(()=>null);if(!file)res.statusCode=404;if(p.endsWith('.svg'))res.setHeader('Content-Type','image/svg+xml');res.end(file||'');return}
 json({})});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{for(const [width,scheme] of [[390,'light'],[1440,'dark']])for(hosted of [false,true]){
 kept={};allowed=false;states=0;did=[];
 const phone=width<600,context=await browser.newContext({viewport:{width,height:phone?844:900},isMobile:phone,hasTouch:phone,colorScheme:scheme,locale:'en-US',serviceWorkers:'block',deviceScaleFactor:shots?2:1});
 await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'||r.request().url().startsWith('data:')?r.continue():r.abort());
 const page=await context.newPage();await page.clock.install();page.on('pageerror',e=>errors.push(e.message));
 const shot=async name=>{if(shots&&!hosted){await page.evaluate(()=>Promise.all(document.getAnimations().filter(a=>a.effect.getTiming().iterations!==Infinity).map(a=>a.finished.catch(()=>0))));await page.screenshot({path:`${shots}/${name}-${width}.png`})}};
 const open=async()=>{await page.goto('about:blank');await page.goto(base);await page.waitForSelector('#tab-inbox:not([hidden])',{state:'attached'});await page.evaluate(()=>openEvent('1','x'));await page.waitForSelector('#email-content .convo-say')};
 const tried=()=>page.clock.fastForward(2100);  // past the line's own later tries
 const line='.emo-ask',press=n=>page[phone?'tap':'click'](`${line} button >> nth=${n}`);
 // No: gone, here and when it is opened again
 await open();await page.waitForSelector(line);await tried();
 assert.equal(await page.locator(line).count(),1,'at one message');
 assert.equal(await page.$eval(line,e=>e.previousElementSibling.dataset.emoAsk),'1','the one it was opened at');
 assert.equal((await page.textContent(line)).replace(/\s+/g,' ').trim(),'Show your workspace’s own emojis? Allow No');
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 assert.deepEqual(did,[{do:'shown',event:1}]);await shot('ask');
 await press(1);await page.waitForFunction(()=>!document.querySelector('.emo-ask'));
 await open();await tried();assert.equal(await page.locator(line).count(),0,'never again after No');assert.equal(kept.state,'no');assert.deepEqual(did.at(-1),{do:'no',event:1});
 // Allow: Slack's page at once, and back on the message with its pictures
 kept={};did=[];await open();await page.waitForSelector(line);await press(0);
 if(!hosted){await page.waitForURL('**/slack-page');await page.click('a')}
 await page.waitForFunction(()=>document.querySelectorAll('.convo-say .emo-own img').length===2,null,{timeout:15000});
 assert.deepEqual(did.filter(a=>a.do!=='state'),[{do:'shown',event:1},{do:'allow',event:1},...hosted?[{form:'source=slack&team=T0ACME0001'}]:[],{do:'back'}]);
 assert.equal(await page.locator(line).count(),0);assert.equal(await page.locator('#health:visible').count(),0,'not on Connections');assert.equal(await page.locator('.convo-main').count()||await page.locator('.convo-from').count(),1,'on that message');await shot('back');
 // Another workspace came back: the message says which one is missing, with Allow for that one
 if(!hosted){other=true;kept={};allowed=false;did=[];await open();await page.waitForSelector(line);await press(0);await page.waitForURL('**/slack-page');await page.click('a');
  await page.waitForFunction(()=>/Acme/.test(document.querySelector('.emo-ask')?.textContent));assert.equal((await page.textContent(line)).trim(),'That was another workspace. Acme Slack isn’t allowed yet. Allow');
  assert.deepEqual(did.filter(a=>a.do==='back'),[{do:'back',other:true}]);assert.ok(did.filter(a=>a.do==='state').every(a=>a.event===1));assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await shot('other');other=false}
 // Slack's row: its Allow goes straight there too; and signed in again through its form, that form gives way to the row (it stayed on "Restarting…")
 if(!hosted){did=[];await page.goto('about:blank');await page.goto(base);await page.waitForSelector('#tab-inbox:not([hidden])',{state:'attached'});await page.evaluate(()=>lazyPart('connections'));
  assert.equal(await page.evaluate(()=>{showTab('health');state.connectors=[{id:'work-slack',service:'slack',email:'pat@acme.example',display_name:'Acme Slack'}];self.cardShow=id=>{self.shownCard=id};connectSignin={source:'slack',state:'done',name:'acme.slack.com',restarting:false};signinEnds();return self.shownCard}),'work-slack');
  await page.evaluate(()=>{const b=document.createElement('button');b.dataset.emoAllow='work-slack';document.body.append(b);b.click()});await page.waitForURL('**/slack-page');assert.deepEqual(did,[{do:'allow',account:'work-slack'}])}
 await context.close();
}
 assert.deepEqual(errors,[]);console.log('slack emoji ask ok');
}finally{await browser.close();server.close()}
