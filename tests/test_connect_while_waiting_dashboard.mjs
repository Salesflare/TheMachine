import assert from 'node:assert/strict';
import {readFile,mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {quiet,trackRequests} from './page-calls.mjs';
const {chromium}=await import('./browser.mjs');

const dashboard=await dashboardPage(),manage_url='https://app.example.org/setup',command='c_00000000000000aa';
const sources=[
 {name:'whatsapp',service:'whatsapp',group:'chat',label:'WhatsApp',hosted_signin:'whatsapp'},
 {name:'zoom',service:'zoom',group:'meetings',label:'Zoom',hosted_signin:'zoom'},
 {name:'android',service:'android',group:'other',label:'Android notifications',hosted_signin:'android',phone_app:true},
 {name:'fireflies',service:'fireflies',group:'meetings',label:'Fireflies',form:{secret:'Fireflies API key'}},
 {name:'linkedin',service:'linkedin',group:'chat',label:'LinkedIn',form:{browser:'linkedin'}}
];
const waiting=(site='linkedin')=>({session:site+'-setup',source:site,group:'chat',label:site==='x'?'X':'LinkedIn',state:'running',signin:site});
let running=null,whatsapp=null,holdPoll=null,releasePoll=null;
const statesAsked=[],posts=[],actions=[];
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid'),send=value=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(value))};
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/brand/avatar.png'){res.setHeader('Content-Type','image/png');res.end(await readFile(new URL('../brand/app-icon-192.png',import.meta.url)));return}
 const logo=/^\/brand\/logos\/([a-z_]+\.svg)$/.exec(url.pathname)?.[1];
 if(logo){try{res.setHeader('Content-Type','image/svg+xml');res.end(await readFile(new URL('../dashboard/logos/'+logo,import.meta.url)))}catch{res.writeHead(404).end()}return}
 if(url.pathname==='/api/status'){send({manage_url,suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]});return}
 if(url.pathname==='/_machine/connect-qr'){
  res.setHeader('Content-Type','image/svg+xml');res.end('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 21 21"><rect width="21" height="21" fill="#fff"/><path d="M0 0h7v7H0zM14 0h7v7h-7zM0 14h7v7H0zM9 9h3v3H9z"/></svg>');return
 }
 let body='';for await(const b of req)body+=b;
 if(url.pathname==='/_machine/connect'){
  const form=new URLSearchParams(body);posts.push(Object.fromEntries(form));
  res.writeHead(303,{Location:'/#connect='+form.get('source')+'/'+command}).end();return
 }
 if(url.pathname==='/_machine/connect-state'){
  const source=url.searchParams.get('s'),id=url.searchParams.get('c');statesAsked.push([source,id]);
  send(source==='whatsapp'?whatsapp:{state:'failed',error:'Zoom did not accept the sign-in. Connect again.'});return
 }
 if(url.pathname==='/api/action'){
  const {action,args}=JSON.parse(body);actions.push(action);
  if(action==='connect_sources')return send({manage_url,sources});
  if(action==='connect_running')return send(running||{});
  if(action==='connect_poll'){
   const step={...running,lines:['The earlier setup is still waiting.']};
   if(holdPoll)await new Promise(r=>{releasePoll=r;holdPoll(args.session);holdPoll=null});
   return send(step)
  }
  if(action==='connect_start'&&running){
   if(args.name!==running.source){res.statusCode=400;return send({error:'Another source is being added; finish or stop that one first'})}
   running={...running,signin:null,session:'replacement',lines:['Starting a new LinkedIn setup.']};return send(running)
  }
  if(action==='browser_login_pages')return send({pages:[{id:'0:fixture',host:'www.linkedin.com',site:'linkedin.com',password:true}]});
 }
 send({})
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port,shots=process.env.SHOTS,errors=[];
if(shots)await mkdir(shots,{recursive:true});
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[1440,900],[390,844],[1440,700]]:[[1440,900],[390,844]];
 for(const [width,height] of sizes){
  const phone=width<500,context=await browser.newContext({viewport:{width,height},hasTouch:phone,isMobile:phone});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),box=page.locator('#connect-add');trackRequests(page);
  page.on('pageerror',e=>errors.push(e.message));
  const shot=async name=>{if(shots)await page.screenshot({path:`${shots}/${name}-${width}x${height}.png`})};
  const open=async hash=>{await page.goto('about:blank');await page.goto(base+'/'+hash)};
  const qrButton=box.getByRole('button',{name:'Show the QR code'});
  running=null;
  await open('#connections=chat');
  await box.locator('[data-connect-signin="whatsapp"]').click();
  await qrButton.waitFor();
  running=waiting();whatsapp={state:'qr',until:Math.floor(Date.now()/1000)+60};
  await qrButton.click();
  await page.waitForFunction(()=>document.querySelector('#connect-add img.connect-qr')?.naturalWidth>0);
  assert.equal(new URL(page.url()).hash,'');
  assert.equal(posts.at(-1).source,'whatsapp');
  assert.deepEqual(statesAsked.at(-1),['whatsapp',command]);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await shot('whatsapp-qr');

  whatsapp={state:'done'};
  const back=box.getByRole('button',{name:'Back',exact:true}),polling=new Promise(r=>{holdPoll=r});
  await back.click();
  await box.getByRole('button',{name:'Sign in to LinkedIn'}).waitFor();
  await page.locator('#signin-pass').waitFor({state:'visible'});
  await page.keyboard.press('Escape');
  try{
   assert.equal(await polling,'linkedin-setup');
   await page.evaluate(()=>{const b=document.createElement('button');b.dataset.hostedReconnect='whatsapp';document.body.append(b);b.click();b.remove()});
   await qrButton.waitFor();
  }finally{releasePoll?.()}
  await quiet(page);
  assert.ok(await qrButton.isVisible());
  assert.equal(await box.getByText('The earlier setup is still waiting.').count(),0);
  assert.ok(!actions.includes('connect_cancel'));
  await shot('whatsapp-reconnect');

  await box.locator('summary').click();
  await box.locator('input[name="signin-phone"]').fill('+1 202 555 0100');
  running=waiting('x');whatsapp={state:'pair',code:'WXYZ-1234'};
  await box.getByRole('button',{name:'Get a code'}).click();
  await box.getByText('WXYZ-1234').waitFor();
  assert.equal(posts.at(-1).way,'code');
  await shot('whatsapp-pair');

  await open('#connect=zoom/f_00000000000000aa');
  await box.getByText('Zoom did not accept the sign-in. Connect again.').waitFor();
  assert.deepEqual(statesAsked.at(-1),['zoom','f_00000000000000aa']);
  await shot('provider-refused');
  await open('#connect=android/stopped');
  await box.getByText('That sign-in didn’t finish.').waitFor();
  assert.equal(await box.locator('h3').innerText(),'Android notifications');
  await shot('provider-stopped');
  await open('#connect=trello/stopped');
  await page.locator('#toast').getByText('That sign-in didn’t finish.').waitFor();
  assert.ok(await page.locator('#health').isVisible());
  await shot('provider-missing');

  running=waiting();
  await open('#connect=fireflies');
  const form=box.locator('form[data-connect-setup="fireflies"]');
  await form.locator('input[type="password"]').fill('fixture-key');
  await form.getByRole('button',{name:'Connect',exact:true}).click();
  await page.locator('#toast').getByText('Another source is being added; finish or stop that one first').waitFor();
  assert.ok(await form.isVisible());
  await shot('local-setup-refused');
  await page.evaluate(()=>{location.hash='#connect=linkedin'});
  await box.locator('form[data-connect-setup="linkedin"]').getByRole('button',{name:'Connect',exact:true}).click();
  await box.getByText('Starting a new LinkedIn setup.').waitFor();
  assert.equal(running.session,'replacement');
  await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser?.close();server.close()}
