import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {catalogText,readCatalog} from './i18n-catalog.mjs';
const {chromium}=await import('./browser.mjs');

const dashboard=await dashboardPage(), en=await readCatalog('en');
const quote='I’m tied up through Wednesday, but I can join the walkthrough Thursday or Friday.';
const rule='Keep notes about room changes to one sentence.';
const title='Confirm a time for the walkthrough', time='2026-12-13T11:00:00Z';
const basic={title,body:'Suggested Thursday or Friday for the walkthrough. The reply is ready to review.',status:'prepared',
 scope:'work',created_at:time,event_ids:[2],source_line:'Source: email from the facilities team'};
const message={...basic,id:'0000000000000001',explanation:{choice:'timing',kind:'message',id:42,quote}};
const none={...basic,id:'0000000000000002'};
const learned={...basic,id:'0000000000000003',explanation:{choice:'short',kind:'rule',id:7,quote:rule}};
const news={id:'todo-explanations',art:'explain',title:catalogText(en,'Why a to-do was prepared that way'),
 text:catalogText(en,'Some prepared to-dos explain a choice. Tap the note to see the earlier message or what your Machine learned.')};
const server=createServer(async(req,res)=>{
 for await(const _ of req);
 const url=new URL(req.url,'http://fixture.invalid');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 res.setHeader('Content-Type','application/json');
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[message,none,learned],first_tips:[],promises:[],suggestion_counts:{},
  facts:[{id:7,text:rule,kind:'draft'}],decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],
  review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]},
  locale:{locale:'en-US',region:'US',language:'en',language_set:true,date_locale:'en-US',languages:{en:'English'}}}));return}
 if(url.pathname==='/api/originals'){res.end(JSON.stringify({originals:[{event_id:42,kind:'gmail.message',title:'Walkthrough availability',body:quote}]}));return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}');
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,colorScheme] of [[1440,900,'light'],[1440,700,'light'],[390,844,'light'],[1440,900,'dark'],[390,844,'dark']]){
  const context=await browser.newContext({viewport:{width,height},colorScheme,locale:'en-US'});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  const page=await context.newPage();
  await page.clock.setFixedTime(new Date(time));
  await page.goto('http://127.0.0.1:'+server.address().port);
  const withNote=page.locator('#task-'+message.id), withoutNote=page.locator('#task-'+none.id);
  const link=withNote.locator('.card-explanation button');
  await link.waitFor();
  assert.equal(await link.textContent(),catalogText(en,'Chose the timing: “{}”',quote));
  await withoutNote.waitFor();
  assert.equal(await withoutNote.locator('.card-explanation').count(),0);
  if(process.env.SHOT_DIR){
   const stem=`${process.env.SHOT_DIR}/${width}x${height}-${colorScheme}`;
   await withNote.screenshot({path:`${stem}-with.png`});
   await withoutNote.screenshot({path:`${stem}-without.png`});
  }
  if(width===390&&colorScheme==='light'){
   // Cards on screen read their own originals ahead when the browser is idle (events-email.js prefetch, ?id=<card>):
   // wait for the cited message's read itself.
   const read=page.waitForRequest(r=>{const u=new URL(r.url());return u.pathname==='/api/originals'&&u.searchParams.get('event')==='42'});
   await link.click();
   await read;
   await page.locator('#email-dialog').waitFor();
   await page.keyboard.press('Escape');
   await page.locator('#email-dialog').waitFor({state:'hidden'});
   await page.locator('#task-'+learned.id+' .card-explanation button').click();
   await page.locator('#learned-7').waitFor();
   assert.match(await page.locator('#learned-7').textContent(),/room changes/);
  }
  if(height!==700){
   await page.evaluate(async entry=>{await lazyPart('whatsnew');whatsNewOpen({entries:[entry]})},news);
   const art=page.locator('#whats-new[open] .wn-art.on');
   await art.waitFor();
   assert.equal(await art.locator('path[stroke-dasharray]').count(),1);
   if(process.env.SHOT_DIR)await page.locator('#whats-new[open]').screenshot({path:`${process.env.SHOT_DIR}/art-${width}-${colorScheme}.png`});
  }
  await context.close();
 }
 console.log('card explanations on desktop and phone ok');
}finally{await browser?.close();await new Promise(r=>server.close(r))}
