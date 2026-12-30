// A lazy part (dashboard_parts.LAZY 'chatgptask'), asked for by setupRender while The Machine's own ChatGPT sign-in could take over
// here (state.chatgpt_own.move, machine/app/chatgpt_own.py): one card at the top of To-dos, then that the switch is on its way.
// Not while no sign-in answers at all: Needs you says that, and can't be put away.
// Later puts it away for a week, a few times, and Settings, Model (settings-chatgpt.js, which starts a sign-in through cgStart too) keeps offering it.
// Its style comes with it, with the sign-in's button, here and in Settings: dark with the logo, as OpenAI asks
document.head.append(Object.assign(document.createElement('style'),{textContent:`
.cg-go{display:inline-flex;align-items:center;gap:8px;background:var(--text);color:var(--bg);border-color:transparent;white-space:nowrap}
.as-body .cg-go{justify-content:center;min-height:46px;margin:0}
.cg-go i.via-ico{flex:none;width:16px;height:16px;color:inherit;opacity:1}
.cg-ask{display:flex;align-items:center;flex-wrap:wrap;gap:14px 16px;padding:16px 20px 16px calc(var(--head-text) - 1px)}
.cg-said{flex:1 1 20em;min-width:0;display:grid;gap:4px;font-size:var(--fs-md);line-height:1.45}
.cg-said strong{color:var(--text);font-weight:var(--fw-strong)}
.cg-said span{color:var(--muted)}
.cg-said small{color:var(--muted);font-size:var(--fs-sm)}
.cg-said .cg-cut{color:var(--orange)}
.cg-expect{flex-basis:100%;margin-top:-4px;color:var(--muted);font-size:var(--fs-sm)}
.cg-acts{flex:none;display:flex;align-items:center;gap:16px}
.cg-acts .cg-go{min-height:36px;margin:0;padding:0 16px;font-size:var(--fs-sm);white-space:nowrap}
.cg-ask .link{min-height:0;margin:0;padding:4px 0;border:0;background:none;box-shadow:none;color:var(--muted);font:inherit;font-size:var(--fs-sm);text-decoration:underline;text-underline-offset:2px;white-space:nowrap}
@media(max-width:560px){.cg-ask{padding-right:16px}.cg-acts{flex-basis:100%}.cg-acts .cg-go{min-height:40px}}
`}));
const cgHere=['127.0.0.1','localhost'].includes(location.hostname),cgInApp=()=>!!(window.machineDesktop?.signIn||window.machinePhone?.signIn);
// A browser on another device: ChatGPT's page ends on one that doesn't open there, whose address they paste. So the sheet says that first
const cgPastes=()=>!cgHere&&!cgInApp();
// A work plan has one setting that only its admin can change; personal plans never read about it. Where the plan isn't known, only after a try
const CG_ADMIN='https://admin.openai.com/external-access?app=dynamic_agent&view=scopes';let cgTried=false;
const cgAdmin=c=>{const plan=(state.model_status?.plan||'').split(' ')[0],tried=cgTried||c.problem==='expired';
 return c.problem==='not_allowed'||!c.ended&&(/^(business|team)$/.test(plan)||tried&&!/^(free|go|plus|pro)$/.test(plan))};
// Nothing came back in time and the plan isn't known: most often they only took long, so it asks and doesn't tell
const cgSetting=c=>html`<small>${c.problem==='not_allowed'||/^(business|team|enterprise|edu)\b/.test(state.model_status?.plan||'')?t('Your work plan needs one setting first: set Use ChatGPT plan to Allowed.'):t('On a work plan? Set Use ChatGPT plan to Allowed first.')} <a class="link" href="${CG_ADMIN}" target="_blank" rel="noopener">${t('Open the setting')} ↗</a></small>`;
const cgAdminSaid=(c,short)=>html`${short?'':cgSetting(c)}<small>${t('Not the admin?')} <button type="button" class="link" data-cg-note>${t('Copy a note for them')}</button></small>`;
// Free can't use it: said before the press wherever the plan isn't known (known free: nothing is offered, chatgpt_own.chatgpt_own_free)
const cgMaybeFree=()=>!/^(go|plus|pro|business|team|enterprise|edu)\b/.test(state.model_status?.plan||''),cgPaid=c=>!c.problem&&!c.signed_in&&cgMaybeFree();
// OpenAI's page warns about every app that registers itself, as ours does: said before they see it
const cgExpect=paid=>html`<small class="cg-expect">${paid?t('Needs a paid plan.')+' ':''}${t('ChatGPT’s page will say it hasn’t verified The Machine. That’s expected.')}</small>`;
// What it asks and what it gives, the same words in both places
// They use their plan for all of it already, so the sentence above the button is the yes to both (chatgpt_own.MOVED, kept with the date)
const cgYes=()=>t('It uses your plan as it does now, also for the reviews, briefs and drafts it does by itself.');
const cgSpare=()=>t('Your ChatGPT plan then takes over when Included AI is used up, also for the reviews, briefs and drafts it does by itself.');
const cgCut=()=>t('Your Machine restarted before the sign-in was done. Try again.');  // here, in the sheet and in Settings
// Someone new to it here: from the sign-in on their plan is the AI of this Machine (chatgpt_own.START, kept with the date)
const cgStartSaid=()=>[t('Use your ChatGPT plan'),t('Your Machine then works on your ChatGPT plan: what you ask it, and the reviews, briefs and drafts it does by itself. The messages for these go to OpenAI.')];
const cgWhy=c=>c.start?cgStartSaid():c.stands_in?[t('ChatGPT ended your sign-in.'),t('Included AI does the work until you sign in again.')+(c.ended&&c.problem!=='other_account'?'':' '+t('It then uses your plan as before, also for the reviews, briefs and drafts it does by itself.'))]
 :c.dead?[t('ChatGPT ended your sign-in.'),t('Nothing new gets checked or prepared until you sign in again.')+(c.ended&&c.problem!=='other_account'?'':' '+t('It then uses your plan as before, also for the reviews, briefs and drafts it does by itself.'))]
 :c.backup?[c.ended?t('ChatGPT ended your sign-in.'):t('Keep ChatGPT as your backup'),(c.ended?t('Sign in again.'):t('Sign in once more, now for The Machine itself.'))+' '+cgSpare()]
 :c.ended?[t('ChatGPT ended your sign-in.'),t('Your Machine still works. Sign in again and answers come faster.')+(c.problem==='other_account'?' '+cgYes():'')]
 :[t('The Machine has a new way to sign in to ChatGPT.'),t('Sign in once more and answers come faster.')+' '+cgYes()];
// Once all is said yes to: the switch is the Machine's, and done is only said when it is
const cgSoon=c=>c.slow?t('Signed in. Your Machine switches over by itself as soon as it can.'):t('Signed in. Your Machine switches over in a few minutes.');
const cgPost=async args=>{const r=await sharePost('chatgpt_own',args);state.chatgpt_own=r.chatgpt_own;return r};
// OpenAI's page, opened in the press itself, so the browser allows it
async function cgStart(another=false){const tab=!DEV.phoneApp&&!cgInApp()&&!window.machineDesktop?window.open('about:blank','_blank'):null;if(tab)tab.opener=null;
 try{const r=await cgPost({do:'sign_in',another,...(state.chatgpt_own?.start||state.chatgpt_own?.move==='sign_in'?{background:true}:{}),...(cgHere?{}:{away:true})});if(r.url){if(tab)tab.location.href=r.url;else location.assign(r.url)}}catch(e){tab?.close();throw e}}
function chatgptAsk(){const c=state.chatgpt_own,move=c?.move;if(c?.done){c.done=false;notice(t('Done. Your Machine now works with your new sign-in.'));cgPost({do:'told'}).catch(errCaught)}
 const show=!c?.later&&!settingUp()&&(move==='sign_in'&&!c.waiting&&!c.dead||move==='switching'&&!c.slow);let el=$('#chatgpt-ask');
 if(!show){if(el)el.hidden=true;return}
 if(!el){el=make('div',{id:'chatgpt-ask',class:'setup-card cg-ask',role:'region','aria-label':'ChatGPT'});$('#setup-card').before(el);el.addEventListener('click',cgAskClick)}
 const off=el.dataset.busy?raw(' disabled'):'',[head,line]=move==='switching'?[cgSoon(c)]:cgWhy(c);
 const h=move==='switching'?html`<div class="cg-said" role="status"><strong>${head}</strong></div>`
 :html`<div class="cg-said"><strong>${head}</strong><span>${line}${cgPaid(c)&&!c.backup?' '+t('It needs a paid plan: Go, Plus, Pro or Business.'):''}</span>${c.problem==='restarted'?html`<small class="cg-cut">${cgCut()}</small>`:''}${cgAdmin(c)?cgAdminSaid(c):''}</div><div class="cg-acts"><button type="button" class="cg-go" data-cg-ask="go"${off}><i class="via-ico via-chatgpt" aria-hidden="true"></i><span>${t('Sign in with ChatGPT')}</span></button><button type="button" class="link" data-cg-ask="later"${off}>${t('Later')}</button></div>${cgPastes()?'':cgExpect(c.backup&&cgPaid(c))}`;
 if(el.dataset.shown!==h.s){el.dataset.shown=h.s;setHTML(el,h)}el.hidden=false}
async function cgAskClick(e){const what=e.target.closest('[data-cg-ask]')?.dataset.cgAsk,el=$('#chatgpt-ask');if(!what||el.dataset.busy)return;el.dataset.busy=1;
 try{if(what==='go'){const steps=cgPastes();if(!steps)await cgStart();lazyRun('aisheet',()=>aiSheet('own',{steps}))}
  else await cgPost({do:'later'})}
 catch(err){errCaught(err);toast(err.message,true)}finally{delete el.dataset.busy;chatgptAsk();self.chatgptOwnDraw?.()}}
document.addEventListener('click',async e=>{if(!e.target.closest('[data-cg-note]'))return;
 try{await navigator.clipboard.writeText(t('Could you allow open-source apps to use our ChatGPT plan? It’s one setting: open {} and set “Use ChatGPT plan” to Allowed. It takes a global admin. I’d like to use it with The Machine (https://themachine.computer).',CG_ADMIN));toast(t('Copied. Send it to your admin.'))}catch(err){errCaught(err);toast(t('Couldn’t copy.'),true)}});
