// A lazy part (dashboard_parts.LAZY 'ownemoji'), loaded with the first message that has one: a Slack workspace's own
// emojis (":party-parrot:") as their pictures, in Chat, the Inbox and the message viewer with its reactions. What shows a message
// gives ownEmo (todos-chat-thread.js) the pictures of the names in it (o.emoji, machine/sources/slack_emoji.py: an address on
// this Machine, or the standard emoji it stands for). The name stays in the text, at no size, so a selection, a copy
// and a quote have it; the picture carries it for a screen reader and as its tooltip.
const emoBad=new Set(),emoWord=/[\p{L}\p{N}]/u,emoSaid=new Map();
const emoPic=(name,src,big)=>html`<span class="emo-own${big?' emo-big':''}" role="img" aria-label="${name}" title="${name}"><span class="emo-name">${name}</span><picture><source media="(prefers-reduced-motion:reduce)" srcset="${src}&still=1"><img src="${src}" alt="" decoding="async" draggable="false"></picture></span>`;
// The codes among a text's words as [text or {name, src}]: never one inside a word or a time (10:30:45), nor one nobody knows
function emoSplit(text,known){const out=[],re=/:([^\s:]{1,100})(?=:)/g;let at=0;
 for(let m;(m=re.exec(text));){const name=`:${m[1]}:`,end=m.index+name.length,a=text[m.index-1]||'',b=text[end]||'',v=Object.prototype.hasOwnProperty.call(known,m[1])&&known[m[1]];
  if(!v||emoBad.has(v)||emoWord.test(a)&&emoWord.test(b)||/^\d+$/.test(m[1])&&/\d/.test(a+b))continue;
  const pic=v.includes('/'),said=pic?'':chatEmoji(v);if(said[0]===':')continue;
  out.push(text.slice(at,m.index),pic?{name,src:v}:said);at=re.lastIndex=end}
 return at?[...out,text.slice(at)]:[text]}
// h (html`` or a text) with its codes as pictures; big: larger when it holds nothing but emojis
function emoPics(o,h,big){if(o.event_id)emoSaid.set(String(o.event_id),o.emoji);
 return htmlEdit(html`${h}`,c=>{
  for(const s of c.querySelectorAll('.emo-raw'))if(emoSplit(s.textContent,o.emoji).length>1)s.replaceWith(s.textContent);
  c.normalize();
  const nodes=[],walk=document.createTreeWalker(c,NodeFilter.SHOW_TEXT);
  for(let n;(n=walk.nextNode());)if(!n.parentElement?.closest('a,code,pre,.emo-own'))nodes.push([n,emoSplit(n.data,o.emoji)]);
  const left=nodes.flatMap(([,p])=>p).filter(x=>!x.src).join('');
  big=big&&!c.querySelector('a,code,pre')&&!/[^\p{Extended_Pictographic}\p{Emoji_Modifier}\u200d\ufe0f\s]/u.test(left);
  for(const [n,parts] of nodes)if(big||parts.length>1)n.replaceWith(htmlNodes(html`${parts.map(x=>x.src?emoPic(x.name,x.src,big):big&&x.trim()?html`<span class="emo-big">${x}</span>`:x)}`))})}
// A picture that doesn't come: its name again, here and when it is drawn anew
document.addEventListener('error',e=>{const s=e.target.closest?.('.emo-own');if(!s)return;emoBad.add(s.querySelector('img').getAttribute('src'));s.replaceWith(s.closest('[data-rx-badge],.rx-menu')?rxSays(s.textContent):s.textContent)},true);
// A reaction pressed here draws its badge again, and the menu has the owner's own ones (events-react-picker.js)
if(self.rxUpdate)emoReactions();else lazyPart('rx').then(emoReactions,()=>{});
function emoReactions(){const update=rxUpdate,show=rxShow,own=(b,el)=>{const emoji=emoSaid.get(b.dataset.rxEvent);if(emoji&&el)setHTML(el,emoPics({emoji},nodeHTML(...el.childNodes)))};
 rxUpdate=(b,data)=>{update(b,data);const badge=b.previousElementSibling;if(badge?.hasAttribute('data-rx-badge'))own(b,badge)};
 rxShow=(b,...more)=>{show(b,...more);for(const el of rxMenu.querySelectorAll('[data-emoji^=":"]'))own(b,el)}}
// What was drawn before this part was in (ownEmo)
const emoSweep=()=>{for(const s of document.querySelectorAll('[data-emo]')){const [emoji,big]=JSON.parse(s.dataset.emo);s.replaceWith(htmlNodes(emoPics({emoji},nodeHTML(...s.childNodes),big)))}};
emoSweep();for(const ms of [100,600,2500])setTimeout(emoSweep,ms);
