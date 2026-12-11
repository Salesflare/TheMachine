// The Inbox (machine/app/inbox.py, GET api/inbox): every conversation, newest first, one row per thread or chat, each
// with the to-do that came of it under it, if any (a link). Rows read as a chat app's list, the same on a phone and a
// computer: the photo with the source's one-color mark on its corner, who and the time, the subject or first words
// under them; a tap opens the conversation (openEvent). Paged as it scrolls (pager), so only the
// rows on screen are ever loaded. Filters: Waiting on me / Waiting on them, a channel; Work or Personal is the sidebar's.
// Reply is the only action, the message viewer's (a reply window), on every row a send can answer: Follow up when the
// owner wrote last.
// A lazy part (dashboard_parts.LAZY 'inbox'), loaded when the tab opens (shell-page-head.js).
const ib={show:'all',channel:'',channels:[]};
// what inbox-split.js and inbox-fresh.js find
const IB_IN={list:'#ib-list',item:'.ib-item',row:'.ib-row'};
const IB_SHOW=[['all','All'],['me','Waiting on me'],['them','Waiting on them']];
// Waiting on me / on them: what the Machine judged is owed (an open to-do or promise), never who wrote last
const IB_EMPTY={all:'No conversations yet.',me:'Nothing waits on you.',them:'You’re not waiting on anyone.'};
// Work or Personal: the sidebar's own filter (scopeFilter), as To-dos has it
const ibArea=()=>scopeFilter==='work'||scopeFilter==='personal'?scopeFilter:'';
const ibKey=()=>`inbox:${ib.show}:${ib.channel}:${ibArea()}`;
// today's as a time, older as a day ("3 Dec")
const ibAt=v=>{const d=new Date(v);return isNaN(d)?'':localDay(d)===localDay(new Date())?fmtHM(d):localeDate(d,DL,{day:'numeric',month:'short'})};
const ibTodo=(word,r)=>html`<b>${t(word)}</b> <a href="#card=${r.todo}" translate="no">${r.title}</a>`;
// Under the row only a current to-do or promise; the waiting tabs only filter
// The same in every tab: Waiting on me / on them only filter, their rows read as All's
const ibOut=r=>{const w={todo:'To-do',waiting:'Waiting on others'}[r.state];
 return w&&r.todo?html`<p class="ib-out"><span>${ibTodo(w,r)}</span></p>`:r.state==='promise'?html`<p class="ib-out"><b>${t('Promise')}</b></p>`:''};
// The owner's own last word reads as theirs, as a chat app's list has it ("You: ..."). No Reply on the row: the row opens
// the conversation, its box there (as WhatsApp's and Gmail's lists)
function ibRow(r){const mail=r.channel==='email',who=(r.who&&sender(r.who))||t('Unknown sender'),said=chatEmoji(r.what)||(mail?t('(no subject)'):''),what=r.mine?t('You: {}',said):said;
 return html`<div class="ib-item" data-ib-thread="${r.thread||r.id}"><button type="button" class="ib-row" data-ib-event="${r.id}"${r.reply?html` data-ib-reply`:html` data-ib-why="${r.why}"`}><span class="ib-src">${personPic({name:who,profile:{photo:r.pic}})}<span class="icon">${markIco(sourceMark(r.kind,r.account))}</span></span><b class="ib-who" translate="no">${who}</b><span class="ib-what" translate="no">${ibReceipt(r)}${what}</span><time class="ib-at">${ibAt(r.at)}</time></button>${ibOut(r)}</div>`}
function ibLoad(cursor){const q=new URLSearchParams({cursor,show:ib.show,channel:ib.channel,area:ibArea()});
 return request('api/inbox?'+q).then(r=>{if(r.channels){const had=ib.channels.length;ib.channels=r.channels;if(!had&&r.channels.length>1)ibBar()}return r})}
function ibBar(){const bar=$('#ib-bar');if(!bar)return;
 setHTML(bar,html`<div class="scope-filter" role="group" aria-label="${t('Show')}">${IB_SHOW.map(([v,label])=>html`<button type="button" data-ib-show="${v}" aria-pressed="${ib.show===v}">${t(label)}</button>`)}</div>${ib.channels.length>1?html`<select class="ib-channel" aria-label="${t('Channel')}"><option value="">${t('All channels')}</option>${ib.channels.map(([v,name])=>html`<option value="${v}"${ib.channel===v?html` selected`:''}>${name}</option>`)}</select>`:''}`)}
// fresh: the tab opened again, so its rows load anew
function inboxView(fresh){const v=$('#conversations');if(!v)return;if(fresh)pagerDrop('inbox');const key=ibKey();
 if(!v.firstChild)setHTML(v,html`<div class="ib-bar" id="ib-bar"></div><div id="ib-list"></div>`);ibBar();
 const p=pager(key,ibLoad,ibRow);const list=$('#ib-list');
 if(list.dataset.key!==key){list.dataset.key=key;setHTML(list,pagerSlot(key,t(IB_EMPTY[ib.show]),'ib-list'))}
 // wide: the list and the open one side by side; new messages come in on their own (inbox-fresh.js)
 pagerMount(list);if(!p.items.length&&p.next!=null&&!p.busy)pagerMore(key);
 lazyRun('ibsplit',()=>ibSplit());lazyRun('ibfresh',()=>ibFreshStart())}
// A filter changed: the list starts over from the newest
function ibPick(k,v){if(ib[k]===v)return;ib[k]=v;pagerDrop('inbox');inboxView()}
document.addEventListener('click',e=>{const b=e.target.closest('#conversations [data-ib-show]');if(b)ibPick('show',b.dataset.ibShow);
 if(e.target.closest('[data-scope]'))setTimeout(()=>{if(!$('#conversations').hidden)inboxView()})});
document.addEventListener('change',e=>{if(e.target.matches('#conversations .ib-channel'))ibPick('channel',e.target.value)});
// A row opened (here, and on the right by inbox-split.js): one that can be answered in the reply window
// (events-reply-window.js), a chat as its chat, an email as its thread with Reply under it, nothing out until Send;
// any other in the message viewer, a line where the box would be saying why (the row's why, machine/reply_target.py
// answer), gone as it closes
function ibOpenRow(row,id=+row.dataset.ibEvent,reply='ibReply' in row.dataset){if(reply)return lazyRun('replywin',()=>openReply(id,0,1));
 const d=$('#email-dialog'),w=row.dataset.ibWhy;$('.ib-why')?.remove();openEvent(''+id,row.querySelector('.ib-what').textContent);
 if(w){d.append(make('p',{class:'ib-why'},w));d.addEventListener('close',()=>$('.ib-why')?.remove(),{once:true})}}
document.addEventListener('click',e=>{const row=e.target.closest('#conversations [data-ib-event]');if(row)ibOpenRow(row)});
// m-ib while the Inbox's list shows: the page's footer drops its line there (a page mark, shell-core.js pageMarks)
PAGE_MARKS.push(['m-ib','#conversations:not([hidden]) #ib-list']);pageMarks();
