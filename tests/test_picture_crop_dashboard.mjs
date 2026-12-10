import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {navClick} from './nav-click.mjs';
import {dashboardPage} from './dashboard-page.mjs';
const {chromium}=await import('./browser.mjs');

// A picture picked in the Picture dialog opens its crop step (graph-crop.js): it moves and zooms (keyboard, wheel,
// slider), Save sends a square 512px JPEG of the frame, and the new picture shows on the page at once, before the page
// loads again (that refresh took seconds while the Graph built, so "Saved." came with the old picture still there).
// Covered: a 4000px photo of about 3 MB (loads fast, its middle square kept), a photo with an EXIF rotation (saved the
// right way up), a wide logo (whole, on white), and Cancel (back to the dialog, the old picture kept, nothing saved).
// SHOT_DIR=… also saves screenshots at 1440x900 and 390x844, light and dark.
const dashboard=await dashboardPage();
const day=new Date(Date.now()-864e5).toISOString();
const OLD='a'.repeat(32),PIC='<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200"><rect width="200" height="200" fill="#c9b8a6"/><circle cx="100" cy="80" r="40" fill="#7a5c48"/></svg>';
const person={id:'email:lee@brushworks.example',kind:'person',name:'Lee Example',strength:2.1,closeness:'regular',last_at:day,signals:6,ids:['lee@brushworks.example'],
 usual_gap_days:7,quiet:false,role:null,org:'org:brushworks.example',org_name:null,org_by:'email',profile:{photo:'api/person-photo?p='+OLD},links:[],recent:[],around:[],open:{}};
const org={id:'org:brushworks.example',kind:'org',name:'Brushworks',domain:'brushworks.example',signals:3,last_at:day,role:null,strength:1,
 profile:{name:'Brushworks',industry:'Software Development'},about:'Software Development',links:[],recent:[],around:[]};
const saved=new Map,posts=[];let slow=0;
const server=createServer(async(req,res)=>{const url=new URL(req.url,'http://fixture.invalid');res.setHeader('Content-Type','application/json');
 if(url.pathname==='/'){res.setHeader('Content-Type','text/html');res.end(dashboard);return}
 if(url.pathname==='/api/person-photo'){const p=url.searchParams.get('p');if(saved.has(p)){res.setHeader('Content-Type','image/jpeg');res.end(saved.get(p))}else{res.setHeader('Content-Type','image/svg+xml');res.end(PIC)}return}
 if(url.pathname==='/api/status'){res.end(JSON.stringify({suggestions:[],promises:[],suggestion_counts:{pending:0},decisions:[],analyses:[],deliveries:[],
  review_health:{},review_runs:[],review_live:{runs:[]},connectors:[],fleet:{on:false,fleets:[]}}));return}
 if(url.pathname==='/api/action'){let body='';for await(const c of req)body+=c;const {action,args}=JSON.parse(body);
  if(action==='graph_pictures_found'){res.end(JSON.stringify({node_id:args.node_id,found:[]}));return}
  if(action==='graph_picture'){posts.push(args);const key=[...crypto.getRandomValues(new Uint8Array(16))].map(b=>b.toString(16).padStart(2,'0')).join(''),link='api/person-photo?p='+key;
   saved.set(key,Buffer.from(args.data.split(',')[1],'base64'));const n=args.node_id===org.id?org:person;n.profile={...n.profile,[n===org?'logo':'photo']:link};n.edited=[n===org?'logo':'photo'];
   slow=true;res.end(JSON.stringify({node_id:args.node_id,picture:link}));return}}
 if(url.pathname==='/api/graph'){const node=url.searchParams.get('node');
  if(node&&slow){slow=false;await new Promise(r=>setTimeout(r,15000))}  // the page's own refresh after a save, slow as while the Graph builds
  res.end(JSON.stringify(node?[person,org].find(n=>n.id===node)||{}:{projects:[],people:[person],quiet:[],new:[],orgs:[org]}));return}
 res.statusCode=url.pathname.startsWith('/brand/')||url.pathname.startsWith('/assets/')?404:200;res.end('{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));

// The fixtures, made in the page as JPEG files: a 4000x3000 landscape of about 3 MB with a blue band at its left that
// the middle square leaves out; 400x200 red over blue stored with EXIF Orientation 6 (shown turned a quarter right: blue
// left, red right); a 600x150 wordmark.
const fixtures=page=>page.evaluate(async()=>{const jpeg=(c,q)=>new Promise(r=>c.toBlob(b=>b.arrayBuffer().then(a=>r(new Uint8Array(a))),'image/jpeg',q));
 const canvas=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return [c,c.getContext('2d')]};
 const [b,g]=canvas(4000,3000),sky=g.createLinearGradient(0,0,0,3000);sky.addColorStop(0,'#7fb2e5');sky.addColorStop(1,'#f3d9b1');g.fillStyle=sky;g.fillRect(0,0,4000,3000);
 g.fillStyle='#f6c453';g.beginPath();g.arc(2300,1100,330,0,7);g.fill();g.fillStyle='#4f7d5c';g.beginPath();g.moveTo(0,2300);g.quadraticCurveTo(1400,1500,2600,2200);g.quadraticCurveTo(3400,2600,4000,2000);g.lineTo(4000,3000);g.lineTo(0,3000);g.fill();
 g.fillStyle='#2f4f3a';g.beginPath();g.moveTo(0,2700);g.quadraticCurveTo(2000,2200,4000,2800);g.lineTo(4000,3000);g.lineTo(0,3000);g.fill();g.fillStyle='#1d4ed8';g.fillRect(0,0,400,3000);
 const d=g.getImageData(0,0,4000,3000),p=d.data;for(let i=0;i<p.length;i+=4){const n=(Math.random()-.5)*36;p[i]+=n;p[i+1]+=n;p[i+2]+=n}g.putImageData(d,0,0);
 let q=.95,big=await jpeg(b,q);while(big.length>3.6e6&&q>.5)big=await jpeg(b,q-=.05);
 const [e,x]=canvas(400,200);x.fillStyle='#e11d48';x.fillRect(0,0,400,100);x.fillStyle='#2563eb';x.fillRect(0,100,400,100);const raw=await jpeg(e,.95);
 const exif=[0xff,0xe1,0,34,0x45,0x78,0x69,0x66,0,0,0x4d,0x4d,0,0x2a,0,0,0,8,0,1,0x01,0x12,0,3,0,0,0,1,0,6,0,0,0,0,0,0];  // APP1: Orientation 6
 const turned=new Uint8Array(raw.length+exif.length);turned.set(raw.slice(0,2));turned.set(exif,2);turned.set(raw.slice(2),2+exif.length);
 const [l,y]=canvas(600,150);y.fillStyle='#fff';y.fillRect(0,0,600,150);y.fillStyle='#0f766e';y.font='bold 72px sans-serif';y.textAlign='center';y.textBaseline='middle';y.fillText('Brushworks',300,75,560);const logo=await jpeg(l,.92);
 const b64=a=>{let s='';for(let i=0;i<a.length;i+=32768)s+=String.fromCharCode(...a.subarray(i,i+32768));return btoa(s)};return {big:b64(big),turned:b64(turned),logo:b64(logo)}});
// The colors of the saved picture at these points of its 512px square
const pixels=(page,link,points)=>page.evaluate(async([link,points])=>{const i=new Image();i.src=link;await i.decode();const c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;
 const g=c.getContext('2d');g.drawImage(i,0,0);return {w:i.naturalWidth,h:i.naturalHeight,at:points.map(([x,y])=>[...g.getImageData(x,y,1,1).data.slice(0,3)])}},[link,points]);
const near=(got,want,at)=>assert.ok(got.every((v,i)=>Math.abs(v-want[i])<48),at+' '+JSON.stringify(got)+' not near '+JSON.stringify(want));
let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 const sizes=process.env.SHOT_DIR?[[1440,900,'light'],[1440,900,'dark'],[390,844,'light'],[390,844,'dark']]:[[1440,900,'light'],[390,844,'dark']];
 if(process.env.SHOT_DIR)await mkdir(process.env.SHOT_DIR,{recursive:true});
 const shot=async(page,name,[w,,scheme])=>{if(process.env.SHOT_DIR)await page.screenshot({path:`${process.env.SHOT_DIR}/crop-${name}-${w}-${scheme}.png`})};
 for(const size of sizes){const [width,height,scheme]=size;
  person.profile={photo:'api/person-photo?p='+OLD};org.profile={name:'Brushworks',industry:'Software Development'};delete org.edited;delete person.edited;posts.length=0;slow=false;
  const context=await browser.newContext({viewport:{width,height},colorScheme:scheme,deviceScaleFactor:2,hasTouch:width<500});
  await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
  const page=await context.newPage(),errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);
  const files=await fixtures(page),file=(name,type='image/jpeg')=>({name:name+'.jpg',mimeType:type,buffer:Buffer.from(files[name],'base64')});
  assert.ok(file('big').buffer.length>2.5e6,'the big fixture is about 3 MB: '+file('big').buffer.length);
  await navClick(page.locator('nav [data-tab="people"]'));
  const open=async id=>{await page.evaluate(id=>{location.hash=graphHash(id)},id);const b=page.locator(`.graph-detail [data-pic-edit="${id}"]`);await b.waitFor();await b.click();await page.locator('#crm-dialog[open] .pic-pick').waitFor()};
  const pick=async f=>{const t0=Date.now();await page.locator('#crm-dialog input[name=pic]').setInputFiles(f);await page.locator('#crm-dialog .crop-stage canvas').waitFor();return Date.now()-t0};
  const shown=id=>page.locator(`.graph-detail [data-pic-edit="${id}"] img`).getAttribute('src');
  const save=async(id,at)=>{const old=await shown(id).catch(()=>null),t0=Date.now();await page.locator('#crm-dialog [data-crop-save]').click();
   // the page's own refresh after the save answers only after 15 s: the picture must show long before that
   await page.waitForFunction(([id,old])=>{const i=document.querySelector(`.graph-detail [data-pic-edit="${id}"] img`);return i&&i.getAttribute('src')!==old&&i.complete&&i.naturalWidth>0},[id,old],{timeout:10000});
   const took=Date.now()-t0;assert.ok(!(await page.locator('#crm-dialog[open]').count()),at+': closed');console.log(at+': the new picture showed after '+took+' ms');
   assert.match(await page.locator('#toast').textContent(),/Saved/);return shown(id)};

  // Cancel: back to the dialog, the old picture kept, nothing sent
  await open(person.id);await pick(file('turned'));await page.locator('#crm-dialog [data-crop-cancel]').click();
  await page.locator('#crm-dialog[open] .pic-now img').waitFor();
  assert.equal(await page.locator('#crm-dialog .pic-now img').getAttribute('src'),'api/person-photo?p='+OLD);
  await page.locator('#crm-dialog .ed-actions [data-crm-close]').click();await page.locator('#crm-dialog[open]').waitFor({state:'detached'});
  assert.equal(await shown(person.id),'api/person-photo?p='+OLD);assert.equal(posts.length,0,'Cancel saves nothing');

  // The big photo: loads fast; keyboard, wheel and slider zoom; its middle square saved, 512px, small
  await open(person.id);const took=await pick(file('big'));assert.ok(took<4000,'a 3 MB 4000px photo loads in '+took+' ms');
  await shot(page,'photo',size);
  const zoom=()=>page.locator('#crm-dialog .crop-zoom input').inputValue().then(Number),z0=await zoom();
  const stage=page.locator('#crm-dialog .crop-stage');await stage.focus();await page.keyboard.press('+');await page.keyboard.press('+');
  await page.waitForFunction(z=>+document.querySelector('#crm-dialog .crop-zoom input').value>z,z0);
  await page.keyboard.press('0');await page.waitForFunction(z=>+document.querySelector('#crm-dialog .crop-zoom input').value===z,z0);
  if(width>500){const r=await stage.boundingBox();await page.mouse.move(r.x+r.width/2,r.y+r.height/2);await page.mouse.wheel(0,-300);
   await page.waitForFunction(z=>+document.querySelector('#crm-dialog .crop-zoom input').value>z,z0);await page.keyboard.press('0')}
  await page.waitForFunction(z=>+document.querySelector('#crm-dialog .crop-zoom input').value===z,z0);
  const link=await save(person.id,'photo '+width);const out=await pixels(page,link,[[4,256],[256,40],[256,500]]);
  assert.deepEqual([out.w,out.h],[512,512]);assert.ok(saved.get(link.split('=')[1]).length<75e3,'small: '+saved.get(link.split('=')[1]).length);
  assert.ok(!(out.at[0][2]>150&&out.at[0][0]<80),'the blue band left of the middle square is cropped out '+JSON.stringify(out.at[0]));
  await shot(page,'photo-saved',size);

  // The EXIF-rotated photo: saved the right way up (blue left, red right)
  await open(person.id);await pick(file('turned'));const turned=await pixels(page,await save(person.id,'exif '+width),[[120,256],[392,256]]);
  near(turned.at[0],[37,99,235],'left');near(turned.at[1],[225,29,72],'right');

  // A wide logo: whole inside the frame, on white
  await open(org.id);assert.equal(await page.locator('#toast.show').count(),0,'no Saved. left behind the dialog');await pick(file('logo'));await shot(page,'logo',size);
  const logo=await pixels(page,await save(org.id,'logo '+width),[[256,40],[256,472],[14,256],[498,256]]);near(logo.at[0],[255,255,255],'above');near(logo.at[1],[255,255,255],'below');
  near(logo.at[2],[255,255,255],'left margin');near(logo.at[3],[255,255,255],'right margin');
  await shot(page,'logo-saved',size);
  // in its list row too, though a wordmark that small would give way to its letter if it weren't the owner's own
  await page.evaluate(()=>{location.hash='#graph=orgs'});
  await page.waitForFunction(id=>{const i=document.querySelector(`#people-view article[data-node="${id}"] .org-pic img`);return i?.complete&&i.naturalWidth>0},org.id,{timeout:10000});
  await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));  // after the image's load handlers (logoReads)
  assert.ok(await page.locator(`#people-view article[data-node="${org.id}"] .org-pic img`).count(),'the owner’s wide logo stays in its row');
  assert.equal(posts.length,3);assert.deepEqual(errors,[]);
  await context.close();
 }
 console.log('Picture crop: crops, keeps EXIF upright, fits a wide logo, cancels, and shows the new picture at once.');
}finally{await browser?.close();server.close()}
