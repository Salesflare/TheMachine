// The Inbox (machine/app/inbox.py, GET api/inbox): every conversation, newest first, one row per thread or chat, each
// with the to-do that came of it under it, if any (a link). Rows read as a chat app's list, the same on a phone and a
// computer: the photo with the source's one-color mark on its corner, who and the time, the subject or first words
// under them; a tap opens the conversation (openEvent). Paged as it scrolls (pager), so only the
// rows on screen are ever loaded. To do and Waiting filter open conversations by who owes a step. The channel picker
// and the Work or Personal sidebar narrow the list. Reply opens in the message viewer; Done and Snooze are in inbox-actions
// (and a finger's swipe, inbox-swipe.js).
// A lazy part (dashboard_parts.LAZY 'inbox'), loaded when the tab opens (shell-page-head.js).
const ib={show:'inbox',channel:'',channels:[]};
// what inbox-split.js and inbox-fresh.js find
const IB_IN={list:'#ib-list',item:'.ib-item',row:'.ib-row'};
// Waiting on me / on them: what the Machine judged is owed (an open to-do or promise), never who wrote last
const IB_EMPTY={inbox:'No open conversations.',all:'No conversations yet.',me:'Nothing waits on you.',them:'You’re not waiting on anyone.',snoozed:'No snoozed conversations.',done:'No completed conversations.'};
// Work or Personal: the sidebar's own filter (scopeFilter), as To-dos has it
const ibArea=()=>scopeFilter==='work'||scopeFilter==='personal'?scopeFilter:'';
const ibKey=()=>`inbox:${ib.show}:${ib.channel}:${ibArea()}`;
// today's as a time, older as a day ("3 Dec")
const ibAt=v=>{const d=new Date(v);return isNaN(d)?'':localDay(d)===localDay(new Date())?fmtHM(d):localeDate(d,DL,{day:'numeric',month:'short'})};
// Current work and promises, plus the outcome of a Salesflare email's own to-do. The waiting tabs only filter.
// A promise says who owes it, as the Promises list heads it ("You promised", "Sam promised"), what, and its date
const ibPromise=r=>html`<p class="ib-out"><b>${r.by==='me'?t('You promised'):t('{} promised',String(r.promiser||'').split(/\s+/)[0]||t('Unknown sender'))}</b> <a href="${promiseHref({id:r.promise})}" translate="no">${r.title}</a>${r.due?' · '+t('due {}',localeDate(new Date(r.due+'T12:00'),DL,{day:'numeric',month:'short'})):''}</p>`;
const ibOut=r=>{if(r.state==='promise'&&r.promise)return ibPromise(r);const w=r.todo&&({todo:'To-do',waiting:'Waiting on others'}[r.state]||
 (r.kind==='salesflare.email'&&{done:'Done',dismissed:'Not needed'}[r.state]));
 // no label on a title that starts with it
 const l=w&&t(w);return w?html`<p class="ib-out">${RegExp('^'+l.split(' ',2).join(' ')+'\\b','i').test(r.title)?'':html`<b>${l}</b> `}<a href="#card=${r.todo}" translate="no">${r.title}</a></p>`:''};
// The owner's own last word reads as theirs, as a chat app's list has it ("You: ..."). No Reply on the row: the row opens
// the conversation, its box there (as WhatsApp's and Gmail's lists)
function ibRow(r){const mail=r.channel==='email',who=(r.who&&sender(r.who))||t('Unknown sender'),said=ownEmo(r,chatEmoji(r.what))||(mail?t('(no subject)'):''),what=r.mine?htmlT('You: {}',said):said;
 return html`<div class="ib-item${r.unread?' ib-new':''}" data-ib-thread="${r.thread||r.id}"><button type="button" class="ib-row" data-ib-event="${r.id}"${r.reply?html` data-ib-reply`:html` data-ib-why="${r.why}"`}><span class="ib-src">${personPic({name:who,profile:{photo:r.pic}})}<span class="icon">${markIco(sourceMark(r.kind,r.account))}</span></span><b class="ib-who" translate="no">${who}</b><span class="ib-what" translate="no">${ibReceipt(r)}${what}</span><time class="ib-at">${ibAt(r.at)}</time></button>${ibOut(r)}${lazyIn('ibactions')?ibRowActions(r):''}</div>`}
function ibLoad(cursor){const key=ibKey(),q=new URLSearchParams({cursor,show:ib.show,channel:ib.channel,area:ibArea()});
 return request('api/inbox?'+q).then(r=>{if(ibKey()===key&&r.channels){const changed=String(ib.channels)!==String(r.channels);ib.channels=r.channels;ib.counts=r.counts;if(changed)ibBar();else for(const e of document.querySelectorAll('[data-ib-count]'))e.textContent=ib.counts?.[e.dataset.ibCount]??''}return r})}
// fresh: the tab opened again, so its rows load anew
function inboxView(fresh){const v=$('#conversations');if(!v)return;if(!lazyIn('ibactions'))return lazyRun('ibactions',()=>inboxView(fresh));if(fresh&&!self.ibSearching?.()){pagerDrop('inbox');if($('#ib-list'))$('#ib-list').dataset.key=''}const key=ibKey();
 if(!v.firstChild)ibMount(v);ibBar();
 if(self.ibSearching?.())return self.ibSearchFilter();
 const p=pager(key,ibLoad,ibRow);const list=$('#ib-list');
 // the sidebar's Work or Personal filter, when on, says so atop the rows as it does atop To-dos (scopeNote)
 if(list.dataset.key!==key){list.dataset.key=key;setHTML(list,html`${scopeNote(false)}${pagerSlot(key,t(IB_EMPTY[ib.show]))}`)}
 // wide: the list and the open one side by side; new messages come in on their own (inbox-fresh.js)
 pagerMount(list);if(!p.items.length&&p.next!=null&&!p.busy)pagerMore(key);
 lazyRun('ibsplit',()=>ibSplit());lazyRun('ibfresh',()=>ibFreshStart());for(const x of ['ibswipe','touch'])lazyPart(x).catch(errCaught)}
// A filter changed: the list starts over from the newest
function ibPick(k,v){if(ib[k]===v)return;ib[k]=v;if(!self.ibSearching?.())pagerDrop('inbox');inboxView()}
document.addEventListener('click',e=>{const n=e.target.closest('#ib-list .scope-note [data-scope]');if(n)scopeSet(n.dataset.scope);
 if(e.target.closest('[data-scope]'))setTimeout(()=>{if(!$('#conversations').hidden)inboxView()})});
// A row opened (here, and on the right by inbox-split.js): one that can be answered in the reply window
// (events-reply-window.js), a chat as its chat, an email as its thread with Reply under it, nothing out until Send;
// any other in the message viewer, a line where the box would be saying why (the row's why, machine/reply_target.py
// answer), gone as it closes
// (its phone's Back in first, as the reply window's: events-pushed.js)
function ibOpenRow(row,id=+row.dataset.ibEvent,reply='ibReply' in row.dataset){if(reply)return lazyRun('replywin',()=>openReply(id,0,1));if(!lazyIn('pushed'))return lazyRun('pushed',()=>ibOpenRow(row,id,0));
 const d=$('#email-dialog'),w=row.dataset.ibWhy;$('.ib-why')?.remove();ibHeader(d,id);openEvent(row.dataset.ibHit||''+id,row.querySelector('.ib-what').textContent);
 if(w){d.append(make('p',{class:'ib-why'},w));d.addEventListener('close',()=>$('.ib-why')?.remove(),{once:true})}}
document.addEventListener('click',e=>{const row=e.target.closest('#conversations [data-ib-event]');if(row)ibOpenRow(row)});
