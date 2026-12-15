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
 const known=state.manage_url&&Object.keys(SIGNIN_COPY).includes(n);
 if(!m[2]){let all;connectPicking=true;try{if(known)showTab('health','add');all=(await connectPost('connect_sources').catch(()=>0))?.sources||[]}finally{connectPicking=false}
  const x=all.find(v=>v.hosted_signin===n)||all.find(v=>v.name===n);
  if(x){connectRun=connectSignin=connectForm=connectGbrain=null;await connectOpenNow(x.name);if(!connectSignin&&x.form){$(`#connect-add [data-connect="${x.name}"]`)?.click();
   // its first field has the focus, as from + Add; on a phone its title, so the keyboard doesn't open by itself
   if(matchMedia('(pointer:coarse)').matches)viewTop($('#connect-add'))}return}}
 if(!known)return;
 connectRun=null;connectForm=null;showTab('health','add');await connectAdd(true);
 // Allow edits, Allow Sheets and Slides (and edits to them): its Docs source
 const src=/^(\w+_docs)_/.exec(n)?.[1],docs=src&&connectList?.sources.find(v=>v.hosted_signin===src);
 const x=n==='codex'?connectList?.codex&&codexSource():docs?{...docs,hosted_signin:n}:connectList?.sources.find(v=>v.hosted_signin===n);if(!x||!connectList.manage_url)return;const command=m[2]&&m[2]!=='stopped'?m[2]:'';
 connectSignin=signinOf(x,command.startsWith('f_')?'checking':command?ON_DASHBOARD.includes(n)?'starting':'connecting':m[2]?'stopped':'intro',command);$('#connect-add').dataset.sig='';renderConnectSignin();hostedPoll();viewTop($('#connect-add'));
 if(m[2]&&sessionStorage.askFor)lazyRun('asklink',()=>askBack())}  // an AI's link led here: it says when to go back to the chat
