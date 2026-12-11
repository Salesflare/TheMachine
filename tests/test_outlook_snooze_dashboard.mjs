// A fixture carries the Outlook reply from confirmation to either Done or a warning in For you.
// SHOTS=<folder> saves both results on desktop and mobile, in both themes.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {chromium} from './browser.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
import {callAfter,quiet} from './page-calls.mjs';

const [first,parts]=JSON.parse(execFileSync('python3',['-c','import json,dashboard_parts;print(json.dumps(dashboard_parts.assemble_split()))'],{encoding:'utf8',maxBuffer:1<<26}));
const lazyFiles=Object.fromEntries(Object.keys(parts).map(group=>[group,`/lazy/${group}.js`]));
const cut=first.lastIndexOf('<script>\n');
const pageSource=first.slice(0,cut)+`<script>self.LAZY_FILES=${JSON.stringify(lazyFiles)}</script>`+first.slice(cut);
const en=await readCatalog('en'),shots=process.env.SHOTS;
const warning=catalogText(en,'Outlook couldn’t confirm the reply. The thread wasn’t snoozed. Check Outlook before sending again.');
const checking=catalogText(en,'Checking it went out…');
const sending=catalogText(en,'Sending…'),sendingReply=catalogText(en,'Sending your reply…');
const approve=catalogText(en,'Nothing goes out until you approve it.');
const emailSent=catalogText(en,'Email sent at {}.','09:00');
const until=catalogText(en,'Thread out of your inbox until {}.','Mon, Dec 14, 09:00');
const id='1234567890abcdef',created_at='2026-12-01T09:00:00Z',today='2026-12-11T09:00:00Z';
let phase,acknowledged,standalone;
function card(){
 const status=phase==='snoozed'||acknowledged?'completed':'prepared';
 const state=phase==='draft'?undefined:{status:'sent',message_id:'reply-id',sent_at:today,snooze_status:phase,snooze_until:'2026-12-14T09:00:00Z',
  ...(phase==='send_unconfirmed'?{snooze_error:warning}:{})};
 const reply={kind:'email',label:'Send reply',account_id:'outlook',revision:'1234567890ab',to:['recipient@example.com'],
  subject:'Re: Workshop',body:'Thanks for the invitation. The workshop time works for me.',thread_id:'conversation-id',state};
 return {id,title:'Reply about the workshop',body:'Confirm the workshop time with the organizer.',status,scope:'work',created_at,event_ids:[1],
  ...(status==='completed'?{closed_at:today}:{}),
  ...(phase==='send_unconfirmed'?{older:true,still_needed:{folded:true}}:{}),
  ...(phase==='confirming'?{chat_asks:JSON.stringify(['Make the reply warmer'])}:{}),
  next_action:reply,next_actions:[reply],action_status:state};
}
const server=createServer(async(req,res)=>{
 const url=new URL(req.url,'http://fixture.invalid');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(pageSource);return;}
 const group=/^\/lazy\/(\w+)\.js$/.exec(url.pathname)?.[1];
 if(group&&parts[group]){res.setHeader('Content-Type','application/javascript');res.end(parts[group]);return;}
 if(url.pathname==='/brand/logos/mono/outlook.svg'){
  res.setHeader('Content-Type','image/svg+xml');
  res.end(await readFile(new URL('../dashboard/logos/mono/outlook.svg',import.meta.url)));return;
 }
 if(/^\/brand\/(?:fonts\/)?[\w.-]+\.(png|webp|woff2)$/.test(url.pathname)){
  const asset=url.pathname==='/brand/avatar.png'?'/brand/app-icon-192.png':url.pathname;
  const type=asset.endsWith('.woff2')?'font/woff2':asset.endsWith('.webp')?'image/webp':'image/png';
  try{const data=await readFile(new URL('..'+asset,import.meta.url));res.setHeader('Content-Type',type);res.end(data);}
  catch{res.statusCode=404;res.end();}return;
 }
 res.setHeader('Content-Type','application/json');
 if(url.pathname==='/api/action'){
  let body='';for await(const chunk of req)body+=chunk;
  const {action,args}=JSON.parse(body);
  if(action==='card_chat'&&args.suggestion_id===id){
   const {kind,to,subject,body}=card().next_action;
   const items=standalone?[]:[{kind:'reply',text:'Drafted a reply.',drafts:[{kind,to,subject,body,reply:true}],at:Date.parse(created_at)}];
   res.end(JSON.stringify({session:!standalone,active:false,items}));return;
  }
  if(action==='decide'&&args.suggestion_id===id&&args.choice==='complete'){
   acknowledged=true;res.end(JSON.stringify({status:'completed'}));return;
  }
 }
 const s=card();
 res.end(url.pathname==='/api/status'?JSON.stringify({suggestions:[s],suggestion_counts:{[s.status]:1},first_tips:phase==='draft'?['change']:[],
  connectors:[{id:'outlook',service:'outlook',display_name:'Work Outlook',status:'ok',last_success:today}],
  decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[]}):'{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
if(shots)await mkdir(shots,{recursive:true});
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height] of [[1440,900],[1440,700],[390,844]])for(const theme of ['light','dark']){
  phase='confirming';acknowledged=false;standalone=height===700;
  const phone=width<500;
  const context=await browser.newContext({viewport:{width,height},isMobile:phone,hasTouch:phone,colorScheme:theme,locale:'en-US',timezoneId:'UTC'});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();
  await page.clock.setFixedTime(new Date(today));
  const base='http://127.0.0.1:'+server.address().port+'/';
  await page.goto(base+'#todos');
  const open=page.locator('#suggestions>article#task-'+id),done=page.locator('#finished-list');
  const shot=async name=>{
   if(!shots)return;
   await quiet(page);
   await page.waitForFunction(()=>document.fonts.status==='loaded'&&Array.from(document.images).every(img=>!img.getClientRects().length||img.complete&&img.naturalWidth));
   if(await open.locator('.draft .via-outlook').count())await open.locator('.draft .via-outlook').evaluate(async icon=>{
    const url=getComputedStyle(icon).maskImage.match(/^url\("(.*)"\)$/)[1],image=new Image();
    image.src=url;await image.decode();
   });
   await page.screenshot({path:`${shots}/${name}-${width}x${height}-${theme}.png`,animations:'disabled'});
  };
  const warningStyle=n=>{const {fontSize,fontWeight,lineHeight,color}=getComputedStyle(n);return {fontSize,fontWeight,lineHeight,color}};
  const checkChat=async (text,role,name,expectedStyle)=>{
   await page.goto(base+'#chat='+id);
   const log=page.locator('#chat-log'),line=log.locator('.chat-sendstate').getByRole(role).or(log.locator(`.chat-sendstate[role="${role}"]`));
   await line.waitFor();
   assert.equal(await line.textContent(),text);
   assert.equal(await log.locator('.chat-sendstate.ok,.went-tag,[data-todo-send],[data-smart]').count(),0);
   assert.equal(await log.locator('.send-progress').count(),Number(role==='status'));
   if(role==='status')assert.equal(await page.locator('#chat-picks [data-chat-say]').count(),0);
   if(expectedStyle)assert.deepEqual(await line.evaluate(warningStyle),expectedStyle);
   await shot(name);
   await page.goto(base+'#todos');
  };
  await open.getByText(checking,{exact:true}).waitFor();
  assert.equal(await open.locator('.card-badges .chip').first().textContent(),sending);
  const head=page.locator('#section-foryou');
  assert.equal(await head.locator('.section-note').textContent(),sendingReply);
  assert.equal(await head.locator('.clear-time').count(),0);
  assert.equal(await open.locator('.sent-ok,.draft.sent,[data-smart],[data-choice="change"],.change-editor').count(),0);
  assert.equal(await page.locator('html').getAttribute('data-theme'),theme);
  await shot('confirming');
  await checkChat(checking,'status','chat-confirming');
  if(height===700&&theme==='light'){
   await page.goto(base+'?stale=1#send='+id+'&revision=1234567890ab&edit=1');
   await page.locator('#toast').getByText(checking,{exact:true}).waitFor();
   assert.equal(await page.locator('#send-dialog[open]').count(),0);
   phase='draft';
   await page.evaluate(()=>refresh());
   assert.equal(await head.locator('.section-note').textContent(),approve);
   assert.equal(await open.locator(':scope > .actions > [data-choice="change"]:visible').count(),1);
   await open.locator('.first-tip').waitFor();
  }

  phase='snoozed';
  await page.evaluate(()=>refresh());
  await open.waitFor({state:'detached'});
  assert.equal(await done.evaluate(d=>d.open),false);
  await done.locator('summary').first().click();
  const success=done.locator('#task-'+id+' .sent-ok');
  await success.waitFor();
  assert.equal(await success.textContent(),emailSent+' '+until);
  assert.equal(await done.locator('.send-warning,[data-smart]').count(),0);
  await shot('confirmed');

  phase='send_unconfirmed';
  await page.reload();
  const alert=open.getByRole('alert');
  await alert.waitFor();
  assert.equal(await alert.textContent(),warning);
  assert.equal(await done.evaluate(d=>d.open),false);
  assert.equal(await open.locator('.sent-ok,.draft.sent,[data-smart]').count(),0);
  assert.ok(!(await open.textContent()).includes(until));
  assert.equal(await alert.evaluate(n=>{
   const style=getComputedStyle(n),probe=document.createElement('span');
   probe.style.color='var(--orange)';n.append(probe);
   const matches=style.color===getComputedStyle(probe).color;probe.remove();return matches;
  }),true,'warning uses the theme’s orange');
  await shot('unconfirmed');
  await checkChat(warning,'alert','chat-unconfirmed',await alert.evaluate(warningStyle));

  const saved=await callAfter(page,'decide',()=>open.locator('[data-choice="complete"]:visible').click());
  assert.equal(saved.args.choice,'complete');
  await open.waitFor({state:'detached'});
  await context.close();
 }
}finally{await browser?.close();server.close();}
console.log('Outlook snooze confirmation dashboard ok');
