// A lazy part (dashboard_parts.LAZY 'connlink'): the links into Connections (#connect=, #signed-in=), which
// openConnectLink (connections-shared.js) opens once 'connections' is in; not in it, as it is at its budget.
// Back from the provider (cloud: open_dashboard to=connect): that sign-in's form, following how it goes
// c_: the command its callback queued; f_: why the provider's answer was refused, which the account keeps for this form
function openSignedInLink(){const m=/^#signed-in=([a-z_]{1,32})(\/again)?$/.exec(location.hash);if(!m)return;
 history.replaceState(null,'',location.pathname+location.search);showTab('health');connectionsSettle();
 const s=SIGNIN_COPY[m[1]];if(s&&!ON_DASHBOARD.includes(m[1]))
  toast(t(m[2]?'Reconnected to {}.':'Connected to {}.',s.title||s.label))}
// Without one to follow: that source's form or first step, by its sign-in or its name in + Add, on any Machine. Nothing
// starts until its button, and an unknown name does nothing.
async function openConnectLinkNow(){const m=/^#connect=([a-z][a-z0-9_]*)(?:\/([cf]_[0-9a-f]{16}|stopped))?$/.exec(location.hash);if(!m)return;
 history.replaceState(null,'',location.pathname+location.search);const n=m[1];
 if(n==='codex')return lazyRun('aisheet',()=>aiSheet('codex'));
 if(!Object.prototype.hasOwnProperty.call(SIGNIN_COPY,n)){
  if(m[2]||!(await connectPost('connect_sources').catch(()=>null))?.sources?.some(v=>v.name===n))return}
 await connectPick();
 if(!m[2]){const all=connectList?.sources||[],x=all.find(v=>v.hosted_signin===n)||all.find(v=>v.name===n);
  if(x&&connectShowSource(x.name)){if(!connectSignin&&x.form){$(`#connect-add [data-connect="${x.name}"]`)?.click();
   // its first field has the focus, as from + Add; on a phone its title, so the keyboard doesn't open by itself
   if(matchMedia('(pointer:coarse)').matches)viewTop($('#connect-add'))}return}}
 const x=hostedSource(n);if(!x||!connectList.manage_url){toast(t('That sign-in didn’t finish.'),true);return}
 const command=m[2]&&m[2]!=='stopped'?m[2]:'';
 connectSignin=signinOf(x,command.startsWith('f_')?'checking':command?ON_DASHBOARD.includes(n)?'starting':'connecting':m[2]?'stopped':'intro',command);$('#connect-add').dataset.sig='';renderConnectSignin();hostedPoll();viewTop($('#connect-add'));
 if(m[2]&&sessionStorage.askFor)lazyRun('asklink',()=>askBack())}  // an AI's link led here: it says when to go back to the chat
// Reconnect on the only TickTick account (connections-cards.js): its sign-in, for that account. True once something shows.
async function ticktickAgain(account){
 connectRun=connectForm=connectSignin=null;showTab('health','add');await connectAdd(true);await connectAddSettled();
 if(connectRun)return true;
 const x=connectList?.sources.find(v=>v.name==='ticktick');
 if(!x||!(x.hosted_signin||x.signin&&!x.signin_off))return false;
 connectSignin={...signinOf(x,'intro'),another:false,account};$('#connect-add').dataset.sig='';renderConnectSignin();viewTop($('#connect-add'));return true}
