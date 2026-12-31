// A lazy part (dashboard_parts.LAZY 'conndata'): Disconnect's question, and Delete data for a connection that is disconnected or
// being disconnected (machine/app/connection_data.py). Disconnect keeps everything and stays the main choice; deleting says in
// numbers what goes and what stays first.
function cdDialog(){let d=$('#cd-dialog');if(d)return d;d=document.createElement('dialog');d.id='cd-dialog';d.setAttribute('aria-labelledby','cd-title');document.body.append(d);return d}
// The question; resolves to the button pressed ('ok', 'other') or '' (Close, Escape). One at a time: two rows tapped while this part
// loads ask twice, and the first is over then, so a yes is never about another connection than the one it names
let cdEnd;
function cdAsk({title,body,ok,danger,other,wait}){const d=cdDialog();cdEnd?.('');
 setHTML(d,html`<form method="dialog"><div class="snooze-heading"><h2 id="cd-title">${title}</h2><button aria-label="${t('Close')}" value="">×</button></div><div id="cd-body" aria-live="polite">${body}</div><div class="actions"><button class="${danger?'danger-solid':'primary'}" value="ok" id="cd-ok"${wait?html` disabled`:''}>${ok}</button>${other?html`<button class="link" value="other">${other}</button>`:html`<button value="">${t('Cancel')}</button>`}</div></form>`);
 return new Promise(done=>{cdEnd=done;d.returnValue='';d.onclose=()=>done(d.returnValue);if(!d.open)d.showModal();if(!wait)$('#cd-ok').focus()})}
const cdService=id=>(state.connectors||[]).find(c=>c.id===id)?.service,cdDocs=id=>(state.connectors||[]).some(c=>c.reconnect_account===id);
// What a plain Disconnect leaves. Obsidian's notes and Telegram's and Signal's own chat store go with it (docs/sources.md)
const cdStays=id=>cdDocs(id)?t('It stops syncing, its Google Docs too. What it already brought in stays.')
 :cdService(id)==='obsidian'?t('It stops syncing, and its notes go from your Machine. Your vault stays as it is.')
 :['telegram','signal'].includes(cdService(id))?t('It stops syncing, and its copy of your chats goes. Messages your Machine already read stay.')
 :t('It stops syncing. What it already brought in stays.');
// Hosted: a Google or Microsoft sign-in is for mail and calendar together, so the other goes too, and the question names it. The
// ones that end in no other way than the account page's until now (disconnect_with) send what was named (also): the cloud ends nothing else
const cdWith=id=>{const c=(state.connectors||[]).find(x=>x.id===id);return c?.disconnect_with&&state.manage_url?(state.connectors||[]).filter(x=>x.id!==id&&x.disconnect_with==='signin'&&c.disconnect_with==='signin'&&x.hosted_signin===c.hosted_signin&&(x.email||'').toLowerCase()===(c.email||'').toLowerCase()):null};
async function connDisconnect(b){const id=b.dataset.disconnect,name=b.dataset.name,and=cdWith(id),also=and?.map(c=>c.id);
 const said=await cdAsk({title:t('Disconnect {}?',name),body:and?.length?html`<p>${t('This stops too, as it’s the same sign-in: {}.',and.map(c=>service(c.service)).join(', '))}</p><p>${t('What they already brought in stays.')}</p>`:html`<p>${cdStays(id)}</p>`,ok:t('Disconnect'),other:!and?.length&&t('Disconnect and delete its data')});
 if(!said)return;if(said==='other')return connDeleteData(id,name,b,null,also);
 b.disabled=true;if('hosted' in b.dataset)return hostedDisconnect(b,also);
 try{connGone(await connectPost('connect_remove',{account:id}),t('Disconnected.'))}catch(err){errCaught(err);toast(err.message,true);b.disabled=false}}
async function hostedDisconnect(b,also){const id=b.dataset.disconnect;
 try{await request('/_machine/disconnect',{method:'POST',body:new URLSearchParams({account:id,...also&&{also:also.join()}})});for(const x of [id,...also||[]])disconnecting.set(x,Date.now()+5*60000);
  toast('Disconnecting. This takes a minute or two.');connectList=null;b.textContent=t('Disconnecting…');for(const wait of [20000,60000,120000])setTimeout(refresh,wait);return true}
 catch(err){errCaught(err);if(also&&(err.status===404||err.field==='account_page')){b.disabled=false;return connAccount(id,err)}toast(err.message==='unknown'?'Your account doesn’t know this connection yet. Try again in a few minutes.':err.message,true);b.disabled=false}}
// An account from before it could end these from here (404), or one that would stop something else than was named: its page
async function connAccount(id,err){const c=(state.connectors||[]).find(x=>x.id===id);if(!c?.account_page)return toast(err.message,true);
 if(await cdAsk({title:t('Disconnect {}?',connTitle(c)),body:html`<p>${err.field?err.message+' ':''}${t('You can disconnect it on your account page.')}</p>`,ok:t('Open your account ↗')}))window.open(c.account_page,'_blank','noopener')}
function connGone(r,said){if(r.restarting)restartSoon();toast(r.live===false&&!r.restarting?t('Disconnected. Restart the service to stop syncing it.'):r.restarting?t('Disconnected. Restarting…'):said);connectList=null;setTimeout(refresh,r.restarting?8000:500)}
// A count in the reader's own digits; t picks the plural by the number itself, and is written out so its forms are found for the catalogs
const cdN=(said,n)=>said.replace(n,n.toLocaleString(DL));
const cdWhat=(n,name,{phone,docs})=>html`${n.messages||n.todos||n.learned?html`<p>${t('What {} brought in goes from your Machine:',name)}</p><ul>${n.messages?html`<li>${cdN(t(['{} message','{} messages'],n.messages),n.messages)}</li>`:''}${n.todos?html`<li>${cdN(t(['{} to-do made only from it, with its drafts and files','{} to-dos made only from it, with their drafts and files'],n.todos),n.todos)}</li>`:''}${n.learned?html`<li>${cdN(t(['{} thing learned from those','{} things learned from those'],n.learned),n.learned)}</li>`:''}<li>${t('What search and people’s pages know only from it')}</li></ul>`:html`<p>${t('Nothing {} brought in is left here, only its settings.',name)}</p>`}${n.kept?html`<p>${cdN(t(['{} to-do also rests on something else. Its title and the files you added stay, its text, draft and results go.','{} to-dos also rest on something else. Their titles and the files you added stay, their text, drafts and results go.'],n.kept),n.kept)}</p>`:''}${docs?html`<p>${t('Its Google Docs stop syncing too. What they brought in stays.')}</p>`:''}<p class="muted">${t('Nothing changes in the account itself.')} ${t('A safety copy stays on your Machine for 7 days, then goes too.')} ${t('Restoring an older backup takes it out again, once tonight’s backup is made.')} ${t('Connect it again and it reads the last days again.')}${phone?' '+t('If WhatsApp still lists your Machine, remove it under Linked devices on your phone.'):''}</p>`;
// b: the Disconnect button of one that is still connected. A count that comes in after its window closed is dropped: the next window is another connection's
let cdTurn=0;
async function connDeleteData(id,name,b,mark,also){const more={phone:mark==='whatsapp'||cdService(id)==='whatsapp',docs:!!b&&cdDocs(id)},turn=++cdTurn;
 const answer=cdAsk({title:t('Delete data?'),body:html`<p class="muted">${t('Counting…')}</p>`,ok:b?t('Disconnect and delete'):t('Delete data'),danger:true,wait:true});
 connectPost('connection_data',{account:id}).then(n=>{if(turn!==cdTurn)return;setHTML($('#cd-body'),cdWhat(n,name,more));$('#cd-ok').disabled=false}).catch(err=>{errCaught(err);if(turn===cdTurn)setHTML($('#cd-body'),html`<p role="alert">${err.message}</p>`)});
 const said=await answer;if(turn===cdTurn)cdTurn++;if(said!=='ok')return;
 const hosted=!!b&&'hosted' in b.dataset;if(b)b.disabled=true;
 // The control plane ends the sign-in first; the Machine hears of the deleting only after its yes, so a no leaves nothing behind
 if(hosted&&!await hostedDisconnect(b,also))return;
 try{const r=await connectPost('connection_delete_data',{account:id,...(hosted?{hosted}:{})});connGone(r,t('Deleting its data. This can take a while.'))}
 catch(err){errCaught(err);toast(err.message,true);if(b)b.disabled=false}}
