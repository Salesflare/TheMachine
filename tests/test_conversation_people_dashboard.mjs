// Conversations use stored source identities and the ordinary profile route. The fixture contains no live accounts.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {createServer} from 'node:http';
import {readFileSync,mkdirSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {quiet} from './page-calls.mjs';

const root=new URL('../',import.meta.url);
const en=await readCatalog('en'),t=key=>catalogText(en,key);
const [data,dashboard,scripts]=JSON.parse(execFileSync('python3',['-c',`import json,sys,tempfile
sys.path[:0]=['.','tests']
import test_message_reply as r
from machine.web.serving import dashboard_files
with tempfile.TemporaryDirectory() as folder:
    print(json.dumps([json.loads(r.dump_channels(folder,clickable=True)), *dashboard_files('fixture', 'owner', '/')]))
`],{cwd:fileURLToPath(root),encoding:'utf8',maxBuffer:1<<24}));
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
const shots=process.env.CONV_PEOPLE_SHOTS,preview=process.env.CONV_PEOPLE_PREVIEW_HOST;
const screens=[[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']];
const proofScreens=[...screens,[1440,700,'light'],[1280,650,'dark']];
const modes=['pointer','keyboard'],labels=modes.flatMap(mode=>[mode,mode+'-3x']);
const server=createServer((req,res)=>{const u=new URL(req.url,'http://fixture.invalid'),p=u.pathname;
 const json=x=>{res.setHeader('content-type','application/json');res.end(JSON.stringify(x))};
 if(p==='/'){res.setHeader('content-type','text/html');res.end(dashboard);return}
 if(Object.hasOwn(scripts,p.slice(1))){res.setHeader('content-type','text/javascript');res.end(scripts[p.slice(1)]);return}
 if(preview&&shots&&p==='/proof/'){res.setHeader('content-type','text/html');res.end(`<!doctype html><meta charset="utf-8"><title>Conversation people proof</title><h1>Conversation people proof</h1><p><a href="/#conversations">Open the fixture</a></p>`+
  proofScreens.map(([w,h,s])=>`<h2>${w} × ${h}, ${s}</h2><ul>${labels.map(label=>`<li><a href="${w}x${h}-${s}-${label}.png">${label}</a></li>`).join('')}</ul>`).join(''));return}
 if(preview&&shots&&proofScreens.some(([w,h,s])=>labels.some(label=>p===`/proof/${w}x${h}-${s}-${label}.png`))){
  try{const file=readFileSync(shots+p.slice(6));res.setHeader('content-type','image/png');res.end(file)}catch{res.statusCode=404;res.end()}return}
 if(p==='/api/status')return json(state);
 if(p==='/api/session')return json({csrf:'fixture'});
 if(p==='/api/inbox')return json(u.searchParams.has('event')?{row:data.inbox.items.find(r=>r.id===+u.searchParams.get('event'))||null}:
  {...data.inbox,items:data.inbox.items.filter(r=>r.id!==direct.id)});
 if(p==='/api/originals')return json(u.searchParams.has('after')?{after:[]}:data.originals[u.search.slice(1)]||{originals:[]});
 if(p==='/api/email')return json({html:''});
 if(p==='/api/graph'){const id=u.searchParams.get('node');return json(id?profile(id):{people:[],orgs:[],projects:[]})}
 if(p==='/api/events')return json([]);
 if(p==='/api/action'&&req.method==='POST'){let body='';req.on('data',x=>body+=x);req.on('end',()=>{const {action,args}=JSON.parse(body);
  json((action==='message_reply'?data.reply[args.event]:action==='message_info'?data.info[args.event]:
   action==='message_person'?data.direct[args.key]:{})||{})});return}
 const asset={'/api/person-photo':'brand/avatar-blink.png','/brand/avatar.png':'brand/app-icon-192.png',
  '/brand/avatar-blink.png':'brand/avatar-blink.png','/brand/sleepy.webp':'brand/sleepy.webp',
  '/brand/sans.woff2':'brand/fonts/inter-latin.woff2','/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2'}[p]
  ||p.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+\.svg)$/)?.[1]?.replace(/^/,'dashboard/logos/mono/');
 if(asset){try{res.setHeader('content-type',asset.endsWith('.png')?'image/png':asset.endsWith('.webp')?'image/webp':asset.endsWith('.svg')?'image/svg+xml':'font/woff2');res.end(readFileSync(new URL(asset,root)))}
  catch{res.statusCode=404;res.end()}return}
 json({items:[],total:0});
});
await new Promise(r=>server.listen(preview?+process.env.CONV_PEOPLE_PREVIEW_PORT:0,preview||'127.0.0.1',r));
if(!preview){
 const {chromium}=await import('./browser.mjs');
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 if(shots)mkdirSync(shots,{recursive:true});
 try{
  for(const [width,height,scheme] of shots?proofScreens:screens){
   const mobile=width<900,context=await browser.newContext({viewport:{width,height},colorScheme:scheme,hasTouch:mobile,isMobile:mobile,deviceScaleFactor:3,
    reducedMotion:'reduce'}),page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(String(e)));
   const popoverFiles=[];page.on('request',r=>{if(new URL(r.url()).pathname.startsWith('/lazy-cpop-'))popoverFiles.push(r.url())});
   await page.goto(`http://127.0.0.1:${server.address().port}/#conversations`);
   const shot=async(name,locator)=>{
    if(!shots)return;
    await quiet(page);await page.evaluate(()=>document.fonts.ready);
    const broken=await page.evaluate(async()=>Promise.all([...document.images].filter(x=>{
     const r=x.getBoundingClientRect();
     return x.checkVisibility()&&r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth;
    }).map(x=>x.decode().then(()=>null,()=>x.getAttribute('src')))));
    assert.deepEqual(broken.filter(Boolean),[],'visible images loaded');
    const path=`${shots}/${width}x${height}-${scheme}-${name}`;
    await page.screenshot({path:path+'.png',scale:'css'});
    await locator.screenshot({path:path+'-3x.png',scale:'device'});
   };
   const open=async r=>{await page.locator(`#ib-list [data-ib-event="${r.id}"]`).click();
    await page.locator(r===mail?'#send-dialog[open] #send-thread':'#send-dialog[open] #send-ctx').waitFor()};
   const chat=page.locator('#send-dialog[open] #send-ctx'),known=chat.getByRole('link',{name:'Mira Stone'}).last(),
    unknown=chat.getByRole('button',{name:'Owen Hart'}),pop=page.getByRole('dialog',{name:'Owen Hart',exact:true});
   await open(group);await known.waitFor();await unknown.waitFor();
   await page.evaluate(()=>document.fonts.ready);
   await chat.evaluate(el=>{el.scrollTop=el.scrollHeight-el.clientHeight-96});
   assert.equal(await chat.locator('.me .cp-person').count(),0);
   const pointer=target=>mobile?target.tap():target.click(),message=pop.getByRole('link',{name:t('Message')}),
    todo=pop.getByRole('button',{name:t('New to-do')});
   const placed=async position=>{
    await quiet(page);
    const box=await pop.boundingBox(),anchor=await unknown.boundingBox(),composer=await page.locator('#send-editor').boundingBox();
    assert.ok(box.x>=7.5&&box.y>=7.5&&box.x+box.width<=width-7.5&&box.y+box.height<=height-7.5&&box.y+box.height<=composer.y-7.5,
     `${width} × ${height}: inside the screen and clear of the composer ${JSON.stringify({box,composer})}`);
    assert.ok(position==='above'?box.y+box.height<=anchor.y:box.y>=anchor.y+anchor.height,
     `${width} × ${height}: should open ${position} the name ${JSON.stringify({box,anchor})}`);
   };
   assert.equal(popoverFiles.length,0,'reading names does not fetch the popover');
   await pointer(unknown);await message.waitFor();
   assert.equal(popoverFiles.length,1,'the first tap fetches the popover');
   assert.match(await pop.innerText(),/555/);
   assert.equal(await pop.locator(':focus-visible').count(),0);
   assert.equal(await pop.locator(':focus').count(),0);
   await placed('above');await shot('pointer',pop);
   await pointer(chat.locator('.convo-turn').filter({has:page.getByRole('button',{name:'Owen Hart'})}).locator('.convo-say').first());
   await pop.waitFor({state:'hidden'});
   await unknown.focus();await page.keyboard.press('Space');
   await page.waitForFunction(()=>document.activeElement.matches('.cp-pop a:focus-visible'));
   await placed('above');await shot('keyboard',pop);
   await page.keyboard.press('Tab');assert.ok(await todo.evaluate(b=>b.matches(':focus-visible')));
   await page.keyboard.press('Escape');await pop.waitFor({state:'hidden'});
   assert.equal(await unknown.evaluate(b=>b===document.activeElement),true);
   await chat.evaluate(el=>{el.scrollTop=el.scrollHeight});
   await pointer(unknown);await message.waitFor();await placed('below');
   assert.equal(popoverFiles.length,1,'reopening uses the loaded popover');
   await pointer(unknown);await pop.waitFor({state:'hidden'});
   await chat.evaluate(el=>{el.scrollTop=el.scrollHeight-el.clientHeight-96});
   const picture=known.locator('.person-pic');
   await picture.scrollIntoViewIfNeeded();await quiet(page);const top=await chat.evaluate(el=>el.scrollTop);
   assert.ok(await chat.evaluate(el=>el.scrollHeight-el.clientHeight-el.scrollTop>48),'Back must restore a place above the newest message');
   await picture.click();await page.locator('#people-view .person-page').waitFor();
   assert.equal(await page.locator('#people-view .person-page h3').textContent(),'Mira Stone');
   await page.goBack();await known.waitFor();
   await page.waitForFunction(y=>Math.abs(document.querySelector('#send-dialog[open] #send-ctx')?.scrollTop-y)<=1,top);
   assert.equal(await page.locator('#conv-info[open]').count(),0);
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
   await meta.getByRole('button',{name:'Ann Other'}).click();
   const ann=page.getByRole('dialog',{name:'Ann Other',exact:true});await ann.waitFor();
   assert.equal(await ann.getByRole('link',{name:t('Message')}).count(),0);
   await page.keyboard.press('Escape');await ann.waitFor({state:'hidden'});
   await page.keyboard.press('Enter');await ann.waitFor();
   assert.ok(await ann.getByRole('button',{name:t('New to-do')}).evaluate(b=>b.matches(':focus-visible')));
   await ann.getByRole('button',{name:t('New to-do')}).click();
   assert.equal(await page.locator('#nc-text').inputValue(),'Ann Other (ann@else.example)');
   await page.keyboard.press('Escape');await page.locator('#new-card[open]').waitFor({state:'hidden'});
   if(mobile){await page.locator('#send-dialog .snooze-heading>button').last().click();await chat.waitFor({state:'hidden'})}
   await open(slack);
   const mention=chat.locator('.convo-say a[aria-label="@Rae Fenn"]');await mention.waitFor();
   assert.match(await mention.getAttribute('href'),/slack/);
   assert.equal(await chat.locator('.convo-say code a').count(),0);
   assert.equal(await chat.locator('.convo-say a').count(),1);
   // Back from a person reached through Open in Inbox keeps that jump's row and reading position.
   if(!shots){
    // The split can be cached while the Inbox controls are still loading on the first visit.
    let releaseControls;
    const controls=new Promise(resolve=>{releaseControls=resolve});
    await page.route('**/lazy-ibactions-*.js',async route=>{await controls;await route.continue()});
    await page.goto(`http://127.0.0.1:${server.address().port}/`);
    await page.waitForFunction(()=>!document.querySelector('#tab-inbox').hidden);
    await page.evaluate(()=>lazyPart('inbox').then(()=>lazyPart('ibsplit')));
    await page.evaluate(id=>openEvent(String(id)),group.id);
    const win=page.locator('#send-dialog[open]');
    await win.locator('.reply-kebab').click();
    // A slow frame can deliver the source dialog's close after the Inbox has switched tabs and loaded its controls.
    if(mobile)await win.evaluate(d=>d.addEventListener('close',e=>{
     e.stopImmediatePropagation();d.finishClose=()=>d.dispatchEvent(new Event('close'));
    },{capture:true,once:true}));
    await win.getByRole('menuitem',{name:t('Open in Inbox')}).click();
    if(mobile){
     await page.waitForFunction(()=>document.querySelector('#send-dialog').finishClose);
     assert.equal(await page.evaluate(()=>{
      const d=document.querySelector('#send-dialog'),jump=history.state?.ibJump;d.finishClose();delete d.finishClose;return jump;
     }),undefined,'the Inbox jump waits for the source dialog to finish closing');
    }
    await page.locator('#conversations:not([hidden])').waitFor({state:'attached'});
    releaseControls();
    await chat.waitFor();
    await win.getByRole('button',{name:t('Mark done'),exact:true}).waitFor();
    const selected=page.locator(`#ib-list [data-ib-event="${group.id}"][aria-current]`);
    await selected.waitFor({state:'attached'});await known.waitFor();await quiet(page);
    await chat.evaluate(el=>{el.scrollTop=el.scrollHeight-el.clientHeight-96});await known.scrollIntoViewIfNeeded();
    const jumpTop=await chat.evaluate(el=>el.scrollTop);
    await known.click();await page.locator('#people-view .person-page').waitFor();
    await page.goBack();await selected.waitFor({state:'attached'});await known.waitFor();
    await page.waitForFunction(y=>Math.abs(document.querySelector('#send-dialog[open] #send-ctx')?.scrollTop-y)<=1,jumpTop);
    assert.equal(await page.evaluate(()=>history.state?.ibJump),'send-dialog');
    assert.equal(new URL(page.url()).hash,'#conversations/'+group.id);
   }
   if(!shots&&width===1440&&scheme==='light'){
    await page.setViewportSize({width:2000,height:900});
    await page.goto(`http://127.0.0.1:${server.address().port}/#conversations`);
    await open(group);
    const dock=page.locator('.ci-dock:not([hidden])'),person=dock.getByRole('button',{name:'Owen Hart'});
    await person.click();await message.waitFor();
    await page.keyboard.press('Escape');await pop.waitFor({state:'hidden'});assert.ok(await dock.isVisible());
    await dock.getByRole('link',{name:'Mira Stone'}).click();await page.locator('#people-view .person-page').waitFor();
    await page.goBack();await person.waitFor();
   }
   assert.deepEqual(errors,[]);
   await context.close();
  }
 }finally{await browser.close();server.close()}
 console.log('conversation people ok');
}
