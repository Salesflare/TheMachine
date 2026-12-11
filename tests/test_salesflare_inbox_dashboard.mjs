import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {mkdirSync,readFileSync,writeFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
import {readCatalog} from './i18n-catalog.mjs';

// Read the app's real Inbox, message viewer and Conversation info responses for made-up mail. Only these reads
// are served. Optional screenshots and a preview server use the same fixture.
const root=new URL('../',import.meta.url);
const archive=process.env.SALESFLARE_BASELINE,save=process.env.SALESFLARE_SAVE_BASELINE;
const fixture=()=>JSON.parse(execFileSync(process.env.PYTHON||(process.platform==='win32'?'python':'python3'),['-c',`
import sys,tempfile
sys.path.insert(0,'tests')
from test_salesflare_inbox import dump
with tempfile.TemporaryDirectory() as folder:
    print(dump(folder))
`],{cwd:fileURLToPath(root),encoding:'utf8'}));
const {dashboard,data,en}=archive?JSON.parse(readFileSync(archive,'utf8')):{
 dashboard:await dashboardPage(),en:await readCatalog('en'),data:fixture()};
if(save){data.reply??=fixture().reply;writeFileSync(save,JSON.stringify({dashboard,data,en}));process.exit(0)}

const locale={locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',hour12:false,auto_hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true};
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},locale};
const brand={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'};
const avatars=new Map([['a'.repeat(32),['AH','#305b55']],['b'.repeat(32),['NF','#584879']]]);
const server=createServer((req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid'),event=url.searchParams.get('event');
 const json=obj=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(obj))};
 const asset=(file,type)=>{try{res.setHeader('Content-Type',type);res.end(readFileSync(new URL(file,root)))}catch{res.statusCode=404;res.end()}};
 const mark=/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/.exec(url.pathname);
 if(mark)return asset('dashboard/logos/mono/'+mark[1]+'.svg','image/svg+xml');
 if(brand[url.pathname])return asset('brand/'+brand[url.pathname],url.pathname.endsWith('.png')?'image/png':'font/woff2');
 if(url.pathname==='/api/person-photo'){
  const pic=avatars.get(url.searchParams.get('p'));
  if(!pic){res.statusCode=404;return res.end()}
  const [initials,color]=pic;
  res.setHeader('Content-Type','image/svg+xml');
  return res.end(`<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
   <rect width="96" height="96" fill="${color}"/>
   <text x="48" y="47.5" fill="#fff" font-family="sans-serif" font-size="30" font-weight="600" text-anchor="middle" dominant-baseline="central">${initials}</text></svg>`)}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 if(url.pathname==='/api/status')return json(state);
 if(url.pathname==='/api/inbox'){
  if(event)return json({row:data.inbox.items.find(r=>String(r.id)===event)||null});
  return json(data[url.searchParams.get('show')]||data.inbox)}
 if(url.pathname==='/api/originals')return json(data.originals[event]||{originals:[]});
 if(url.pathname==='/api/email')return json({html:''});
 if(url.pathname==='/api/events')return json([]);
 if(url.pathname==='/api/graph'){
  const id=url.searchParams.get('node');
  return json(id?{id,kind:'person',name:data.people[id],ids:[],emails:[],phones:[],profile:{},links:[],around:[],recent:[],open:{}}
   :{projects:[],people:[],quiet:[],new:[],orgs:[]})}
 if(req.method==='POST'&&url.pathname==='/api/action'){let body='';req.on('data',c=>body+=c);
  req.on('end',()=>{const {action,args}=JSON.parse(body);
   if(action==='message_info')return json(data.info[args.event]||{});
   if(action==='message_reply'&&data.reply[args.event])return json(data.reply[args.event]);
   res.statusCode=400;json({error:'This preview only reads fixture data.'})});return}
 if(url.pathname.includes('i18n'))return json(en);
 json({})});
const host=process.env.SALESFLARE_PREVIEW_HOST||'127.0.0.1',port=+(process.env.SALESFLARE_PREVIEW_PORT||0);
await new Promise((resolve,reject)=>server.once('error',reject).listen(port,host,resolve));
if(port){console.log('Preview: http://'+host+':'+port+'/#conversations/'+data.event)}else{
 const {chromium}=await import('./browser.mjs');
 const shots=process.env.SALESFLARE_SHOTS;
 if(shots)mkdirSync(shots,{recursive:true});
 const sizes=shots?[[1440,900,'light'],[1440,900,'dark'],[1440,700,'light'],[390,844,'light'],[390,844,'dark']]:[[1440,900,'light'],[390,844,'dark']];
 let browser;
 try{
  browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
  for(const [width,height,colorScheme] of sizes){
   const context=await browser.newContext({viewport:{width,height},colorScheme,locale:'en-US',timezoneId:'UTC',deviceScaleFactor:shots?3:1});
   await context.clock.setFixedTime(new Date('2026-12-11T10:00:00Z'));
   const page=await context.newPage(),issues=[];
   page.on('pageerror',e=>issues.push(e.message));
   const stem=width+'x'+height+'-'+colorScheme;
   const shot=async(name,loc)=>{if(!shots)return;
    await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].filter(i=>i.offsetWidth).map(i=>i.decode()))});
    await (loc||page).screenshot({path:shots+'/'+stem+'-'+name+'.png',animations:'disabled',...(loc?{}:{scale:'css'})})};
   await page.goto('http://'+host+':'+server.address().port+'/#conversations');
   const row=page.locator('[data-ib-event="'+data.event+'"]'),viewer=page.locator('#send-dialog');
   await row.waitFor();
   assert.equal(await row.locator('.ib-who').textContent(),archive?'Asa Hollow':'Nim Finch');
   assert.equal(await row.locator('.ib-what').textContent(),'Studio tour');
   const done=row.locator('..').locator('.ib-out');
   assert.equal(await done.count(),1);
   assert.equal(await done.textContent(),en.Done+' Confirm the entrance');
   assert.equal(await done.locator('a').getAttribute('href'),'#card='+'a'.repeat(16));
   if(!archive){
    const dismissed=page.locator(`[data-ib-event="${data.dismissed}"]`).locator('..').locator('.ib-out');
    assert.equal(await dismissed.count(),1);
    assert.equal(await dismissed.textContent(),en['Not needed']+' Reserve the meeting room');
    assert.equal(await dismissed.locator('a').getAttribute('href'),'#card='+'d'.repeat(16));
    assert.equal(await page.locator('[data-ib-event="'+data.gmail+'"] .ib-what').textContent(),'Delivery window');
    assert.equal(await page.locator('[data-ib-event="'+data.readOnly+'"] .ib-what').textContent(),en['You: {}'].replace('{}',en['(no subject)']));
    const incoming=page.locator('[data-ib-event="'+data.readOnlyIncoming+'"]');
    assert.equal(await incoming.locator('.ib-who').textContent(),'Ivy Moss');
    assert.equal(await incoming.locator('.ib-what').textContent(),'Samples');
   }
   await shot('list');await shot('row-3x',row.locator('..'));
   if(shots&&!archive)await shot('incoming-row-3x',page.locator('[data-ib-event="'+data.readOnlyIncoming+'"]').locator('..'));
   if(shots&&!archive)await shot('gmail-row-3x',page.locator('[data-ib-event="'+data.gmail+'"]').locator('..'));
   await row.click();
   const heading=viewer.locator('#send-title .reply-name');
   await heading.waitFor();
   assert.equal(await heading.textContent(),archive?'Asa Hollow':'Nim Finch');
   if(!archive){
    assert.equal(await viewer.locator('#send-title img').getAttribute('src'),'api/person-photo?p='+'b'.repeat(32));
    assert.equal(await viewer.locator('.mg-subject').textContent(),'Studio tour');
    assert.equal(await viewer.locator('.mg-to').last().textContent(),en['to {}'].replace('{}','Tess, Nim'));
    const portraits=await Promise.all([viewer.locator('#send-title img'),viewer.locator('.mg-top img').last()].map(pic=>
     pic.evaluate(async img=>{await img.decode();
      const canvas=document.createElement('canvas');canvas.width=canvas.height=48;
      canvas.getContext('2d').drawImage(img,0,0,48,48);return canvas.toDataURL()})));
    assert.notEqual(...portraits);
   }
   await shot('conversation');await shot('header-3x',viewer.locator('.snooze-heading'));
   await viewer.locator('.reply-kebab').click();
   await viewer.getByRole('menuitem',{name:en['Conversation info']}).click();
   const info=page.locator('#conv-info');
   await info.locator('.ci-body[aria-busy="false"]').waitFor();
   const people=info.locator('.ci-part').filter({has:page.getByRole('heading',{name:en.People,exact:true})});
   if(!archive){
    assert.equal(await info.locator('.ci-top>b').textContent(),'Nim Finch');
    assert.equal(await info.locator('.ci-top').getAttribute('href'),'#graph/email%3Anim%40customer.example');
    assert.equal(await info.locator('.ci-top img').getAttribute('src'),'api/person-photo?p='+'b'.repeat(32));
    assert.equal(await info.locator('.ci-top>small').textContent(),'nim@customer.example · '+en.Email);
    assert.deepEqual(await people.locator('.ci-row b').allTextContents(),['Asa Hollow','Tess Quartz']);
    assert.equal(await people.getByRole('button',{name:'Tess Quartz'}).locator('.person-pic').getAttribute('data-i'),'TQ');
    assert.equal(await people.getByRole('link',{name:'Asa Hollow'}).getAttribute('href'),'#graph/email%3Aasa%40team.example');
   }
   await shot('info');
   if(shots&&!archive)await shot('people-3x',people);
   if(!archive){
    await info.locator('[data-ci-close]').click();
    await viewer.locator('[data-reply]').first().click();
    const recipients=viewer.locator('.reply-to[data-f="to"] dd');
    await recipients.waitFor();
    assert.match(await recipients.textContent(),/Asa|asa@team\.example/);
    await page.evaluate(()=>document.querySelector('#send-dialog').close());
    const readOnly=page.locator('#email-dialog');
    await page.locator('[data-ib-event="'+data.readOnly+'"]').click();
    await readOnly.locator('#email-title').filter({hasText:'Nim Finch'}).waitFor();
    assert.equal(await readOnly.locator('#email-title').textContent(),'Nim Finch');
    await readOnly.locator('.email-body').waitFor();
    await readOnly.locator('.reply-kebab').click();
    await readOnly.getByRole('menuitem',{name:en['Conversation info']}).click();
    await info.locator('.ci-top>b').filter({hasText:'Nim Finch'}).waitFor();
    assert.equal(await info.locator('.ci-top>b').textContent(),'Nim Finch');
    assert.deepEqual(await info.locator('.ci-row.cp-person b').allTextContents(),['Ivy Moss']);
    await shot('read-only-info');
    await page.evaluate(()=>{for(const d of document.querySelectorAll('dialog[open]'))d.close()});
    await page.locator('[data-ib-event="'+data.readOnlyIncoming+'"]').click();
    await readOnly.locator('#email-title').filter({hasText:'Ivy Moss'}).waitFor();
    assert.equal(await readOnly.locator('#email-title').textContent(),'Ivy Moss');
    assert.equal((await readOnly.locator('.email-who').textContent()).trim(),'ivy@studio.example');
    assert.equal(await readOnly.locator('.email-subject').textContent(),'Samples');
    await shot('read-only-incoming');
    if(shots){
     await page.evaluate(async entry=>{for(const d of document.querySelectorAll('dialog[open]'))d.close();
      await lazyPart('whatsnew');whatsNewOpen({entries:[entry]})},data.news);
     await page.locator('#whats-new .wn-art.on svg').waitFor();
     await shot('whats-new');
    }
   }
   assert.deepEqual(issues,[]);
   await context.close();
  }
  console.log('Salesflare Inbox dashboard ok');
 }finally{await browser?.close();server.close()}
}
