import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {mkdirSync,readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {chromium} from './browser.mjs';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {quiet,trackRequests} from './page-calls.mjs';

// Both entry points open the same composer. Stub the upload endpoint; nothing is sent.
const baseline=process.env.REPLY_TRANSFER_BASELINE,shots=process.env.REPLY_TRANSFER_SHOTS;
const [dashboard,scripts]=baseline?[await dashboardPage(baseline),{}]:JSON.parse(execFileSync(
 process.env.PYTHON||(process.platform==='win32'?'python':'python3'),
 ['-c',"import json; from machine.web.serving import dashboard_files; print(json.dumps(dashboard_files('fixture', 'owner', '/')))"],
 {encoding:'utf8',maxBuffer:4*1024*1024}));
const catalog=await readCatalog('en'),en=(key,...args)=>catalogText(catalog,key,...args);
if(shots)mkdirSync(shots,{recursive:true});
const now=Date.parse('2026-12-11T10:04:00Z'),at=new Date(now).toISOString(),uploads=[],removals=[];
const rows=[
 {id:1,kind:'whatsapp.message',channel:'whatsapp',who:'Studio chat',what:'Could you share the updated floor plan?'},
 {id:2,kind:'gmail.message',channel:'email',who:'Studio desk',what:'The floor plan is ready for review.'},
 {id:3,kind:'signal.message',channel:'signal',who:'Studio team',what:'Thanks for the update.'}
].map(r=>({...r,thread:String(r.id),reply:true,at}));
const state={inbox:true,suggestions:[{id:'layout',title:'Share the updated floor plan',body:'The studio asked for the layout.',
 status:'pending',scope:'work',created_at:at,event_ids:[1],source_line:'Source: WhatsApp from Studio chat'}],
 promises:[],connectors:[],decisions:[],analyses:[],deliveries:[],check:{},fleet:{on:false},
 locale:{locale:'en-US',region:'US',language:'en',language_set:true,languages:{en:'English'}}};
const paint=()=>{const c=document.createElement('canvas');c.width=320;c.height=200;const g=c.getContext('2d');
 g.fillStyle='#ede9df';g.fillRect(0,0,320,200);g.fillStyle='#273c39';g.fillRect(26,23,268,154);
 g.fillStyle='#94bda9';for(const [x,y,w,h] of [[34,31,154,138],[196,31,90,58],[196,97,90,72]])g.fillRect(x,y,w,h);
 g.fillStyle='#567c73';g.fillRect(67,61,75,72);g.fillRect(218,114,47,38);
 return ['image/png','image/jpeg'].map(type=>c.toDataURL(type).split(',')[1])};
const kinds=['','WhatsApp','email','Signal'];
const server=createServer(async (req,res)=>{
 const u=new URL(req.url,'http://fixture.invalid'),event=u.searchParams.get('id')==='layout'?1:Number(u.searchParams.get('event'));
 const json=value=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(value))};
 if(u.pathname==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 const script=scripts[u.pathname.slice(1)];if(typeof script==='string'){res.setHeader('Content-Type','text/javascript');return res.end(script)}
 if(u.pathname==='/api/status')return json(state);
 if(u.pathname==='/api/session')return json({csrf:'fixture'});
 if(u.pathname==='/api/inbox')return json({items:rows,next:null});
 if(u.pathname==='/api/email'&&event===2)return json({html:'<p>The floor plan is ready for review.</p>'});
 if(u.pathname==='/api/originals'){
  const r=rows[event-1];return json({originals:r?[{event_id:r.id,kind:kinds[r.id],title:'Floor plan',body:r.what,reply:'reply',
   ...(r.id===2?{}:{chat:r.who}),
   from:r.id===2?'Studio desk <studio@example.com>':r.who,to:'owner@example.com',occurred_at:at}]:[]});
 }
 if(u.pathname==='/api/action'&&req.method==='POST'){
  let raw='';for await(const chunk of req)raw+=chunk;
  const {action,args}=JSON.parse(raw);
  if(action==='message_reply'){const r=rows[args.event-1];return json({kind:r.channel,to:r.id===2?'Studio desk <studio@example.com>':r.who,
   from:'owner@example.com',subject:'Re: Floor plan',people:{to:['studio@example.com'],cc:[]}})}
  if(action==='chat_upload'){uploads.push(args);return json({id:'cf_'+String(uploads.length).padStart(20,'0'),name:args.name,
   type:args.name.endsWith('.png')?'image/png':args.name.endsWith('.jpg')?'image/jpeg':'application/pdf'})}
  if(action==='chat_file_remove'){removals.push(args);return json({removed:true})}
  res.statusCode=400;return json({error:'Unavailable in the fixture'});
 }
 const asset={'/brand/avatar.png':'app-icon-192.png','/brand/avatar-blink.png':'avatar-blink.png',
  '/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'}[u.pathname];
 if(asset){res.setHeader('Content-Type',asset.endsWith('.png')?'image/png':'font/woff2');return res.end(readFileSync(new URL('../brand/'+asset,import.meta.url)))}
 const mark=u.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mark){try{res.setHeader('Content-Type','image/svg+xml');return res.end(readFileSync(new URL('../dashboard/logos/mono/'+mark[1]+'.svg',import.meta.url)))}catch{}}
 json({});
});
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
const url=`http://127.0.0.1:${server.address().port}/`;
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of shots?[[1440,900],[1440,700],[390,844]]:[[1440,900],[390,844]])
 for(const theme of ['light','dark']){
  const mobile=width<500,context=await browser.newContext({viewport:{width,height},colorScheme:theme,locale:'en-US',
   timezoneId:'UTC',isMobile:mobile,hasTouch:mobile,deviceScaleFactor:shots?3:1});
  await context.clock.setFixedTime(now);await context.grantPermissions(['clipboard-read','clipboard-write']);
  await context.route('**/*',route=>new URL(route.request().url()).origin===new URL(url).origin?route.continue():route.abort());
  const page=await context.newPage(),errors=[];trackRequests(page);page.on('pageerror',e=>errors.push(e.message));
  await page.goto(url);await page.locator('#task-layout [data-original="read"]').waitFor();
  const win=page.locator('#send-dialog'),text=win.locator('#send-body'),rich=win.locator('#send-rich-body'),
   hint=win.getByText(en('Drop to attach'),{exact:true}),
   tray=win.locator('.reply-tray'),preview=tray.locator('.chat-att.img:not(.up) img'),error=win.locator('#send-error'),
   row=id=>page.locator(`#conversations .ib-row[data-ib-event="${id}"]`);
  const [png,jpeg]=await page.evaluate(paint);
  const screenshot=async name=>{if(shots){await page.evaluate(async()=>{await document.fonts.ready;
   await Promise.all([...document.images].filter(i=>i.checkVisibility()).map(i=>i.decode()))});
   await page.screenshot({path:`${shots}/${name}-${width}x${height}-${theme}.png`,scale:'css',animations:'disabled'})}};
  const trayShot=async name=>{if(shots)await tray.screenshot({
   path:`${shots}/${name}-tray-3x-${width}x${height}-${theme}.png`,scale:'device',animations:'disabled'})};
  const paste=(editor,entries=[],strings={})=>editor.evaluate((el,{entries,strings})=>{
   const clipboardData=new DataTransfer();
   for(const [name,type,b64] of entries)clipboardData.items.add(new File([Uint8Array.from(atob(b64),c=>c.charCodeAt(0))],name,{type}));
   for(const [type,value] of Object.entries(strings))clipboardData.setData(type,value);
   return el.dispatchEvent(new ClipboardEvent('paste',{clipboardData,bubbles:true,cancelable:true}));
  },{entries,strings});
  const dropEvent=(target,type,file=true)=>target.evaluate((el,{type,file})=>{
   const dataTransfer=new DataTransfer();
   if(file)dataTransfer.items.add(new File(['%PDF-1.4'],'Floor plan.pdf',{type:'application/pdf'}));
   dataTransfer.setData('text/plain','This is not a caption');
   return el.dispatchEvent(new DragEvent(type,{dataTransfer,bubbles:true,cancelable:true}));
  },{type,file});
  const ready=async()=>{await preview.waitFor();await preview.evaluate(img=>img.decode())};
  const open=async(id,editor)=>{await row(id).click();await editor.waitFor({timeout:6000}).catch(async e=>{
   throw Error([e.message,errors,await win.getAttribute('class'),await win.textContent()].join('\n'))})};
  const clip=win.getByRole('button',{name:en('Attach a file'),exact:true});
  const shut=async()=>{await win.evaluate(d=>d.close());await win.locator('.reply-go').waitFor({state:'detached'})};
  const inbox=()=>page.locator('#tab-inbox').evaluate(b=>b.click());
  const image=['image.png','image/png',png],name='Pasted image 2026-12-11 10.04.png';

  await inbox();await open(1,text);await clip.waitFor();await text.focus();
  if(baseline){await paste(text,[image]);assert.equal(await preview.count(),0);assert.equal(uploads.length,0);
   await screenshot('before-paste');await context.close();continue}
  assert.equal(await clip.getAttribute('title'),en('Attach, paste, or drop files'));
  // Chromium's real paste action still inserts plain text at the caret. Permissions here only seed the test clipboard.
  await page.evaluate(()=>navigator.clipboard.writeText('Here is the layout.'));
  await text.press('ControlOrMeta+V');
  assert.equal(await text.inputValue(),'Here is the layout.');assert.equal(await tray.isHidden(),true);
  // The same native keyboard path with an image, followed by a dispatched File event for coverage in the other entry point.
  if(!mobile){
   await page.evaluate(async b64=>{const blob=await (await fetch('data:image/png;base64,'+b64)).blob();
    await navigator.clipboard.write([new ClipboardItem({'image/png':blob})])},png);
   await text.press('ControlOrMeta+V');
  }else assert.equal(await paste(text,[image]),false,'image-only paste is consumed');
  await ready();assert.equal(await preview.getAttribute('alt'),en('Photo'));
  assert.equal(uploads.at(-1).name,name);
  assert.equal(await text.inputValue(),'Here is the layout.');
  await screenshot('after-paste-whatsapp');await trayShot('whatsapp');
  await preview.locator('..').getByRole('button').click();assert.equal(await tray.isHidden(),true);
  if(!mobile&&process.platform==='linux'){
   // Reproduce WebKitGTK's empty paste event while keeping the real gesture and the PNG on the system clipboard.
   await page.evaluate(()=>{window.machineDesktop={version:1};
    document.addEventListener('paste',e=>Object.defineProperty(e,'clipboardData',{value:new DataTransfer()}),{capture:true,once:true})});
   const before=uploads.length;
   await text.press('Control+V');await ready();
   assert.equal(uploads.length,before+1);assert.equal(uploads.at(-1).name,name);
   await preview.locator('..').getByRole('button').click();
   await page.evaluate(()=>{delete window.machineDesktop});
  }
  await shut();

  // Dropping on the email thread opens Reply. Leaving the target clears the highlight.
  const thread=win.locator('#send-thread .reply-last');
  await open(2,thread);assert.equal(await rich.isHidden(),true);
  const htmlMessage=thread.frameLocator('iframe').locator('p');
  await htmlMessage.waitFor();await page.evaluate(()=>document.fonts.ready);await quiet(page);
  await dropEvent(thread,'dragenter',false);assert.equal(await dropEvent(thread,'dragover',false),true);
  assert.equal(await hint.isHidden(),true,'dragged text does not show the attachment target');
  await dropEvent(thread,'dragleave',false);
  // Reproduce a drag that starts while the phone's conversation is sliding into place.
  if(mobile)await win.evaluate(d=>{d.style.transition='none';d.style.translate='64px 0'});
  await dropEvent(thread,'dragenter');assert.equal(await dropEvent(thread,'dragover'),false);
  await hint.waitFor({state:'visible'});
  const centered=async()=>{await quiet(page);
   const offsets=await hint.evaluate(el=>{const a=el.closest('dialog').getBoundingClientRect(),b=el.getBoundingClientRect();
    return [b.x+b.width/2-a.x-a.width/2,b.y+b.height/2-a.y-a.height/2]});
   assert.ok(offsets.every(delta=>Math.abs(delta)<=1),`the hint is centered in the conversation (${width}x${height} ${theme}: ${offsets.join(', ')} px)`)};
  await centered();
  // With no new drag event, the hint still follows the pane as it finishes sliding or the window resizes.
  if(mobile)await win.evaluate(d=>d.style.removeProperty('translate'));
  else await page.setViewportSize({width,height:height-100});
  await centered();await screenshot('drop-after-layout-shift');
  if(mobile)await win.evaluate(d=>d.style.removeProperty('transition'));
  else await page.setViewportSize({width,height});
  await centered();
  const contrast=await hint.evaluate(el=>{const css=getComputedStyle(el),light=color=>{
   const rgb=color.match(/[\d.]+/g).slice(0,3).map(x=>Number(x)/255);
   return rgb.reduce((out,v,i)=>out+[.2126,.7152,.0722][i]*(v<=.04045?v/12.92:((v+.055)/1.055)**2.4),0)};
   const [a,b]=[light(css.color),light(css.backgroundColor)].sort((x,y)=>y-x);return (a+.05)/(b+.05)});
  assert.ok(contrast>=4.5,`${theme}: ${contrast.toFixed(2)}:1`);await screenshot('drop-highlight');
  // Moving from the message to an element inside it leaves the pane active.
  const message=thread.locator('.email-body');
  await dropEvent(message,'dragenter');await dropEvent(thread,'dragleave');
  assert.equal(await hint.isVisible(),true);
  await dropEvent(message,'dragleave');assert.equal(await hint.isHidden(),true);
  await dropEvent(htmlMessage,'dragenter');assert.equal(await dropEvent(htmlMessage,'dragover'),false);
  await hint.waitFor({state:'visible'});
  assert.equal(await dropEvent(htmlMessage,'drop'),false);await rich.waitFor();await tray.locator('[title="Floor plan.pdf"]:not(.up)').waitFor();
  assert.equal(await hint.isHidden(),true,'the hover cue ends as soon as the files are dropped');
  assert.equal((await rich.innerText()).trim(),'','a file drop never inserts clipboard text');assert.equal(uploads.at(-1).name,'Floor plan.pdf');

  // Mixed content keeps the editor's plain-text path, and ignores both the remote HTML image and non-image Files.
  const before=uploads.length;await rich.focus();
  await paste(rich,[['image.png','image/jpeg',jpeg],['copy.pdf','application/pdf',png]],
   {'text/plain':'The updated layout','text/html':'<b>The updated layout</b><img src="https://example.invalid/layout.png">'});
  await ready();
  assert.equal(uploads.length,before+1);assert.equal(uploads.at(-1).name,'Pasted image 2026-12-11 10.04.jpg');
  assert.equal(await rich.innerText(),'The updated layout');assert.equal(await rich.locator('b,img').count(),0);
  const pdfRemove=tray.getByRole('button',{name:en('Remove {}','Floor plan.pdf')}),
   imageRemove=tray.getByRole('button',{name:en('Remove {}',en('Photo'))});
  const [pdfButton,imageButton,imageBox]=await Promise.all([pdfRemove.boundingBox(),imageRemove.boundingBox(),preview.boundingBox()]);
  assert.deepEqual([imageButton.width,imageButton.height],[pdfButton.width,pdfButton.height]);
  assert.ok(imageButton.x>=imageBox.x+imageBox.width,'the hit area does not cover the thumbnail');
  await screenshot('after-paste-email');await trayShot('email');
  const remove=page.waitForResponse(r=>r.url().endsWith('/api/action')&&r.request().postDataJSON()?.action==='chat_file_remove');
  await pdfRemove.focus();await page.keyboard.press('Tab');
  assert.equal(await imageRemove.evaluate(b=>b.matches(':focus-visible')),true);
  await page.keyboard.press('Enter');assert.ok((await remove).ok());
  assert.deepEqual(removals.at(-1),{draft:uploads.at(-1).draft,id:'cf_'+String(uploads.length).padStart(20,'0')});
  assert.equal(await preview.count(),0);assert.equal(await pdfRemove.isVisible(),true);
  assert.equal(await pdfRemove.evaluate(b=>b===document.activeElement),true,'focus moves to the remaining attachment');
  await screenshot('after-removing-image');
  await paste(rich,[],{'text/html':'<img src="https://example.invalid/remote.png">'});
  assert.equal(uploads.length,before+1);assert.equal(await rich.locator('img').count(),0);
  await paste(rich,[['layout.svg','image/svg+xml',png]]);assert.match(await error.innerText(),/layout\.svg/);
  await rich.evaluate(el=>{const clipboardData=new DataTransfer();
   clipboardData.items.add(new File([new Uint8Array(5*1048576+1)],'large.png',{type:'image/png'}));
   el.dispatchEvent(new ClipboardEvent('paste',{clipboardData,bubbles:true,cancelable:true}))});
  assert.match(await error.innerText(),/large\.png is too big/);
  assert.equal(uploads.length,before+1,'the picker type check also applies to paste');
  await shut();

  // A channel without a paperclip shows the normal channel restriction and uploads nothing.
  await open(3,text);assert.equal(await clip.count(),0);
  await paste(text,[image]);assert.equal(await error.innerText(),en('Files go by WhatsApp, Intercom or email only'));
  await dropEvent(text,'dragenter');assert.equal(await hint.isHidden(),true);
  await dropEvent(text,'drop');assert.equal(await error.innerText(),en('Files go by WhatsApp, Intercom or email only'));
  assert.equal(uploads.length,before+1);await screenshot('unsupported-channel');await shut();

  await page.locator('[data-tab=inbox]').first().evaluate(b=>b.click());
  await page.locator('#task-layout [data-original="read"]').click();await clip.waitFor();
  assert.equal(await paste(text,[['floor-plan.png','image/png',png]]),false);
  await ready();assert.equal(await preview.getAttribute('alt'),'floor-plan.png');
  assert.equal(uploads.at(-1).name,'floor-plan.png');await screenshot('after-paste-todo');await trayShot('todo');
  assert.deepEqual(errors,[]);await context.close();
 }
 console.log('reply transfer dashboard ok');
}finally{await browser?.close();server.close()}
