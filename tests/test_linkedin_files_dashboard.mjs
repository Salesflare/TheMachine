import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
const {chromium}=await import('./browser.mjs');

// The actual connector-shaped originals, to-do chat and Inbox replies, with no live LinkedIn calls.
const before=Boolean(process.env.LINKEDIN_FILES_BEFORE),beforeMedia=Boolean(process.env.LINKEDIN_MEDIA_BEFORE);
const shots=process.env.LINKEDIN_FILES_SHOTS;
const py=`import sys,tempfile
sys.path.insert(0,'tests')
from test_linkedin import dump_files
with tempfile.TemporaryDirectory() as folder:
    print(dump_files(folder, bool(int(sys.argv[1])), bool(int(sys.argv[2]))))`;
const data=JSON.parse(execFileSync('python3',['-c',py,+before,+beforeMedia],{encoding:'utf8'}));
const dashboard=await dashboardPage(process.env.LINKEDIN_FILES_BEFORE);
const en=await readCatalog('en'),label=key=>catalogText(en,key);
const mediaLabels=['Photo','Photo','Video','Voice message'].map(label);
const mediaPreview=['Photo attached','Photo attached','Video attached','Voice message attached'].map(label).join(' · ');
const state={suggestions:[data.card],promises:[],suggestion_counts:{},decisions:[],deliveries:[],inbox:true,
 review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},
 locale:{locale:'en-US',language:'en',language_set:true,clock:'24',hour12:false,date_locale:'en-US',languages:{en:'English'},saveable:true}};
const assets={'/brand/avatar.png':'app-icon-192.png','/brand/sans.woff2':'fonts/inter-latin.woff2','/brand/serif.woff2':'fonts/source-serif-4-latin.woff2'};
const server=createServer(async(req,res)=>{
 const u=new URL(req.url,'http://fixture.invalid');
 const send=x=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(x))};
 if(u.pathname==='/'){res.setHeader('Content-Type','text/html');return res.end(dashboard)}
 if(u.pathname==='/api/status')return send(state);
 if(u.pathname==='/api/inbox')return send(data.inbox);
 if(u.pathname==='/api/originals')return send(data.originals[u.search.slice(1)]||{originals:[]});
 if(u.pathname==='/api/action'&&req.method==='POST'){
  let raw='';for await(const chunk of req)raw+=chunk;
  const {action,args}=JSON.parse(raw);
  if(action==='card_chat')return send(data.chat);
  if(action==='message_reply'&&!args.draft)return send(data.reply[args.event]||{});
  return send({});
 }
 if(assets[u.pathname]){
  const file=assets[u.pathname];res.setHeader('Content-Type',file.endsWith('.png')?'image/png':'font/woff2');
  return res.end(readFileSync(new URL('../brand/'+file,import.meta.url)));
 }
 const mono=u.pathname.match(/^\/brand\/logos\/mono\/([a-z0-9_-]+)\.svg$/);
 if(mono){try{res.setHeader('Content-Type','image/svg+xml');return res.end(readFileSync(new URL('../dashboard/logos/mono/'+mono[1]+'.svg',import.meta.url)))}catch{}}
 return send({});
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const origin='http://127.0.0.1:'+server.address().port;
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=shots?[[390,844],[1280,800],[1440,900],[1440,700]]:[[390,844],[1280,800]];
 for(const [width,height] of sizes)for(const colorScheme of shots?['light','dark']:[width===390?'dark':'light']){
  const cx=await browser.newContext({viewport:{width,height},colorScheme,locale:'en-US',reducedMotion:'reduce'});
  await cx.route('**/*',r=>r.request().url().startsWith(origin+'/')?r.continue():r.abort());
  const page=await cx.newPage(),errors=[];page.on('pageerror',error=>errors.push(error.message));
  const shot=async name=>{if(shots){
   await page.evaluate(()=>document.fonts.ready);
   assert.deepEqual(await page.locator('img:visible').evaluateAll(xs=>xs.filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src)),[]);
   await page.screenshot({path:`${shots}/${before||beforeMedia?'before':'after'}-${name}-${width}x${height}-${colorScheme}.png`});
  }};
  const file=async(box, caption, name, size)=>{
   await box.waitFor();
   if(caption)assert.ok(await box.getByText(caption,{exact:true}).isVisible());
   if(before){assert.equal(await box.locator('.attachment').count(),0);return}
   const chip=box.locator('.attachment').filter({hasText:name}).first();await chip.waitFor();
   assert.equal(await chip.getAttribute('href'),'https://www.linkedin.com/messaging/thread/2-ABC%3D%3D/');
   assert.equal(await chip.getAttribute('download'),null);
   assert.match(await chip.innerText(),size);
   assert.equal(await chip.locator('svg').count(),1);
   assert.equal(await box.locator('draft').count(),0);
   if(caption)assert.ok(await chip.evaluate((a,text)=>a.parentElement.previousElementSibling?.textContent.includes(text),caption));
  };
  const caption='Could you review the pilot outline?';
  await page.goto(origin+'/#chat='+data.card.id);
  const source=page.locator('#chat-log .chat-source').first();
  await file(source,caption,'Review packet.pdf',/24 KB/);
  if(!before&&!beforeMedia)assert.equal(await source.getByRole('link',{name:label('Photo'),exact:true}).count(),1);
  await shot('todo');
  await source.getByRole('button',{name:'Read the thread'}).click();
  const viewer=page.locator('#send-dialog[open] #send-ctx, #email-dialog[open] #email-content');
  const bubble=viewer.locator('.convo-say').filter({hasText:caption});
  await file(bubble,caption,'Review packet.pdf',/24 KB/);
  await shot('conversation');
  await page.keyboard.press('Escape');
  await viewer.waitFor({state:'hidden'});
  await page.goto(origin+'/#conversations');
  const inboxRow=page.locator('#conversations .ib-row').first();
  await inboxRow.waitFor();
  if(!before&&!beforeMedia)assert.equal(await inboxRow.locator('.ib-what').innerText(),mediaPreview);
  await shot('inbox-list');
  await inboxRow.click();
  await file(bubble,caption,'Review packet.pdf',/24 KB/);
  if(!before){
   assert.equal(await bubble.getByText('Shared post: Pilot notes <draft>',{exact:true}).count(),1);
   await file(viewer.locator('.convo-say').filter({hasText:'Checklist.pdf'}),'','Checklist.pdf',/4 KB/);
   assert.doesNotMatch(await viewer.innerText(),/\[attachment\]/);
  }
  if(!before&&!beforeMedia){
   const media=viewer.locator('.convo-say').filter({has:page.getByRole('link',{name:label('Voice message'),exact:true})});
   assert.deepEqual(await media.locator('.attachment').allInnerTexts(),mediaLabels);
   assert.equal(await media.locator('.convo-said .attachment[href="https://www.linkedin.com/messaging/thread/2-ABC%3D%3D/"]').count(),4);
  }
  await shot('inbox');
  assert.deepEqual(errors,[]);
  await cx.close();
 }
 console.log('LinkedIn attachment chips on the to-do, in the conversation, and in Inbox');
}finally{await browser?.close();server.close()}
