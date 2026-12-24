// A lazy part (dashboard_parts.LAZY 'liwelcome'): the LinkedIn welcome on the LinkedIn card (machine/people/linkedin_welcome.py,
// machine/app/linkedin_welcome.py), there while the config flag linkedin_welcome is on. connections-cards.js draws it
// only once this part is in (lazyIn('liwelcome'), else lazyRun). With the flag linkedin_sequences on, the view says so
// and the card shows LinkedIn sequences instead (the 'lsq' part, connections-li-seq.js).
// The card says whether it runs and why not, with Pause, Resume and Stop, and lists who is in it. Its texts, daily cap
// and the connection that adds people are set in a dialog of its own (a card redraws whole): Save keeps them, Approve
// and turn on saves them and approves exactly that revision. Any change pauses it until approved again.
let liw=null;
const connNeeds=n=>html`<b class="conn-needs">${t(['{} needs you','{} need you'],n)}</b>`;
const LIW_STEP={invite:'Invite next',accept:'Invited, waits for an accept',dm1:'First message next',dm2:'Second message next'};
const LIW_END={done:'Done',stopped:'Stopped',expired:'Expired'};
const liwSet=v=>{liw=v;connCardsDraw()};
async function liwPost(action,args={}){try{liwSet(await connectPost(action,args));return true}catch(e){errCaught(e);toast(e.message,true);return false}}
function liwBox(){if(liw?.sequences)return lazyIn('lsq')?lsqBox():phoneWait('lsq');if(!liw){if(liw===null){liw=false;connectPost('linkedin_welcome_view').then(liwSet,e=>{liw=null;errCaught(e)})}return ''}
 const v=liw,on=v.state==='on',needs=v.state==='paused'&&v.why||'',btn=(act,label)=>html`<button type="button" class="head-link" data-liw="${act}">${t(label)}</button>`;
 const line=on?t('LinkedIn welcome: on. Up to {} invites a day, in your work hours.',v.cap):v.state==='paused'?[t('LinkedIn welcome: paused.'),v.why||'',v.approved?'':t('Approve the texts again to turn it back on.')].filter(Boolean).join(' '):t('LinkedIn welcome: off.');
 const row=p=>html`<li><b>${p.name}</b> <span class="muted">${p.state==='waiting'?t(LIW_STEP[p.step]||''):[t(LIW_END[p.state]||''),p.why].filter(Boolean).join(': ')}</span></li>`;
 return connFold('liw',t('LinkedIn welcome'),[on?t('on'):needs?connNeeds(1):t(v.state==='paused'?'paused':'off')],needs,html`<p class="note">${line}</p>${v.people.length?html`<details><summary>${t(['{} person','{} people'],v.people.length)}</summary><ul class="crm-sync-list">${v.people.map(row)}</ul></details>`:''}
<div class="sf-actions">${btn('edit',on||v.approved?'Texts':'Set up')}${on?btn('pause','Pause'):''}${v.state==='paused'&&v.approved?btn('resume','Resume'):''}${v.state!=='off'?btn('stop','Stop'):''}</div>`)}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-liw]');if(!b)return;const act=b.dataset.liw;
 if(act==='edit'){lazyRun('liwform',()=>liwOpen());return}
 if(act==='stop'&&!confirm(t('Stop the LinkedIn welcome? Nobody in it gets anything more.')))return;
 if(act==='approve'&&!confirm(t('Send these texts by themselves to each person this connection adds?')))return;
 b.disabled=true;try{
  if(act==='save'||act==='approve'){await lazyPart('liwform');const form=liwForm();form.cap=+form.cap;if(!await liwPost('linkedin_welcome_save',form))return;
   if(act==='approve'&&!await liwPost('linkedin_welcome_approve',{revision:liw.revision}))return;
   liwDialog().close();toast(act==='approve'?t('On. It starts with the next person added.'):t('Saved.'));return}
  await liwPost('linkedin_welcome_state',{do:act})}finally{b.disabled=false}});
