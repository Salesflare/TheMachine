import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFileSync} from 'node:fs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// The map above places under an answer in Chat (dashboard/answer-map.js): a pin and its row go together by tap and by keyboard, one finger scrolls the
// chat and two move the map, nothing is asked of another company, and without a map it is a list. Made-up places; the pieces of the map are empty here.
const raw=await dashboardPage(process.env.PAGE),SCOPE='a1'.repeat(16),library=['leaflet.js','protomaps-leaflet.js'].map(f=>readFileSync(new URL('../dashboard/map/'+f,import.meta.url),'utf8')).join('\n');
let n=0,mode='',tiles=0,asked=[];const at=new Date().toISOString(),line=x=>({id:++n,ident:'line-'+n,at,via:'app',text:'',...x});
const PLACES=[['Casa Amarela',[38.7101,-9.1378]],['Padaria do Largo',[38.7107,-9.1421]],['Jardim Verde',[38.7168,-9.1425]],['Far away',null]];
const part=(id,map)=>({id,kind:'places',name:'Breakfast',about:'Near your hotel',picks:true,...(map?{map:'small'}:{}),hub:{name:'your hotel',at:[38.7098,-9.1365]},rows:PLACES.map(([name,at],i)=>({n:i+1,name,line:'open early',address:name+' 1, Lisboa',...(at?{at}:{})})),say:''});
const lines=[line({who:'owner',text:'Where can we have breakfast?'}),line({who:'machine',text:'Three are close.'}),...Array.from({length:14},(_,i)=>line({who:i%2?'machine':'owner',text:'Something else '+i}))];
const server=createServer(async(req,res)=>{let body='';for await(const c of req)body+=c;const url=new URL(req.url,'http://fixture.invalid');asked.push(url.pathname);res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(raw.replace('__CSRF__','').replaceAll('__UI_VERSION__','v1').replace('__BASE__','/').replace('__CACHE_SCOPE__',SCOPE));return}
 if(url.pathname==='/map.js'){if(mode==='broken'){res.statusCode=500;res.end();return}res.setHeader('Content-Type','text/javascript');res.end(library);return}
 if(url.pathname.startsWith('/api/map/')){tiles++;res.setHeader('Content-Type','application/octet-stream');res.end();return}
 if(url.pathname==='/api/session'){res.end(JSON.stringify({csrf:'c'.repeat(64),cache_scope:SCOPE}));return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({main_chat:true,first_name:'Pat',suggestions:[],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){const r=JSON.parse(body||'{}');if(r.action==='main_chat_view'){const mark='m';res.end(JSON.stringify((r.args||{}).mark===mark?{same:true,mark}:{lines,older:false,todos:{},thinking:false,working:null,mark}));return}
  res.end('{"ok":true}');return}
 res.statusCode=url.pathname.startsWith('/brand/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const base='http://127.0.0.1:'+server.address().port+'/',errors=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const open=async phone=>{const context=await browser.newContext({viewport:{width:phone?390:1440,height:844},isMobile:phone,hasTouch:phone,locale:'en-US',serviceWorkers:'block',reducedMotion:'reduce'}),page=await context.newPage(),away=[];
 page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(!r.url().startsWith(base)&&!/^(data|blob):/.test(r.url()))away.push(r.url())});await page.goto(base+'#chat');await page.locator('.rw-row').first().waitFor();return {context,page,away}};
try{
 // A chat without places never loads the map
 mode='none';lines[1].part=undefined;lines[1].part={...part(2,false),kind:'table',cols:['Who'],rows:[{n:1,name:'Aster',line:'',cells:[]},{n:2,name:'Birch',line:'',cells:[]}]};
 {const {context,page}=await open(true);assert.equal(asked.includes('/map.js'),false,'the map only comes when there is one');assert.equal(await page.locator('.rw-map').count(),0);await context.close()}
 for(const phone of [false,true]){mode='';tiles=0;lines[1].part=part(2,true);const {context,page,away}=await open(phone),pins=page.locator('.am-pin'),pin=name=>page.getByRole('button',{name,exact:true}).and(page.locator('.am-pin')),row=k=>page.locator(`.rw-row[data-n="${k}"]`),press=l=>phone?l.tap():l.click();
  await pins.first().waitFor();assert.equal(await pins.count(),3,'a place without a point has no pin');assert.match(await row(4).textContent(),/Not on the map/);assert.equal(await page.locator('.am-hub').textContent(),'Your hotel');
  const see=()=>page.evaluate(()=>[document.querySelector('.rw-row.see')?.dataset.n,document.querySelector('.am-pin.see')?.textContent].join());
  await page.locator('#mc-log').evaluate(()=>document.querySelector('.rw-map').scrollIntoView());assert.equal(await see(),'1,1');
  await press(pin('Jardim Verde'));assert.equal(await see(),'3,3','a pin shows its row');assert.match(await row(3).textContent(),/Open in Maps/);
  await press(row(2).locator('[data-rw-see]'));assert.equal(await see(),'2,2','a row shows its pin');
  await pin('Casa Amarela').focus();await page.keyboard.press('Enter');assert.equal(await see(),'1,1','by keyboard too');
  assert.ok(await page.evaluate(()=>{const b=document.querySelector('.rw-map').getBoundingClientRect();return [...document.querySelectorAll('.am-pin')].every(p=>{const r=p.getBoundingClientRect();return r.left>=b.left&&r.right<=b.right&&r.top>=b.top&&r.bottom<=b.bottom})}),'all pins are in view');
  assert.ok(await page.getByRole('link',{name:'© OpenStreetMap'}).isVisible());assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
  await page.locator('.am.in').waitFor();assert.ok(tiles>0);assert.deepEqual(away,[],'nobody else is asked');
  if(phone){const box=await page.locator('.rw-map').boundingBox(),x=box.x+box.width/2,y=box.y+box.height/2,cdp=await context.newCDPSession(page),where=()=>page.evaluate(()=>{const m=document.querySelector('.rw-map').am.map,c=m.getCenter();return [c.lat.toFixed(5),c.lng.toFixed(5),m.getZoom()].join()}),top=()=>page.locator('#mc-log').evaluate(e=>Math.round(e.scrollTop));
   const move=async points=>{await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:points(0)});for(let i=1;i<=8;i++){await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:points(i)})}await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]})};
   const was=await where(),from=await top();await move(i=>[{x:x-80,y:y+30-i*9,id:1}]);await page.waitForFunction(from=>document.getElementById('mc-log').scrollTop>from,from);assert.equal(await where(),was,'one finger leaves the map');assert.ok(await top()>from,'and scrolls the chat');
   await page.evaluate(()=>document.querySelector('.rw-map').scrollIntoView());const b=await page.locator('.rw-map').boundingBox(),Y=b.y+b.height/2,X=b.x+b.width/2;await move(i=>[{x:X-20-i*6,y:Y,id:1},{x:X+20+i*6,y:Y,id:2}]);await page.waitForFunction(zoom=>document.querySelector('.rw-map').am.map.getZoom()!==zoom,+was.split(',')[2])}
  await context.close()}
 // Without what draws it, or without a file, the list stands there as before
 for(const how of ['broken','']){mode=how;lines[1].part=part(2,how==='broken');const {context,page}=await open(true);await page.waitForFunction(()=>!document.querySelector('.rw-map'));assert.equal(await page.locator('.rw-row').count(),4);
  await page.locator('.rw-row[data-n="2"] [data-rw-see]').tap();assert.match(await page.locator('.rw-row[data-n="2"]').textContent(),/Open in Maps/);await context.close()}
 assert.deepEqual(errors,[]);console.log('ok')
}finally{await browser.close();server.close()}
