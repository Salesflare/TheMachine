import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {callAfter,quiet} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

// #ask=<id>, the link a connected AI gives its owner (machine/store/ai_asks.py): a source opens its own form under one line
// that says who asked, and the form's button sends the link's id with its start; a change shows what it is with one button; any link that
// no longer works says so. Opening one presses nothing. Signing one in again: its sign-in with that button, or one question
// first when it would start right away. Connected, also after the provider's page: the way back to the chat. SHOTS=<folder> saves screenshots.
const dashboard=await dashboardPage(),ID=c=>c.repeat(32);
const form=(x={})=>({ask:[],secret:null,scope:true,company:'Acme',...x});
const src=(name,label,group,x={})=>({name,service:name,label,group,what:'What it brings in.',connected:0,broker:false,form:form(),...x});
const SOURCES=[src('fireflies','Fireflies','meetings',{form:form({secret:'Fireflies API key'})}),src('slack','Slack','chat',{signin:'slack'})];
const asked=(x={})=>({by:'Claude',get at(){return new Date(Date.now()-125e3).toISOString()},messages:false,...x});  // now, when asked: a slow run stays 2 minutes
const ASKS={[ID('p')]:asked({kind:'connect',source:'fireflies',area:'personal'}),[ID('f')]:asked({kind:'connect',source:'fireflies',messages:true}),[ID('s')]:asked({kind:'connect',source:'slack'}),
 [ID('n')]:asked({kind:'connect',source:'no_such_source'}),
 [ID('r')]:asked({kind:'reconnect',account:'sl'}),[ID('k')]:asked({kind:'reconnect',account:'ff'}),[ID('o')]:asked({kind:'reconnect',account:'other'}),
 [ID('c')]:asked({kind:'change',title:'Move your morning summary?',lines:['Now: 08:00','To: 07:00'],button:'Move it'}),
 [ID('h')]:asked({kind:'setting',title:'Change a setting?',changes:[['Morning starts','Now: 08:00','New: 09:00'],
  ['Morning summary','Now: 08:30','New: 09:05']],button:'Change it',review:'old'}),
 [ID('t')]:asked({kind:'routine',title:'Add this routine?',button:'Add routine',review:'first',
  routine:{name:'Open support tickets',instructions:'Summarize tickets that still need a reply, grouped by team.',
   rule:{unit:'week',n:1},anchor:'2026-12-14',at:'09:00',steps:{get:{command:'python3 read_sample.py --team support'},check:{command:'python3 check_sample.py'}},
   preview:{state:'ready',started_at:'2026-12-14T12:00:00Z',result:'**Three tickets need a reply.**\n\n- Two are waiting for a status update.\n- One needs a new owner.'}}})};
const out={boundary:'work:acme.example',last_success:null,error:'x_auth_expired',events:0},connectors=[
 {...out,id:'sl',service:'slack',display_name:'Acme',connect_name:'slack',signin:'slack'},{...out,id:'ff',service:'fireflies',display_name:'Fireflies',connect_name:'fireflies'}];
let calls=[],used=new Set(),run='running',hosted=false,fails=false,went=[];
const assets={'/brand/avatar.png':'brand/app-icon-192.png','/brand/sleepy.webp':'brand/sleepy.webp',
 '/brand/sans.woff2':'brand/fonts/inter-latin.woff2','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2'};
const assetTypes={png:'image/png',webp:'image/webp',woff2:'font/woff2'};
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(assets[url.pathname]){res.setHeader('Content-Type',assetTypes[url.pathname.split('.').at(-1)]);res.end(await readFile(new URL('../'+assets[url.pathname],import.meta.url)));return}
 if(url.pathname==='/_machine/connect'){let body='';for await(const b of req)body+=b;went.push(Object.fromEntries(new URLSearchParams(body)));res.setHeader('Content-Type','text/html');res.end('<p>The provider</p>');return}
 if(url.pathname==='/_machine/connect-state'){res.end(JSON.stringify({state:'done'}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({...(hosted?{manage_url:'https://account.example/'}:{}),suggestions:[],promises:[],connectors,suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}));return}
 if(url.pathname==='/api/action'){let body='';for await(const b of req)body+=b;const {action,args}=JSON.parse(body);if(action!=='todo_ready')calls.push({action,args});
  const live=ASKS[args.id]&&!used.has(args.id),gone=args.ask&&used.has(args.ask);let out={};
  if(action==='connect_sources')out={saveable:true,manage_url:hosted?'https://account.example/':null,paired:true,sources:hosted?SOURCES.map(s=>s.signin?{...s,hosted_signin:s.signin}:s):SOURCES};
  else if(action==='ai_ask')out=live?ASKS[args.id]:{gone:true};
  else if(action==='ai_ask_press'&&args.id===ID('h')&&args.review==='old')
   out={...ASKS[args.id],changes:[ASKS[args.id].changes[0],['Morning summary','Now: 08:45','New: 09:05']],review:'new'};
  else if(action==='ai_ask_press'&&ASKS[args.id]?.kind!=='change')out=live?{done:true}:{gone:true};
  else if(/^ai_ask_/.test(action)){out=live?action==='ai_ask_press'?{done:true}:{dismissed:true}:{gone:true};used.add(args.id)}
  else if(/^connect_(start|signin)$/.test(action)&&gone)out={gone:true};
  else if(/^connect_(start|signin)$/.test(action)&&fails){res.statusCode=400;out={error:'Not now'}}
  else if(action==='connect_start')out={session:'s1',name:'fireflies',source:'fireflies',label:'Fireflies',state:'running',lines:['Checking the key…']};
  else if(action==='connect_poll')out={session:'s1',source:'fireflies',label:'Fireflies',state:run,lines:['Checking the key…'],...(run==='done'?{account:'ff',live:true}:{})};
  else if(action==='connect_signin')out={state:'waiting',url:'https://example.org/'};
  res.end(JSON.stringify(out));return}
 res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,shots=process.env.SHOTS;if(shots)await mkdir(shots,{recursive:true});
const errors=[];let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const colorScheme of shots?['light','dark']:['light'])for(const [width,height] of shots?[[1440,900],[1440,700],[390,844]]:[[1280,800],[390,844]]){
  const context=await browser.newContext({viewport:{width,height},colorScheme}),page=await context.newPage(),box=page.locator('#connect-add'),line=page.locator('#conn-asked'),dialog=page.locator('#ask-dialog');
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  page.on('pageerror',e=>errors.push(e.message));
  const open=async id=>{used=new Set();calls=[];went=[];fails=false;run='running';await page.goto('about:blank');await page.goto(base+'/#ask='+id)};
  const presses=()=>calls.filter(c=>/^ai_ask_|^connect_(start|signin)$/.test(c.action)).map(c=>c.action);
  const sent=action=>calls.filter(c=>c.action===action).at(-1).args;
  const fits=async()=>assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no sideways scroll');
  const shot=async name=>{if(shots){await quiet(page);await page.screenshot({path:`${shots}/ask-${name}-${width}x${height}-${colorScheme}.png`})}};
  const signIn=async()=>{const [tab]=await Promise.all([page.waitForEvent('popup'),callAfter(page,'connect_signin',()=>box.getByRole('button',{name:'Sign in with Slack'}).click())]);
   await tab.close();await page.bringToFront()};
  // a source with a key: its form, under who asked; nothing pressed by opening it
  await open(ID('f'));await box.locator('form[data-connect-setup="fireflies"]').waitFor();
  assert.match(await line.innerText(),/^Claude asked for this 2 minutes ago\. It also reads your messages\./);
  assert.equal(new URL(page.url()).hash,'','the address is cleaned up');await fits();await quiet(page);assert.deepEqual(presses(),[]);await shot('key');
  // its button is the one press: it connects, and the link is used up
  await box.locator('input[name="secret"]').fill('k');await box.locator('form button.primary').click();
  await page.waitForFunction(()=>document.querySelector('#connect-add').textContent.includes('Checking the key'));
  assert.deepEqual(presses(),['connect_start']);assert.equal(sent('connect_start').ask,ID('f'));assert.ok(await line.isVisible());
  // connected: the line says where to go on
  run='done';await line.getByText('You can go back to your chat with Claude.').waitFor();await shot('done');
  // an AI that sees one area only: that one is picked, and can be changed
  await open(ID('p'));await line.waitFor();assert.ok(await box.locator('input[name="scope"][value="personal"]').isChecked());assert.ok(await box.locator('.connect-company').isHidden());
  // a start that fails: the form stays, and its next press carries the same link
  await open(ID('f'));await line.waitFor();fails=true;await box.locator('input[name="secret"]').fill('k');const go=box.locator('form button.primary');await go.click();await page.getByText('Not now').first().waitFor();
  fails=false;await go.click();await page.waitForFunction(()=>document.querySelector('#connect-add').textContent.includes('Checking the key'));assert.equal(sent('connect_start').ask,ID('f'));
  // pressed after the link ended: nothing starts, and it says so
  await open(ID('f'));await line.waitFor();used.add(ID('f'));await box.locator('input[name="secret"]').fill('k');await go.click();await dialog.getByText('This link no longer works. Ask your AI again.').waitFor();
  await line.waitFor({state:'detached'});assert.equal(await box.locator('form').count(),0);await dialog.getByRole('button',{name:'Close'}).click();
  // one that signs in at its provider: its first step, and the press goes with its button
  await open(ID('s'));await box.getByRole('button',{name:'Sign in with Slack'}).waitFor();assert.match(await line.innerText(),/^Claude asked for this 2 minutes ago\.$/);
  await quiet(page);assert.deepEqual(presses(),[]);await shot('signin');
  await signIn();
  assert.deepEqual(presses(),['connect_signin']);assert.equal(sent('connect_signin').ask,ID('s'));
  // hosted, the account runs the sign-in: the Machine checks the link first, and only then does the page go there
  hosted=true;for(const late of [false,true]){await open(ID('s'));const b=box.getByRole('button',{name:'Sign in with Slack'});await b.waitFor();await line.waitFor();if(late)used.add(ID('s'));
   await callAfter(page,'ai_ask_press',()=>b.click());assert.deepEqual(presses(),['ai_ask_press']);
   if(late){await dialog.getByText('This link no longer works. Ask your AI again.').waitFor();assert.deepEqual(went,[])}else{await page.getByText('The provider').waitFor();assert.equal(went[0].source,'slack');
    // back from there: who asked, and once connected the way back to the chat; a later sign-in of one's own says nothing of it
    for(const [end,text,name] of [['stopped','Claude asked for this','hosted-stopped'],['c_0123456789abcdef','You can go back to your chat with Claude.','hosted-done']]){await page.goto('about:blank');await page.goto(base+'/#connect=slack/'+end);await line.getByText(text).waitFor();await shot(name)}
    await page.goto('about:blank');await page.goto(base+'/#connect=slack/c_0123456789abcdef');await box.locator('.connect-signin').waitFor();await quiet(page);assert.equal(await line.count(),0);
    // canceled there: the same link works again
    await page.goto('about:blank');await page.goto(base+'/#ask='+ID('s'));await b.waitFor();await line.waitFor()}}
  hosted=false;
  // another source or the list: who asked doesn't stay
  await open(ID('f'));await line.waitFor();await box.locator('[data-connect-back]').click();await line.waitFor({state:'detached'});assert.deepEqual(presses(),[]);
  // signing one in again at its provider: that step, its button the press
  await open(ID('r'));await box.getByRole('button',{name:'Sign in with Slack'}).waitFor();await line.waitFor();
  assert.match(await line.innerText(),/^Claude asked for this/);await quiet(page);assert.deepEqual(presses(),[]);
  await signIn();
  assert.deepEqual(presses(),['connect_signin']);assert.equal(sent('connect_signin').ask,ID('r'));
  // one that starts right away on Reconnect asks first; the button starts it, with the link's id
  await open(ID('k'));await dialog.getByRole('button',{name:'Reconnect'}).waitFor();assert.equal(await dialog.locator('h2').innerText(),'Reconnect Fireflies?');
  await fits();await quiet(page);assert.deepEqual(presses(),[]);await shot('reconnect');
  await callAfter(page,'connect_start',()=>dialog.getByRole('button',{name:'Reconnect'}).click());await dialog.waitFor({state:'hidden'});
  assert.deepEqual(presses(),['connect_start']);assert.equal(sent('connect_start').ask,ID('k'));assert.equal(sent('connect_start').account,'ff');await line.waitFor();
  // a change: what exactly, one button; Not now only ends the link
  await open(ID('c'));await dialog.getByRole('button',{name:'Move it'}).waitFor();
  assert.equal(await dialog.locator('h2').innerText(),'Move your morning summary?');assert.match(await dialog.innerText(),/Now: 08:00[\s\S]*To: 07:00[\s\S]*Claude asked for this/);
  await fits();await quiet(page);assert.deepEqual(presses(),[]);await shot('change');
  await dialog.getByRole('button',{name:'Move it'}).click();await dialog.waitFor({state:'hidden'});assert.deepEqual(presses(),['ai_ask_press']);
  await open(ID('c'));await dialog.getByRole('button',{name:'Not now'}).click();await dialog.waitFor({state:'hidden'});assert.deepEqual(presses(),['ai_ask_dismiss']);
  // Settings show all effects. A changed preview stays open and the next press confirms that version.
  await open(ID('h'));const change=dialog.getByRole('button',{name:'Change it'});await change.waitFor();
  assert.match(await dialog.innerText(),/Morning starts\s+Now: 08:00 · New: 09:00\s+Morning summary\s+Now: 08:30 · New: 09:05/);
  await fits();await shot('setting');await change.click();await dialog.getByText('The preview changed. Review it again.').waitFor();
  assert.equal(sent('ai_ask_press').review,'old');assert.match(await dialog.innerText(),/Now: 08:45 · New: 09:05/);
  await fits();await shot('review-again');await change.click();await dialog.waitFor({state:'hidden'});assert.equal(sent('ai_ask_press').review,'new');
  // The Routines preview shows the imported scripts and result. A link declined meanwhile shows the gone state.
  await open(ID('t'));const add=dialog.getByRole('button',{name:'Add routine'});await add.waitFor();
  assert.deepEqual(await dialog.locator('.rt-step code').allTextContents(),['python3 read_sample.py --team support','python3 check_sample.py']);
  await dialog.getByText('Three tickets need a reply.').waitFor();await fits();await shot('routine');
  used.add(ID('t'));await add.click();await dialog.getByText('This link no longer works. Ask your AI again.').waitFor();
  // used, unknown, not a source here, or not an id at all: the same words
  for(const id of [ID('x'),ID('n'),ID('o'),'abc']){await open(id);await dialog.getByText('This link no longer works. Ask your AI again.').waitFor();assert.deepEqual(presses(),[]);
   if(id===ID('x'))await shot('gone')}
  await dialog.getByRole('button',{name:'Close'}).click();await dialog.waitFor({state:'hidden'});
  // an address that tries more than an id does nothing
  calls=[];await page.evaluate(()=>{location.hash='#ask=https://evil.example/'});await quiet(page);assert.ok(!calls.some(c=>c.action==='ai_ask'));
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('ok');
}finally{await browser?.close();server.close()}
