import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Values from the status that reach the page: the first look's counts are whole numbers and the usage
// page is a web address, whatever the status says. The first look with real counts and the ChatGPT link still show.
const dashboard=await dashboardPage(),en=await readFile(new URL('../i18n/en.json',import.meta.url),'utf8');
const server=createServer((req,res)=>{const u=new URL(req.url,'http://x');res.setHeader('Content-Type','application/json');
 if(u.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(u.pathname==='/i18n/en.json'){res.end(en);return}
 if(u.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],connectors:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_runs:[],done_counts:{all:1}}));return}
 if(!u.pathname.startsWith('/api/')){res.statusCode=404;res.end();return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const page=await browser.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
 await page.goto('http://127.0.0.1:'+server.address().port+'/');await page.waitForFunction(()=>typeof firstLookBar==='function'&&typeof make==='function'&&typeof resetAction==='function'&&typeof toast==='function'&&typeof i18nLanguages==='function');
 const got=await page.evaluate(()=>{const parse=html=>{const t=document.createElement('template');t.innerHTML=html;return t.content};
  const nodes=a=>{const f=document.createDocumentFragment();f.append(...a);return f};
  const look=i=>nodes([flHead(i),...firstLookBar(i)]),bar=look({title:'',done:'3"><img src=x onerror=alert(1)>',total:'8"><b>'}),text=look({done:'3',total:'8'}),good=look({done:3,total:12}),
   built=make('p',{title:'<b>'},'<img src=x onerror=alert(1)>',null,false,'');
  const link=parse(resetAction({usage_page:'javascript:alert(1)',resets:1})),real=parse(resetAction({usage_page:'https://chatgpt.com/codex/settings/usage'}));
  return {hostile:bar.querySelectorAll('img,b').length,hostileText:bar.textContent,text:text.textContent,good:good.textContent,width:good.querySelector('i').style.width,
   now:good.querySelector('[role=progressbar]').getAttribute('aria-valuenow'),link:link.querySelectorAll('a').length,built:[built.children.length,built.textContent,built.title],real:real.querySelector('a')?.href}});
 assert.equal(got.hostile,0,'no markup from the counts');
 assert.equal(got.hostileText,'','a count that is no number shows no count');
 assert.equal(got.text,'Reading 3 of 8 messages…');
 assert.deepEqual([got.good,got.width,got.now],['Reading 3 of 12 messages…','25%','3']);
 assert.equal(got.link,0,'no javascript: link');
 assert.deepEqual(got.built,[0,'<img src=x onerror=alert(1)>','<b>'],'make: text stays text');
 assert.equal(got.real,'https://chatgpt.com/codex/settings/usage');
 // ids and language codes from the service go into attributes escaped
 const attrs=await page.evaluate(()=>{toast('Saved',false,'7"><b>x');const b=document.querySelector('#toast');
  i18nLanguages({languages:{'nl"><b>':'Nederlands',en:'English'},language:'en'});const sel=document.getElementById('locale-language');
  return {toastB:b.querySelectorAll('b').length,undo:b.querySelector('[data-undo]')?.dataset.undo,selB:sel?sel.querySelectorAll('b').length:-1,codes:sel?[...sel.options].map(o=>o.value):[]}});
 assert.deepEqual(attrs,{toastB:0,undo:'7"><b>x',selB:0,codes:['nl"><b>','en']});
 // the list still ends with Done / dismissed after the first look's place (firstLookFill runs after the whole list)
 await page.locator('#finished-list').waitFor();
 // with nothing done or dismissed yet (a first run) there is no empty Done / dismissed fold
 await page.evaluate(()=>{state.done_counts={all:0};render()});
 assert.equal(await page.locator('#finished-list').count(),0,'no empty Done / dismissed');
 assert.deepEqual(errors,[]);
 console.log('ok first look counts and the usage link');
}finally{await browser?.close();server.close()}
