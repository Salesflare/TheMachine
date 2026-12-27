import assert from 'node:assert/strict';
import {mkdir, readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {chromium} from './browser.mjs';
// A queued to-do that has to wait says why and roughly when (s.preparation_hold from preparation_step), instead of
// "I'll start shortly." for minutes (2026-10-29: one sat there 8 minutes). Every line is in all seven catalogs.
const html=await dashboardPage();
const fmt=html.slice(html.indexOf("let DL='en-US'"),html.indexOf('\n',html.indexOf('const fmtDHM=')));
const when=html.slice(html.indexOf('const pauseWhen='),html.indexOf('\n',html.indexOf('const pauseWhen=')));
const block=html.slice(html.indexOf('function holdNote('),html.indexOf('function preparationNote('));
const used=[];
const t=(k,...a)=>{used.push(k);let i=0;return k.replace(/\{\}/g,()=>a[i++])};
const holdNote=new Function('t',fmt+'\n'+when+'\n'+block+';return holdNote')(t);
assert.equal(holdNote(null),'');  // no reason: it starts within seconds, the card keeps "I'll start shortly."
assert.equal(holdNote({why:'after'}),'Starts after the current one.');
assert.equal(holdNote({why:'busy'}),'Starts when one of the running to-dos finishes.');
assert.equal(holdNote({why:'others'}),'Starts after the other to-dos.');
const soon=new Date();soon.setMinutes(soon.getMinutes()+20);
const at=Math.floor(soon/1000),day=soon.toDateString()===new Date().toDateString();
assert.match(holdNote({why:'limit',until:at}),day?/^Waiting for the usage limit to reset\. Starts around \d{1,2}:\d{2}( [AP]M)?\.$/:/^Waiting for the usage limit to reset\. Starts around /);
assert.match(holdNote({why:'budget',until:at}),/^Saving usage for now\. Starts around /);
assert.equal(holdNote({why:'budget'}),'Saving usage for now. Starts when there’s room.');
assert.match(holdNote({why:'retry',until:at}),/^Trying again around /);
assert.equal(holdNote({why:'retry',until:Math.floor(Date.now()/1000)-60}),'');  // past: back to "I'll start shortly."
// Its start waits for the Gateway to come back (2026-11-02, after a reboot): said plainly, never a live "Preparing…" timer
assert.equal(holdNote({why:'ai'}),'Waiting for the AI to come back. Then I’ll carry on.');
assert.match(html,/if\(s\.preparation_status==='starting'&&s\.preparation_error==='openclaw_unavailable'\)return html`<p class="note">\$\{holdNote\(\{why:'ai'\}\)\}<\/p>`;/);
for(const lang of ['en','nl','fr','de','es','it','pt-BR','zh-CN','ja','ko','ru']){
 const cat=JSON.parse(await readFile(new URL(`../i18n/${lang}.json`,import.meta.url),'utf8'));
 for(const k of new Set(used)){assert.ok(cat[k],`${lang}: ${k}`);assert.equal((cat[k].match(/\{\}/g)||[]).length,(k.match(/\{\}/g)||[]).length,`${lang}: ${k}`);assert.ok(!cat[k].includes('—'),`${lang}: no em dash`)}
}
// Two newer sentences, in English until the languages get them
assert.equal(holdNote({why:'limit',until:null}),'Your AI is at its limit. I’ll carry on when it has room again.');
assert.equal(holdNote({why:'signin',until:null,name:'Claude'}),'Claude is signed out. Sign in again and I’ll carry on.');
// The queued note uses it first
assert.match(html,/if\(s\.preparation_status==='queued'\)return html`<p class="note">\$\{holdNote\(s\.preparation_hold\)\|\|/);

// The real card and chat render the same note. The chat is still active, so Stop remains available.
const en=JSON.parse(await readFile(new URL('../i18n/en.json',import.meta.url),'utf8'));
const overloaded=t(en['{} is overloaded right now. I’ll carry on as soon as it answers.'],'OpenAI');
const down=t(en['{} isn’t responding right now. I’ll carry on as soon as it answers.'],en['The AI service']);
const id='baabcdef01234567';
let card={id,title:'Prepare the project update',body:'Draft a short note with the next steps.',status:'accepted',
 created_at:'2026-12-17T09:00:00Z',preparation_status:'queued',preparation_hold:{why:'ai',note:overloaded}};
const server=createServer(async(req,res)=>{
 const path=new URL(req.url,'http://fixture.invalid').pathname;
 if(path==='/'){res.setHeader('Content-Type','text/html');return res.end(html)}
 const font={'/brand/serif.woff2':'source-serif-4-latin.woff2','/brand/sans.woff2':'inter-latin.woff2'}[path];
 if(font){res.setHeader('Content-Type','font/woff2');return res.end(await readFile(new URL('../brand/fonts/'+font,import.meta.url)))}
 res.setHeader('Content-Type','application/json');
 if(path==='/api/status')return res.end(JSON.stringify({suggestions:[card],promises:[],connectors:[],review_health:{},review_runs:[]}));
 let body='';for await(const part of req)body+=part;
 if(path==='/api/action'&&JSON.parse(body||'{}').action==='card_chat')
  return res.end(JSON.stringify({session:true,items:[],active:true,status:card.preparation_status,status_note:card.preparation_hold.note}));
 res.end('{}');
});
await new Promise(ok=>server.listen(0,'127.0.0.1',ok));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,
  args:['--no-sandbox','--disable-dev-shm-usage']});
 const shots=process.env.SHOTS_DIR;
 if(shots)await mkdir(shots,{recursive:true});
 for(const [width,height] of [[1440,900],[1440,700],[390,844]]){
  const context=await browser.newContext({viewport:{width,height}});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage(),url='http://127.0.0.1:'+server.address().port;
  for(const [key,status,note] of [['overloaded','queued',overloaded],['provider-error','queued',down],['gateway','starting',en['Waiting for the AI to come back. Then I’ll carry on.']]]){
   card={...card,preparation_status:status,preparation_error:status==='starting'?'openclaw_unavailable':'provider_error',preparation_hold:{why:'ai',note}};
   await page.goto(url);
   const tile=page.locator('#task-'+id);
   await tile.getByText(note,{exact:true}).waitFor();
   await page.evaluate(()=>document.fonts.ready);
   if(shots)await tile.screenshot({path:`${shots}/${key}-todo-${width}x${height}.png`});
   await page.goto(url+'/#chat='+id);
   // said beside the dots, once: nothing above the message box, whose Stop says it runs
   await page.locator('#chat-log .chat-live .chat-live-note').getByText(note,{exact:true}).waitFor();
   await page.locator('[data-chat-stop]').waitFor();
   assert.equal((await page.locator('#chat-status').textContent()).trim(),'');
   if(shots)await page.locator('.chat-main').screenshot({path:`${shots}/${key}-chat-${width}x${height}.png`});
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  }
  await context.close();
 }
}finally{await browser?.close();server.close()}
console.log('preparation wait ok');
