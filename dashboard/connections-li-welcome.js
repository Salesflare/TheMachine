// A lazy part (dashboard_parts.LAZY 'liwelcome'): the LinkedIn welcome on the LinkedIn card (linkedin_welcome.py,
// machine/app/linkedin_welcome.py), there while the config flag linkedin_welcome is on. connections-cards.js draws it
// only once this part is in (lazyIn('liwelcome'), else lazyRun).
// The card says whether it runs and why not, with Pause, Resume and Stop, and lists who is in it. Its texts, daily cap
// and the connection that adds people are set in a dialog of its own (a card redraws whole): Save keeps them, Approve
// and turn on saves them and approves exactly that revision. Any change pauses it until approved again.
let liw=null,liwAsked=false;
const LIW_STEP={invite:'Invite next',accept:'Invited, waits for an accept',dm1:'First message next',dm2:'Second message next'};
const LIW_LONG='Maximiliana';  // a long first name, for the note's length
const LIW_END={done:'Done',stopped:'Stopped',expired:'Expired'};
const LIW_FIELDS=[['invite','Connection request note'],['dm1','First message, 2 hours after they accept'],['dm2','Second message, 3 days later']];
const liwFill=(s,name)=>s.includes('{first_name}')?s.replaceAll('{first_name}',name).split(/\s+/).join(' ').trim():s.trim();
const liwSet=v=>{liw=v;renderHealthTabs();if($('#liw-dialog')?.open)liwDraw()};
async function liwPost(action,args={}){try{liwSet(await connectPost(action,args));return true}catch(e){errCaught(e);toast(e.message,true);return false}}
function liwBox(){if(!liw){if(!liwAsked){liwAsked=true;connectPost('linkedin_welcome_view').then(liwSet,e=>{liwAsked=false;errCaught(e)})}return html`<p class="muted">${t('Loading the LinkedIn welcome…')}</p>`}
 const v=liw,on=v.state==='on',btn=(act,label)=>html`<button type="button" class="head-link" data-liw="${act}">${t(label)}</button>`;
 const line=on?t('LinkedIn welcome: on. Up to {} invites a day, in your work hours.',v.cap):v.state==='paused'?[t('LinkedIn welcome: paused.'),v.why||'',v.approved?'':t('Approve the texts again to turn it back on.')].filter(Boolean).join(' '):t('LinkedIn welcome: off.');
 const row=p=>html`<li><b>${p.name}</b> <span class="muted">${p.state==='waiting'?t(LIW_STEP[p.step]||''):[t(LIW_END[p.state]||''),p.why].filter(Boolean).join(': ')}</span></li>`;
 return html`<p class="note">${line}</p>${v.people.length?html`<details><summary>${t(['{} person','{} people'],v.people.length)}</summary><ul class="crm-sync-list">${v.people.map(row)}</ul></details>`:''}
<div class="sf-actions">${btn('edit',on||v.approved?'Texts':'Set up')}${on?btn('pause','Pause'):''}${v.state==='paused'&&v.approved?btn('resume','Resume'):''}${v.state!=='off'?btn('stop','Stop'):''}</div>`}
function liwDialog(){let d=$('#liw-dialog');if(d)return d;d=document.createElement('dialog');d.id='liw-dialog';d.setAttribute('aria-labelledby','liw-title');document.body.append(d);
 d.addEventListener('input',liwCount);return d}
function liwDraw(){const v=liw,d=liwDialog();
 const box=([k,label])=>html`<label>${t(label)}<br><textarea name="${k}" rows="3" maxlength="2000" placeholder="${t('Your text. {first_name} becomes their first name.')}">${v.texts[k]||''}</textarea></label>${k==='invite'?html`<small class="muted" data-liw-count></small>`:''}`;
 setHTML(d,html`<form method="dialog"><div class="snooze-heading"><h2 id="liw-title">${t('LinkedIn welcome')}</h2><button aria-label="${t('Close')}">×</button></div></form>
<form id="liw-form"><p class="muted">${t('Each person your connection adds gets these by themselves, with only their first name filled in. It stops when they write.')}</p>${LIW_FIELDS.map(box)}
<label>${t('Invites a day, at most')} <input type="number" name="cap" min="1" max="50" value="${v.cap}"></label>
<label>${t('Adds people')} <select name="source"><option value="">${t('Pick a connection')}</option>${v.connections.map(c=>html`<option value="${c.id}"${c.id===v.source?html` selected`:''}>${c.name}</option>`)}</select></label>
${v.connections.length?'':html`<p class="fine">${t('Add a key with Read & edit in Settings, Apps first.')}</p>`}${v.state==='on'?html`<p class="fine">${t('Saving a change pauses it until you approve again.')}</p>`:''}
<div class="actions"><button type="button" class="primary" data-liw="approve">${t('Approve and turn on')}</button><button type="button" data-liw="save">${t('Save')}</button></div></form>`);liwCount()}
function liwCount(){const f=$('#liw-form'),c=f?.querySelector('[data-liw-count]');if(c)c.textContent=t('{} of {} characters with a long first name',liwFill(f.invite.value,LIW_LONG).length,liw.note_max)}
const liwForm=()=>{const f=$('#liw-form');return {texts:Object.fromEntries(LIW_FIELDS.map(([k])=>[k,f[k].value])),cap:Number(f.cap.value),source:f.source.value}};
document.addEventListener('click',async e=>{const b=e.target.closest('[data-liw]');if(!b)return;const act=b.dataset.liw;
 if(act==='edit'){liwDraw();liwDialog().showModal();return}
 if(act==='stop'&&!confirm(t('Stop the LinkedIn welcome? Nobody in it gets anything more.')))return;
 if(act==='approve'&&!confirm(t('Send these texts by themselves to each person this connection adds?')))return;
 b.disabled=true;try{
  if(act==='save'||act==='approve'){if(!await liwPost('linkedin_welcome_save',liwForm()))return;
   if(act==='approve'&&!await liwPost('linkedin_welcome_approve',{revision:liw.revision}))return;
   liwDialog().close();toast(act==='approve'?t('On. It starts with the next person added.'):t('Saved.'));return}
  await liwPost('linkedin_welcome_state',{do:act})}finally{b.disabled=false}});
