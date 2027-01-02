// A lazy part (dashboard_parts.LAZY 'connlink'): the links into Connections (#connect=, #signed-in=), which
// openConnectLink (connections-shared.js) opens once 'connections' is in; not in it, as it is at its budget.
// Back from the provider (cloud: open_dashboard to=connect): that sign-in's form, following how it goes
// c_: the command its callback queued; f_: why the provider's answer was refused, which the account keeps for this form
function openSignedInLink(){const m=/^#signed-in=([a-z_]{1,32})(\/again)?$/.exec(location.hash);if(!m)return openReconnectLink();
 history.replaceState(null,'',location.pathname+location.search);if(m[1]==='slack')lazyRun('ownemoji',async()=>await emoBack()||signedInShow(m));else signedInShow(m)}
function signedInShow(m){showTab('health');connectionsSettle(()=>{picksDue(m[1]);chatBack()});
 const s=SIGNIN_COPY[m[1]];if(s&&!ON_DASHBOARD.includes(m[1]))
  toast(t(m[2]?'Reconnected to {}.':'Connected to {}.',s.title||s.label))}
// A notice about a source that stopped (machine/app/source_stopped.py): its Reconnect, the one its Needs you line has. That
// one opens the form for the right account; without one (its organization blocks it), its card. Works again: Connections.
function openReconnectLink(){const m=/^#reconnect=([a-f0-9]{12})$/.exec(location.hash);if(!m||shownCached)return;
 history.replaceState(null,'',location.pathname+location.search);showTab('health');
 const all=(state.connectors||[]).filter(c=>c.stop_ref===m[1]),li=[...document.querySelectorAll('#needs-you li')].find(x=>all.some(c=>c.id===x.dataset.needs)),b=li?.querySelector('button');
 if(b)b.click();else if(all[0])cardShow(all[0].id,true);else toast(t('Solved: it reads again.'))}
// Without one to follow: that source's form or first step, by its sign-in or its name in + Add, on any Machine. Nothing
// starts until its button, and an unknown name does nothing.
async function openConnectLinkNow(){const m=/^#connect=([a-z][a-z0-9_]*)(?:\/([cf]_[0-9a-f]{16}|stopped))?$/.exec(location.hash);if(!m)return;
 if(/^chatgpt(_setup)?$/.test(m[1])&&!state.chatgpt_own&&shownCached)return;  // the live status says it, and comes back to this link
 history.replaceState(null,'',location.pathname+location.search);const n=m[1];
 if(n==='slack'&&m[2]&&await lazyPart('ownemoji').then(()=>emoBack(m[2][0]==='f'),()=>0))return;  // Allow, pressed at a message: back to it; f_: it was another workspace
 if(n==='chatgpt')return state.chatgpt_own?lazyRun('aisheet',()=>aiSheet('own',{steps:true})):toast(t('This isn’t available on this Machine.'),true);
 // From their account's setup: a step of it (shell-ai-setup.js), or straight back where that can't be
 if(n==='chatgpt_setup')return lazyRun('aisheet',()=>state.chatgpt_own?aiSheet('own',{steps:true,setup:1}):asAway());
 if(n==='slack_bot')return lazyRun('slackbot',()=>botBack(m[2]));
 if(n==='codex')return lazyRun('aisheet',()=>aiSheet('codex'));
 await connectLinkTo(m,n);if(!m[2])connectLinkOn(n)}
// Its setup already waits on Google's page, opened in a browser that can't finish it (handOpen): then that step takes the new
// form's place (any other setup stays as it is: its form's Connect starts it anew). Asked once that form shows, so no link ever waits for it, and not when they went on meanwhile
async function connectLinkOn(n){const cut=connectCut,r=await connectPost('connect_running').catch(()=>null);
 if(r?.source!==n||!r.session||!r.question?.google||cut!==connectCut||connectRun||[...document.querySelectorAll('#connect-add input')].some(f=>f.type!=='checkbox'&&f.type!=='radio'&&f.value!==f.defaultValue))return;
 connectForm=connectSignin=connectGbrain=null;connectRun=r;$('#connect-add').dataset.sig='';renderConnectRun();connectPoll()}
async function connectLinkTo(m,n){
 if(!Object.prototype.hasOwnProperty.call(SIGNIN_COPY,n)){
  if(m[2]||!(await connectPost('connect_sources').catch(()=>null))?.sources?.some(v=>v.name===n))return}
 await connectPick();
 if(!m[2]){const all=connectList?.sources||[],x=all.find(v=>v.hosted_signin===n)||all.find(v=>v.name===n);
  if(x&&connectShowSource(x.name)){if(!connectSignin&&x.form){$(`#connect-add [data-connect="${x.name}"]`)?.click();
   // its first field has the focus, as from + Add; on a phone its title, so the keyboard doesn't open by itself
   if(matchMedia('(pointer:coarse)').matches)viewTop($('#connect-add'))}return}}
 const x=hostedSource(n);if(!x||!connectList.manage_url){toast(t('That sign-in didn’t finish.'),true);return}
 const command=m[2]&&m[2]!=='stopped'?m[2]:'';
 connectSignin=signinOf(x,command.startsWith('f_')?'checking':command?ON_DASHBOARD.includes(n)?'starting':'connecting':m[2]?'stopped':'intro',command);
 // Which account and side it was for, so Try again doesn't make a new one
 let was;try{was=JSON.parse(sessionStorage.signinFor||'null')}catch{}
 delete sessionStorage.signinFor;if(m[2]&&was?.via===n){delete was.via;Object.assign(connectSignin,was)}
 $('#connect-add').dataset.sig='';renderConnectSignin();hostedPoll();viewTop($('#connect-add'));
 if(m[2]&&sessionStorage.askFor)lazyRun('asklink',()=>askBack())}  // an AI's link led here: it says when to go back to the chat
// Reconnect on the only TickTick account, or on Search Console with the owner's own Google app (connections-cards.js): its
// sign-in through the control plane where there is one, for that account. True once something shows; else the other way.
async function signinAgain(name,account){
 connectRun=connectForm=connectSignin=null;showTab('health','add');await connectAdd(true);await connectAddSettled();
 if(connectRun)return true;
 const x=connectList?.sources.find(v=>v.name===name),email=name==='search_console'&&connectCard({account})?.email;
 if(!x||!(x.hosted_signin||x.signin&&!x.signin_off))return false;
 connectSignin={...signinOf(x,'intro'),another:false,account,...(email?{email}:{})};$('#connect-add').dataset.sig='';renderConnectSignin();viewTop($('#connect-add'));return true}
