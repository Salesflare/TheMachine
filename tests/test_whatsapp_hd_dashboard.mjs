import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// Two WhatsApp messages that are one HD photo, from before wacli said so (dashboard/events-photos-same.js): the open
// chat compares the two pictures and tells the Machine, once, and nothing in it moves. The same picture saved twice is
// one; a second shot right after it is not: the camera a hair further, someone's eyes shut, another crop, a dark
// picture that can't tell. A photo's caption reads under it, as in WhatsApp. Pictures are drawn here, made up.
// WA_HD_SHOTS=dir saves screenshots.
const shots=process.env.WA_HD_SHOTS,now=Date.now()-36e5,at=s=>new Date(now+s*1e3).toISOString();
const files={};
// A scene of soft hills, a house, people and grain, drawn at full size and saved as WhatsApp does: small and squeezed, or sharp
const draw=async ({w,h,W,H,shift=0,shut=false,dark=false,crop=0,seed=7,q})=>{
 const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');let s=seed;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 g.save();g.translate(shift,shift/2);if(crop)g.scale(1+crop,1+crop);
 const sky=g.createLinearGradient(0,0,0,H);sky.addColorStop(0,'#5f8fc4');sky.addColorStop(1,'#f0d9b8');g.fillStyle=sky;g.fillRect(-50,-50,W+100,H+100);
 for(let k=0;k<4;k++){g.fillStyle=['#8aa57f','#6d8f62','#4f7448','#3a5a36'][k];g.beginPath();g.moveTo(-50,H);for(let x=-50;x<=W+50;x+=20)g.lineTo(x,H*(.45+k*.12)+Math.sin(x/(130+40*k)+k*2)*H*.05);g.lineTo(W+50,H);g.fill()}
 for(let k=0;k<700;k++){g.fillStyle=`hsl(${80+rnd()*60} 40% ${20+rnd()*40}%)`;g.fillRect(rnd()*W,H*(.55+rnd()*.45),4+rnd()*14,3+rnd()*9)}
 g.fillStyle='#b5523b';g.fillRect(W*.62,H*.42,W*.2,H*.22);g.fillStyle='#f3ead9';for(let k=0;k<6;k++)g.fillRect(W*(.64+.06*(k%3)),H*(.45+.08*(k>2)),W*.03,H*.045);
 for(const [x,skin] of [[.22,'#e0b08c'],[.36,'#a8754f']]){g.fillStyle=x<.3?'#2d4a7a':'#c9a227';g.fillRect(W*(x-.05),H*.58,W*.1,H*.3);g.fillStyle=skin;g.beginPath();g.arc(W*x,H*.5,W*.045,0,7);g.fill();
  g.fillStyle='#fff';for(const e of [-.017,.017]){g.beginPath();g.ellipse(W*(x+e),H*.495,W*.009,W*(shut?.001:.007),0,0,7);g.fill()}
  g.fillStyle='#231a14';for(const e of [-.017,.017]){g.beginPath();g.ellipse(W*(x+e),H*.495,W*.005,W*(shut?.001:.005),0,0,7);g.fill()}}
 g.restore();if(dark){g.fillStyle='rgba(0,0,0,.97)';g.fillRect(0,0,W,H)}
 const o=document.createElement('canvas');o.width=w;o.height=h;const t=o.getContext('2d');t.imageSmoothingQuality='high';t.drawImage(c,0,0,w,h);return o.toDataURL('image/jpeg',q)};
const SMALL={w:1000,h:750,W:2400,H:1800,q:.5},HD={w:2400,h:1800,W:2400,H:1800,q:.9};
const pairs={ // name: [first, second, one]
 same:[SMALL,HD,true],tall:[{...SMALL,w:499,h:1080,W:1200,H:2600},{...HD,w:1200,h:2600,W:1200,H:2600},true],
 moved:[SMALL,{...HD,shift:8},false],shut:[SMALL,{...HD,shut:true},false],crop:[SMALL,{...HD,crop:.01},false],
 other:[SMALL,{...HD,seed:99,shift:200},false],dark:[{...SMALL,dark:true},{...HD,dark:true},false],shape:[SMALL,{...HD,h:1776},false]};
const wp=n=>'wp_'+String(n).padStart(20,'0');
let chat=[],heard=null;const told=[];
const say=(id,s,more={})=>({kind:'WhatsApp',view:'chat',from:'Robin Vale',to:'',cc:'',title:'Robin Vale',occurred_at:at(s),body:'',event_id:id,key:'m'+id,chat:'Robin Vale',dm:true,...more});
const pic=(id,s,size,more={},photo={})=>say(id,s,{photo:{id:wp(id),alt:'Two people in front of a house',compare:{size},...photo},...more});
const dashboard=await dashboardPage(),card={id:'c1',title:'Print the photo of the house',body:'',status:'pending',scope:'personal',created_at:at(0),event_ids:[1],source_line:'Source: WhatsApp from Robin Vale'};
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/blank'){res.setHeader('Content-Type','text/html');res.end('<!doctype html>');return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[card],promises:[],suggestion_counts:{},decisions:[],analyses:[],deliveries:[],review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/originals'){res.end(JSON.stringify({originals:chat}));return}
 if(url.pathname==='/api/whatsapp-photo'){const f=files[url.searchParams.get('id')];res.setHeader('Content-Type','image/jpeg');res.end(f);return}
 if(url.pathname==='/api/action'&&req.method==='POST'){let body='';for await(const c of req)body+=c;const {action,args}=JSON.parse(body);if(action==='whatsapp_same_photo'){told.push(args);heard?.()}res.end('{}');return}
 res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const errors=[],base=`http://127.0.0.1:${server.address().port}/`;let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const paint=await browser.newPage();await paint.goto(base+'blank');
 const jpeg=async d=>Buffer.from((await paint.evaluate(draw,d)).split(',')[1],'base64');
 const open=async(width,height,scheme)=>{const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,locale:'en-US',isMobile:width<500,hasTouch:width<500});
  await context.route('**/*',route=>new URL(route.request().url()).hostname==='127.0.0.1'?route.continue():route.abort());
  const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));await page.goto(base);await page.locator('#task-c1').waitFor();
  await page.evaluate(()=>openEmail('c1'));await page.locator('#email-content .wa-photo img').first().waitFor();return {context,page}};

 for(const [name,[a,b,one]] of Object.entries(pairs)){
  files[wp(1)]=await jpeg(a);files[wp(2)]=await jpeg(b);told.length=0;
  chat=[pic(1,0,files[wp(1)].length),pic(2,1,Math.max(files[wp(2)].length,2*files[wp(1)].length))];
  const answered=new Promise(r=>{heard=r}),{context,page}=await open(390,844,'light');
  await page.locator('#email-content .wa-photo img').nth(1).scrollIntoViewIfNeeded();
  await answered;
  if(process.env.WA_HD_NUMBERS)console.log(name,await page.evaluate(()=>{const [a,b]=document.querySelectorAll('#email-content .wa-photo img'),w=a.naturalWidth,h=a.naturalHeight,x=grayOf(a,w,h),y=grayOf(b,w,h);let s=0,m=0;x.forEach((v,i)=>{const d=Math.abs(v-y[i]);s+=d;m=Math.max(m,d)});return [(s/x.length).toFixed(2),m.toFixed(1)]}));
  assert.deepEqual(told,[{first:1,second:2,same:one}],name);
  assert.equal(await page.locator('#email-content .wa-photo').count(),2,name+': nothing moves while it is open');
  await context.close()}

 // Stored newest first, both in one second: the sharp one stands before the normal one, and the smaller file is still the first
 for(const [width,height,scheme] of [[390,844,'light'],[1440,900,'dark']])for(const one of [true,false]){
  files[wp(1)]=await jpeg(one?HD:{...HD,shift:8});files[wp(2)]=await jpeg(SMALL);told.length=0;
  chat=[pic(1,0,files[wp(1)].length),pic(2,0,files[wp(2)].length)];
  const answered=new Promise(r=>{heard=r}),{context,page}=await open(width,height,scheme);
  await page.locator('#email-content .wa-photo img').nth(1).scrollIntoViewIfNeeded();await answered;
  assert.deepEqual(told,[{first:2,second:1,same:one}],'reversed '+width);
  assert.equal(await page.locator('#email-content .wa-photo').count(),2);
  await context.close()}

 // Never compared: more seconds, another sender, not twice as big, told already, one with a message in between, one the Machine doesn't ask about
 files[wp(1)]=files[wp(3)]=await jpeg(SMALL);files[wp(2)]=files[wp(4)]=await jpeg(HD);
 for(const [why,list] of Object.entries({seconds:[pic(1,0,1e5),pic(2,4,1e6)],sender:[pic(1,0,1e5),pic(2,1,1e6,{from:'You'})],size:[pic(1,0,1e5),pic(2,1,19e4)],
  told:[pic(1,0,1e5),pic(2,1,1e6,{},{compare:{size:1e6,told:true}})],between:[pic(1,0,1e5),say(3,1,{body:'Look'}),pic(2,2,1e6)],beside:[pic(1,0,1e5),pic(2,1,1e6),say(3,1,{body:'Look'})],
  album:[pic(2,0,1e6),pic(1,0,1e5),pic(4,0,12e5),pic(3,0,11e4)],link:[pic(1,0,1e5),pic(2,1,1e6,{},{compare:undefined})]})){
  chat=list;told.length=0;const {context,page}=await open(1440,900,'light');
  await page.waitForFunction(()=>[...document.querySelectorAll('#email-content .wa-photo img')].every(i=>i.complete&&i.naturalWidth)&&typeof samePhotos==='function');
  await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));assert.equal(await page.evaluate(()=>sameDone.size),0,why);
  assert.deepEqual(told,[],why);await context.close()}

 // The photo, then its caption, then the time in the corner; the sharp file has an address of its own
 chat=[say(4,-60,{body:'Did you get a good one of the house?',from:'You'}),pic(1,0,1e5,{body:'This one came out best, shall I print it?'},{sharp:true,compare:undefined}),pic(5,40,1e5,{from:'You',body:'Lovely'},{compare:undefined}),pic(6,70,1e5,{},{compare:undefined})];
 files[wp(5)]=files[wp(6)]=files[wp(1)];
 for(const [width,height,scheme] of [[390,844,'light'],[390,844,'dark'],[1440,900,'light'],[1440,900,'dark']]){
  const {context,page}=await open(width,height,scheme);
  await page.waitForFunction(()=>[...document.querySelectorAll('#email-content .wa-photo img')].every(i=>i.complete&&i.naturalWidth));
  assert.equal(await page.locator('#email-content .wa-photo img').first().getAttribute('src'),'api/whatsapp-photo?id='+wp(1)+'&sharp=1');
  const boxes=await page.evaluate(()=>[...document.querySelectorAll('#email-content .convo-say:has(.wa-photo)')].map(say=>{const r=e=>e.getBoundingClientRect(),w=document.createTreeWalker(say.querySelector('.convo-said'),NodeFilter.SHOW_TEXT);let n,text;
   while((n=w.nextNode()))if(n.data.trim()&&!n.parentElement.closest('button')){const g=document.createRange();g.selectNodeContents(n);text=g.getBoundingClientRect();break}
   const p=r(say.querySelector('.wa-photo')),t=r(say.querySelector('.convo-t')),b=r(say);return {photo:[p.left-b.left,p.bottom],text:text&&[text.left-b.left,text.top,text.bottom],time:t.top,wide:b.right-p.right}}));
  for(const b of boxes.slice(0,2)){assert.ok(b.text[1]>=b.photo[1],'the caption is under the photo');assert.ok(Math.abs(b.text[0]-b.photo[0])<=1.5,'and starts at its edge '+JSON.stringify(b))}
  for(const b of boxes)assert.ok(b.time>=b.photo[1],'the time is off the photo');
  if(shots)await page.locator('#email-dialog').screenshot({path:`${shots}/caption-${width}-${scheme}.png`});
  await context.close()}
 assert.deepEqual(errors,[]);
 console.log('ok whatsapp hd photos dashboard');
}finally{await browser?.close();server.close()}
