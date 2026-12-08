// The Inbox (machine/app/inbox.py, GET api/inbox): every conversation, newest first, one row per thread or chat, each
// with what came of it: its to-do (a link), Answered, Waiting on them for N days, or No action and the check's reason.
// Rows read like the Last check's (todos-mail-check.js): the source's one-color mark, who, the subject or first words,
// the time; a tap opens the newest message in the message viewer (openEvent). Paged as it scrolls (pager), so only the
// rows on screen are ever loaded. Filters: Waiting on me / Waiting on them, a channel; Work or Personal is the sidebar's.
// Reply is the only action: a to-do to answer the message, with it attached (card_new), opened at once.
// A lazy part (dashboard_parts.LAZY 'inbox'), loaded when the tab opens (shell-page-head.js).
const ib={show:'all',channel:'',channels:[]};
const IB_SHOW=[['all','All'],['me','Waiting on me'],['them','Waiting on them']];
// Work or Personal: the sidebar's own filter (scopeFilter), as To-dos has it
const ibArea=()=>scopeFilter==='work'||scopeFilter==='personal'?scopeFilter:'';
const ibKey=()=>`inbox:${ib.show}:${ib.channel}:${ibArea()}`;
// today's as a time, older as a day ("3 Dec")
const ibAt=v=>{const d=new Date(v);return isNaN(d)?'':localDay(d)===localDay(new Date())?fmtHM(d):localeDate(d,DL,{day:'numeric',month:'short'})};
const ibTodo=(word,r)=>html`<b>${t(word)}</b> <a href="#card=${r.todo}" translate="no">${r.title}</a>`;
function ibOutcome(r){
 return r.state==='todo'?ibTodo('To-do',r):r.state==='done'?ibTodo('Done',r):r.state==='dismissed'?ibTodo('Not needed',r):r.state==='answered'?t('Answered'):
  r.state==='them'?t(['Waiting on them · {} day','Waiting on them · {} days'],r.days):r.state==='unchecked'?t('Not checked'):r.why?html`${t('No action')} · <span translate="no">${r.why}</span>`:t('No action')}
function ibRow(r){const mail=r.channel==='email',who=(r.who&&sender(r.who))||t('Unknown sender'),what=r.what||(mail?t('(no subject)'):'');
 return html`<div class="ib-item"><button type="button" class="ib-row" data-ib-event="${r.id}"><span class="ib-src"><span class="icon">${markIco(sourceMark(r.kind,r.account))}</span></span><b class="ib-who" translate="no">${who}</b><span class="ib-what" translate="no">${what}</span><time class="ib-at">${ibAt(r.at)}</time></button><p class="ib-out${r.state==='todo'||r.state==='them'?' ib-strong':''}"><span>${ibOutcome(r)}</span>${r.reply?html`<button type="button" class="ghost ib-reply" data-ib-reply="${r.id}" data-ib-who="${r.who||''}">${t('Reply')}</button>`:''}</p></div>`}
function ibLoad(cursor){const q=new URLSearchParams({cursor,show:ib.show,channel:ib.channel,area:ibArea()});
 return request('api/inbox?'+q).then(r=>{if(r.channels){const had=ib.channels.length;ib.channels=r.channels;if(!had&&r.channels.length>1)ibBar()}return r})}
function ibBar(){const bar=$('#ib-bar');if(!bar)return;
 setHTML(bar,html`<div class="scope-filter" role="group" aria-label="${t('Show')}">${IB_SHOW.map(([v,label])=>html`<button type="button" data-ib-show="${v}" aria-pressed="${ib.show===v}">${t(label)}</button>`)}</div>${ib.channels.length>1?html`<select class="ib-channel" aria-label="${t('Channel')}"><option value="">${t('All channels')}</option>${ib.channels.map(([v,name])=>html`<option value="${v}"${ib.channel===v?html` selected`:''}>${name}</option>`)}</select>`:''}`)}
// fresh: the tab opened again, so its rows load anew
function inboxView(fresh){const v=$('#conversations');if(!v)return;if(fresh)pagerDrop('inbox');const key=ibKey();
 if(!v.firstChild)setHTML(v,html`<div class="ib-bar" id="ib-bar"></div><div id="ib-list"></div>`);ibBar();
 const p=pager(key,ibLoad,ibRow);const list=$('#ib-list');
 if(list.dataset.key!==key){list.dataset.key=key;setHTML(list,pagerSlot(key,t(ib.show==='all'?'No conversations yet.':'No one waiting.'),'ib-list'))}
 pagerMount(list);if(!p.items.length&&p.next!=null&&!p.busy)pagerMore(key)}
// A filter changed: the list starts over from the newest
function ibPick(k,v){if(ib[k]===v)return;ib[k]=v;pagerDrop('inbox');inboxView()}
document.addEventListener('click',e=>{const b=e.target.closest('#conversations [data-ib-show]');if(b)ibPick('show',b.dataset.ibShow);
 if(e.target.closest('[data-scope]'))setTimeout(()=>{if(!$('#conversations').hidden)inboxView()})});
document.addEventListener('change',e=>{if(e.target.matches('#conversations .ib-channel'))ibPick('channel',e.target.value)});
document.addEventListener('click',e=>{const row=e.target.closest('#conversations [data-ib-event]');if(row)openEvent(row.dataset.ibEvent,row.querySelector('.ib-what')?.textContent.trim()||'')});
// Reply: a to-do to answer it, the message attached, as New to-do makes one; the check fills in the reply to send
document.addEventListener('click',async e=>{const b=e.target.closest('#conversations [data-ib-reply]');if(!b)return;b.disabled=true;
 try{const who=b.dataset.ibWho,made=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action:'card_new',args:{text:who?t('Reply to {}',sender(who)):t('Reply'),scope:null,due:null,due_at:null,about:[],attach:[+b.dataset.ibReply]}})});
  pagerDrop('inbox');showTab('inbox');history.replaceState(null,'',location.pathname+location.search+'#card='+made.id);await refresh()}
 catch(err){errCaught(err);toast(err.message||t('Couldn’t add the to-do'),true);b.disabled=false}});
