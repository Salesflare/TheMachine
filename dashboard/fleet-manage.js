// Fleet › Manage (docs/help/fleet.md): the people, invites, roles and join requests of each Fleet you own or help run.
// Hosted: the control plane answers on this very host with the owner's sign-in (/_machine/fleet, the cloud's
// fleet_manage.py); what changes them is its own part (fleet-manage-edit.js, loaded with that answer). Self-hosted,
// where a device token never gets an owner's powers, or before the control plane answers: who is in it and their roles,
// and a link to that Fleet's part of the account. Each Fleet ends with its Fleet settings step on the account, by hop or
// in a new tab.
let manageData=null,manageAt=0,manageBusy=null;const manageAsk=new Map(),manageInviting=new Set();  // manageAsk: fleet id -> the change waiting for its confirmation, shown under the row it is about; manageInviting: the Fleets whose invite form is open
const MANAGE_ROLE={owner:'Owner',admin:'Admin',member:'Member'},MANAGE_SIZE={standard:'Standard',big:'Bigger'},MANAGE_KIND={work:'Work Fleet',family:'Family Fleet'};
const manageMine=x=>(x.people||[]).find(p=>p.me)?.role;
// One reading at a time; one asked for after a change (force) starts once the one under way is in, and is waited for
async function manageLoad(force){if(!state?.manage_url)return;if(manageBusy){if(!force)return;await manageBusy}else if(!force&&Date.now()-manageAt<60000)return;
 return manageBusy=(async()=>{const first=!manageAt;try{const r=await fetch('/_machine/fleet',{credentials:'same-origin',redirect:'manual'});if(r.ok)manageSet(await r.json())}catch{}
  manageBusy=null;manageAt=Date.now();if(first&&!manageData&&!$('#fleet').hidden)fleetView(false,true)})()}
function manageSet(next){const {ok,made,skipped,confirm,...view}=next||{};if(!Array.isArray(view.fleets))return;const changed=JSON.stringify(view)!==JSON.stringify(manageData);manageData=view;if(changed&&!$('#fleet').hidden)fleetView(false,true)}
// Back from the account's confirmation (or another tab): read again
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&state?.manage_url&&!$('#fleet').hidden)manageLoad(true)});
// The Fleets this view is for: the control plane's answer, else the ones the directory says you own or help run
function manageFleets(f){if(manageData)return manageData.fleets;return (f.fleets||[]).filter(x=>MANAGE_KIND[x.kind]&&['owner','admin'].includes(manageMine(x)))}
const manageWaiting=f=>fleetHeirs(f).length+(manageData?manageData.fleets.reduce((n,x)=>n+(x.joins||[]).length+(x.members||[]).filter(m=>m.request?.decide).length,0):0);
const manageEuro=n=>t('€{} a month',n),manageDraw=()=>{if(manageData&&!$('#fleet').hidden)fleetView(false,true)};
// Hosted: which Machine answers for you in a Fleet (x), or your company's Fleet on offer (no x); fleet-manage-edit.js
const manageMore=x=>manageData&&lazyIn('fleetedit')?x?manageUse(x):manageOffer():'';
// The People box of a Fleet with nobody else in it yet: Invite people opens this view at that Fleet, for whoever runs it
function manageInvite(x,none){return ['owner','admin'].includes(manageMine(x))&&(state?.manage_url||state?.account_url)?html`<p class="muted">${t('Nobody else yet.')} <button type="button" class="link" data-manage-open="${x.id}">${t('Invite people')}</button></p>`:html`<p class="muted">${none}</p>`}
function managePane(f){if(state?.manage_url){manageLoad();if(!lazyIn('fleetedit'))lazyRun('fleetedit',manageDraw)}const list=manageFleets(f);if(!list.length)return '';
 const head=(x,n)=>html`<div class="manage-head"><h2 class="ell">${x.name}</h2><span class="chip"><span class="ct">${t(MANAGE_KIND[x.kind]||x.kind)}</span></span><span class="muted">${t(['{} person','{} people'],n)}</span></div>${fleetHeir(f,x)}`;
 return html`<div class="fleet-manage">${list.map(x=>manageData&&lazyIn('fleetedit')?manageFull(x,head):manageRead(x,head))}</div>`}
// Read only: who is in it, their roles, and that Fleet's part of the account
function manageRead(x,head){const people=x.people||[],tag=s=>html`<span class="fp-tag">${s}</span>`;
 const go=state.manage_url?html`<form method="post" action="/_machine/account-hop" class="manage-go" data-buy><input type="hidden" name="to" value="fleet"><button class="primary">${t('Manage on your account')}</button></form>`
  :state.account_url?html`<p class="manage-go" data-buy><a class="button primary" href="${safeHref(state.account_url+'?tab=fleet&part=settings&fleet='+encodeURIComponent(x.id))}" target="_blank" rel="noopener">${t('Manage on your account')} ↗</a></p>`:'';
 return html`<section class="manage-fleet" id="manage-${x.id}">${head(x,people.length)}${fleetAcct(x,'Start another Fleet')}<div class="fleet-box"><h3>${t('People')}</h3><ul class="fleet-people">${people.map(p=>html`<li class="fp-row"><span class="fp-who"><span class="fp-name"><strong>${p.label||p.name}</strong>${p.me?tag(t('you')):''}${tag(t(MANAGE_ROLE[p.role]||p.role||'Member'))}</span><small class="fp-meta">${p.email||''}</small></span></li>`)}</ul>${state.manage_url&&(!manageAt||manageData)?html`<p class="muted">${t('Loading…')}</p>`:html`<p class="muted">${t('Invites, roles and removing people are on your account.')}</p>${go}`}</div></section>`}
fleetOn('click',e=>{const go=e.target.closest('[data-manage-open]');if(!go)return;showFleetPane('manage');if(manageData)lazyRun('fleetedit',()=>manageInviteOpen(go.dataset.manageOpen));else document.getElementById('manage-'+go.dataset.manageOpen)?.scrollIntoView({block:'start',behavior:'smooth'})});
