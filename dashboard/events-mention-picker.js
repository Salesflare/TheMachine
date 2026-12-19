// "@" in a WhatsApp group's box, as WhatsApp has it (a lazy part, dashboard_parts.LAZY 'mention'): a small list of the
// group's members (message_reply's 'mention', or message_mentions for a to-do's draft), filtered as more is typed;
// arrows and Enter or Tab pick, a click picks, Escape closes. A picked member is "@Name" in the text, marked under it,
// and Backspace takes the whole of it. Any "@Name" of a member, the AI's too, is one: Send tags them
// (whatsapp_send.mention_wire). Nothing goes out without Send.
let atOff=null;
const atNames=s=>s.mention?Promise.resolve(s.mention):(s.mentionAsk??=sharePost('message_mentions',{account_id:s.account_id,chat_id:s.chat_id})
 .then(r=>s.mention=r.names||[],()=>[]));
const atRe=names=>names.length?new RegExp('(?<![\\p{L}\\p{N}_@])@('+[...names].sort((a,b)=>b.length-a.length).map(n=>n.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|')+')(?![\\p{L}\\p{N}_])','gu'):null;
// the send dialog's box (editSend): a to-do's draft opens in it, its mentions marked
function mentionEdit(s){atNames(s).then(names=>{const d=$('#send-dialog');if(sendDraft===s&&d.open&&!$('#send-editor').hidden&&names.length)mentionOn($('#send-body'),names,d,s.compose&&$('#send-body-label').parentElement)})}
// pill: a chat's rounded box around the label (replyChat), when the reply window has one
function mentionOn(text,names,d,pill){atOff?.();
 const id='wa-at-list',menu=make('div',{class:'wa-at-menu',id,role:'listbox','aria-label':t('Group members'),popover:'manual'}),
  ink=make('div',{class:'wa-at-ink','aria-hidden':'true'}),re=atRe(names),undo=[];
 let shown=[],at=0,start=-1;
 const on=(el,ev,fn,o)=>{el.addEventListener(ev,fn,o);undo.push(()=>el.removeEventListener(ev,fn,o))};
 text.after(ink);text.classList.add('wa-at-box');text.setAttribute('aria-autocomplete','list');text.setAttribute('aria-controls',id);text.setAttribute('aria-expanded','false');
 // the marks: a copy of the text in the box's own type and place, clear but for each mention's tint
 const fit=()=>{const c=getComputedStyle(text);
  for(const k of ['fontFamily','fontSize','fontWeight','fontStyle','fontStretch','fontVariant','fontFeatureSettings','fontVariationSettings',
   'fontKerning','fontOpticalSizing','textRendering','direction','letterSpacing','wordSpacing','lineHeight','textIndent','tabSize','paddingTop','paddingRight','paddingBottom','paddingLeft',
   'borderTopWidth','borderRightWidth','borderBottomWidth','borderLeftWidth','borderRadius','boxSizing','textTransform'])ink.style[k]=c[k];
  // its scrollbar's room
  const bar=text.offsetWidth-text.clientWidth-parseFloat(c.borderLeftWidth)-parseFloat(c.borderRightWidth);
  Object.assign(ink.style,{top:text.offsetTop+'px',left:text.offsetLeft+'px',width:text.offsetWidth+'px',height:text.offsetHeight+'px',
   paddingRight:parseFloat(c.paddingRight)+Math.max(0,bar)+'px'});ink.scrollTop=text.scrollTop};
 const tokens=()=>re?[...text.value.matchAll(re)].map(m=>[m.index,m.index+m[0].length]):[];
 const draw=()=>{const v=text.value;let last=0;const out=[];
  for(const [a,b] of tokens()){out.push(v.slice(last,a),make('mark',{},v.slice(a,b)));last=b}
  ink.replaceChildren(...out,v.slice(last)+'\n');fit()};
 const close=()=>{if(start<0&&!menu.isConnected)return;start=-1;shown=[];menu.remove();text.setAttribute('aria-expanded','false');text.removeAttribute('aria-activedescendant')};
 // where the "@" is drawn: its place in the copy
 const spot=()=>{let n=start;for(const x of ink.childNodes){const s=x.textContent;if(n<s.length){const g=document.createRange(),node=x.nodeType===3?x:x.firstChild;
  g.setStart(node,n);g.setEnd(node,n+1);return g.getBoundingClientRect()}n-=s.length}return null};
 // a chat's pill: over all of it, as WhatsApp has it; a to-do's tall box: under the line with the "@" (over it when the screen ends first)
 const place=()=>{const r=(pill||text).getBoundingClientRect(),c=!pill&&spot(),h=menu.offsetHeight,
  w=Math.min(pill?Math.max(r.width,220):280,340,innerWidth-16),x=c?c.left-14:r.left,left=Math.max(8,Math.min(x,Math.min(r.right-(pill?0:6),innerWidth-8)-w)),
  [top,bottom]=c?[c.bottom+6,c.top-6]:[r.bottom+6,r.top-6],up=c?top+h>innerHeight-8&&bottom-h>=8:r.top-8>=Math.min(h,140);
  Object.assign(menu.style,{width:w+'px',left:left+'px',top:up?'auto':Math.round(top)+'px',bottom:up?Math.round(innerHeight-bottom)+'px':'auto'})};
 const mark=()=>{[...menu.children].forEach((o,i)=>o.setAttribute('aria-selected',i===at));const o=menu.children[at];
  if(o){text.setAttribute('aria-activedescendant',o.id);o.scrollIntoView({block:'nearest'})}};
 const find=()=>{const c=text.selectionStart;if(c!==text.selectionEnd)return close();
  const m=/(?:^|[^\p{L}\p{N}_@])@([^\n@]{0,40})$/u.exec(text.value.slice(0,c)),q=m?.[1].toLocaleLowerCase();
  // inside a picked one
  if(m&&tokens().some(([a,b])=>c-m[1].length-1>=a&&c<=b))return close();
  const hits=m?names.filter(n=>{const l=n.toLocaleLowerCase();return l.startsWith(q)||!q.includes(' ')&&l.split(/\s+/).some(w=>w.startsWith(q))}).slice(0,50):[];
  if(!hits.length)return close();
  start=c-m[1].length-1;if(hits.join('\n')!==shown.join('\n')){shown=hits;at=0;
   menu.replaceChildren(...hits.map((n,i)=>{const o=make('div',{class:'wa-at-option',role:'option',id:id+'-'+i,'aria-selected':'false','data-at':n});
    setHTML(o,html`${personPic({name:n})}<span translate="no">${n}</span>`);return o}))}
  if(!menu.isConnected){(text.closest('dialog')||document.body).append(menu);menu.showPopover?.();text.setAttribute('aria-expanded','true')}
  place();mark()};
 const pick=n=>{const c=text.selectionStart,s=start;close();text.focus();text.setSelectionRange(s,c);
  if(!document.execCommand('insertText',false,'@'+n+' '))text.setRangeText('@'+n+' ',s,c,'end');text.dispatchEvent(new Event('input',{bubbles:true}))};
 // first of all keys (the window's, as it captures): the Inbox's Escape and the box's Enter wait while the list is open
 on(window,'keydown',e=>{if(e.target!==text)return;
  if(start>=0&&shown.length){
   if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();at=(at+(e.key==='ArrowDown'?1:shown.length-1))%shown.length;mark();return}
   if((e.key==='Enter'||e.key==='Tab')&&!e.shiftKey&&!e.isComposing){e.preventDefault();e.stopImmediatePropagation();pick(shown[at]);return}
   if(e.key==='Escape'){e.preventDefault();e.stopImmediatePropagation();close();return}}
  if((e.key==='Backspace'||e.key==='Delete')&&text.selectionStart===text.selectionEnd&&!e.isComposing){const c=text.selectionStart,
   hit=tokens().find(([a,b])=>e.key==='Backspace'?c>a&&c<=b:c>=a&&c<b);
   if(hit){e.preventDefault();text.setSelectionRange(...hit);if(!document.execCommand('delete'))text.setRangeText('',...hit,'end');text.dispatchEvent(new Event('input',{bubbles:true}))}}},{capture:true});
 on(text,'input',()=>{draw();find()});on(text,'click',find);on(text,'focus',fit);on(text,'scroll',()=>{ink.scrollTop=text.scrollTop});
 on(text,'keyup',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'||e.key==='Home'||e.key==='End')find()});
 on(text,'blur',()=>setTimeout(()=>{if(document.activeElement!==text)close()},150));
 on(menu,'pointerdown',e=>e.preventDefault());on(menu,'click',e=>{const o=e.target.closest('[data-at]');if(o)pick(o.dataset.at)});
 on(window,'resize',()=>{fit();if(start>=0)place()});
 const seen=new ResizeObserver(fit);seen.observe(text);undo.push(()=>seen.disconnect());
 const off=atOff=()=>{if(atOff!==off)return;atOff=null;close();for(const f of undo)f();ink.remove();text.classList.remove('wa-at-box');
  for(const a of ['aria-autocomplete','aria-controls','aria-expanded','aria-activedescendant'])text.removeAttribute(a)};
 d?.addEventListener('close',off,{once:true});draw();return off}
