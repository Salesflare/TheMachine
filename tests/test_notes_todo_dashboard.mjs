import assert from 'node:assert/strict';
import {readFile,mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A to-do that points to meeting notes (a watch or phone recording, a meeting bot, a call: meeting_writer.READY_KEY)
// has the notes' whole Summary as its body: Show more shows all of it, never a text cut off with "…". The notes
// themselves are one tap away, the way any to-do opens its message: its Meeting notes line, and Read notes at the end
// of its row, open them in the message viewer, all of them. NOTES_SHOTS=<dir> writes 390x844 dark and light and
// 1280x800, folded, open and with the notes shown.
const dashboard=await dashboardPage();
const summary='An informal talk where contact details were swapped and an old article about a break-in at a port terminal came up. '+
 'It also went over company sales, a large funding round and checking code changes by themselves before they ship. '+
 'Nobody decided anything, but there was a long tail of side topics that keeps this paragraph well past three hundred characters, '+
 'so the last words only show when the whole summary is there: the end of the summary.';
const notes='## Summary\n\n'+summary+'\n\n## Code checks\n\n- A workflow that checks each pull request came up.\n\n## Decisions\n\nNo decisions.\n\n## Action items\n\n- **Owner**: add the shared number. The last line of the notes.';
const now=new Date();now.setHours(16,0,0,0);
const card={id:'n'.repeat(16),title:'Notes from your 15:42 recording',body:summary,status:'pending',scope:'work',created_at:now.toISOString(),
 event_ids:[9],account_ids:['cal'],source_line:'Source: meeting notes · Sun 20 Dec',source_mark:{kind:'meeting.notes',account_id:'cal',app:null},origin:null,owner_step:1,original_urls:[]};
// as Store.event_views serves meeting notes (message_view.shape)
const original={kind:'meeting notes',from:'',to:'',cc:'',title:'Recorded meeting (Dec 20, 15:42)',occurred_at:now.toISOString(),body:notes,clipped:false,url:null,event_id:9,attachments:[],
 view:'card',source:'meeting.notes',app:'',format:'markdown'};
const errors=[];
const server=createServer((req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname.startsWith('/brand/')){readFile(new URL('../'+(url.pathname.startsWith('/brand/fonts/')?url.pathname.slice(1):'brand/app-icon-192.png'),import.meta.url)).then(b=>{res.setHeader('Content-Type',url.pathname.endsWith('.woff2')?'font/woff2':'image/png');res.end(b)},()=>{res.statusCode=404;res.end()});return}
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/originals'){res.end(JSON.stringify({originals:[original]}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[card],promises:[],connectors:[{id:'cal',email:'owner@example.com',service:'calendar',status:'ok'}],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],
  review_health:{},review_runs:[],review_live:{runs:[]},fleet:{on:false,fleets:[]}}));return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/';
const shots=process.env.NOTES_SHOTS;if(shots)await mkdir(shots,{recursive:true});
const art='#task-'+card.id;
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 for(const [width,height,scheme] of [[390,844,'dark'],[390,844,'light'],[1280,800,'dark']]){const mobile=width<600;
  const context=await browser.newContext({viewport:{width,height},isMobile:mobile,hasTouch:mobile,locale:'en-US',timezoneId:'UTC',colorScheme:scheme});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(width+': '+e.message));
  await page.clock.install({time:now});await page.goto(base);await page.locator(art).waitFor();
  const shot=async name=>{if(shots)await page.locator(art).screenshot({path:`${shots}/${name}-${width}-${scheme}.png`})};
  await shot('folded');
  // Show more: the whole summary, its last words in sight inside the body's own box
  const more=page.locator(art+' .more[data-more]').first();
  if(mobile)assert.ok(await more.isVisible(),'a phone folds the long summary');
  if(await more.isVisible()){await more.click();
   await page.waitForFunction(id=>document.querySelector(`#task-${id} .more[data-more]`)?.getAttribute('aria-expanded')==='true',card.id)}
  const body=await page.locator(art+' .body').first().evaluate(b=>({text:b.textContent.replace(/\s+/g,' ').trim(),cut:b.scrollHeight>b.clientHeight+1,clamp:b.classList.contains('clamp')}));
  assert.equal(body.text,summary,'the whole summary shows');
  assert.equal(body.cut,false,'nothing hidden in the open body');
  assert.equal(body.clamp,false);
  await shot('open');
  // One way to read the notes: Read notes on the row, and the Meeting notes line, both open them whole
  const read=page.locator(art+' .card-foot [data-original="read"]');
  assert.equal(await read.count(),1,'a Read notes link on the to-do');
  assert.equal((await read.textContent()).trim(),'Read notes');
  for(const opener of [read,page.locator(art+' .read-original[data-original="read"]')]){
   assert.equal(await opener.count(),1);
   await opener.click();
   await page.locator('#email-dialog[open] #email-content').getByText('The last line of the notes.').waitFor();
   const shown=await page.locator('#email-dialog').evaluate(d=>({title:document.querySelector('#email-title').textContent,text:d.textContent,wide:d.scrollWidth<=d.clientWidth+1}));
   assert.equal(shown.title,original.title);
   assert.equal(await page.locator('#email-dialog .msg-app strong').first().textContent(),'Meeting notes','named as on the to-do, capital first');
   assert.ok(shown.text.includes('the end of the summary.'),'the notes show whole');
   assert.ok(shown.wide,'nothing wider than the viewer');
   if(opener===read){
    const all=page.locator('#email-dialog button').filter({hasText:/^Show more$/});
    if(await all.count()){await all.first().click();await all.first().waitFor({state:'detached'}).catch(()=>{})}
    if(shots)await page.screenshot({path:`${shots}/notes-${width}-${scheme}.png`});
   }
   await page.evaluate(()=>document.querySelector('#email-dialog').close());
  }
  await context.close();
 }
 assert.deepEqual(errors,[]);
 console.log('notes to-do dashboard ok');
}finally{await browser?.close();server.close()}
