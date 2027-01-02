// The sign-in sheet (shell-ai-signin.js) after a sign-in while Included AI does the work: who does it from now on, as the
// account says (GET /_machine/ai). Included AI picked: it goes on, with one button to their own. A stand-in, no AI of
// their own before, or a month used up: theirs takes over by itself. No answer: only that they are signed in.
// s.pick draws the sheet meanwhile; s.busy keeps a page that comes back from asking the test question already.
const asAI=async body=>{const r=await asSoon(fetch('/_machine/ai',{credentials:'same-origin',redirect:'manual',cache:'no-store',...body&&{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}}));
 if(!r.ok)throw Error('unavailable');return r.json()};
async function asIncluded(s){s.busy=1;const n=AS_NAME[s.p],a=await asAI().catch(()=>null);if(aiSi!==s)return;
 const own=a?.want==='own'||a?.used_up&&a.over?.state!=='off',chosen=a?.want==='included'&&!own;
 if(!chosen)return asEnd(s,own?t('Signed in. Your {} takes over from Included AI by itself.',n):t('You’re signed in to {}.',n));
 s.title=()=>t('Use your {} now?',n);s.use=()=>asUse(s);s.pick=()=>html`<p role="status">${t('You’re signed in to {}.',n)}${a.used_up?'':' '+t('Included AI is still doing the work.')}</p>${asGo('use',t('Use your {}',n))}<div class="as-more">${asLink('close',t('Not now'))}</div>`;
 s.say='included';asDraw();asKept(null);needsYouPlace()}
// Their press: Settings, Model's own switch (aiSourceCall), followed until their AI does the work; then the test question
async function asUse(s){s.title=()=>t('Change your AI');s.pick=()=>asWait(t('Switching to your own AI…'));s.say=null;asDraw();const until=Date.now()+3e5;
 await Promise.race([sharePost('ai_switch',{to:'own'}).catch(()=>{}),new Promise(r=>setTimeout(r,1500))]);let sent=0;
 while(aiSi===s){let a=null;try{a=await asAI(sent?null:{source:'own'});sent=1}catch(e){errCaught(e)}if(aiSi!==s)return;
  if(sent&&a?.want==='own'&&a.source==='own'){await asSoon(refresh()).catch(()=>{});if(aiSi!==s)return;s.pick=s.title=null;s.busy=s.lapsed=0;if(lazyIn('aisource'))aiSourceCall();return asTest(s,true)}
  if(a?.error||Date.now()>until){s.title=asStays;s.pick=()=>html`<p role="status">${t('The switch didn’t finish.')}${a?.source==='included'?' '+t('Included AI is still doing the work.'):''}</p>${asGo('use',t('Try again'))}<div class="as-more">${asLink('close',t('Not now'))}</div>`;return asDraw()}
  await new Promise(r=>setTimeout(r,4000))}}
