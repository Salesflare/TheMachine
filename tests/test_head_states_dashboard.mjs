import assert from 'node:assert/strict';
import {mkdir,readFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {dashboardPage} from './dashboard-page.mjs';
import {NOW,STATES,WATCH_READS,base} from './head-states.mjs';
const {chromium}=await import('./browser.mjs');

// Everything that can show above the first to-do (tests/head-states.mjs), drawn with the real page on a computer and on
// a phone (there in German, whose words are longer) and measured: nothing wider than the page, every block's words (the
// offline notice's box) on the cards' text edge, even gaps between blocks, only the head's few text sizes, and a head whose line keeps its place
// whatever the check says. A block the page can draw there without a state in head-states.mjs fails: add its state.
// SHOTS=<folder> also saves a picture of each, light and dark; ONLY=<pattern> draws a few; TONGUES=fr,ru others.
const ROOT=new URL('..',import.meta.url),dashboard=await dashboardPage();
const SHOTS=process.env.SHOTS,ONLY=process.env.ONLY;
const TYPE={json:'application/json',woff2:'font/woff2',webp:'image/webp',png:'image/png',svg:'image/svg+xml'};
const ASSET={'/brand/serif.woff2':'brand/fonts/source-serif-4-latin.woff2','/brand/sans.woff2':'brand/fonts/inter-latin.woff2','/brand/avatar.png':'brand/app-icon-192.png'};
let status=base();
const server=createServer(async(req,res)=>{const path=new URL(req.url,'http://fixture.invalid').pathname;
 const send=(type,body)=>{res.setHeader('Content-Type',type);res.end(body)};
 if(path==='/')return send('text/html',dashboard);
 if(path==='/api/status')return send(TYPE.json,JSON.stringify(status));
 if(path==='/api/reviews/live')return send(TYPE.json,JSON.stringify(status.review_live));
 const file=ASSET[path]||(/^\/brand\/logos\/(mono\/)?[\w.-]+$/.test(path)?path.replace('/brand/','dashboard/'):'')||(/^\/brand\/[\w.-]+$/.test(path)?path.slice(1):'')||(/^[\w-]+\.json$/.test(path.split('/i18n/')[1])?'i18n/'+path.split('/i18n/')[1]:'');
 if(file)try{return send(TYPE[file.split('.').pop()]||'application/octet-stream',await readFile(new URL(file,ROOT)))}catch{res.statusCode=404}
 send(TYPE.json,'{}')});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const url='http://127.0.0.1:'+server.address().port+'/',errors=[];
const locale=l=>({locale:'en-US',region:'US',language:l,language_set:true,clock:'24',hour12:false,auto_hour12:true,date_locale:l==='en'?'en-GB':l,languages:{en:'English',de:'Deutsch'},saveable:true});

// In the page: the blocks above the first to-do, top to bottom, with where their words start, their sizes and their box
function headBlocks(){
 const on=e=>e&&!e.hidden&&e.getClientRects().length>0&&e.getBoundingClientRect().height>1,main=document.querySelector('main');
 const list=document.querySelector('#suggestions'),stop=list.querySelector(':scope>#section-foryou,:scope>details'),out=[];
 const add=(name,e)=>{if(on(e))out.push([name,e])};
 const named=e=>e.id==='page-head'?'head':/^fu-sending/.test(e.id)?'fu-sending':e.id||e.classList[e.classList[0]==='empty'?1:0]||e.tagName.toLowerCase();
 for(const e of main.children){if(e.id==='inbox')break;if(e.id==='toast'||e.tagName==='DIALOG')continue;
  if(e.id==='banners'){for(const b of e.children)add(b.id,b);continue}
  if(e.id==='page-head'){add('head',e);const p=e.querySelector('#head-panel');if(on(p))out.push(['panel',p]);continue}add(named(e),e)}
 for(const e of document.querySelector('#inbox').children){if(e===list)break;if(e.tagName!=='SCRIPT')add(named(e),e)}
 for(const e of list.children){if(e===stop)break;if(e.tagName==='ARTICLE'&&out.at(-1)?.[0]==='section-just-done')out.at(-1)[2]=e;else add(named(e),e)}
 const edge=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--head-text')),box=list.getBoundingClientRect();
 // text only read out (clipped away) isn't on screen
 const unseen=n=>{for(let a=n.parentElement;a&&a!==document.body;a=a.parentElement)if(getComputedStyle(a).clipPath!=='none')return true};
 const words=e=>{const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT),r=document.createRange(),seen=[];
  for(let n;n=w.nextNode();){if(!n.data.trim()||n.data.trim()==='×'||!on(n.parentElement)||n.parentElement.closest('[aria-hidden=true],.poke-hint'))continue;const s=getComputedStyle(n.parentElement);if(s.visibility==='hidden'||unseen(n))continue;
   r.selectNodeContents(n);for(const q of r.getClientRects())if(q.width>1)seen.push({x:q.left-box.left,y:q.top,r:q.right,size:parseFloat(s.fontSize),t:n.data.trim().slice(0,30)})}
  return seen};
 const next=stop?.getBoundingClientRect().top;
 return {title:!!document.querySelector('#page-head .page-title')?.getClientRects().length,edge,width:box.width,over:document.documentElement.scrollWidth-document.documentElement.clientWidth,first:next,line:document.querySelector('#head-line')?.getBoundingClientRect().toJSON(),
  // a line led by an icon (the setup card's rows) starts where the icon's strokes do, not its box: shapes' rects leave the stroke's half out.
  // Folded to one line, its icon stands in the arrows' gutter and its words on the edge, like the sections' heads; Try
  // next's row (try-next.js) always stands so, under that folded line
  blocks:out.map(([name,e,last])=>{const b=e.getBoundingClientRect(),w=words(e),top=Math.min(...w.map(x=>x.y)),
   icons=[...e.querySelectorAll('.setup-row:not(.try-row) svg.setup-ic')].filter(on).filter(i=>{const q=i.getBoundingClientRect();return q.top<top+20&&q.bottom>top}).map(i=>({t:'(icon)',
    x:Math.min(...[...i.children].map(c=>c.getBoundingClientRect().left))-parseFloat(getComputedStyle(i).strokeWidth)/2*i.getBoundingClientRect().width/24-box.left})),
   lead=[...w.filter(x=>x.y<top+6),...icons].sort((a,c)=>a.x-c.x)[0];
   return {name,top:b.top,bottom:(last||e).getBoundingClientRect().bottom,left:b.left-box.left,right:b.right-box.left,lead:lead?+lead.x.toFixed(1):null,says:lead?.t,wide:Math.max(0,...w.map(x=>x.r-box.left)),sizes:[...new Set(w.map(x=>x.size))].sort((a,c)=>a-c)}})}}

// In the page: every notice over the list, with its dot, its box and where what it offers sits
function notices(){const shown=e=>e.getClientRects().length>0,round=x=>Math.round(x*10)/10;
 return [...document.querySelectorAll('.limit-banner,.fixed-notice,#needs-you li,#offline-bar,#notice')].filter(shown).map(e=>{
  const words=e.id==='notice'?e:e.firstElementChild,r=document.createRange(),s=getComputedStyle(e),box=(e.closest('#banners')||e).getBoundingClientRect(),out={says:words.textContent.slice(0,30)};
  r.selectNodeContents(words);const first=r.getClientRects()[0];
  const rows={};for(const q of r.getClientRects())if(q.width>1)rows[Math.round(q.top/6)]=Math.min(rows[Math.round(q.top/6)]??1e4,round(q.left-first.left));out.lines=Object.values(rows);
  out.box=[s.paddingTop,s.paddingBottom,s.fontSize,getComputedStyle(e.closest('#banners')||e).borderTopLeftRadius].join(' ');
  if(e.id==='notice')return out;
  // a copy of the dot beside the dot itself, on the same line at the same height, to measure
  const d=getComputedStyle(words,'::before'),i=document.createElement('i');Object.assign(i.style,{display:d.display,width:d.width,height:d.height,verticalAlign:d.verticalAlign});
  words.prepend(i);const at=i.getBoundingClientRect(),line=document.createRange();line.selectNodeContents(i.nextSibling);const l=line.getClientRects()[0];
  out.dot={off:round((at.top+at.bottom)/2-(l.top+l.bottom)/2),toEdge:round(first.left-box.left-parseFloat(d.marginRight)-parseFloat(d.width)-1),toWords:parseFloat(d.marginRight)};i.remove();
  // the cross itself, not its box: level with the buttons beside it, or with the first line when those are under it
  const x=e.querySelector('.fixed-close');if(x){const c=document.createElement('canvas').getContext('2d'),f=getComputedStyle(x),t=document.createRange();c.font=`${f.fontWeight} ${f.fontSize} ${f.fontFamily}`;t.selectNodeContents(x);
   const g=c.measureText('×'),q=t.getClientRects()[0],ink=(q.top+q.bottom)/2+(g.fontBoundingBoxAscent-g.fontBoundingBoxDescent)/2-(g.actualBoundingBoxAscent-g.actualBoundingBoxDescent)/2;
   const b=e.querySelector('.head-link')?.getBoundingClientRect(),beside=b&&b.top<words.getBoundingClientRect().bottom-1;out.cross=round(ink-(beside?(b.top+b.bottom)/2:(l.top+l.bottom)/2))}
  const w=words.getBoundingClientRect(),end=e.getBoundingClientRect().right-parseFloat(s.paddingRight);let left=first.left;
  out.offers=[...e.children].filter(x=>x!==words&&shown(x)&&!x.matches('.fixed-close,.fixed-off')).map(x=>{const b=x.getBoundingClientRect(),next=x.nextElementSibling,stop=next&&shown(next)?next.getBoundingClientRect().left-8:end;
   return {says:x.textContent.slice(0,20),off:round((b.top+b.bottom-w.top-w.bottom)/2),under:b.top>=w.bottom-1,right:round(stop-b.right),left:round(b.left-left)}});
  return out})}
// Centered by design, or led by the robot: their words don't start on the edge. A to-do's own card has its own sizes
const CENTERED=new Set(['all-clear','milestone']),CARD=new Set(['fu-sending']),CHIPS=new Set(['xr-row']),DOTTED=new Set(['limit-banner','fixed-notice','needs-you','offline-bar','stale-note']),SIZES={wide:[12.5,13,13.5,15,17,20,26,30],phone:[12,12.5,13,13.5,15,17,20,26]};
const box={},problems=[],seen=new Set(),rows=[];
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
async function pass(kind,language,only){const phone=kind==='phone',width=phone?390:1280;
 const context=await browser.newContext({viewport:{width,height:SHOTS?1700:phone?844:900},hasTouch:phone,timezoneId:'UTC',locale:'en-US',reducedMotion:'reduce',colorScheme:'light',deviceScaleFactor:+process.env.SCALE||(SHOTS?2:1)}),page=await context.newPage();
 await context.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
 await page.addInitScript(WATCH_READS);
 await page.addInitScript(()=>{localStorage.setItem('folded-sections','["foryou"]');localStorage.setItem('kb-hint','1');localStorage.setItem('pokes-total','9');localStorage.setItem('poke-hint-at',String(Date.now()))});
 page.on('pageerror',e=>errors.push(`${kind}: ${e.message}`));await page.clock.setFixedTime(NOW);
 status={...base(),locale:locale(language)};await page.goto(url);await page.locator('#section-foryou').waitFor();await page.evaluate(()=>document.fonts.ready);
 let plain=null;
 for(const[name,s]of Object.entries(STATES)){if(name!=='plain'&&(only&&!only.test(name)||ONLY&&!new RegExp(ONLY).test(name)))continue;
  status={...base(),...s.is,locale:locale(language)};
  await page.evaluate(async run=>{checkOpen=false;checkSaid=0;document.querySelector('#tagline').textContent=t('Your group chats, summarized. You’re welcome.');
   await refresh();deviceRender();if(run)await (0,eval)(run);pageHead();document.activeElement?.blur();document.querySelectorAll('.kb-on').forEach(e=>e.classList.remove('kb-on'));
   // the counters as they end, not on their way up
   tallyShown={...state.done_tally||{today:0,week:0,one_click:0}};if(state.done_tally)tallyDraw();tallySync();document.scrollingElement.scrollTop=0;
   await new Promise(r=>setTimeout(r,60))},s.run||'');
  const m=await page.evaluate(headBlocks),at=`${name}, ${kind} ${language}`,bad=x=>problems.push(`${at}: ${x}`);
  if(SHOTS){await mkdir(SHOTS,{recursive:true});for(const c of['light','dark']){await page.emulateMedia({colorScheme:c,reducedMotion:'reduce'});await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
   await page.screenshot({path:`${SHOTS}/${Object.keys(STATES).indexOf(name).toString().padStart(2,'0')}-${kind}-${language}-${c}.png`})}await page.emulateMedia({colorScheme:'light',reducedMotion:'reduce'})}
  // One rule for every notice: the dot on the first line's middle, 8 to 10px before the words; on a phone it starts on the
  // cards' text edge (m.edge), wide it hangs in the padding, as far from the edge as from the words. One box; what it
  // offers at the right beside the words and level with all of them, or under them on their left edge
  for(const n of await page.evaluate(notices)){if(n.box!==(box[kind]??=n.box))bad(`"${n.says}" has its own box: ${n.box}, not ${box[kind]}`);
   if(n.dot&&(Math.abs(n.dot.off)>1.5||Math.abs(n.dot.toEdge-(phone?m.edge-1:n.dot.toWords))>1||n.dot.toWords<8||n.dot.toWords>10))bad(`the dot of "${n.says}" is off: ${JSON.stringify(n.dot)}`);
   if(Math.abs(n.cross||0)>1)bad(`the cross of "${n.says}" sits ${n.cross}px off`);
   if(n.lines?.some(x=>Math.abs(x)>.5))bad(`the lines of "${n.says}" don't start together: ${n.lines}`);
   for(const o of n.offers||[])if(Math.abs(o.under?o.left:o.right)>1.5||!o.under&&Math.abs(o.off)>1)bad(`"${o.says}" hangs loose beside "${n.says}": ${JSON.stringify(o)}`)}
  rows.push({at,...m});const names=m.blocks.map(b=>b.name);for(const n of names)seen.add(n);
  const want=phone&&s.phone||s.has;if(names.slice().sort().join()!==want.slice().sort().join())bad(`shows ${names.join(', ')}, not ${want.join(', ')}`);
  if(!m.title)bad('no title, for screen readers too');
  if(m.over>0)bad(`wider than the page by ${m.over}px`);
  m.blocks.forEach((b,i)=>{
   // the row of names: its chips stand on the cards' own edge, like any box; opened, its one line on the words' edge
   if(CHIPS.has(b.name)&&!/all shown/.test(name)){if(Math.abs(b.left)>.5)bad(`${b.name} starts at ${b.left}, not on the cards' edge`)}
   else if(!CENTERED.has(b.name)&&b.lead!=null&&Math.abs(b.lead-m.edge-(phone&&DOTTED.has(b.name)?15:0))>(b.name==='setup-card'?1:1.5))bad(`${b.name} starts at ${b.lead}, not on the edge (${m.edge}): "${b.says}"`);
   if(b.wide>m.width+.5||b.right>m.width+.5||b.left<-.5)bad(`${b.name} runs past the list (${b.left} to ${Math.max(b.wide,b.right).toFixed(1)} of ${m.width})`);
   const odd=b.sizes.filter(x=>!SIZES[kind].includes(x));if(odd.length&&!CARD.has(b.name))bad(`${b.name} uses ${odd.join(', ')}px`);
   const p=m.blocks[i-1],gap=p&&b.top-p.bottom;if(p&&b.name!=='panel'&&!(['fixed-notice','needs-you'].includes(b.name)&&p.top<m.blocks.find(x=>x.name==='head')?.top)&&(gap<7.5||gap>40))bad(`${gap.toFixed(1)}px between ${p.name} and ${b.name}`)});
  const line=m.line,head=m.blocks.find(b=>b.name==='head');
  if(head&&Math.abs(line.height-20)>.5)bad(`the head's line is ${line.height}px high`);
  const under=x=>{const i=x.blocks.findIndex(b=>b.name==='head');return (x.blocks[i+1]?.top??x.first)-x.blocks[i].bottom};
  if(name==='plain')plain=m;else if(head&&!['panel','all-clear'].includes(m.blocks[m.blocks.indexOf(head)+1]?.name)&&Math.abs(under(m)-under(plain))>1)bad(`${under(m).toFixed(1)}px under the head, not ${under(plain)}`);
  // only the check differs: the list stays where it was
  else if(!s.run?.includes('data-check-open')&&m.blocks.length===1&&head&&!/hello/.test(name)&&m.first!=null&&Math.abs(m.first-plain.first)>.5)bad(`For you moved by ${m.first-plain.first}px`);
  if(s.off)await page.evaluate(off=>(0,eval)(off),s.off)}
 await context.close()}
try{
 await pass('wide','en');await pass('phone','de');
 // the two longest lines, with Check now beside them, in the other languages
 for(const l of['es','fr','it','nl','pt-BR','ru','ja','ko','zh-CN'])await pass('phone',l,/^check (failed|late)$/);
 for(const l of(process.env.TONGUES||'').split(',').filter(Boolean))await pass('phone',l);
 if(SHOTS)await import('node:fs/promises').then(f=>f.writeFile(SHOTS+'/measured.json',JSON.stringify(rows,null,1)));
 assert.deepEqual(problems,[]);assert.deepEqual(errors,[]);
 // Nothing is drawn there without a state: the page's own places over the list, and the list's, in the order they are
 // written. A new one goes in this list and gets its state in head-states.mjs.
 const lf=async f=>(await readFile(new URL(f,ROOT),'utf8')).replace(/\r\n?/g,'\n');
 const draw=(await lf('dashboard/shell-render.js')).match(/listDraw\(\$\('#suggestions'\),html`([\s\S]*?)\$\{\[\[fuv\.foryou/)?.[1];
 assert.ok(draw,'the list is drawn in shell-render.js');
 assert.deepEqual([...draw.matchAll(/\$\{(?:loading\?'':|self\.)?(\w+)\??\.?\(/g)].map(m=>m[1]).filter(n=>!['clearPose','checkBusy','clearLine','clearCheck'].includes(n)),
  ['tripSlot','milestoneSlot','repeatOfferLine','routineOfferLine','keptRows','mailCheckSlot','justDoneList','scopeNote','digestEntry','firstLookNote','fuSendingCards'],'what the list draws above For you: a new one needs a state in tests/head-states.mjs');
 const context=await browser.newContext(),page=await context.newPage();await page.setContent(dashboard.replace(/<script[\s\S]*?<\/script>/g,''));
 assert.deepEqual(await page.evaluate(()=>{const out=[];for(const e of document.querySelectorAll('main>*')){if(e.id==='inbox'){for(const c of e.children){if(c.id==='suggestions')break;out.push(c.id)}break}
   if(e.tagName==='DIALOG')continue;if(e.id==='banners')out.push(...[...e.children].map(c=>c.id));else out.push(e.id||e.tagName)}return out}),
  ['toast','limit-banner','fixed-notice','needs-you','page-head','notice','stale-note','offline-bar','setup-card','try-next','suggestion-summary','suggestion-stats','first-look'],'the page\'s places above the list: a new one needs a state in tests/head-states.mjs');
 await context.close();
 if(!ONLY)for(const s of Object.values(STATES))for(const n of[...s.has,...s.phone||[]])assert.ok(seen.has(n),n+' never showed');
 console.log(`head states: ${Object.keys(STATES).length} measured on a computer and a phone`);
}finally{await browser.close();server.close()}
