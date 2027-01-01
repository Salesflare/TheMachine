import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Connections, Chat: The Machine in Slack (machine/bot connection, docs/slack-bot.md#adding-it). Only while the status
// has slack_bot: right after the Slack cards, where it answers, or Add to Slack for someone who may add it: straight to
// Slack and back to a line that says so (fleet_slack_add, #connect=slack_bot). Allow files and Allow reactions, the same way, where it lacks them, in one button. Without a Slack card it still shows under Chat. Its logo and name line up with the cards'.
// SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage();
const ADD='fl_0123456789abcdef';
const SLACK={id:'work-slack',service:'slack',group:'chat',display_name:'Acme Slack',last_success:new Date().toISOString(),signals_24h:4};
const TELEGRAM={id:'tg',service:'telegram',group:'chat',display_name:'Telegram',last_success:new Date().toISOString(),signals_24h:2};
let hosted=false,calls=[],after=null,chat=false,bot=null,connectors=[SLACK,TELEGRAM];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],
  review_health:{},review_runs:[],slack_bot:bot,manage_url:hosted?'https://app.example.org/setup':null,...(chat?{main_chat:true}:{})}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action}=JSON.parse(body);
  if(action==='connect_sources'){res.end(JSON.stringify({saveable:true,manage_url:null,sources:[{name:'slack',service:'slack',group:'chat',label:'Slack',connected:1,broker:false}]}));return}
  if(action==='fleet_slack_add'){calls.push(JSON.parse(body).args);res.end(JSON.stringify({url:'/slack-allow'}));return}
  if(action==='fleet_slack_state'){bot=after||bot;res.end(JSON.stringify({slack_bot:bot}));return}
  res.end('{}');return}
 if(url.pathname==='/slack-allow'){res.setHeader('Content-Type','text/html');res.end('<title>Allow</title>');return}
 if(url.pathname==='/_machine/connect-state'){res.end(JSON.stringify({state:'failed',error:'Slack did not accept that. Start again.'}));return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port;
const shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
const left=(loc)=>loc.evaluate(e=>Math.round(e.getBoundingClientRect().left));
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [scheme,width,height] of [['light',1440,900],['dark',1440,900],['light',390,844],['dark',390,844]]){
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme}),page=await context.newPage();
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  const tag=`${width}-${scheme}`,open=async()=>{await page.goto('about:blank');await page.goto(base+'/#connections=chat');await page.locator('#connectors>article[data-conn="tg"]').waitFor({state:'attached'})};
  // off for them: no row
  bot=null;connectors=[SLACK,TELEGRAM];await open();
  assert.equal(await page.locator('#connectors .conn-bot').count(),0);
  // added: where, right after the Slack card, no button
  bot={in:['Acme'],add:null};await open();
  const row=page.locator('#connectors .conn-bot');await row.waitFor();
  assert.deepEqual(await page.locator('#connectors>article:not([hidden])').evaluateAll(a=>a.map(x=>x.dataset.conn||x.className)),['work-slack','conn-bot','tg']);
  assert.equal(await row.locator('.conn-name').innerText(),'The Machine in Slack');
  assert.equal(await row.locator('small').innerText(),'In Acme: mention it or write to it, and your own Machine answers.');
  assert.equal(await row.locator('a,button').count(),0);
  const card=page.locator('#connectors>article[data-conn="work-slack"] .conn-row');
  assert.equal(await left(row.locator('.icon')),await left(card.locator('.icon')),'logos line up');
  assert.equal(await left(row.locator('.conn-name')),await left(card.locator('.conn-name')),'names line up');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`${tag}: no sideways scroll`);
  if(shots)await page.locator('#connectors').screenshot({path:`${shots}/slack-bot-added-${tag}.png`});
  // not yet in a workspace, and theirs to add: one text link to the cloud's page, in the browser
  // Chat on, where the direct message is part of it: also who else may read that
  chat=true;bot={in:[],add:ADD};connectors=[TELEGRAM];await open();await row.waitFor();
  assert.equal(await row.locator('small').innerText(),'Your team mentions it or writes to it, and each person’s own Machine answers. Your company’s Slack admins may be able to export direct messages.');
  if(shots)await page.locator('#connectors').screenshot({path:`${shots}/slack-bot-chat-${tag}.png`});
  chat=false;
  bot={in:[],add:ADD};connectors=[TELEGRAM];await open();
  await row.waitFor();
  const add=row.getByRole('button',{name:'Add to Slack'});
  assert.equal(await row.locator('small').innerText(),'Your team mentions it or writes to it, and each person’s own Machine answers.');
  assert.deepEqual(await page.locator('#connectors>article:not([hidden])').evaluateAll(a=>a.map(x=>x.dataset.conn||x.className)),['tg','conn-bot']);
  const box=await row.boundingBox(),link=await add.boundingBox(),text=await row.locator('small').boundingBox();
  assert.ok(link.y>=text.y+text.height-1,`${tag}: the link sits under its line`);
  assert.ok(link.x+link.width<=box.x+box.width,`${tag}: the link stays in its row`);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`${tag}: no sideways scroll`);
  if(shots)await page.locator('#connectors').screenshot({path:`${shots}/slack-bot-add-${tag}.png`});
  // hosted: Slack's page in this tab, and back to the row, which says it was added
  const line=row.locator('small').first(),back=async how=>{await page.goto('about:blank');await page.goto(base+'/#connect=slack_bot'+how);await page.locator('#connectors>article[data-conn="tg"]').waitFor({state:'attached'})};
  hosted=true;calls=[];after={in:['Acme'],add:null,files:null};await open();await add.click();await page.waitForURL('**/slack-allow');
  assert.deepEqual(calls,[{fleet:ADD,files:false,desktop:false}]);
  await back('');await row.getByText('Added to Acme.').waitFor();
  assert.equal(await line.innerText(),'Added to Acme. Mention it or write to it, and your own Machine answers.');
  assert.equal(await row.locator('button').count(),0);
  assert.equal(await page.evaluate(()=>location.hash+(localStorage['slack-bot']||'')),'');
  if(shots)await page.locator('#connectors').screenshot({path:`${shots}/slack-bot-just-added-${tag}.png`});
  // can't read files yet: Allow files, and once it can, one line that says so
  bot={in:['Acme'],add:null,files:{fleet:ADD,in:['Acme']}};calls=[];await open();await row.waitFor();
  assert.equal(await row.locator('small').last().innerText(),'Can’t read files yet.');
  if(shots)await page.locator('#connectors').screenshot({path:`${shots}/slack-bot-files-${tag}.png`});
  await row.getByRole('button',{name:'Allow files'}).click();await page.waitForURL('**/slack-allow');
  assert.deepEqual(calls,[{fleet:ADD,files:true,desktop:false}]);
  await back('');await row.getByText('It can read files now.').waitFor();
  assert.equal(await row.locator('button').count(),0);
  if(shots)await page.locator('#connectors').screenshot({path:`${shots}/slack-bot-files-allowed-${tag}.png`});
  // the same for reactions, with what they are for; both in one button, and one that was left out at Slack is still offered
  const lack={fleet:ADD,in:['Acme']},WHY=' Once allowed, a 👍 in your direct messages with it can be your answer. Everything else works without it.';
  bot={in:['Acme'],add:null,files:lack,reactions:lack};calls=[];after={in:['Acme'],add:null,files:null,reactions:lack};await open();await row.waitFor();
  assert.equal(await row.locator('small').last().innerText(),'Can’t read files yet. Can’t see reactions yet.'+WHY);assert.equal(await row.locator('button').count(),1);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`${tag}: no sideways scroll`);
  if(shots)await page.locator('#connectors').screenshot({path:`${shots}/slack-bot-both-${tag}.png`});
  await row.getByRole('button',{name:'Allow files and reactions'}).click();await page.waitForURL('**/slack-allow');assert.deepEqual(calls,[{fleet:ADD,files:true,desktop:false}]);
  await back('');await row.getByText('It can read files now.').waitFor();assert.equal(await row.locator('small').last().innerText(),'Can’t see reactions yet.'+WHY);
  if(shots)await page.locator('#connectors').screenshot({path:`${shots}/slack-bot-reactions-${tag}.png`});
  after={in:['Acme'],add:null,files:null,reactions:null};await row.getByRole('button',{name:'Allow reactions'}).click();await page.waitForURL('**/slack-allow');
  await back('');await row.getByText('It can see reactions now.').waitFor();assert.equal(await row.locator('button').count(),0);assert.equal(await row.getByText('It can read files now.').count(),0);
  // stopped at Slack, or refused: why, and the button is still there
  bot={in:[],add:ADD};after=null;
  await back('/stopped');await page.getByText('That sign-in didn’t finish.').waitFor();await add.waitFor();
  await back('/f_0123456789abcdef');await page.getByText('Slack did not accept that. Start again.').waitFor();
  // self-hosted: Slack's page in a new tab; this one says it too, once it is there
  hosted=false;await open();const [tab]=await Promise.all([context.waitForEvent('page'),add.click()]);await tab.waitForURL('**/slack-allow');await tab.close();
  after={in:['Acme'],add:null,files:null};await page.bringToFront();await row.getByText('Added to Acme.').waitFor({timeout:15000});
  // the desktop app: from its window, never a tab of its own
  after=null;bot={in:[],add:ADD};calls=[];await page.addInitScript(()=>{window.machineDesktop={}});await open();await add.click();await page.waitForURL('**/slack-allow');
  assert.equal(calls[0].desktop,true);
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('ok: The Machine in Slack in Connections');
}finally{await browser?.close();server.close()}
