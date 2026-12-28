// A lazy part (dashboard_parts.LAZY 'fleetcosts'): a hosted Machine's What it costs, Start another Fleet and Leave this
// Fleet (the quiet row under each Fleet's name, fleet-tabs.js fleetAcct), in a window of the app's own. The control plane
// answers on this very host with the owner's sign-in (/_machine/fleet-costs, the cloud's web/fleet_costs_api.py), and a
// change goes there from this page. What changes what anyone pays (confirming and paying, paying for your Machine
// yourself, the card, invoices, canceling, leaving a Fleet that pays for your Machine) is never done here: its button
// is a one-time hop (/_machine/account-hop) to that step of the account, which shows the amount and asks to confirm. A
// control plane without this view yet: the hop straight away, as before. Amounts are today's prices, without list prices.
let fcData=null,fcOpen=null;
const FC_SIZE={standard:'Standard',big:'Bigger'};
const fcEuro=n=>t('€{} a month',n);
const fcDay=d=>d?localeDate(new Date(d+'T12:00:00'),DL,{day:'numeric',month:'long',year:'numeric'}):'';
const fcHop=(to,fleet,label,cls='link')=>html`<form method="post" action="/_machine/account-hop" class="inline"><input type="hidden" name="to" value="${to}">${fleet?html`<input type="hidden" name="fleet" value="${fleet}">`:''}<button class="${cls}">${label}</button></form>`;
function fcHopNow(to,fleet){const f=document.createElement('form');f.method='post';f.action='/_machine/account-hop';f.hidden=true;
 for(const [k,v] of Object.entries(fleet?{to,fleet}:{to})){const i=document.createElement('input');i.type='hidden';i.name=k;i.value=v;f.append(i)}document.body.append(f);f.submit()}
function fcDialog(){let d=$('#fc-dialog');if(d)return d;d=document.createElement('dialog');d.id='fc-dialog';d.dataset.leave='out';d.setAttribute('aria-labelledby','fc-title');document.body.append(d);
 d.addEventListener('click',fcClick);d.addEventListener('submit',fcSubmit);d.addEventListener('close',()=>{fcOpen=null});return d}
function fcShell(title,body){const d=fcDialog();setHTML(d,html`<form method="dialog"><div class="snooze-heading"><h2 id="fc-title" class="ell">${title}</h2><button aria-label="${t('Close')}">×</button></div></form><div class="fc-body">${body}</div>`);if(!d.open)d.showModal();return d}
async function fcLoad(){const r=await fetch('/_machine/fleet-costs',{credentials:'same-origin',redirect:'manual'});if(!r.ok)throw Error('unavailable');const d=await r.json();if(!Array.isArray(d.fleets))throw Error('unavailable');fcData=d;return d}
async function fcPost(body,btn){if(btn)btn.disabled=true;$('#fc-error')?.remove();
 try{const r=await fetch('/_machine/fleet-costs',{method:'POST',headers:{'Content-Type':'application/json'},credentials:'same-origin',redirect:'manual',body:JSON.stringify(body)});
  let d={};try{d=await r.json()}catch{}if(!r.ok)throw Error(d.error||t('That did not work. Try again.'));if(Array.isArray(d.fleets))fcData=d;return d}
 catch(err){errCaught(err);const p=document.createElement('p');p.id='fc-error';p.className='fc-error';p.setAttribute('role','alert');p.textContent=err.message;(btn?.closest('form,.actions')||$('#fc-dialog .fc-body'))?.after(p);if(btn)btn.disabled=false;return null}}
// From the row under a Fleet's name: its window, after the control plane's answer; without one, the account's step
async function fleetCostsGo({facct:to,fleet}){const me=fcOpen={to,fleet},here=()=>fcOpen===me&&$('#fc-dialog').open;
 const titles={fleet_costs:t('What it costs'),fleet_start:t('Start a Fleet'),fleet_leave:t('Leave this Fleet')};
 fcShell(titles[to],html`<p class="muted">${t('Loading…')}</p>`);
 // closed meanwhile, or offline: never away from the page
 try{await fcLoad()}catch{if(!here())return;$('#fc-dialog').close();return navigator.onLine?fcHopNow(to,fleet):toast(t('Can’t reach your account right now.'),true)}if(fcOpen===me)fcDraw()}
function fcDraw(){if(!fcOpen||!$('#fc-dialog').open)return;const {to,fleet}=fcOpen,x=fcData.fleets.find(f=>f.id===fleet);
 if(to==='fleet_start'?!fcData.start:!x){$('#fc-dialog').close();return fcHopNow(to,fleet)}
 if(to==='fleet_start')return fcShell(t('Start a Fleet'),fcStart(fcData.start));
 if(to==='fleet_leave')return fcShell(t('Leave {}?',x.name),fcLeave(x));
 fcShell(t('What {} costs',x.name),fcCosts(x))}
// One member's line: what the Fleet pays for them, in words
function fcWhat(l){const size=t(FC_SIZE[l.plan]||'Standard');
 return {seat:t('{} Machine, paid by the Fleet',size)+(l.device?' · '+t('Self-hosted, through the Network'):''),wait:t('{} Machine, waiting for payment',size),device:t('Self-hosted, through the Network'),
  elsewhere:t('Paid by another Fleet'),own:t('On their own plan'),none:t('No Machine yet')}[l.what]||''}
function fcCosts(x){const owner=x.role==='owner',manager=owner||x.role==='admin';
 const unpaid={unpaid:t('It is not paid for yet.'),failed:t('The payment did not go through.'),ended:t('Its subscription ended.')}[x.unpaid];
 const free=x.free?(x.until?t('Free until {}',fcDay(x.until)):t('Free for now')):'';
 let h=html`${unpaid?html`<p class="fc-note" role="status">${unpaid}${owner?'':' '+t('The owner can fix it.')}</p>`:''}`;
 if(!manager)h=html`${h}<p>${t('Being in this Fleet costs you nothing; {} pays.',x.payer||t('the owner'))}</p>`;
 else{const tag=s=>html`<span class="fp-tag">${s}</span>`;
  h=html`${h}<ul class="fc-lines">${x.lines.map(l=>html`<li><span class="grow"><strong>${l.name}</strong>${l.you?tag(t('you')):''}<small>${fcWhat(l)}</small></span><span class="fc-amount">${l.amount?fcEuro(l.amount):'€0'}</span></li>`)}<li class="fc-total"><span class="grow"><strong>${t('Total')}</strong><small>${free||t('excl. VAT')}</small></span><span class="fc-amount">${fcEuro(x.total)}</span></li></ul>`;
  h=html`${h}<p class="muted">${x.payer?t('Paid by {}; members pay nothing.',x.payer):t('Paid by you; members pay nothing.')}${x.invoice?' '+t('Next invoice: {} on {}.',x.invoice.amount,fcDay(x.invoice.day)):''}</p>`;
  if(x.confirm)h=html`${h}<div class="actions fc-main">${fcHop('fleet_costs',x.id,t('Confirm and start paying'),'primary')}</div>`}
 h=html`${h}${fcYours(x)}`;
 if(x.billing)h=html`${h}${fcBilling(x)}`;
 return html`${h}<p class="muted fc-more"><a class="learn" href="${HELP}fleet#what-it-costs-leaving-and-starting-a-fleet" target="_blank" rel="noopener">${t('How Fleet pricing works')}</a></p>`}
// Your own Machine: who pays for it, and moving that (one payer per server)
function fcYours(x){const y=x.yours;if(!y)return'';let h;
 if(y.pays==='fleet')h=html`<p>${t('{} pays for your Machine.',x.name)}</p>${fcHop('fleet_costs',x.id,t('Pay for it myself…'))}`;
 else{h=html`<p>${y.pays==='self'?t('You pay for your Machine yourself.'):t('Another of your Fleets pays for your Machine.')}</p>`;
  if(y.asked)h=html`${h}<p class="muted">${t('Asked {} to pay for it. Waiting for its owner to confirm.',x.name)}</p><div class="actions"><button type="button" data-fc-do="ask-withdraw">${t('Withdraw')}</button></div>`;
  else h=html`${h}<div class="actions"><button type="button" data-fc-do="ask-pay">${t('Ask {} to pay for it',x.name)}</button></div><p class="muted">${y.first?t('{}, paid by its owner, who confirms it first.',fcEuro(y.ask)):t('{}, paid by its owner.',fcEuro(y.ask))} ${y.pays==='self'?t('Your own plan then ends.'):t('You pay nothing.')}</p>`}
 return html`<div class="fc-sec"><h3>${t('Your Machine')}</h3>${h}</div>`}
// The owner's billing details for this Fleet's invoices; the card, invoices and canceling are on the account (Stripe)
function fcBilling(x){const b=x.billing,work=x.kind==='work';
 const who=[b.name,b.email||b.placeholder,b.vat,b.card||t('no card yet')].filter(Boolean).join(' · ');
 const field=(name,label,value,attrs)=>html`<label class="fc-field"><span>${label}</span><input name="${name}" value="${value}" ${attrs}></label>`;
 return html`<div class="fc-sec"><h3>${t('Billing')}</h3><p class="muted">${b.shared?t('Still billed together with your other subscriptions. Give it its own card to split it off.'):t('Billed on its own: {}.',who)}</p>${b.ends?html`<p>${t('Canceled: it ends on {}.',fcDay(b.ends))}</p><div class="actions"><button type="button" data-fc-do="resume">${t('Keep it')}</button></div>`:''}<form class="fc-details"><div class="fc-fields">${field('bill_email',t('Billing email'),b.email,html`type="email" placeholder="${b.placeholder}" autocomplete="email"`)}${work?html`${field('bill_name',t('Company'),b.name,html`maxlength="120" autocomplete="organization"`)}${field('vat',t('VAT number'),b.vat,html`maxlength="20" placeholder="BE0123456789"`)}`:''}</div><div class="actions"><button>${t('Save')}</button></div></form>${b.card_step||b.invoices||b.cancel?html`<p class="fc-more">${fcHop('fleet_costs',x.id,t('Card, invoices and canceling'))}</p>`:''}</div>`}
function fcStart(s){const both=s.kinds.length>1;
 return html`<form class="fc-start">${both?html`<div class="fc-kinds" role="radiogroup">${s.kinds.map((k,i)=>html`<label class="fleet-option"><input type="radio" name="kind" value="${k}"${i?'':html` checked`}><span>${t(k==='work'?'Work Fleet':'Family Fleet')}</span></label>`)}</div>`:html`<input type="hidden" name="kind" value="${s.kinds[0]}">`}<label class="fc-field"><span>${t('Name')}</span><input name="name" required maxlength="${s.max_name||60}" placeholder="${t('Like your company or your family')}"></label><details class="fc-fold"><summary>${t('Billing details (optional)')}</summary><div class="fc-fields"><label class="fc-field"><span>${t('Billing email')}</span><input name="bill_email" type="email" placeholder="${s.email}"></label><label class="fc-field"><span>${t('Company')}</span><input name="bill_name" maxlength="120"></label><label class="fc-field"><span>${t('VAT number')}</span><input name="vat" maxlength="20" placeholder="BE0123456789"></label></div></details><div class="actions fc-main"><button class="primary">${t('Start the Fleet')}</button></div><p class="muted">${t('Starting a Fleet is free. A card is asked only when you confirm something paid.')}</p></form>`}
function fcLeave(x){const l=x.leave;
 if(!l.can)return html`<p>${l.admin?t('To leave, first make someone else its owner.'):t('To leave, first make someone else an admin, then its owner.')}</p><div class="actions fc-main"><button type="button" class="primary" data-fc-manage>${t('Members and roles')}</button></div>`;
 if(l.web)return html`<p>${t('Leaving changes what you pay. Your account shows what changes and asks you to confirm.')}</p><div class="actions fc-main">${fcHop('fleet_leave',x.id,t('Review and confirm'),'primary')}</div>`;
 return html`<p>${t('Your Machine stops asking and answering in it.')}${l.work?' '+t('Your work accounts for it and what they brought in are removed from your Machine. Personal sources and your other companies’ accounts stay. An email names any account kept because it might be theirs.'):''}${l.last?' '+t('You are the last one in it, so the Fleet ends.'):''}</p><div class="actions fc-main"><button type="button" class="danger" data-fc-do="leave">${l.last?t('Leave and end the Fleet'):t('Leave the Fleet')}</button></div>`}
async function fcClick(e){const d=$('#fc-dialog');
 if(e.target===d)return d.close();
 if(e.target.closest('[data-fc-manage]')){d.close();return showFleetPane('manage')}
 const b=e.target.closest('[data-fc-do]');if(!b)return;const what=b.dataset.fcDo,{fleet}=fcOpen;
 const r=await fcPost({do:what,fleet},b);if(!r)return;
 if(r.hop)return fcHopNow(r.hop,fleet);
 toast(t({'ask-pay':'Asked. Its owner confirms it.','ask-withdraw':'Withdrawn.',resume:'Kept. It renews as before.',leave:'Left it.'}[what]));
 if(what==='leave'){d.close();fleetFresh()}
 else{const typed=[...d.querySelectorAll('.fc-details input')].map(i=>i.value);fcDraw();if(d.typed)d.querySelectorAll('.fc-details input').forEach((i,n)=>{i.value=typed[n]??i.value})}}  // billing details typed and not saved stay
async function fcSubmit(e){const f=e.target;if(!f.matches('.fc-details,.fc-start'))return;e.preventDefault();const v=n=>f.elements[n]?.value.trim()||'',btn=f.querySelector('button:not([type=button])');
 if(f.matches('.fc-details')){const r=await fcPost({do:'billing',fleet:fcOpen.fleet,bill_email:v('bill_email'),bill_name:v('bill_name'),vat:v('vat')},btn);if(r){$('#fc-dialog').typed=0;toast(t('Saved.'));fcDraw()}return}
 const r=await fcPost({do:'create',kind:f.querySelector('[name=kind]:checked')?.value||v('kind'),name:v('name'),bill_email:v('bill_email'),bill_name:v('bill_name'),vat:v('vat')},btn);if(!r)return;
 if(r.hop)return fcHopNow(r.hop);
 $('#fc-dialog').close();toast(t('Started. Invite people next.'));await fleetFresh();showFleetPane('manage')}
// The Fleet tab again, with Manage's view read anew (fleet-manage.js)
async function fleetFresh(){await fleetView();if(typeof manageLoad==='function')await manageLoad(true)}
