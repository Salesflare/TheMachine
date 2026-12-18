// The ink audit (tests/test_inbox_split_page_dashboard.mjs): what the eye sees, measured in the screenshot's own pixels
// (at 3x), never from a box. A part's ink is where its pixels differ from what's around it by at least half the
// strongest difference there (a shape's fill or ring: by a few levels, its faintest part counts too). Checked, within
// INK_TOLERANCE:
// - the filter pills: one top, one bottom, one height; each one's text, its capitals' middle, on the pill's middle;
//   pressed or not, the text stays where it is (one border, clear when not pressed)
// - a chat's composer: the placeholder's capitals' middle, the sparkle's body (its small plus left out), the paperclip
//   and the send circle all on the pill's middle (one rule for every icon: the capitals' middle)
// - every avatar with initials (rows, the window's head, Conversation info): the letters' ink in the middle of the circle,
//   across and up and down
// - list rows: the same step from baseline to baseline down a row (name, preview, the to-do under it), the time's
//   baseline on the name's, the photo on the first two lines (a chat app's), and the same space from a row's last line to
//   the next row's name whether it has two lines or three
// - the source marks keep their brand's shape; their size and place are one rule in the CSS (their ink only reported)
// Returns rows {where, item, off, tol} (CSS px) for align_audit.mjs checkAlign, and {where, item, size} for the table.
export const INK_TOLERANCE=.33;
const CAPS=/[ABD-FH-IK-NPRTV-Z]/;  // a capital that sits on the baseline and stops at cap height: no round one (C, G, O, S, U
// overshoot both), no J or Q

// One screenshot of clip, at the page's pixel ratio; each region's ink, in the page's CSS px
export async function inkIn(page,clip,regions){
 if(!regions.length)return [];
 const vp=page.viewportSize(),x=Math.max(0,Math.floor(clip.x)),y=Math.max(0,Math.floor(clip.y));
 const c={x,y,width:Math.min(vp.width,Math.ceil(clip.x+clip.width))-x,height:Math.min(vp.height,Math.ceil(clip.y+clip.height))-y};
 if(c.width<1||c.height<1)return regions.map(()=>null);
 const png=await page.screenshot({clip:c,animations:'disabled',caret:'hide'});
 return page.evaluate(async([b64,c,regions])=>{
  const bmp=await createImageBitmap(new Blob([Uint8Array.from(atob(b64),ch=>ch.charCodeAt(0))],{type:'image/png'}));
  const W=bmp.width,H=bmp.height,k=W/c.width,cv=new OffscreenCanvas(W,H),g=cv.getContext('2d');g.drawImage(bmp,0,0);
  const D=g.getImageData(0,0,W,H).data,at=(px,py)=>(py*W+px)*4,X=v=>Math.round((v-c.x)*k),Y=v=>Math.round((v-c.y)*k);
  return regions.map(r=>{
   const x0=Math.max(0,X(r.x)),y0=Math.max(0,Y(r.y)),x1=Math.min(W,X(r.x+r.w)),y1=Math.min(H,Y(r.y+r.h));
   if(x1-x0<2||y1-y0<2)return null;
   let bg;
   // a given point: the middle value of a 3x3 patch around it, as one pixel of a grained backdrop is a few levels off;
   // with bgRow (a row that is all backdrop, as above a pill) column by column along it, as the wash shades across
   // a wide part
   let col=null;
   if(r.bg){const cy=Y(r.bg[1]),med=(cx)=>{const e=[[],[],[]];for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){
     const i=at(Math.min(W-1,Math.max(0,cx+dx)),Math.min(H-1,Math.max(0,cy+dy)));for(let ch=0;ch<3;ch++)e[ch].push(D[i+ch])}
    return e.map(v=>v.sort((p,q)=>p-q)[v.length>>1])};if(r.bgRow){col=[];for(let px=x0;px<x1;px++)col[px]=med(px)}bg=med(X(r.bg[0]))}
   // what's around it: the middle value of the region's edge pixels, channel by channel (a grained or shaded
   // backdrop has no one most common color; a glyph's solid core would win that count)
   else{const e=[[],[],[]],put=i=>{for(let ch=0;ch<3;ch++)e[ch].push(D[i+ch])};
    for(let px=x0;px<x1;px++){put(at(px,y0));put(at(px,y1-1))}for(let py=y0+1;py<y1-1;py++){put(at(x0,py));put(at(x1-1,py))}
    bg=e.map(v=>v.sort((p,q)=>p-q)[v.length>>1])}
   const d=(px,py)=>{const i=at(px,py),b=col?col[px]:bg;return Math.max(Math.abs(D[i]-b[0]),Math.abs(D[i+1]-b[1]),Math.abs(D[i+2]-b[2]))};
   let m=0;for(let py=y0;py<y1;py++)for(let px=x0;px<x1;px++)m=Math.max(m,d(px,py));
   if(m<10)return null;
   const t=r.shape?Math.min(6,m/2):m/2,on=(px,py)=>d(px,py)>=t;
   let bx0=1e9,by0=1e9,bx1=-1,by1=-1,n=0;
   for(let py=y0;py<y1;py++)for(let px=x0;px<x1;px++)if(on(px,py)){n++;bx0=Math.min(bx0,px);bx1=Math.max(bx1,px);by0=Math.min(by0,py);by1=Math.max(by1,py)}
   if(r.cross){  // a circle: across on the row through its middle, up and down on the column through that
    let cy=Y(r.cross[1]);for(let i=0;i<2;i++){let l=-1,rr=-1;for(let px=x0;px<x1;px++)if(on(px,cy)){if(l<0)l=px;rr=px}
     const cx=Math.round((l+rr)/2);let tp=-1,bt=-1;for(let py=y0;py<y1;py++)if(on(cx,py)){if(tp<0)tp=py;bt=py}
     bx0=l;bx1=rr;by0=tp;by1=bt;cy=Math.round((tp+bt)/2)}}
   const L=c.x+bx0/k,R=c.x+(bx1+1)/k,T=c.y+by0/k,B=c.y+(by1+1)/k;
   return {left:L,right:R,top:T,bottom:B,x:(L+R)/2,y:(T+B)/2,w:R-L,h:B-T,fill:n/((bx1-bx0+1)*(by1-by0+1))}})},[png.toString('base64'),c,regions])}

const union=rs=>{const x=Math.min(...rs.map(r=>r.x)),y=Math.min(...rs.map(r=>r.y));
 return {x,y,width:Math.max(...rs.map(r=>r.x+r.w))-x,height:Math.max(...rs.map(r=>r.y+r.h))-y}};

export async function inkAudit(page,where){
 const out=[],put=(item,off)=>out.push({where,item,off:Math.round(off*100)/100,tol:INK_TOLERANCE}),size=(item,v)=>out.push({where,item,size:Math.round(v*100)/100});
 await page.evaluate(()=>document.fonts.ready);
 // where things are, to know which pixels to look at (boxes only say where to look; the ink says where it is)
 const L=await page.evaluate(CAPS=>{CAPS=new RegExp(CAPS);
  // shown and in front (not under a window or screen over it)
  const vis=e=>{if(!e||!e.checkVisibility())return false;const b=e.getBoundingClientRect();if(!b.width)return false;
   // whole in the screenshot and in every box that scrolls or clips it
   if(b.top<0||b.bottom>innerHeight||b.left<0||b.right>innerWidth)return false;
   for(let a=e.parentElement;a&&a!==document.body;a=a.parentElement){const s=getComputedStyle(a),c=a.getBoundingClientRect();
    if(/auto|scroll|hidden|clip/.test(s.overflowY)&&(b.top<c.top-.5||b.bottom>c.bottom+.5))return false;
    if(/auto|scroll|hidden|clip/.test(s.overflowX)&&(b.left<c.left-.5||b.right>c.right+.5))return false}
   const h=document.elementFromPoint(b.left+b.width/2,b.top+b.height/2);return !!h&&(h===e||e.contains(h)||h.contains(e))},R=e=>{const b=e.getBoundingClientRect();return {x:b.left,y:b.top,w:b.width,h:b.height}};
  // the first capital of an element's text: its own box (where to look)
  const cap=(el,re=CAPS)=>{const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);for(let n;(n=w.nextNode());){const i=n.textContent.search(re);
   if(i>=0){const g=document.createRange();g.setStart(n,i);g.setEnd(n,i+1);const b=g.getBoundingClientRect();return {x:b.left,y:b.top,w:b.width,h:b.height}}}return null};
  const pills=[...document.querySelectorAll('.ib-bar .scope-filter button')].filter(vis).map(b=>({...R(b),cap:cap(b),on:b.getAttribute('aria-pressed')==='true'}));
  const d=document.querySelector('#send-dialog[open]'),pill=d?.querySelector('.reply-pill'),text=d?.querySelector('#send-body');
  let composer=null;
  if(vis(pill)&&vis(text)){const s=getComputedStyle(text),c=document.createElement('canvas').getContext('2d'),ch=(text.value||text.placeholder).trim()[0]||'';
   c.font=`${s.fontStyle} ${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;const T=text.getBoundingClientRect(),x=T.left+parseFloat(s.borderLeftWidth)+parseFloat(s.paddingLeft);
   const ic=sel=>{const e=pill.querySelector(sel)||d.querySelector(sel);return vis(e)?R(e):null};
   composer={pill:R(pill),text:CAPS.test(ch)?{x,y:T.top,w:c.measureText(ch).width,h:T.height}:null,sparkle:ic('#send-draft svg'),clip:ic('.reply-clip svg'),cam:ic('.reply-cam svg'),go:ic('.reply-go')}}
  const pics=[...document.querySelectorAll('#ib-list .ib-src .person-pic,#send-dialog[open] .reply-av .person-pic,:is(#conv-info[open],.ci-dock:not([hidden])) :is(.person-pic,.org-pic)')]
   .filter(p=>vis(p)&&!p.querySelector('img')&&p.dataset.i).map(p=>({...R(p),i:p.dataset.i,where:p.closest('#ib-list')?'row':p.closest('.ci-body')?'info':'head'}));
  const rows=[...document.querySelectorAll('#ib-list .ib-item')].filter(vis).slice(0,6).map(it=>{const q=s=>{const e=it.querySelector(s);return vis(e)?e:null},
   lines=['.ib-who','.ib-what','.ib-out'].map(q).filter(Boolean);
   return {item:R(it),pic:q('.ib-src .person-pic')&&R(q('.ib-src .person-pic')),lines:lines.map(e=>({...R(e),cap:cap(e)})),at:q('.ib-at')&&cap(q('.ib-at'),/[1247]/),mark:q('.ib-src .icon')&&R(q('.ib-src .icon'))}});
  return {pills,composer,pics,rows,vh:innerHeight}},CAPS.source);

 // the filter pills
 if(L.pills.length>1){
  const regs=L.pills.flatMap(p=>[{x:p.x+1,y:p.y-2,w:p.w-2,h:p.h+4,bg:[p.x+p.w/2,p.y-1.5],bgRow:1,shape:1},p.cap&&{x:p.cap.x,y:p.y+2,w:p.cap.w,h:p.h-4}]).filter(Boolean);
  const ink=await inkIn(page,union(L.pills.map(p=>({x:p.x,y:p.y-3,w:p.w,h:p.h+6}))),regs);
  let j=0;const got=L.pills.map(p=>({p,shape:ink[j++],text:p.cap?ink[j++]:null}));
  // a pill's own shape where it shows one (a clear one: the pressed one's middle)
  const shown=got.filter(g=>g.shape&&g.shape.h>g.p.h*.8),ref=shown.find(g=>g.p.on)||shown[0];
  if(ref){size('pill height',ref.shape.h);for(const g of shown){put(`pill top (${g===ref?'itself':'vs the pressed one'})`,g.shape.top-ref.shape.top);put('pill bottom vs the pressed one',g.shape.bottom-ref.shape.bottom)}
   for(const g of got)if(g.text){const s=g.shape&&g.shape.h>g.p.h*.8?g.shape:ref.shape;put(`pill text capitals on its middle${g.p.on?' (pressed)':''}`,g.text.y-s.y);size(`pill text capital top${g.p.on?' (pressed)':''}`,g.text.top-s.top);size(`pill text capital bottom${g.p.on?' (pressed)':''}`,s.bottom-g.text.bottom)}}}

 // pressed or not: the same text in the same place (each pill pressed in turn, as a style only)
 if(L.pills.length>1){
  const before=await inkIn(page,union(L.pills),L.pills.filter(p=>p.cap).map(p=>({x:p.cap.x-1,y:p.y+2,w:p.cap.w+2,h:p.h-4})));
  await page.evaluate(()=>{for(const b of document.querySelectorAll('.ib-bar .scope-filter button'))b.dataset.inkWas=b.getAttribute('aria-pressed'),b.setAttribute('aria-pressed',String(b.dataset.inkWas!=='true'))});
  const after=await inkIn(page,union(L.pills),L.pills.filter(p=>p.cap).map(p=>({x:p.cap.x-1,y:p.y+2,w:p.cap.w+2,h:p.h-4})));
  const moved=await page.evaluate(n=>{const r=[...document.querySelectorAll('.ib-bar .scope-filter button')].filter(b=>b.checkVisibility()).map(b=>b.getBoundingClientRect());
   for(const b of document.querySelectorAll('.ib-bar .scope-filter button')){b.setAttribute('aria-pressed',b.dataset.inkWas);delete b.dataset.inkWas}return r.length===n},L.pills.length);
  if(moved)before.forEach((b,i)=>{const a=after[i];if(a&&b){put('pill text, pressed vs not: up and down',a.y-b.y);put('pill text, pressed vs not: across',a.x-b.x)}})}

 // a chat's composer
 const C=L.composer;
 if(C){const P=C.pill,regs=[{x:P.x+P.w/2-1,y:P.y-3,w:2,h:P.h+6,bg:[P.x+P.w/2,P.y-2.5],shape:1}];
  if(C.text)regs.push({x:C.text.x,y:P.y+3,w:C.text.w,h:P.h-6});
  // the sparkle's body: its small plus hidden for the moment
  const ink=await inkIn(page,{x:P.x,y:P.y-4,width:Math.max(P.w,C.go?C.go.x+C.go.w-P.x:0)+2,height:P.h+8},regs);
  const pill=ink[0],text=C.text?ink[1]:null;
  if(pill){size('composer pill height',pill.h);if(text)put('composer placeholder capitals on the pill\'s middle',text.y-pill.y);
   const icons=[];
   if(C.sparkle){await page.evaluate(()=>{for(const p of [...document.querySelectorAll('#send-dialog[open] #send-draft svg path')].slice(1))p.style.visibility='hidden'});
    icons.push(['sparkle body',(await inkIn(page,{x:C.sparkle.x-2,y:C.sparkle.y-2,width:C.sparkle.w+4,height:C.sparkle.h+4},[{x:C.sparkle.x-1,y:C.sparkle.y-1,w:C.sparkle.w+2,h:C.sparkle.h+2}]))[0]]);
    await page.evaluate(()=>{for(const p of document.querySelectorAll('#send-dialog[open] #send-draft svg path'))p.style.visibility=''})}
   for(const [k,b] of [['paperclip',C.clip],['camera',C.cam]])if(b)icons.push([k,(await inkIn(page,{x:b.x-2,y:b.y-2,width:b.w+4,height:b.h+4},[{x:b.x-1,y:b.y-1,w:b.w+2,h:b.h+2}]))[0]]);
   if(C.go){const g=C.go,[circle,arrow]=await inkIn(page,{x:g.x-3,y:g.y-3,width:g.w+6,height:g.h+6},[{x:g.x-2,y:g.y-2,w:g.w+4,h:g.h+4,bg:[g.x-1.5,g.y+g.h/2],shape:1,cross:[g.x+g.w/2,g.y+g.h/2]},
     {x:g.x+g.w*.2,y:g.y+g.h*.2,w:g.w*.6,h:g.h*.6}]);
    icons.push(['send circle',circle]);if(circle&&arrow)put('composer send arrow in its circle',arrow.y-circle.y)}
   for(const [k,i] of icons)if(i)put(`composer ${k} on the pill's middle`,i.y-pill.y)}}

 // initials in their circle
 if(L.pics.length){const regs=L.pics.flatMap(p=>[{x:p.x-1,y:p.y-1,w:p.w+2,h:p.h+2,bg:[p.x+.5,p.y-1.5],bgRow:1,shape:1,cross:[p.x+p.w/2,p.y+p.h/2]},{x:p.x+p.w*.2,y:p.y+p.h*.2,w:p.w*.6,h:p.h*.6}]);
  // the letters against their circle alone: a row's source mark and the head's channel badge hidden for the moment
  await page.evaluate(()=>{for(const m of document.querySelectorAll('.ib-src .icon,.reply-badge'))m.style.visibility='hidden'});
  const parts=[];for(const p of L.pics)parts.push(...await inkIn(page,{x:p.x-2,y:p.y-2,width:p.w+4,height:p.h+4},regs.slice(parts.length,parts.length+2)));
  await page.evaluate(()=>{for(const m of document.querySelectorAll('.ib-src .icon,.reply-badge'))m.style.visibility=''});
  L.pics.forEach((p,i)=>{const c=parts[2*i],t=parts[2*i+1];if(c&&t){put(`${p.where} initials ${p.i.length>1?'(two)':'(one)'} across`,t.x-c.x);put(`${p.where} initials ${p.i.length>1?'(two)':'(one)'} up and down`,t.y-c.y)}})}

 // list rows: baselines (a capital's ink bottom), the photo on the first two lines, the time on the name
 const rows=L.rows.filter(r=>r.pic&&r.lines.length>1&&r.lines.every(l=>l.cap)&&r.item.y>=0&&r.item.y+r.item.h<L.vh);
 const M=[];
 for(const r of rows){const regs=[{x:r.pic.x-1,y:r.pic.y-1,w:r.pic.w+2,h:r.pic.h+2,bg:[r.pic.x+.5,r.pic.y+.5],shape:1,cross:[r.pic.x+r.pic.w/2,r.pic.y+r.pic.h/2]},
   ...r.lines.map(l=>({x:l.cap.x,y:l.y,w:l.cap.w,h:l.h})),r.at&&{x:r.at.x,y:r.at.y,w:r.at.w,h:r.at.h},r.mark&&{x:r.mark.x-1,y:r.mark.y-1,w:r.mark.w+2,h:r.mark.h+2}].filter(Boolean);
  const ink=await inkIn(page,{x:r.item.x,y:r.item.y,width:r.item.w,height:r.item.h},regs);
  const pic=ink[0],lines=ink.slice(1,1+r.lines.length),at=r.at?ink[1+r.lines.length]:null,mark=r.mark?ink.at(-1):null;
  if(!pic||lines.some(l=>!l))continue;M.push({lines,pic,at,mark,n:lines.length,k:L.rows.indexOf(r)})}
 for(const m of M){const b=m.lines.map(l=>l.bottom),step=b[1]-b[0];
  put(`row photo on the first two lines (${m.n} lines)`,m.pic.y-(m.lines[0].top+b[1])/2);
  if(m.n>2)put('row to-do line: its baseline step less the name\'s to the preview',(b[2]-b[1])-step);
  if(m.at)put('row time baseline on the name\'s',m.at.bottom-b[0])}
 // from a row's last line to the next row's name: the same after two lines as after three
 // next to each other only: a row left out (no capital to measure, as #launch) is a gap between two rows, not one
 let first=null;
 for(let i=0;i+1<M.length;i++){if(M[i+1].k!==M[i].k+1)continue;const gap=M[i+1].lines[0].bottom-M[i].lines.at(-1).bottom;size(`row: last baseline to the next name's (${M[i].n} lines)`,gap)
  if(first===null)first=gap;else put('row: last baseline to the next name\'s, alike for every row',gap-first)}
 if(M.length){const m=M[0];size('row baseline step',m.lines[1].bottom-m.lines[0].bottom)}
 // the source marks keep their brand's shape; their ink's size, for the table
 for(const m of M)if(m.mark)size('row mark ink, larger side',Math.max(m.mark.w,m.mark.h));
 return out}
