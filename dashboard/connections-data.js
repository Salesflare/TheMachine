// A lazy part (dashboard_parts.LAZY 'conndata'): Disconnect's question, and Delete data for a connection that is disconnected or
// being disconnected (machine/app/connection_data.py). Disconnect keeps everything and stays the main choice; deleting says in
// numbers what goes and what stays first.
function cdDialog(){let d=$('#cd-dialog');if(d)return d;d=document.createElement('dialog');d.id='cd-dialog';d.setAttribute('aria-labelledby','cd-title');document.body.append(d);return d}
// The question; resolves to the button pressed ('ok', 'other') or '' (Close, Escape). body: a promise may fill it in later (cdFill)
function cdAsk({title,body,ok,danger,other,wait}){const d=cdDialog();
 setHTML(d,html`<form method="dialog"><div class="snooze-heading"><h2 id="cd-title">${title}</h2><button aria-label="${t('Close')}" value="">×</button></div><div id="cd-body" aria-live="polite">${body}</div><div class="actions"><button class="${danger?'danger-solid':'primary'}" value="ok" id="cd-ok"${wait?html` disabled`:''}>${ok}</button>${other?html`<button class="link" value="other">${other}</button>`:html`<button value="">${t('Cancel')}</button>`}</div></form>`);
 return new Promise(done=>{d.returnValue='';d.addEventListener('close',()=>done(d.returnValue),{once:true});if(!d.open)d.showModal();if(!wait)$('#cd-ok').focus()})}
async function connDisconnect(b){const id=b.dataset.disconnect,name=b.dataset.name,docs=state.connectors.some(c=>c.reconnect_account===id);
 const said=await cdAsk({title:t('Disconnect {}?',name),body:html`<p>${docs?t('It stops syncing, its Google Docs too. What it already brought in stays.'):t('It stops syncing. What it already brought in stays.')}</p>`,ok:t('Disconnect'),other:t('Disconnect and delete its data')});
 if(!said)return;if(said==='other')return connDeleteData(id,name,b);
 b.disabled=true;if('hosted' in b.dataset)return hostedDisconnect(b);
 try{connGone(await connectPost('connect_remove',{account:id}),t('Disconnected.'))}catch(err){errCaught(err);toast(err.message,true);b.disabled=false}}
function connGone(r,said){if(r.restarting)restartSoon();toast(r.live===false&&!r.restarting?t('Disconnected. Restart the service to stop syncing it.'):r.restarting?t('Disconnected. Restarting…'):said);connectList=null;setTimeout(refresh,r.restarting?8000:500)}
// A count in the reader's own digits; t picks the plural by the number itself
const cdN=(forms,n)=>t(forms,n).replace(n,n.toLocaleString(DL));
const cdWhat=(n,name,phone)=>html`${n.messages||n.todos||n.learned?html`<p>${t('What {} brought in goes from your Machine:',name)}</p><ul>${n.messages?html`<li>${cdN(['{} message','{} messages'],n.messages)}</li>`:''}${n.todos?html`<li>${cdN(['{} to-do made only from it, with its drafts and files','{} to-dos made only from it, with their drafts and files'],n.todos)}</li>`:''}${n.learned?html`<li>${cdN(['{} thing learned from those','{} things learned from those'],n.learned)}</li>`:''}<li>${t('What search and people’s pages know only from it')}</li></ul>`:html`<p>${t('Nothing {} brought in is left here, only its settings.',name)}</p>`}${n.kept?html`<p>${cdN(['{} to-do also rests on something else. It stays, without what came from here.','{} to-dos also rest on something else. They stay, without what came from here.'],n.kept)}</p>`:''}<p class="muted">${t('Nothing changes in the account itself.')} ${t('A safety copy stays on your Machine for 7 days, then goes too.')}${phone?' '+t('If WhatsApp still lists your Machine, remove it under Linked devices on your phone.'):''}</p>`;
// b: the Disconnect button of one that is still connected
async function connDeleteData(id,name,b,mark){const phone=mark==='whatsapp'||(state.connectors||[]).some(c=>c.id===id&&c.service==='whatsapp');
 const answer=cdAsk({title:t('Delete data?'),body:html`<p class="muted">${t('Counting…')}</p>`,ok:b?t('Disconnect and delete'):t('Delete data'),danger:true,wait:true});
 connectPost('connection_data',{account:id}).then(n=>{setHTML($('#cd-body'),cdWhat(n,name,phone));$('#cd-ok').disabled=false}).catch(err=>{errCaught(err);setHTML($('#cd-body'),html`<p role="alert">${err.message}</p>`)});
 if(await answer!=='ok')return;
 const hosted=!!b&&'hosted' in b.dataset;if(b)b.disabled=true;
 // The control plane ends the sign-in first; the Machine hears of the deleting only after its yes, so a no leaves nothing behind
 if(hosted&&!await hostedDisconnect(b))return;
 try{const r=await connectPost('connection_delete_data',{account:id,...(hosted?{hosted}:{})});connGone(r,t('Deleting its data. This can take a while.'))}
 catch(err){errCaught(err);toast(err.message,true);if(b)b.disabled=false}}
