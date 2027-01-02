// A lazy part (dashboard_parts.LAZY 'capture'): Capture, in the box of a line in Chat (events-react-picker.js), with `capture` on. That line, the one before it and the rows
// or chart under it as a picture with the robot beside it, in the milestone's dialog (todos-milestone-share.js). The Machine says what starts hidden (machine/app/chat_capture.py);
// everything else happens here, on the device: nothing is kept, uploaded or sent by itself.
// What is hidden is never drawn: in its place comes a solid bar that is equally long for a name of two letters and one of thirty, so neither its length nor how many words it has can be
// read, and the file holds only pixels. In the preview a tap on a word or a bar hides or shows it, × takes a line out, and a tap on the robot gives him another pose.
// captScene says where everything stands and captPaint draws it, so a video can later draw the same scene picture by picture.
const CAPT_SHOWN=0,CAPT_OTHERS=2,CAPT_W=1080,CAPT_H={square:1080,tall:1920},CAPT_MIN=.28,CAPT_PAD=72;
const CAPT_POSES=['sticker-working','sticker-question','sticker-thumbs-up','laugh','sticker-oh-no','sticker-idea','sticker-love','party-512','sticker-good-night'];
const CAPT_REACT={'😂':'laugh','❤️':'sticker-love','😍':'sticker-love','🎉':'party-512','🙌':'party-512','👏':'party-512','🔥':'party-512','👍':'sticker-thumbs-up','😮':'sticker-oh-no','😢':'sticker-oh-no','👎':'sticker-oh-no','🤔':'sticker-question'};
const CAPT_THEME={dark:{card:'#ffffff12',line:'#ffffff24',you:'#ffffff1f',bar:'#8d80b8',him:'#f5e5bf',ink:'#fffaf0',soft:'#d9cff0',chart:'#ffd76b',shade:'#0000004d'},
 light:{card:'#ffffff8c',line:'#1d1d1b24',you:'#ffffffa6',bar:'#1d1d1b',him:'#1d1d1b',ink:'#1d1d1b',soft:'#5b4a14',chart:'#40366a',shade:'#7a5a0040'}};
const captPics={},captPic=n=>captPics[n]??=new Promise((ok,no)=>{const im=new Image();im.crossOrigin='anonymous';im.onload=()=>ok(im);im.onerror=()=>{delete captPics[n];no(new Error(t('Couldn’t make the image. Try again in a moment.')))};im.src='brand/'+n+'.webp'});
const CAPT_SPACED=/[\u2e80-\u9fff\uf900-\ufaff\uff00-\uff60\u3040-\u30ff]/,CAPT_RTL=/[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufefc]/,CAPT_LETTER=/[\p{L}\p{N}]/u;
let capt=null;  // what the open dialog shows: {id, before, lines, part, pose, told, drawn}
// Each word is one to tap. What starts hidden stays one piece, however many words it has
const captWords=s=>self.Intl?.Segmenter?[...new Intl.Segmenter(undefined,{granularity:'word'}).segment(s)].map(x=>x.segment):s.split(/(\s+|[.,!?;:()“”"«»]+)/).filter(Boolean);
const captTokens=p=>p.flatMap(([text,state,within])=>state===CAPT_SHOWN?captWords(text).map(w=>({text:w,hid:false,was:0})):[{text,hid:true,was:state,within}]);
function captTake(d){const part=d.part;return {lines:d.lines.map(l=>({who:l.who,units:l.units.map(u=>({tok:captTokens(u.p),go:!!u.go,out:false}))})),cut:!!d.cut,
 part:part&&{kind:part.kind,title:{tok:captTokens(part.title),out:false},more:!!part.more,rows:part.rows.map(r=>({out:false,name:captTokens(r.name),line:captTokens(r.line||[]),cells:r.cells.map(captTokens),from:r.from,high:r.high}))},
 pose:CAPT_REACT[d.react]||(part?'sticker-idea':'sticker-working')}}
// ---- where things stand
// The words of one paragraph in lines of this width: [{h, items: [{tok, text, x, w}]}]. A bar counts as one word of a fixed width
function captFlow(c,tok,width,px,weight,fam,most=99){c.font=msFont(weight,px,fam);
 // What was hidden as one and now shows runs on in words, and is still one to tap
 tok=tok.flatMap(k=>!k.hid&&/\S\s+\S/.test(k.text)?k.text.split(/(\s+)/).filter(Boolean).map(text=>({text,hid:false,of:k})):[k]);
 const rtl=CAPT_RTL.test(tok.filter(x=>!x.hid).map(x=>x.text).join('')||'')||!tok.some(x=>!x.hid&&/\p{L}/u.test(x.text))&&tok.some(x=>CAPT_RTL.test(x.text)),
  bar=px*3.1,lines=[],open=()=>lines.push({items:[],w:0});open();let gap=0,glue=false,cut=false;
 const put=(k,text,w)=>{const l=lines.at(-1);l.items.push({tok:k.of||k,text,x:l.w+(l.items.length?gap:0),w});l.w=l.items.at(-1).x+w;gap=0};
 const fits=w=>!lines.at(-1).items.length||lines.at(-1).w+gap+w<=width;
 for(let i=0;i<tok.length;i++){const k=tok[i];if(!k.hid&&!/\S/.test(k.text)){gap=px*.26;glue=false;continue}
  // What follows without a space (a comma, the end of a quotation) stays with it
  let w=k.hid?bar:c.measureText(k.text).width,tail=0;for(let j=i+1;j<tok.length&&!tok[j].hid&&/^[^\p{L}\p{N}\s]+$/u.test(tok[j].text);j++)tail+=c.measureText(tok[j].text).width;
  const mark=!k.hid&&!CAPT_LETTER.test(k.text)&&glue;
  if(!k.hid&&!mark&&w>width){for(const ch of k.text){const cw=c.measureText(ch).width;if(!fits(cw))open();put(k,ch,cw)}glue=true;continue}
  if(!mark&&!fits(w+tail)&&(!glue||k.hid||CAPT_SPACED.test(k.text)||lines.at(-1).items.at(-1)?.tok.hid)){open();gap=0}
  put(k,k.hid?'':k.text.trim(),w);glue=true}
 if(lines.length>most){cut=true;lines.length=most;const l=lines.at(-1),dots=c.measureText('…').width;while(l.items.length>1&&l.w+dots>width){l.items.pop();l.w=l.items.at(-1).x+l.items.at(-1).w}l.items.push({text:'…',x:l.w,w:dots});l.w+=dots}
 return {lines:lines.filter(l=>l.items.length),rtl,px,weight,fam,cut,w:Math.max(0,...lines.map(l=>l.w)),step:px*(fam==='serif'?1.14:1.34)}}
const captHigh=f=>f.lines.length*f.step;
// The same lines as narrow as they can be, so no word is left alone on the last one
function captEven(c,tok,width,px,weight,fam,most){const f=captFlow(c,tok,width,px,weight,fam,most),n=f.lines.length;if(n<2||n>4)return f;let lo=width/n,hi=width,out=f;while(hi-lo>12){const mid=(lo+hi)/2,g=captFlow(c,tok,mid,px,weight,fam,most);if(g.lines.length>n||g.cut!==f.cut)lo=mid;else{hi=mid;out=g}}return out}
const captShort=l=>l.who==='machine'&&l.paras.reduce((n,p)=>n+p.tok.reduce((m,k)=>m+(k.hid?6:k.text.length),0),0)<=64;
// A short answer has each sentence on a line of its own: the stop before the second one is the joke
function captSentences(l){const all=l.units.flatMap(u=>u.out?[]:u.tok);if(l.who!=='machine'||all.reduce((n,k)=>n+(k.hid?6:k.text.length),0)>64)return captParas(l);
 const out=[];for(const u of l.units){if(u.out)continue;let p={tok:[],units:[u]};for(const [i,k] of u.tok.entries()){p.tok.push(k);if(!k.hid&&/[.!?…。！？]$/.test(k.text)&&(/^\s/.test(u.tok[i+1]?.text||'')||/[。！？]$/.test(k.text))){out.push(p);p={tok:[],units:[]}}}if(p.tok.some(k=>k.hid||/\S/.test(k.text)))out.push(p)}return out}
// The paragraphs of one line. Sentences of one paragraph that can be taken out one by one still run on in it
function captParas(l){const out=[];for(const u of l.units){if(u.out)continue;if(u.go&&out.length&&!out.at(-1).ended)out.at(-1).tok.push({text:' ',hid:false},...u.tok),out.at(-1).units.push(u);else out.push({tok:[...u.tok],units:[u]})}return out}
// Everything in the picture, at the largest size that fits: words first, then fewer rows, and the last words end with …
// He says it: a balloon with the answer and its rows, him under it, and what was asked above it. In a square with rows he stands on them, beside the words: a balloon leaves him no room.
function captScene(s,size,bot){const W=CAPT_W,H=CAPT_H[size],tall=size==='tall',c=captScene.c??=document.createElement('canvas').getContext('2d'),inner=W-2*CAPT_PAD,lines=s.lines.map(l=>({who:l.who,paras:captSentences(l)})).filter(l=>l.paras.length),
  rows=s.part?.rows.filter(r=>!r.out)||[],part=rows.length&&s.part,on=part&&!tall,top=tall?210:on?150:58;
 const chars=lines.reduce((n,l)=>n+l.paras.reduce((m,p)=>m+p.tok.reduce((k,x)=>k+(x.hid?6:x.text.length*(CAPT_SPACED.test(x.text)?2:1)),0),0),0);
 const least=on?350:tall?(part||chars>420?560:700):chars>420?300:chars>200?400:chars>90?480:560,floor=H-(tall?190:30);
 const make=(k,many,most)=>{const out=[];let y=top,cut=false,feet=0,ball=null;const say=(y,f,x,w,more)=>{cut||=f.cut;out.push({y,f,x,w,say:!!ball,...more});return y+captHigh(f)};
  lines.forEach((l,i)=>{const his=l.who==='machine',after=i&&!his;
   if(his&&!on){ball={box:'say',x:CAPT_PAD,y,w:inner};out.push(ball);y+=40}else ball=null;
   const px=his?150*k:Math.max(34,Math.min(after?50:54,64*k)),pad=ball?54:after?36:0,wide=(after?inner-90:inner)-2*pad-(on?least-40:0);
   let left=his?most:Math.min(most,6);const fs=[];for(const p of l.paras){const f=left>0&&captEven(c,p.tok,wide,his?Math.max(38,px):px,his?650:500,his?'serif':'sans',left);if(!f){const e=fs.at(-1)[1],z=e.lines.at(-1);if(!e.cut)z.items.push({text:'…',x:z.w,w:0});cut=true;break}left-=f.lines.length;fs.push([p,f])}
   const w=Math.max(...fs.map(([,f])=>f.w));
   const x=after?W-CAPT_PAD-pad-w:CAPT_PAD+pad;if(after){y+=26;out.push({box:'you',x:x-pad,y,w:w+2*pad,h:fs.reduce((n,[,f])=>n+captHigh(f)+12,0)+40});y+=24}
   fs.forEach(([p,f],n)=>y=say(y,f,x,after?w:wide,{units:p.units,ink:his?'him':after||on?'ink':'ask'})+(his?l.paras[n+1]&&p.units.length&&!captShort(l)?px*.3:0:12));
   y+=ball?46:after?40:on?30:18;if(ball)ball.h=y-ball.y});
  if(part){if(on){y=Math.max(y+6,top+least*.72);feet=y}
   let box=ball;if(!box){box={box:on?'card':'say',x:CAPT_PAD,y,w:inner};out.push(box);y+=on?30:40;if(!on)ball=box}
   const shown=rows.slice(0,many),px=Math.max(36,Math.min(46,70*k)),pad=on?36:54,x=CAPT_PAD+pad,w=inner-2*pad;
   if(!part.title.out&&part.title.tok.length){const f=captFlow(c,part.title.tok,w,px,650,'sans',2);y=say(y,f,x,w,{units:[part.title],ink:'ink'})+18}
   if(part.kind==='chart'){const high=tall?400:Math.max(150,300*Math.min(1,k*1.2)),slot=w/rows.length,all=rows.every(r=>r.cells[0].every(q=>!q.hid)),small=Math.min(34,Math.max(26,slot*.34)),step=Math.ceil(96/slot);
    // While an amount is hidden the bars go in five steps: with one of them shown, the others can't be worked out
    const at=v=>all?v:Math.ceil(v*5-1e-6)/5;if(rows.some(r=>!r.cells[0][0]?.hid))y+=small*1.5;
    rows.forEach((r,i)=>{const bx=x+i*slot,bh=Math.max(6,at(r.high)*high),low=at(r.from)*high;out.push({bar:1,x:bx+slot*.14,y:y+high-low-bh,w:slot*.72,h:bh,row:r,say:!!ball});
     if((rows.length-1-i)%step)return;const f=captFlow(c,r.name,Math.max(slot*step,90),small,500,'sans',1),g=captFlow(c,r.cells[0],Math.max(slot*step,90),small,600,'sans',1);
     for(const l of f.lines)for(const it of l.items)if(it.tok?.hid){it.w=Math.min(it.w,slot*step*.7);l.w=it.x+it.w}
     say(y+high+12,f,bx+slot/2-f.lines[0]?.w/2||0,w,{ink:'soft'});if(!r.cells[0][0]?.hid)say(y+high-low-bh-small*1.35,g,bx+slot/2-g.lines[0]?.w/2||0,w,{ink:'ink'})});y+=high+small*1.5+18}
   else{for(const r of shown){const cells=r.cells.filter(q=>q.length).slice(0,2),cw=cells.length?Math.min(230,w*.5/cells.length):0,nw=w-cw*cells.length-(cells.length?24:0),f=captFlow(c,r.name,nw,px,600,'sans',2);out.push({rule:1,x,y,w,say:!!ball});y+=16;
     cells.forEach((q,i)=>{const g=captFlow(c,q,cw-16,px*.92,500,'sans',2);say(y,g,x+w-cw*(cells.length-i),cw,{ink:'ink',end:true})});
     const y1=y;y=say(y,f,x,nw,{units:[r],ink:'ink'});if(r.line.length){const g=captFlow(c,r.line,nw,px*.82,450,'sans',2);y=say(y+2,g,x,nw,{ink:'soft'})}y=Math.max(y,y1+px*1.34)+16}
    if(shown.length<rows.length||part.more){const f=captFlow(c,captTokens([[t('And more'),CAPT_SHOWN]]),w,px*.82,450,'sans',1);out.push({rule:1,x,y,w,say:!!ball});y=say(y+14,f,x,w,{ink:'soft'})+14}}
   y+=on?10:26;box.h=y-box.y}
  return {out,y,cut,feet,ball}};
 const room=on?H-CAPT_PAD+30:floor-least*.93;let best=null,k=1;
 for(k=tall?1.12:1;k>=CAPT_MIN-.001;k-=.03){best=make(k,tall?6:3,99);if(best.y<=room)break}
 if(best.y>room)for(let most=30;most>1;most--){best=make(CAPT_MIN,most<4?1:tall?4:2,most);if(best.y<=room)break}
 // What is left over makes him larger, and then stays above it all
 const him=on?least:Math.min(tall?860:700,(floor-best.y)/.93),left=Math.max(0,on?room-best.y:floor-him*.93-best.y),feet=on?best.feet+left*.6+6:floor-left*(tall?.45:.3),down=on?left*.6:feet-him*.93-best.y;
 for(const o of best.out)o.y+=down;
 const at={x:on?W-him-56:tall?50:18,y:feet-him*.97,w:him,h:him};
 return {W,H,size,s,bot,items:best.out,cut:best.cut,him:at,tall,on,tail:best.ball&&{x:at.x+him*.64,y:best.y+down}}}
// ---- the picture
const CAPT_SAY={him:'#1d1d1b',ink:'#1d1d1b',soft:'#6b6250',bar:'#1d1d1b',line:'#1d1d1b1f',chart:'#40366a'};
function captPaint(c,scene,dark){const {W,H,him,bot,tall,on,tail}=scene,ms=MS_THEME[dark?'dark':'light'],own=CAPT_THEME[dark?'dark':'light'],hits=[];
 const g=c.createLinearGradient(0,0,W*.4,H);g.addColorStop(0,ms.bg[0]);g.addColorStop(1,ms.bg[1]);c.fillStyle=g;c.fillRect(0,0,W,H);
 const mx=him.x+him.w/2,my=him.y+him.h/2,glow=c.createRadialGradient(mx,my,10,mx,my,him.w*.95);glow.addColorStop(0,ms.glow);glow.addColorStop(1,ms.glow.slice(0,7)+'00');c.fillStyle=glow;c.fillRect(0,0,W,H);
 if(on)msWordmark(c,CAPT_PAD,66,230,ms.ink);else msWordmark(c,W-CAPT_PAD-(tall?270:228),him.y+him.h*.97-(tall?60:54),tall?270:228,ms.ink);
 // He stands on something: a soft shade under his feet
 c.save();c.translate(mx-him.w*.03,him.y+him.h*.945);c.scale(1,.1);const sh=c.createRadialGradient(0,0,0,0,0,him.w*.42);sh.addColorStop(0,own.shade);sh.addColorStop(1,own.shade.slice(0,7)+'00');c.fillStyle=sh;c.fillRect(-him.w/2,-him.w/2,him.w,him.w);c.restore();
 const robot=()=>{c.imageSmoothingQuality='high';c.drawImage(bot,him.x,him.y,him.w,him.h)};if(on)robot();
 for(const o of scene.items){const th=o.say?CAPT_SAY:own;if(o.box){c.fillStyle=o.box==='say'?(dark?'#fbf6ea':'#ffffff'):own[o.box];c.beginPath();msRound(c,o.x,o.y,o.w,o.h,o.box==='say'?54:o.box==='you'?38:34);c.fill();continue}
  if(o.rule){c.fillStyle=th.line;c.fillRect(o.x,o.y,o.w,2);continue}
  if(o.bar){c.fillStyle=th.chart;c.beginPath();msRound(c,o.x,o.y,o.w,o.h,Math.min(10,o.w/3));c.fill();if(o.row.cells[0][0])hits.push({tok:o.row.cells[0][0],x:o.x,y:o.y-30,w:o.w,h:o.h+30});continue}
  const f=o.f;c.font=msFont(f.weight,f.px,f.fam);c.textBaseline='alphabetic';c.direction=f.rtl?'rtl':'ltr';c.textAlign=f.rtl?'right':'left';
  f.lines.forEach((l,n)=>{const from=o.end?o.x+o.w-l.w:o.x,base=o.y+n*f.step+f.px*(f.fam==='serif'?.9:1);
   for(const it of l.items){const x=f.rtl?o.x+o.w-it.x-it.w:from+it.x;
    if(it.tok?.hid){c.fillStyle=th.bar;c.beginPath();msRound(c,x+f.px*.04,base-f.px*.74,it.w-f.px*.08,f.px*.86,f.px*.2);c.fill()}
    else{c.fillStyle=o.ink==='ask'?ms.ink:th[o.ink];c.fillText(it.text,f.rtl?x+it.w:x,base)}
    if(it.tok&&(it.tok.hid||CAPT_LETTER.test(it.text))){const y=base-f.px*.9,z=hits.at(-1);if(z?.tok===it.tok&&z.y===y){const r=Math.max(z.x+z.w,x+it.w);z.x=Math.min(z.x,x);z.w=r-z.x}else hits.push({tok:it.tok,x,y,w:it.w,h:f.px*1.16})}}});
  if(o.units?.length)hits.push({units:o.units,y:o.y,h:f.step,x:o.x,w:o.w})}
 if(tail){c.fillStyle=dark?'#fbf6ea':'#ffffff';c.beginPath();c.moveTo(tail.x,tail.y-2);c.lineTo(tail.x-him.w*.02,tail.y+him.w*.15);c.lineTo(tail.x+him.w*.2,tail.y-2);c.fill()}
 if(!on)robot();
 return hits}
async function captDraw(s,size,dark){await Promise.all([document.fonts?.load(msFont(650,110,'serif')),document.fonts?.load(msFont(500,50,'sans')),document.fonts?.load(msFont(650,50,'sans'))]).catch(()=>{});
 const scene=captScene(s,size,await captPic(s.pose)),cv=document.createElement('canvas');cv.width=scene.W;cv.height=scene.H;return {cv,scene,hits:captPaint(cv.getContext('2d'),scene,dark)}}
// ---- the dialog
// The words are buttons over the picture, so they can be pressed, and with the keyboard too
const CAPT_X=raw('<svg viewBox="0 0 20 20" aria-hidden="true"><path d="m6 6 8 8M14 6l-8 8"/></svg>'),captPart=(x,of)=>(x/of*100).toFixed(2)+'%';
function captOver(){const d=$('#ms-share'),f=d.querySelector('.ms-frame'),{scene:{W,H,him,items,cut},hits}=capt.drawn,was=document.activeElement?.dataset?.capt,words=[...new Set(hits.filter(x=>x.tok).map(x=>x.tok))],lines=hits.filter(x=>x.units);
 capt.words=words;capt.out=lines.map(x=>x.units);let card=items.find(o=>o.box==='card');
 const at=(x,y,w,h)=>`left:${captPart(x,W)};top:${captPart(y,H)};width:${captPart(w,W)};height:${captPart(h,H)}`;
 const box=html`${hits.filter(x=>x.tok).map(x=>html`<button type="button" class="capt-word" data-capt="w${words.indexOf(x.tok)}" style="${at(x.x,x.y,x.w,x.h)}" aria-pressed="${x.tok.hid}" aria-label="${x.tok.hid?t('Hidden. Show it'):t('Hide “{}”',x.tok.text)}"></button>`)}
<button type="button" class="capt-bot" data-capt="bot" style="${at(him.x+him.w*.12,him.y+him.h*.2,him.w*.76,him.h*.72)}" aria-label="${t('Another pose')}" title="${t('Another pose')}"></button>
${lines.map((x,i)=>html`<button type="button" class="capt-x" data-capt="x${i}" style="left:${x.x<CAPT_PAD+1?0:captPart(x.x-CAPT_PAD,W)};top:${captPart(x.y+x.h/2,H)}" aria-label="${t('Take this line out')}" title="${t('Take this line out')}">${CAPT_X}</button>`)}${card&&capt.part.kind==='chart'?html`<button type="button" class="capt-x" data-capt="chart" style="left:0;top:${captPart(card.y+card.h/2,H)}" aria-label="${t('Take the chart out')}" title="${t('Take the chart out')}">${CAPT_X}</button>`:''}`;
 f.querySelector('.capt-over')?.remove();const over=document.createElement('div');over.className='capt-over';setHTML(over,box);f.append(over);if(was)over.querySelector(`[data-capt="${was}"]`)?.focus();
 const all=[...capt.lines.flatMap(l=>l.units),...(capt.part?[capt.part.title,...capt.part.rows]:[])];d.querySelector('[data-capt-back]').hidden=!all.some(u=>u.out);d.querySelector('.capt-cut').hidden=!(cut||capt.cut)}
const captAgain=()=>{msSay('');msPreview().catch(e=>{errCaught(e);msSay(e.message,true)})};
function captPress(e){const b=e.target.closest('[data-capt],[data-capt-back]');if(!b||!capt)return;const k=b.dataset.capt||'';
 if(b.hasAttribute('data-capt-back')){for(const u of [...capt.lines.flatMap(l=>l.units),...(capt.part?[capt.part.title,...capt.part.rows]:[])])u.out=false}
 else if(k==='bot')capt.pose=CAPT_POSES[(CAPT_POSES.indexOf(capt.pose)+1)%CAPT_POSES.length];
 else if(k==='chart')for(const u of [capt.part.title,...capt.part.rows])u.out=true;
 else if(k[0]==='x')for(const u of capt.out[+k.slice(1)])u.out=true;
 else{const w=capt.words[+k.slice(1)];if(w.hid&&w.was===CAPT_OTHERS&&!capt.told){if(!confirm(t('Someone else wrote this. Show it in the picture?')))return;capt.told=true}
  // Of what someone else wrote the names and numbers stay hidden, each to show by itself
  if(w.hid&&w.within){for(const l of [...capt.lines.flatMap(l=>l.units.map(u=>u.tok)),...(capt.part?.rows||[]).flatMap(r=>[r.name,r.line])]){const i=l.indexOf(w);if(i>=0)l.splice(i,1,...captTokens(w.within))}}else w.hid=!w.hid}
 captAgain()}
// A line that was deleted meanwhile, here or on another device, goes nowhere any more
const captGone=()=>{const there=[...mc.older,...mc.d.lines];if(capt.ids.every(id=>there.some(l=>l.id===id)))return false;$('#ms-share').close();toast(t('This message is gone.'),true);return true};
async function captOpen(id){try{const d=await sharePost('main_chat_capture',{id});await Promise.all([lazyPart('milestone'),lazyPart('msshare')]);const mine=capt={ids:d.ids,...captTake(d)};
  await msOpen({sizes:[['square',t('Square')],['tall',t('Tall')]],both:true,name:size=>'the-machine-chat'+(size==='tall'?'-tall':'')+'.png',alt:t('Preview'),gone:captGone,back:`[data-rx-event="c${id}"]`,
   draw:async size=>{const x=await captDraw(mine,size,msDark());mine.drawn=x;return x.cv},drawn:captOver,
   more:html`<p class="capt-check"><b>${t('Check it before you share.')}</b> ${t('Tap a word to hide or show it.')} <button type="button" data-capt-back hidden>${t('Put the lines back')}</button></p><p class="capt-cut" hidden>${t('It doesn’t all fit. Take lines out to choose what shows.')}</p>`});
  $('#ms-share').onclick=captPress}catch(e){errCaught(e);toast(e.message,true)}}
