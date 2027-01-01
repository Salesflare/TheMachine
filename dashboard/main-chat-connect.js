// A lazy part (dashboard_parts.LAZY 'askconn'): what to connect, under an answer in Chat that needs it (machine/app/ask_connect.py): one or two equal
// buttons and Not now, a line while its first messages come in, and one link once they said not now. Connect and Reconnect are Connections' own.
const acButton=(o,cls)=>{const c=o.do==='reconnect'&&(state.connectors||[]).find(c=>c.id===o.account),words=o.do==='reconnect'?t('Reconnect {}',o.label):o.do==='on'?t('Turn on {}',o.label):t('Connect {}',o.label);
 if(c){const b=needsYouReconnect({[c.hosted_signin&&state.manage_url?'hosted':'reconnect']:c,action:words});b.className=cls;b.dataset.ac=c.connect_name||o.source;return raw(b.outerHTML)}
 return html`<button type="button" class="${cls}" data-ac="${o.source}" ${o.do==='on'?html`data-ac-on="${o.account}"`:html`data-connect-open="${o.source}"`}>${words}</button>`};
// On a to-do that stopped for a source that is there but can't be read: the one button for that
const acFor=(c,name,cls)=>acButton({do:c.signals===false?'on':'reconnect',source:name,account:c.id,label:SERVICE_NAMES[name]||name},cls);
function acHtml(p){if(p.reading)return html`<p class="ac-line" role="status"><span class="spin" aria-hidden="true"></span>${t('Reading {} now. I’ll go on when it’s in.',p.offers[0].label)}</p>`;
 if(p.quiet)return html`<div class="ac quiet" data-ac-id="${p.id}">${acButton(p.offers[0],'ac-link')}</div>`;
 return html`<div class="ac mc-btns" data-ac-id="${p.id}">${p.offers.map(o=>acButton(o,''))}<button type="button" class="ac-link" data-ac-later>${t('Not now')}</button></div>`}
// Which source they went to connect from here: once it is, Connections brings them back (chatBack)
document.addEventListener('click',async e=>{const b=e.target.closest('[data-ac],[data-ac-later]'),x=b?.dataset,box=b?.closest('.ac');if(!b)return;
 if(!('acLater' in x)&&!x.acOn){if(box)sessionStorage.mcBack=JSON.stringify([x.ac,Date.now()]);return}
 e.stopPropagation();b.disabled=true;try{if(x.acOn)await sharePost('connect_abilities',{account:x.acOn,signals:true,actions:(state.connectors||[]).find(c=>c.id===x.acOn)?.actions===true});else await sharePost('main_chat_connect',{id:+box.dataset.acId,do:'later'});
  await (box?mcPoll():refresh())}catch(err){errCaught(err);toast(err.message,true)}b.disabled=false},true);
