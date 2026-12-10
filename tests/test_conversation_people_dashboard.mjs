// Conversations use stored source identities and the ordinary profile route. The fixture contains no live accounts.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {createServer} from 'node:http';
import {readFileSync,mkdirSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';

const root=new URL('../',import.meta.url);
const en=await readCatalog('en'),t=key=>catalogText(en,key);
const data=JSON.parse(execFileSync('python3',['-c',`import sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
with tempfile.TemporaryDirectory() as folder:
    print(r.dump_channels(folder,clickable=True))
`],{cwd:fileURLToPath(root),encoding:'utf8'}));
const group=data.inbox.items.find(r=>r.who==='Booth crew'),mail=data.inbox.items.find(r=>r.what==='Spring fair logistics'),
 direct=data.inbox.items.find(r=>r.who==='Owen Hart'),slack=data.inbox.items.find(r=>r.channel==='slack'&&r.who==='#launch');
assert.ok(group&&mail&&direct&&slack);
assert.equal(data.direct['15550100200@s.whatsapp.net'].event,direct.id);
assert.deepEqual(data.direct['15550100300@s.whatsapp.net'],{});
const groupOriginal=data.originals['event='+group.id],initial=groupOriginal.around.before[0];
groupOriginal.around.before.unshift(...Array.from({length:22},(_,i)=>({...initial,event_id:1000+i,from:i%2?'You':initial.from,
 occurred_at:new Date(Date.parse(initial.occurred_at)-(22-i)*60000).toISOString(),person:i%2?undefined:initial.person,
 body:i%2?'I’ll bring the tape and the spare clips.':'If the side door is locked, check in at the main desk.'})));
const state={suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],check:{},fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,clock:'24',date_locale:'en-US',languages:{en:'English'}}};
const names={'p:mira':'Mira Stone','email:mila@north.example':'Mila Under','email:theo@north.example':'Theo Park'};
const profile=id=>({id,kind:'person',name:names[id],strength:2,signals:3,ids:[],side:'work',edited:[],emails:[],phones:[],
 profile:{},links:[],recent:[],around:[],open:{}});
const dashboard=await dashboardPage(),shots=process.env.CONV_PEOPLE_SHOTS,preview=process.env.CONV_PEOPLE_PREVIEW_HOST;
const screens=[[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']];
const server=createServer((req,res)=>{const u=new URL(req.url,'http://fixture.invalid'),p=u.pathname;
 const json=x=>{res.setHeader('content-type','application/json');res.end(JSON.stringify(x))};
 if(p==='/'){res.setHeader('content-type','text/html');res.end(dashboard);return}
 if(preview&&shots&&p==='/proof/'){res.setHeader('content-type','text/html');res.end(`<!doctype html><meta charset="utf-8"><title>Conversation people proof</title><h1>Conversation people proof</h1><p><a href="/#conversations">Open the fixture</a></p>`+
  screens.map(([w,h,s])=>`<h2>${w} × ${h}, ${s}</h2><ul>${['group','details','profile','back','email',w<900?'press-3x':'hover-3x'].map(label=>`<li><a href="${w}x${h}-${s}-${label}.png">${label}</a></li>`).join('')}</ul>`).join(''));return}
 if(preview&&shots&&/^\/proof\/(390x844|1440x900|1440x700)-(light|dark)-(group|details|profile|back|email|press-3x|hover-3x)\.png$/.test(p)){
  try{const file=readFileSync(shots+p.slice(6));res.setHeader('content-type','image/png');res.end(file)}catch{res.statusCode=404;res.end()}return}
 if(p==='/api/status')return json(state);
 if(p==='/api/inbox')return json({...data.inbox,items:data.inbox.items.filter(r=>r.id!==direct.id)});
 if(p==='/api/originals')return json(u.searchParams.has('after')?{after:[]}:data.originals[u.search.slice(1)]||{originals:[]});
 if(p==='/api/email')return json({html:''});
 if(p==='/api/graph'){const id=u.searchParams.get('node');return json(id?profile(id):{people:[],orgs:[],projects:[]})}
 if(p==='/api/events')return json([]);
 if(p==='/api/action'&&req.method==='POST'){let body='';req.on('data',x=>body+=x);req.on('end',()=>{const {action,args}=JSON.parse(body);
  json((action==='message_reply'?data.reply[args.event]:action==='message_info'?data.info[args.event]:
   action==='message_person'?data.direct[args.key]:{})||{})});return}
 const asset={'/api/person-photo':'brand/avatar-blink.png','/brand/avatar.png':'brand/app-icon-192.png',
  '/brand/sans.woff2':'brand/fonts/inter-latin.woff2','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2'}[p]
  ||p.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+\.svg)$/)?.[1]?.replace(/^/,'dashboard/logos/mono/');
 if(asset){try{res.setHeader('content-type',asset.endsWith('.png')?'image/png':asset.endsWith('.svg')?'image/svg+xml':'font/woff2');res.end(readFileSync(new URL(asset,root)))}
  catch{res.statusCode=404;res.end()}return}
 json({items:[],total:0});
});
await new Promise(r=>server.listen(preview?+process.env.CONV_PEOPLE_PREVIEW_PORT:0,preview||'127.0.0.1',r));
if(!preview){
 const {chromium}=await import('./browser.mjs');
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 if(shots)mkdirSync(shots,{recursive:true});
 try{
  for(const [width,height,scheme] of [...screens,...(shots?[[1440,700,'light']]:[])]){
   const mobile=width<900,context=await browser.newContext({viewport:{width,height},colorScheme:scheme,hasTouch:mobile,isMobile:mobile,deviceScaleFactor:3,
    reducedMotion:'reduce'}),page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(String(e)));
   await page.goto(`http://127.0.0.1:${server.address().port}/#conversations`);
   const shot=async(name,locator)=>{if(shots){await page.evaluate(()=>document.fonts.ready);
    await (locator||page).screenshot({path:`${shots}/${width}x${height}-${scheme}-${name}.png`,scale:locator?'device':'css'})}};
   const open=async r=>{await page.locator(`#ib-list [data-ib-event="${r.id}"]`).click();
    await page.locator(r===mail?'#send-dialog[open] #send-thread':'#send-dialog[open] #send-ctx').waitFor()};
   const chat=page.locator('#send-dialog[open] #send-ctx'),known=chat.getByRole('link',{name:'Mira Stone'}).last(),
    unknown=chat.getByRole('button',{name:'Owen Hart'}),pop=page.getByRole('dialog',{name:'Owen Hart',exact:true});
   await open(group);await known.waitFor();await unknown.waitFor();
   await page.evaluate(()=>document.fonts.ready);
   await chat.evaluate(el=>{el.scrollTop=el.scrollHeight-el.clientHeight-96});
   assert.equal(await chat.locator('.me .cp-person').count(),0);
   let press;
   if(mobile&&shots){const cdp=await context.newCDPSession(page);await cdp.send('DOM.enable');await cdp.send('CSS.enable');
    const {root}=await cdp.send('DOM.getDocument'),{nodeId}=await cdp.send('DOM.querySelector',{nodeId:root.nodeId,selector:'[data-cp="Owen Hart"]'});
    press=state=>cdp.send('CSS.forcePseudoState',{nodeId,forcedPseudoClasses:state?['active']:[]});await press(true)}
   else await unknown.hover();
   await shot(mobile?'press-3x':'hover-3x',unknown);
   await press?.(false);
   await shot('group');
   await unknown.focus();await page.keyboard.press('Space');await pop.waitFor();
   assert.match(await pop.innerText(),/555/);
   const message=pop.getByRole('link',{name:t('Message')});await message.waitFor();
   await shot('details');await page.keyboard.press('Escape');await pop.waitFor({state:'hidden'});
   assert.equal(await unknown.evaluate(b=>b===document.activeElement),true);
   await known.scrollIntoViewIfNeeded();const top=await chat.evaluate(el=>el.scrollTop);
   assert.ok(await chat.evaluate(el=>el.scrollHeight-el.clientHeight-el.scrollTop>48),'Back must restore a place above the newest message');
   await known.locator('.person-pic').click();await page.locator('#people-view .person-page').waitFor();
   assert.equal(await page.locator('#people-view .person-page h3').textContent(),'Mira Stone');
   await shot('profile');await page.goBack();await known.waitFor();
   await page.waitForFunction(y=>Math.abs(document.querySelector('#send-dialog[open] #send-ctx')?.scrollTop-y)<=1,top);
   assert.equal(await page.locator('#conv-info[open]').count(),0);
   await shot('back');
   await page.locator('#send-title .reply-name').click();
   const info=page.locator('#conv-info[open]');
   await info.getByRole('button',{name:'Owen Hart'}).click();await pop.waitFor();
   await page.keyboard.press('Escape');await pop.waitFor({state:'hidden'});assert.ok(await info.isVisible());
   await info.locator('[data-ci-close]').click();
   await unknown.click();await message.click();
   await page.waitForFunction(()=>document.querySelector('#send-title .reply-name')?.textContent==='Owen Hart');
   if(mobile){await page.locator('#send-dialog .snooze-heading>button').last().click();await chat.waitFor({state:'hidden'})}
   await open(mail);const head=page.locator('#send-thread .reply-last'),meta=head.locator('.mg-meta');
   await head.locator('.mg-to').click();
   await meta.getByRole('link',{name:'Theo Park'}).waitFor();
   await meta.getByRole('button',{name:'Ann Other'}).waitFor();
   assert.equal(await meta.getByRole('button',{name:/owner@/}).count(),0);
   await shot('email');
   await meta.getByRole('button',{name:'Ann Other'}).click();
   const ann=page.getByRole('dialog',{name:'Ann Other',exact:true});await ann.waitFor();
   assert.equal(await ann.getByRole('link',{name:t('Message')}).count(),0);
   await ann.getByRole('button',{name:t('New to-do')}).click();
   assert.equal(await page.locator('#nc-text').inputValue(),'Ann Other (ann@else.example)');
   await page.keyboard.press('Escape');await page.locator('#new-card[open]').waitFor({state:'hidden'});
   if(mobile){await page.locator('#send-dialog .snooze-heading>button').last().click();await chat.waitFor({state:'hidden'})}
   await open(slack);
   const mention=chat.locator('.convo-say a[aria-label="@Rae Fenn"]');await mention.waitFor();
   assert.match(await mention.getAttribute('href'),/slack/);
   assert.equal(await chat.locator('.convo-say code a').count(),0);
   assert.equal(await chat.locator('.convo-say a').count(),1);
   assert.deepEqual(errors,[]);
   await context.close();
  }
 }finally{await browser.close();server.close()}
 console.log('conversation people ok');
}
