// Settings, Account's lines only a hosted Machine has, from the control plane's summary: a trial without a card, an
// open payment and a plan that ends, each with its one way out; backups and connected accounts; its data and the email
// sign-in data. Keep plan works right here (/_machine/billing); a card and paying open the account's own pages (a hop,
// then Stripe).
// Not in 'settings', which is at its budget. acctBill(d): {top, machine, data: rows; ends: Keep plan}
Object.assign(ACCT_GO,{card:'Add a card',pay:'Pay now',signin_data:'Download'});ACCT_BUY.add('card').add('pay');
function acctBill(d){const p=d.plan,tr=d.trial,late=d.overdue,bk=d.backup,ex=d.export,c=d.connections||[],sd=acctGo(d,'signin_data'),top=[],machine=[],data=[];
 if(tr&&!tr.card&&acctGo(d,'card'))top.push(acctRow(esc(t('Free trial')),esc(tr.state==='grace'?t('Ended. Your Machine goes offline on {}.',acctDay(tr.offline_on)):t('Until {}',acctDay(tr.trial_ends))),acctGo(d,'card'),true));
 if(late)top.push(acctRow(esc(t('Payment failed')),esc(t('On {0}. Your Machine pauses on {1}.',acctDay(late.since),acctDay(late.pause))),acctGo(d,'pay'),true));
 if(d.server){if(bk)machine.push(acctRow(esc(t('Backups')),[t('Each night, encrypted, kept in the EU'),bk.last?t('Last: {}',humanDay(new Date(bk.last))):t('First one tonight')].map(esc).join(' · ')));
  machine.push(`<div><span class="grow">Connected accounts<small>${c.length?c.map(x=>esc(x.service)+': '+esc(x.email)).join('<br>'):'None yet'}</small></span>${acctGo(d,'connections')}</div>`)}
 if(ex)data.push(acctRow(esc(t('Your data')),esc(ex.ready?t('Your export is ready until {}.',acctDay(ex.until)):t('Export everything to run it on your own computer.')),acctGo(d,'data')));
 if(sd)data.push(acctRow(esc(t('Email sign-in data')),esc(t('When we sent you sign-in codes.')),sd));
 return{top,machine,data,ends:p?.resumable?`<button type="button" class="head-link" data-buy data-acct-resume${acct.keeping?' disabled':''}>${esc(t('Keep plan'))}</button>`:''}}
$('#acct-list').addEventListener('click',async e=>{const b=e.target.closest('[data-acct-resume]');if(!b||acct.keeping)return;acct.keeping=true;renderAccount();
 try{const r=await fetch('/_machine/billing',{method:'POST',credentials:'same-origin',redirect:'manual',headers:{'Content-Type':'application/json'},body:JSON.stringify({action:'resume'})});
  const v=await r.json().catch(()=>({}));if(!r.ok)throw Error(v.error||'Can’t reach your account right now. Try again.');acct.data={...v,hop:true};acct.at=Date.now();notice(t('Plan kept'))}
 catch(err){errCaught(err);notice(t(err.message),true)}finally{acct.keeping=false;renderAccount()}});
