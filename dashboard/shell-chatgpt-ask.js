// A lazy part (dashboard_parts.LAZY 'chatgptask'), asked for by setupRender while The Machine's own ChatGPT sign-in could take over
// here (state.chatgpt_own.move, machine/app/chatgpt_own.py): one card at the top of To-dos. First to sign in, then for the second yes;
// Later puts it away for good, and Settings, Model (settings-chatgpt.js, which starts a sign-in through cgStart too) keeps offering it.
const cgHere=['127.0.0.1','localhost'].includes(location.hostname),cgInApp=()=>!!(window.machineDesktop?.signIn||window.machinePhone?.signIn);
// A work plan has one setting that only its admin can change; personal plans never read about it. Where the plan isn't known, only after a try
const CG_ADMIN='https://admin.openai.com/external-access?app=dynamic_agent&view=scopes';let cgTried=false;
const cgAdmin=c=>{const plan=(state.model_status?.plan||'').split(' ')[0],tried=cgTried||c.problem==='expired';
 return c.problem==='not_allowed'||!c.ended&&(/^(business|team)$/.test(plan)||tried&&!/^(free|go|plus|pro)$/.test(plan))};
const cgAdminSaid=()=>html`<small>${t('Your work plan needs one setting first: set Use ChatGPT plan to Allowed.')} <a class="link" href="${CG_ADMIN}" target="_blank" rel="noopener">${t('Open the setting')} ↗</a></small><small>${t('Not the admin?')} <button type="button" class="link" data-cg-note>${t('Copy a note for them')}</button></small>`;
// What it asks and what it gives, the same words in both places
const cgWhy=()=>[t('The Machine has a new way to sign in to ChatGPT.'),t('Sign in once more and answers come faster, on the plan you have.')];
const cgPost=async args=>{const r=await sharePost('chatgpt_own',args);state.chatgpt_own=r.chatgpt_own;return r};
// OpenAI's page, opened in the press itself, so the browser allows it
async function cgStart(another=false){const tab=!DEV.phoneApp&&!cgInApp()&&!window.machineDesktop?window.open('about:blank','_blank'):null;if(tab)tab.opener=null;
 try{const r=await cgPost({do:'sign_in',another,...(cgHere?{}:{away:true})});if(r.url){if(tab)tab.location.href=r.url;else location.assign(r.url)}}catch(e){tab?.close();throw e}}
function chatgptAsk(){const c=state.chatgpt_own,move=c?.move,show=!c?.later&&!settingUp()&&(move==='sign_in'&&!c.waiting||move==='background');let el=$('#chatgpt-ask');
 if(!show){if(el)el.hidden=true;return}
 if(!el){el=make('div',{id:'chatgpt-ask',class:'setup-card cg-ask',role:'region','aria-label':'ChatGPT'});$('#setup-card').before(el);el.addEventListener('click',cgAskClick)}
 const [head,line]=move==='background'?[t('You’re signed in to ChatGPT.'),t('May your Machine also use it for work it does by itself? That’s reviews, briefs and drafts.')]:cgWhy(),off=el.dataset.busy?raw(' disabled'):'';
 const h=html`<div class="cg-said"><strong>${head}</strong><span>${line}</span>${move==='sign_in'&&cgAdmin(c)?cgAdminSaid():''}</div><div class="cg-acts">${move==='background'?html`<button type="button" class="primary" data-cg-ask="yes"${off}>${t('Allow')}</button>`:html`<button type="button" class="cg-go" data-cg-ask="go"${off}><i class="ai-mark via-ico via-chatgpt" aria-hidden="true"></i><span>${t('Sign in with ChatGPT')}</span></button>`}<button type="button" class="link" data-cg-ask="later"${off}>${t('Later')}</button></div>`;
 if(el.dataset.shown!==h.s){el.dataset.shown=h.s;setHTML(el,h)}el.hidden=false}
async function cgAskClick(e){const what=e.target.closest('[data-cg-ask]')?.dataset.cgAsk,el=$('#chatgpt-ask');if(!what||el.dataset.busy)return;el.dataset.busy=1;
 try{if(what==='go'){const going=cgStart();showSettings('model');await going}
  else{await cgPost(what==='yes'?{do:'background',on:true}:{do:'later'});if(what==='yes')notice(t('Done. Your Machine now works with your new sign-in.'))}}
 catch(err){errCaught(err);toast(err.message,true)}finally{delete el.dataset.busy;chatgptAsk();self.chatgptOwnDraw?.()}}
document.addEventListener('click',async e=>{if(!e.target.closest('[data-cg-note]'))return;
 try{await navigator.clipboard.writeText(t('Could you allow open-source apps to use our ChatGPT plan? It’s one setting: open {} and set “Use ChatGPT plan” to Allowed. It takes a global admin. I’d like to use it with The Machine (https://themachine.computer).',CG_ADMIN));toast(t('Copied. Send it to your admin.'))}catch(err){errCaught(err);toast(t('Couldn’t copy.'),true)}});
