// A lazy part (dashboard_parts.LAZY 'here'): what a hosted Machine's dashboard does itself where it linked to the account's
// setup page before ([data-here], connections-shared.js): Turn on checks, and Ask for a source. An account from before this
// answers 404, and one that wants a sign-in 401: then the link goes where it always went.
const hereAsk=(path,body)=>request('/_machine/'+path,body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{cache:'no-store'});
const hereOld=(err,href)=>[401,404].includes(err.status)&&!!href&&(location.assign(href),true);
const hereDo=a=>a.dataset.here==='checks'?checksOn(a.href):sourceAsk(a.href||state.manage_url,a.dataset.hereName);
// Turn on checks: the line says it is on its way, on every tab, until the Machine says they are on
let checksTimer=0;
function checksDraw(on){self.checksGoing=on;renderNeedsYou();renderReviewLive()}
async function checksOn(href){if(self.checksGoing)return;checksDraw(true);
 try{checksNext((await hereAsk('checks',{on:true})).state,0)}catch(err){checksDraw(false);if(hereOld(err,href))return;errCaught(err);toast(err.message,true)}}
function checksNext(s,n){clearTimeout(checksTimer);
 if(state.reviews_on)return checksDraw(false);
 if(s==='failed'||n>75){checksDraw(false);return toast(t('Checks didn’t turn on. Try again.'),true)}
 if(s==='on')refresh().catch(()=>{});
 checksTimer=setTimeout(()=>hereAsk('checks').then(r=>checksNext(r.state,n+1),()=>checksNext('',n+1)),4000)}
const SOURCE_EG='Airtable';
// Ask for a source: a small form; the request goes where the account's Connections page sends it, and the window says so
async function sourceAsk(href,name){let d;try{d=await hereAsk('ask-source')}catch(err){if(!hereOld(err,href)){errCaught(err);toast(err.message,true)}return}
 let box=$('#here-dialog');if(!box){box=document.createElement('dialog');box.id='here-dialog';box.setAttribute('aria-labelledby','here-title');document.body.append(box);
  box.addEventListener('click',e=>{if(e.target.closest('[data-here-close]'))box.close()})}
 sourceDraw(box,d,href);if(!box.open)box.showModal();const f=box.querySelector('input');if(f&&name){f.value=name;box.querySelector('textarea').focus()}else f?.focus()}
const sourceHead=(title,body)=>html`<div class="snooze-heading"><h2 id="here-title">${title}</h2><button type="button" aria-label="${t('Close')}" data-here-close>×</button></div>${body}`;
// What it built, or waits for: Connect right here once it is ready, the rest on the account's page
const sourceAt=s=>s==='building'?t('Being built'):s==='question'?t('Needs your answer'):s==='ready'?t('Ready'):t('Could not be built');
const sourceList=(d,href)=>d.requests.length?html`<h3>${t('Your requests')}</h3><ul>${d.requests.map(r=>html`<li><span><b translate="no">${r.name}</b> <small>${sourceAt(r.status)}</small></span>${
 r.status==='ready'?html`<a class="head-link" href="#connect=${r.service}" data-here-close>${t('Connect')}</a>`:r.status==='building'?'':html`<a class="head-link" href="${safeHref(href)}" target="_blank" rel="noopener">${r.status==='question'?t('Answer'):t('See why')} ↗</a>`}</li>`)}</ul>`:'';
function sourceDraw(box,d,href){const busy=d.requests.some(r=>r.status==='building');
 if(d.needs||busy)return setHTML(box,sourceHead(t('Ask for a source'),html`<p>${d.needs==='model'?t('Connect your AI first. It builds each new source.'):d.needs?t('Your Machine can’t build a new source right now.'):t('One is being built. Ask for the next one when it’s done.')}</p>${sourceList(d,href)}`));
 setHTML(box,sourceHead(t('Ask for a source'),html`<form><p>${t('Your AI builds it and tests it on your Machine.')}</p>
<label class="f">${t('Service')}<input name="name" maxlength="60" required autocomplete="off" placeholder="${SOURCE_EG}"></label>
<label class="f">${t('What should it read? Where do you get an API key?')}<textarea name="details" maxlength="4000" required placeholder="${t('Records assigned to me. API key: Account, Developer hub.')}"></textarea></label>
<label class="c"><input type="checkbox" name="share" checked><span>${t('Share it with everyone')}<br><small>${t('It becomes part of The Machine, open source. Nothing of yours is in it.')} ${d.github?t('Your GitHub account is named as co-author.'):''}</small></span></label>
<p class="alert" role="alert" hidden></p><div class="actions"><button class="primary">${t('Build it')}</button><button type="button" data-here-close>${t('Cancel')}</button></div></form>${sourceList(d,href)}`));
 const f=box.querySelector('form'),b=f.querySelector('.primary'),why=f.querySelector('.alert');
 f.onsubmit=async e=>{e.preventDefault();b.disabled=true;why.hidden=true;const name=f.name.value.trim();
  try{const now=await hereAsk('ask-source',{name,details:f.details.value,share:f.share.checked});
   setHTML(box,sourceHead(t('Sent'),html`<p role="status">${t('Your AI is building {}. This takes a few minutes.',name)}</p>${sourceList(now,href)}<div class="actions"><button type="button" class="primary" data-here-close>${t('Done')}</button></div>`));box.querySelector('.primary').focus()}
  catch(err){errCaught(err);why.textContent=err.message;why.hidden=false;b.disabled=false}}}
