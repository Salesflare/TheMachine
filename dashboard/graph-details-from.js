// How do you know this? on a person's or organization's page (machine/people/detail_page.py): pressing a detail opens one line
// under it, "LinkedIn, December 12 · Also Google contacts · Before: Sales Lead, until November". All sources lists each
// one with its value and the message it was read in; Not right takes the value away for good, with Undo. One open at a time.
const knownDay=(d,o)=>/^\d{4}-\d\d-\d\d/.test(d||'')?localeDate(new Date(String(d).slice(0,10)+'T12:00'),DL,{month:'long',day:'numeric',...(String(d).slice(0,4)===String(new Date().getFullYear())?{}:{year:'numeric'}),...o}):'';
const knownValue=(field,v)=>{if(field==='phone')return phoneShown(v);const m=field==='birthday'&&/^(\d{4}|-)-(\d\d)-(\d\d)$/.exec(v);return m?bdayDate({year:m[1]==='-'?0:+m[1],month:+m[2],day:+m[3]}):v};
// A source with its day; what is counted or typed as you go has none that says much
const knownSaid=s=>s.at&&!['messages','address'].includes(s.source)?t('{}, {}',knownFrom(s.source),knownDay(s.at)):knownFrom(s.source);
function knownLine(a){const yes=a.sources.filter(s=>s.agrees),top=yes[0],also=[...new Set(yes.slice(1).map(s=>knownFrom(s.source)))].filter(x=>x!==knownFrom(top.source)),b=a.before[0];
 return [top?knownSaid(top):t('Source not kept'),also.length?t('Also {}',andList(also)):'',b?t('Before: {}',t('{}, until {}',knownValue(a.field,b.value),knownDay(b.until))):''].filter(Boolean).join(' · ')}
const knownRow=(field,s,shown)=>html`<li><span class="known-v">${knownValue(field,s.value)}</span> <small class="muted">${shown}${s.event_id?html` · <button type="button" class="link" data-quote-event="${s.event_id}">${t('Read')}</button>`:''}</small></li>`;
const knownList=a=>html`<ul class="known-all">${a.sources.map(s=>knownRow(a.field,s,knownSaid(s)))}${a.before.map(b=>knownRow(a.field,b,t('{}, until {}',knownFrom(b.source||'unknown'),knownDay(b.until))))}</ul>`;
function knownClose(){for(const x of document.querySelectorAll('.known-box'))x.remove();for(const b of document.querySelectorAll('[data-known][aria-expanded=true]'))b.setAttribute('aria-expanded','false')}
async function knownOpen(b){const was=b.getAttribute('aria-expanded')==='true';knownClose();if(was)return;b.setAttribute('aria-expanded','true');
 const {known:field,knownNode:node_id,knownValue:value}=b.dataset;let a;
 try{a=await graphPost('graph_detail',{node_id,field,...(value?{value}:{})})}catch(x){errCaught(x);b.setAttribute('aria-expanded','false');toast(x.message,true);return}
 if(!b.isConnected||b.getAttribute('aria-expanded')!=='true')return;
 const more=a.sources.length+a.before.length>1||a.sources.some(s=>s.event_id);
 const box=htmlNodes(html`<div class="known-box" role="status"><p><span>${knownLine(a)}</span><span class="known-acts">${more?html`<button type="button" class="link" data-known-all>${t('All sources')}</button>`:''}${a.can_say_not_right?html`<button type="button" class="link" data-known-wrong>${t('Not right')}</button>`:''}</span></p></div>`).firstElementChild;
 (b.closest('.name-row')||b.closest('.kv,p')||b).after(box);  /* under the whole head, so nothing in it moves */
 box.addEventListener('click',async e=>{const all=e.target.closest('[data-known-all]'),no=e.target.closest('[data-known-wrong]');
  if(all){all.remove();box.querySelector('p>span').remove();box.prepend(htmlNodes(knownList(a)).firstElementChild);return}if(!no)return;no.disabled=true;
  const args={node_id,field,value:value||a.value};
  try{await graphPost('graph_not_right',args);if(graphNode===node_id)await people(graphNode,true);toast(t('Taken away. It won’t come back here.'));
   const u=make('button',{type:'button'},t('Undo'));u.onclick=async()=>{u.disabled=true;try{await graphPost('graph_not_right',{...args,undo:true});$('#toast').classList.remove('show');if(graphNode===node_id)await people(graphNode,true)}catch(x){errCaught(x);u.disabled=false}};
   $('#toast').append(' ',u);toastFor(10000)}catch(x){errCaught(x);no.disabled=false;toast(x.message,true)}})}
// The Picture dialog's one line: who gave the picture
async function knownPicture(node){try{const a=await graphPost('graph_detail',{node_id:node,field:'picture'}),p=$('#crm-form [data-pic-known]');if(crm?.node!==node||!p||!a.sources.length)return;p.textContent=knownLine(a);p.hidden=false}catch{}}
