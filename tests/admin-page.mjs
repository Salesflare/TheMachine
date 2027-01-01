import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {limitSteps,quiet} from './page-calls.mjs';
import {base} from './head-states.mjs';
import {NOW,household} from './admin-household.mjs';
import {chromium} from './browser.mjs';

// The Admin page for its two tests, test_admin_dashboard.mjs (what it shows) and test_admin_actions_dashboard.mjs (what a
// press does): a made-up Machine that answers (fx is what it has now), and eachPage, which runs a test at 390 and 1440
// with the helpers both use. SHOTS=<dir> writes screenshots, light and dark.
export const SHOTS=process.env.SHOTS,posts=[],uploads=[],fx={on:true,data:household(),fails:false,url:''};
const ROOT=new URL('..',import.meta.url),dashboard=await dashboardPage(),errors=[];
const ASSET={'/brand/serif.woff2':['font/woff2','brand/fonts/source-serif-4-latin.woff2'],'/brand/sans.woff2':['font/woff2','brand/fonts/inter-latin.woff2'],'/brand/wave.webp':['image/webp','brand/wave.webp'],'/brand/avatar.png':['image/png','brand/app-icon-192.png']};
// The nth request of this kind, once it is here: the page shows a change before it asks
export const sent=async(op,n=1)=>{for(const end=Date.now()+15000;;await new Promise(r=>setTimeout(r,20))){const all=posts.filter(p=>p.op===op);if(all.length>=n)return all[n-1];assert.ok(Date.now()<end,`no ${op} was sent`)}};
const status=()=>({...base(),admin_page:fx.on||undefined,inbox:true,locale:{locale:'en',language:'en',language_set:true,clock:'24',hour12:false,date_locale:'en-US',languages:{},saveable:true}});
let off=null;  // what was taken off stays off through a refresh, until Undo or other data
const left=()=>{if(off?.of!==fx.data)return fx.data;const d=structuredClone(fx.data);for(const k of off.kind==='all'?['way','back','all']:[off.kind]){const n=d[k].rows.length;d[k].rows=d[k].rows.filter(r=>r.id!==off.id);if(d[k].n)d[k].n-=n-d[k].rows.length}return d};
const TODAY_='2026-12-28',chose=(d,a)=>{const all=[...d.subs.rows,...d.all.rows],r=all.find(x=>x.id===a.id);if(r.choice==='canceled'){Object.assign(r,r.was);for(const k of['was','canceled','canceled_on','after'])delete r[k];delete r.ends}
 delete r.choice;if(a.choice)r.choice=a.choice;if(a.choice==='canceled'){r.was={next:r.next,change:r.change,yearly:r.yearly};Object.assign(r,{canceled:true,canceled_on:TODAY_,ends:r.next?.day});for(const k of['next','change','yearly'])delete r[k];if(!r.ends){d.subs.rows=d.subs.rows.filter(x=>x!==r);r.bought_on=TODAY_;if(!d.all.rows.includes(r))d.all.rows.unshift(r)}}};
const answer=a=>{if(a.op==='choose')chose(fx.data,a);if(a.op==='off')off={of:fx.data,kind:a.kind,id:a.id};if(a.op==='undo')off=null;if(a.op==='page')return left();if(a.op==='section')return household()[a.kind];if(a.op==='files')return {files:{2001:[{name:'invoice-2026-88.pdf'}]},manuals:fx.data.all.rows.find(r=>r.id===a.id)?.items?.[0].name.includes('Voltaro P9')?[0]:[]};
 if(a.op==='search')return {rows:a.text==='phone'?fx.data.all.rows.filter(r=>r.items[0].name.startsWith('Phone')):[],more:false};
 if(a.op==='list')return {rows:[{...fx.data.all.rows[0],id:'b:old',bought_on:'2025-05-02'}],next:null};if(a.op==='manual')return a.wait?{done:true,manual:{url:'https://support.voltaro.example/p9.pdf',title:'Voltaro P9 user manual'}}:{looking:true};if(['off','arrived','join','apart','waiting','details','unfile','correct','new','same','payer'].includes(a.op))return {undo:7};if(a.op==='receipt')return a.wait?{form:{name:'Tent Fjell 2',supplier:'Kampeerhuis',total:'249.00',currency:'EUR',date:'2024-05-04',more:0}}:{looking:true};if(a.op==='shown'||a.op==='close')return {near:[]};if(a.op==='near')return {rows:fx.data.all.rows.slice(0,3)};if(a.op==='choose')return {choice:a.choice||null,...(a.choice==='cancel'?{draft:{to:'help@streamly.example',subject:'Cancel my Streamly Standard subscription',body:'Hello',link:'https://streamly.example/cancel'}}:{})};return {done:true}};
const server=createServer(async(req,res)=>{const path=new URL(req.url,'http://fixture.invalid').pathname,send=(type,body)=>{res.setHeader('Content-Type',type);res.end(body)};
 if(path==='/')return send('text/html',dashboard.replace('__BASE__','/'));
 if(req.method==='POST'){let s='';for await(const c of req)s+=c;const p=JSON.parse(s||'{}');if(p.action==='chat_upload'){uploads.push([req.headers['x-upload'],p.args]);return send('application/json','{"id":"cf_0123456789abcdef0123"}')}if(p.action!=='admin_page')return send('application/json','{}');posts.push(p.args);
  if(fx.fails){res.statusCode=400;return send('application/json','{"error":"Not now"}')}return send('application/json',JSON.stringify(answer(p.args)))}
 if(path==='/api/status')return send('application/json',JSON.stringify(status()));
 if(ASSET[path])return send(ASSET[path][0],await readFile(new URL(ASSET[path][1],ROOT)));
 send('application/json','{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));fx.url='http://127.0.0.1:'+server.address().port+'/';

// run() on a page of its own for each size and color scheme
export async function eachPage(schemes,run){
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 for(const width of[390,1440])for(const colorScheme of schemes){
  const phone=width<500,context=await browser.newContext({viewport:{width,height:phone?844:900},hasTouch:phone,isMobile:phone,timezoneId:'UTC',locale:'en-US',colorScheme,reducedMotion:'reduce',deviceScaleFactor:SHOTS?2:1}),page=limitSteps(await context.newPage());
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());page.on('pageerror',e=>errors.push(e.message));await page.clock.setFixedTime(NOW);
  const shot=async(name,full)=>{if(!SHOTS)return;await mkdir(SHOTS,{recursive:true});if(full)await page.setViewportSize({width,height:await page.evaluate(()=>Math.max(innerHeight,document.documentElement.scrollHeight))});await quiet(page);
   await page.screenshot({path:`${SHOTS}/${name}-${width}-${colorScheme}.png`});if(full)await page.setViewportSize({width,height:phone?844:900})};
  const press=l=>phone?l.tap():l.click(),
    // Edit and Remove are behind the … of the opened line, as on a to-do
    more=async(box,name)=>{await press(box.locator('.more-actions>summary'));const b=box.locator('.more-menu').getByText(name,{exact:true});await b.waitFor();await press(b)},
    // a row drawn again while the page scrolls to it: once more, on the new one
    toView=async(l,left=5)=>{try{await l.scrollIntoViewIfNeeded()}catch(e){if(!left||!/not attached/.test(e.message))throw e;await toView(l,left-1)}},line=(kind,name)=>page.locator(`[data-pu^="${kind}:"]`,{hasText:name}),open=async()=>{await page.goto('about:blank');await page.goto(fx.url+'#admin');await page.locator('.pu').first().waitFor()},
    tab=async id=>{const b=page.locator(`[data-pu-tab="${id}"]`);if(await b.getAttribute('aria-selected')!=='true'){await press(b);await page.locator(`[data-pu-tab="${id}"][aria-selected="true"]`).waitFor()}},tabs=()=>page.locator('[data-pu-tab]').evaluateAll(l=>l.map(b=>b.innerText.replace(/\s+/g,' ').trim()));
  const says=async(kind,name)=>(await line(kind,name).first().innerText()).replace(/·/g,'').replace(/\s+/g,' ').trim();
  posts.length=uploads.length=0;await run({page,width,phone,colorScheme,shot,press,more,toView,line,open,tab,tabs,says});await context.close();
 }
 assert.deepEqual(errors,[]);
}finally{await browser.close();server.closeAllConnections();server.close()}}
