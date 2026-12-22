import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Do it's draft shows while Slack is still read (machine/app/draft_first.py): one quiet line on the to-do and on its draft in
// the chat, with Send there as always. Opening it to send tells the Machine, so the text stays under their hands. A changed
// draft takes the earlier one's place; one they had in hand gets a short line; a handled one looks done, never closed.
// SHOT_DIR=<folder> also saves screenshots.
const dashboard=await dashboardPage(process.env.DASHBOARD);
const ID='d1d1d1d1d1d1d1d1',LINE='Still checking Slack',at=Date.now(),iso=new Date(at).toISOString();
const ONE='Hi Tobias,\n\nWe can do the kickoff on Tuesday at 10:00.\n\nBest,\n\nRobin',TWO=ONE.replace('Tuesday','Wednesday');
const WHY='Ilse moved the kickoff to Wednesday in Slack';
let card,items,asked;
const draft=(body,revision)=>({kind:'email',label:'Send reply',to:['tobias@fjordline.example'],to_name:'Tobias Brandt',from:'robin@larkspur.example',account_id:'work-mail',subject:'Re: Kickoff',body,revision});
const reply=(text,body,n)=>({kind:'reply',text,drafts:[{kind:'email',to:['Tobias'],subject:'Re: Kickoff',body,reply:true}],at:at+n});
const reset=()=>{asked=[];card={id:ID,title:'Confirm the kickoff with Tobias',body:'The reply to Tobias is ready.',status:'prepared',scope:'work',created_at:iso,event_ids:[1],early:0,source_line:'Email from Tobias Brandt',
  preparation_status:'done',outcome:JSON.stringify({state:'needs_you',needs:'check the draft and send it'}),next_actions:[draft(ONE,'r1')],checking:LINE};
 items=[{kind:'source',from:'Tobias Brandt',via:'email',title:'Kickoff',text:'When can we start?',mine:false,at:at-36e5},{kind:'event',text:'Do it',mine:true,at:at-9e4},reply('Proposes Tuesday at 10:00.',ONE,-6e4)]};
const state=()=>({suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}});
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify(state()));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body);
  if(r.action==='draft_touched'){asked.push(r.args.id);res.end('{"kept":true}');return}
  if(r.action==='card_chat'){res.end(JSON.stringify({session:true,status:'done',active:false,cursor:null,items,live:null,step:null}));return}
  res.end('{}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const home='http://127.0.0.1:'+server.address().port+'/',errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,tag,scheme] of [[1440,900,'desktop','light'],[390,844,'phone','light'],[1440,900,'desktop','dark'],[390,844,'phone','dark']]){
  reset();
  const context=await browser.newContext({viewport:{width,height},locale:'en-US',timezoneId:'Europe/Brussels',hasTouch:tag==='phone',isMobile:tag==='phone',colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
  const shot=async n=>{if(process.env.SHOT_DIR)await page.screenshot({path:`${process.env.SHOT_DIR}/${n}-${tag}-${scheme}.png`,animations:'disabled'})};
  const read=()=>page.evaluate(()=>refresh().then(()=>chatPoll())),log=page.locator('#chat-log'),line=page.getByText(LINE,{exact:true}).and(page.locator(':visible'));
  await page.goto(home);const row=page.locator('#task-'+ID);await row.waitFor();
  assert.equal((await row.locator('.status-line').textContent()).trim(),LINE);
  assert.equal(await line.count(),1);await shot('list');
  await page.evaluate(id=>chatGo(id),ID);await log.getByText('Tuesday at 10:00.',{exact:false}).last().waitFor();
  assert.equal(await log.getByText(LINE,{exact:true}).count(),1);
  const send=log.locator('.chat-result.current [data-smart]:visible').first();assert.ok(await send.isEnabled());await shot('checking');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  // Opened to send: the Machine hears it once, and closing it leaves everything as it was
  assert.deepEqual(asked,[]);await send.click();await page.locator('#send-dialog[open]').waitFor();
  await page.waitForFunction(()=>!!ktNow);await shot('sending');assert.deepEqual(asked,[ID]);
  await page.keyboard.press('Escape');await page.locator('#send-dialog').waitFor({state:'hidden'});
  // It had them in hand: the same draft, and a short line about what came in
  const kept=items;delete card.checking;items=[...kept,{kind:'event',text:'New since this draft: '+WHY,at:at-3e4}];await read();
  await log.getByText('New since this draft: '+WHY).waitFor();
  assert.equal(await log.getByText(LINE,{exact:true}).count(),0);assert.equal(await log.locator('.chat-draft.current').getByText('Tuesday').count(),1);await shot('told');
  // Nobody did: the new draft, with why, and the earlier one steps back
  card.next_actions=[draft(TWO,'r2')];items=[...kept,reply('Updated the draft: '+WHY,TWO,-3e4)];await read();
  await log.locator('.chat-draft.current').getByText('Wednesday at 10:00.',{exact:false}).waitFor();
  assert.equal(await log.locator('.chat-draft.current').count(),1);assert.equal(await log.getByText('Show what changed').count(),1);await shot('changed');
  // Handled already: it looks handled and stays open
  card.next_actions=[draft(ONE,'r1')];items=kept;card.handled_hint=JSON.stringify({reason:'Ilse told Tobias in Slack',event_ids:[4],at:iso});await read();
  await page.evaluate(()=>{location.hash=''});await page.waitForFunction(()=>!chatId);
  await page.evaluate(id=>{for(let d=document.getElementById('task-'+id);d;d=d.parentElement)if(d.tagName==='DETAILS')d.open=true},ID);
  await row.getByText('Ilse told Tobias in Slack').first().waitFor();assert.match(await row.innerText(),/Looks done/);
  assert.equal(card.status,'prepared');await shot('handled');
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('ok - a draft shows while Slack is still read, and what comes in never changes one in their hands');
}finally{await browser?.close();server.close()}
