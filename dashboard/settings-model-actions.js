// Settings, Model's three actions, loaded on their press (settings-models.js): Use a reset, also on the limit banner and on a
// to-do (todos-reset-nudge.js), after its confirm; Done on the line about training; and
// the whole test of a model none of us checked (machine/quiet_trial.py), followed until it is done.
async function modelAction(action,args){try{const d=await request('api/action',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify({action,args:args||{}})});
 if(d.model_status)state.model_status=d.model_status;if(d.model_usage)state.model_usage=d.model_usage;renderModelUsage();return d}catch(err){errCaught(err);notice(err.message,true)}}
async function modelAct(b){if(b.disabled)return;if(b.matches('[data-ai-train-done]'))return aiTrainDone(b);if(b.dataset.modelTrial)return modelTrial(b);
 const n=state.model_status?.resets?.available||0;
 if(!confirm(t(['This uses 1 of your {} reset. Your ChatGPT usage limits start over now.','This uses 1 of your {} resets. Your ChatGPT usage limits start over now.'],n)))return;b.disabled=true;
 const d=await modelAction('model_reset',{key:crypto.randomUUID()});b.disabled=false;if(!d)return;
 notice(t(({reset:'Usage reset. Your limits start over now.',nothingToReset:'Nothing to reset right now; no reset was used.',noCredit:'No reset was available.',alreadyRedeemed:'That reset was already used.'})[d.outcome]||'Done.'))}
// Hidden at once, kept on the Machine
async function aiTrainDone(b){b.disabled=true;
 const was=state.ai_training;state.ai_training={...was,state:'done'};renderModelUsage();
 const d=await modelAction('ai_training_done',{provider:b.dataset.aiTrainDone});if(d?.ai_training)state.ai_training=d.ai_training;else if(!d){state.ai_training=was;renderModelUsage()}}
async function modelTrial(b){b.disabled=true;const d=await modelAction('model_trial',{model:b.dataset.modelTrial});b.disabled=false;if(!d)return;state.model_trials=d.model_trials;renderModelUsage();
 while((state.model_trials||[]).some(r=>r.state==='testing')){await new Promise(r=>setTimeout(r,4000));await refresh().catch(()=>{})}renderModelUsage()}
