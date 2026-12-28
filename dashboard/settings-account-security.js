// Settings, Account's own parts (acctParts, drawn by renderAccount once this part is in): a hosted Machine's address,
// which is also the username friends add, or a self-hosted one's username, then friends, sign-in and the data row.
// Hosted, the address and sign-in change right here, through the owner's sign-in on this very host (the control
// plane's cloud/web/machine_security.py: /_machine/username, /_machine/security; a change only from this page): Change
// opens the address field, Manage lists the passkeys, the app's sign-ins and the phones with notifications. Adding a
// passkey and new recovery codes stay on the account's page (a hop): a passkey belongs to the account's own address,
// and the codes are a sign-in secret. Export opens General's Export, where Everything packs on the owner's server.
// Self-hosted and paired: a link to that part of the account, which asks to sign in there.
var acctSec={open:'',v:null,u:null,edit:'',err:''};
async function acctCall(part,body){const r=await fetch('/_machine/'+part,{credentials:'same-origin',redirect:'manual',...(body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{})});
 let d=null;try{d=await r.json()}catch{}if(!r.ok)throw Error(t(d?.error&&d.error!=='signed out'?d.error:'Can’t reach your account right now.'));return d}
const acctIn=(d,k)=>d.hop&&(d.actions||[]).includes(k)?`<button type="button" class="head-link" data-acct-in="${k}"${k==='data'?'':` aria-expanded="${acctSec.open===k}"`}>${esc(t(acctSec.open===k?k==='security'?'Done':'Cancel':ACCT_GO[k]))}</button>`:acctGo(d,k);
function acctParts(d){const rows=[],sec=d.security,fr=d.friends,ex=d.export,o=acctSec.open;
 if(d.name)rows.push(acctRow(esc(t('Address')),`<span translate="no">${esc(d.name)}</span>`,acctIn(d,'username'))+(o==='username'?acctNameBody():''));
 else if(fr?.on&&'username' in d)rows.push(acctRow(esc(t('Username')),d.username?`<span translate="no">${esc(d.username)}</span>`:esc(t('None yet'))));
 if(fr?.on)rows.push(acctRow(esc(t('Friends')),esc(fr.waiting?t(['{} friend request waiting','{} friend requests waiting'],fr.waiting):t('Friends add you by your username.')),acctGo(d,'friends')));
 if(sec)rows.push(acctRow(esc(t('Sign-in')),[t('Two-factor on'),sec.recovery?t(['{} recovery code left','{} recovery codes left'],sec.recovery):'',sec.passkeys?t(['{} passkey','{} passkeys'],sec.passkeys):'',sec.phones?t(['{} phone signed in','{} phones signed in'],sec.phones):''].filter(Boolean).map(esc).join(' · '),acctIn(d,'security'))+(o==='security'?acctSecBody(d):''));
 if(ex)rows.push(acctRow(esc(t('Your data')),esc(ex.ready?t('Your export is ready until {}.',acctDay(ex.until)):t('Export everything to run it on your own computer.')),acctIn(d,'data')));
 return rows}
const acctWait=()=>`<div class="acct-body"><small${acctSec.err?' role="alert"':''}>${esc(acctSec.err||t('Loading…'))}</small></div>`;
// The address: the name before the Machines' domain, with names.claim's own limits and why not
function acctNameBody(){const u=acctSec.u;if(!u)return acctWait();
 const note=u.moving_to?t('Moving to {} in a minute or so.',u.moving_to):u.wait?t('You can change it again from {}.',acctDay(u.wait)):t('Your old address forwards for 30 days. You can change it once a week.');
 return`<div class="acct-body"><form class="acct-name" data-acct-name><label class="acct-name-field"><input name="name" value="${esc(acctSec.typed||u.name||'')}" maxlength="30" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="${esc(t('Username'))}" required><span translate="no">.${esc(u.domain)}</span></label><button class="primary">${esc(t('Save'))}</button></form>${acctSec.err?`<small class="acct-error" role="alert">${esc(acctSec.err)}</small>`:''}<small>${esc(note)}</small></div>`}
// Passkeys (Rename, Remove), the app's sign-ins (Sign out) and the phones that get notifications (Remove); then the two
// ways that stay on the account's page, as text links
function acctSecBody(d){const v=acctSec.v;if(!v)return acctWait();
 const btn=(go,label)=>`<button type="button" class="quiet" data-sec="${esc(go)}">${esc(t(label))}</button>`,
  item=(name,meta,acts)=>`<div class="acct-item"><span class="grow"><strong translate="no">${esc(name)}</strong><small>${meta.filter(Boolean).map(esc).join(' · ')}</small></span>${acts}</div>`,
  head=h=>`<h3 class="acct-sub">${esc(t(h))}</h3>`;
 const keys=v.passkeys.map(k=>acctSec.edit===k.id?`<form class="acct-item acct-rename" data-sec-rename="${esc(k.id)}"><input name="name" value="${esc(k.name)}" maxlength="60" aria-label="${esc(t('Rename'))}" required><button class="head-link">${esc(t('Save'))}</button>${btn('cancel:','Cancel')}</form>`
  :item(k.name,[t('Added {}',acctDay(k.added)),k.device,k.used&&t('Last used {}',acctDay(k.used))],btn('rename:'+k.id,'Rename')+btn('remove:'+k.id,'Remove')));
 const apps=v.sessions.map(s=>item(s.kind==='computer'?t('Computer')+(s.name?` (${s.name})`:''):s.name,[t('Signed in {}',acctDay(s.since))],btn('signout:'+s.id,'Sign out')));
 const phones=v.phones.map(p=>item(p.name,[t('Added {}',acctDay(p.added))],btn('phone_remove:'+p.id,'Remove')));
 const hop=label=>`<form method="post" action="/_machine/account-hop"><input type="hidden" name="to" value="security"><button class="acct-quiet">${esc(t(label))}</button></form>`;
 return`<div class="acct-body">${head('Passkeys')}${keys.join('')||`<div class="acct-item"><small>${esc(t('None yet'))}</small></div>`}${apps.length?head('Signed in to the app')+apps.join(''):''}${phones.length?head('Phones with notifications')+phones.join(''):''}${acctSec.err?`<small class="acct-error" role="alert">${esc(acctSec.err)}</small>`:''}${(d.actions||[]).includes('security')?`<div class="acct-links">${hop('Add a passkey')}${hop('New recovery codes')}</div>`:''}</div>`}
async function acctOpen(k){acctSec={...acctSec,open:acctSec.open===k?'':k,edit:'',err:'',typed:''};renderAccount();if(!acctSec.open)return;
 try{acctSec[k==='security'?'v':'u']=await acctCall(k)}catch(err){errCaught(err);acctSec.err=err.message}renderAccount();
 if(k==='username')$('[data-acct-name] input')?.focus()}
// A change: the part's new state; the account's counts read again (loadAccount) so the row above says the same
async function acctChange(part,body,done){acctSec.err='';
 try{acctSec[part==='security'?'v':'u']=await acctCall(part,body);acctSec.typed='';if(done)notice(t(done));renderAccount();loadAccount(true)}
 catch(err){errCaught(err);acctSec.err=err.message;renderAccount()}}
$('#acct-list').addEventListener('click',async e=>{const go=e.target.closest('[data-acct-in]'),b=e.target.closest('[data-sec]');
 if(go){if(go.dataset.acctIn==='data')settingsAt('settings-export');else acctOpen(go.dataset.acctIn);return}
 if(!b)return;const at=b.dataset.sec.indexOf(':'),what=b.dataset.sec.slice(0,at),id=b.dataset.sec.slice(at+1);
 if(what==='rename'||what==='cancel'){acctSec.edit=what==='rename'?id:'';acctSec.err='';renderAccount();$('[data-sec-rename] input')?.select();return}
 const ask={remove:'Remove this passkey? It stops working here.',signout:'Sign out of the app on this device?',phone_remove:'Remove this phone? It stops getting notifications.'}[what];
 if(!ask||!confirm(t(ask)))return;b.disabled=true;await acctChange('security',{action:what,id},what==='signout'?'Signed out':'Removed')});
$('#acct-list').addEventListener('submit',async e=>{const f=e.target;if(!f.matches('[data-acct-name],[data-sec-rename]'))return;e.preventDefault();
 const name=f.elements.name.value.trim();if(!name)return;f.querySelector('button').disabled=true;
 if(f.dataset.secRename){acctSec.edit='';await acctChange('security',{action:'rename',id:f.dataset.secRename,name},'Renamed')}
 else{acctSec.typed=name;await acctChange('username',{name:name.toLowerCase()},'Saved.')}});  // refused: what was typed stays
