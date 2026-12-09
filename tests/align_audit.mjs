// The alignment audit (tests/test_inbox_split_page_dashboard.mjs): what the eye sees, measured. An icon's center is
// its drawn artwork's (each shape's getBBox, mapped to the screen), not its button's, as artwork can sit off-center in
// its viewBox. A line of text's center is its x-height's middle (its baseline, less half the font's x-height), not
// its line box's; a capital's (B, I) is its cap height's. A box to type in, its placeholder's baseline from its line
// box and the font's metrics. Each item is checked against its row's text:
// - a chat's composer: the sparkle, the paperclip (and camera), the send arrow on the box's line of text; the send
//   circle inset evenly in the pill (top, right, bottom) or, outside it, centered on it; the pill's sides alike
// - an email's compose toolbar: every tool's artwork on the B and I; the head's send arrow on the head's text
// - a window's head: the avatar and ⋮ on the name and the line under it, as one block
// - a list row: the avatar on the name and preview, the time's baseline on the name's, the source mark set alike
//   off the avatar's corner, right and down
// And the sizes and spacing a chat app's layout is judged by (rows {where, item, size}, not checked).
// Returns rows {where, item, off} (px; 0 is aligned); checkAlign fails on any over TOLERANCE.
import assert from 'node:assert/strict';
export const TOLERANCE=.5;
export const alignAudit=(page,where)=>page.evaluate(where=>{
 const out=[],put=(item,off)=>out.push({where,item,off:Math.round(off*100)/100}),
  vis=e=>!!e&&e.checkVisibility()&&e.getBoundingClientRect().width>0,
  ink=svg=>{let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
   for(const p of svg.querySelectorAll('path,circle,rect,line,polyline,polygon,ellipse')){const b=p.getBBox(),m=p.getScreenCTM();
    for(const [x,y] of [[b.x,b.y],[b.x+b.width,b.y],[b.x,b.y+b.height],[b.x+b.width,b.y+b.height]]){const q=new DOMPoint(x,y).matrixTransform(m);
     x0=Math.min(x0,q.x);y0=Math.min(y0,q.y);x1=Math.max(x1,q.x);y1=Math.max(y1,q.y)}}
   return {x:(x0+x1)/2,y:(y0+y1)/2,left:x0,right:x1,top:y0,bottom:y1}},
  ctx=document.createElement('canvas').getContext('2d'),
  font=el=>{const s=getComputedStyle(el);ctx.font=`${s.fontStyle} ${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;
   const m=ctx.measureText('Hx');return {asc:m.fontBoundingBoxAscent,desc:m.fontBoundingBoxDescent,x:ctx.measureText('x').actualBoundingBoxAscent,cap:ctx.measureText('H').actualBoundingBoxAscent,s}},
  // the first line's baseline: a text node's own box, else (a box to type in, its placeholder) its first line box
  base=el=>{const f=font(el),t=[...el.childNodes].find(n=>n.nodeType===3&&n.textContent.trim());
   // text: the layout's own baseline, the bottom of an empty inline-block set on it for the moment
   if(t&&el.tagName!=='TEXTAREA'){const p=document.createElement('span');p.style.cssText='display:inline-block;width:0;height:0;vertical-align:baseline';
    t.before(p);const y=p.getBoundingClientRect().bottom;p.remove();return {y,f}}
   const r=el.getBoundingClientRect(),L=f.s.lineHeight==='normal'?f.asc+f.desc:parseFloat(f.s.lineHeight);
   return {y:r.top+parseFloat(f.s.borderTopWidth)+parseFloat(f.s.paddingTop)+(L-f.asc-f.desc)/2+f.asc,f}},
  xmid=el=>{const b=base(el);return b.y-b.f.x/2},capmid=el=>{const b=base(el);return b.y-b.f.cap/2},
  box=e=>e.getBoundingClientRect(),mid=e=>{const r=box(e);return (r.top+r.bottom)/2},
  // a two-line block (a head's name and line under it, a row's name and preview): from the first's cap top to the
  // second's baseline
  block=(a,b)=>{const top=base(a),bot=base(b);return (top.y-top.f.cap+bot.y)/2};
 const d=document.querySelector('#send-dialog[open]');
 if(d){
  // a chat's composer
  const pill=d.querySelector('.reply-pill'),text=d.querySelector('#send-body');
  if(vis(pill)&&vis(text)){const y=xmid(text),P=box(pill),bw=parseFloat(getComputedStyle(pill).borderTopWidth);
   for(const [item,sel] of [['sparkle','#send-draft svg'],['paperclip','.reply-clip svg'],['camera','.reply-cam svg']]){const e=pill.querySelector(sel);if(vis(e))put(`composer ${item}`,ink(e).y-y)}
   const go=d.querySelector('.reply-pill~.reply-go');
   if(vis(go)){const G=box(go);put('composer send arrow',ink(go.querySelector('svg')).y-y);
    if(G.right<=P.right){const top=G.top-P.top-bw,bottom=P.bottom-bw-G.bottom,right=P.right-bw-G.right;
     put('send circle: top gap less bottom',top-bottom);put('send circle: right gap less bottom',right-bottom);
     const first=pill.querySelector('#send-draft svg');if(vis(first))put('pill sides: left gap less right',(ink(first).left+ink(first).right)/2-P.left-(P.right-(G.left+G.right)/2))}
    else{put('send circle on the pill\'s center',mid(go)-(P.top+P.bottom)/2);
     const first=pill.querySelector('#send-draft svg'),last=[...pill.querySelectorAll('.reply-clip svg,.reply-cam svg')].filter(vis).pop();
     if(vis(first)&&last)put('pill sides: left gap less right',(ink(first).left+ink(first).right)/2-P.left-(P.right-(ink(last).left+ink(last).right)/2))}}}
  // an email's toolbar: each tool on the B and I
  const tools=d.querySelector('#send-rich .mail-tools');
  if(vis(tools)){const bi=['b','i'].map(k=>tools.querySelector(`[data-mail-tool="${k}"]>*`)).filter(vis),y=bi.reduce((s,e)=>s+capmid(e),0)/bi.length;
   if(bi.length)for(const svg of [...tools.querySelectorAll('svg')].filter(vis)){const b=svg.closest('button');put(`toolbar ${b.dataset.mailTool||b.id||b.className}`,ink(svg).y-y)}}
  // the head: the avatar, ⋮ and the send arrow on the name and the line under it
  const name=d.querySelector('#send-title .reply-name'),sub=d.querySelector('#send-title .reply-sub');
  if(vis(name)&&vis(sub)){const y=block(name,sub);
   const av=d.querySelector('#send-title .reply-av .person-pic');if(vis(av))put('head avatar',mid(av)-y);
   const k=d.querySelector('.reply-kebab');if(vis(k))put('head ⋮',mid(k)-y);  // its three dots drawn centered in it (::before)
   const go=d.querySelector('.snooze-heading .reply-go svg');if(vis(go))put('head send arrow',ink(go).y-y)}}
 // list rows, on a phone and side by side
 for(const row of [...document.querySelectorAll('#ib-list .ib-item .ib-row')].filter(vis).slice(0,3)){
  const av=row.querySelector('.ib-src .person-pic'),who=row.querySelector('.ib-who'),what=row.querySelector('.ib-what'),at=row.querySelector('.ib-at'),mark=row.querySelector('.ib-src .icon');
  if(!vis(av)||!vis(who)||!vis(what))continue;const A=box(av);
  put('row avatar on name and preview',mid(av)-block(who,what));
  if(vis(at))put('row time baseline on name\'s',base(at).y-base(who).y);
  if(vis(mark)){const M=box(mark);put('row mark: right less down off the corner',(M.right-A.right)-(M.bottom-A.bottom))}}
 // sizes and spacing (px, not checked here: for the table against the reference)
 const size=(item,v)=>out.push({where,item,size:Math.round(v*100)/100});
 if(d){const pill=d.querySelector('.reply-pill'),pane=d.closest('#ib-pane')||d;
  if(vis(pill)){const P=box(pill),D=box(pane);size('composer height',P.height);size('composer gap to bottom',D.bottom-P.bottom);size('composer left padding',P.left-D.left);
   const go=d.querySelector('.reply-pill~.reply-go');size('composer right padding',D.right-Math.max(P.right,vis(go)?box(go).right:0));
   for(const [k,sel] of [['sparkle','#send-draft svg'],['paperclip','.reply-clip svg']]){const g=pill.querySelector(sel);if(vis(g)){const i=ink(g);size(`composer ${k} height`,i.bottom-i.top);if(k==='sparkle')size('composer first icon center from the left',i.x-P.left)}}}
  const head=d.querySelector('.snooze-heading'),name=d.querySelector('#send-title .reply-name'),sub=d.querySelector('#send-title .reply-sub'),av=d.querySelector('#send-title .reply-av .person-pic');
  if(vis(head)&&vis(name)){const H=box(head);size('head height',H.height);if(vis(av))size('head avatar',box(av).height);size('head title baseline',base(name).y-H.top);size('head title cap height',font(name).cap);
   if(vis(av)){size('head avatar left gap',box(av).left-box(pane).left);size('head avatar to title',box(name).left-box(av).right)}if(vis(sub))size('head subline baseline',base(sub).y-H.top)}
  const says=[...d.querySelectorAll('#send-ctx .convo-say')].filter(vis);
  if(says.length>1){const D=box(d.querySelector('#send-ctx')),E=box(pane);size('bubbles left gap to the pane',Math.min(...says.map(e=>box(e).left))-E.left);size('bubbles right gap to the pane',E.right-Math.max(...says.map(e=>box(e).right)));
   const turn=[...d.querySelectorAll('#send-ctx .convo-turn')].find(t=>[...t.querySelectorAll('.convo-say')].filter(vis).length>1);if(turn){const [a,b]=[...turn.querySelectorAll('.convo-say')].filter(vis).map(box);size('gap between bubbles, same sender',b.top-a.bottom)}size('conversation left padding',Math.min(...says.map(e=>box(e).left))-D.left);size('conversation right padding',D.right-Math.max(...says.map(e=>box(e).right)));
   const [a,b]=says.slice(-2).map(box);size('gap between bubbles',b.top-a.bottom)}}
 const rows=[...document.querySelectorAll('#ib-list .ib-item')].filter(vis);
 if(rows.length>1){const R=box(rows[0]),L=box(document.querySelector('#ib-list')),av=rows[0].querySelector('.person-pic'),who=rows[0].querySelector('.ib-who'),what=rows[0].querySelector('.ib-what'),at=rows[0].querySelector('.ib-at');
  size('row height',R.height);size('row gap (divider)',box(rows[1]).top-R.bottom);if(vis(av)){size('row avatar',box(av).height);size('row left gap',box(av).left-L.left);size('row avatar to text',box(who).left-box(av).right)}
  if(vis(av))size('row avatar center',mid(av)-R.top);size('row name baseline',base(who).y-R.top);size('row name cap height',font(who).cap);if(vis(at))size('row time right gap',L.right-box(at).right);if(vis(at))size('row time baseline',base(at).y-R.top);size('row preview baseline',base(what).y-R.top)}
 const chips=[...document.querySelectorAll('.ib-split .ib-bar .scope-filter button')].filter(vis);
 if(chips.length>1){const [a,b]=chips.map(box);size('chip height',a.height);size('gap between chips',b.left-a.right);size('chips left gap',a.left-box(document.querySelector('#ib-list')).left)}
 return out},where);
export const checkAlign=(rows,label)=>{const bad=rows.filter(r=>r.off!=null&&Math.abs(r.off)>TOLERANCE);
 assert.deepEqual(bad,[],`${label}: off by more than ${TOLERANCE}px ${JSON.stringify(bad)}`)};
