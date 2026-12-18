// Settings, Export's Everything on a hosted Machine (loaded by loadExport when export_status says hosted): the owner's
// server packs it and it downloads straight from there (/_export/...), through the owner's sign-in on this very host
// (the control plane's cloud/web/machine_security.py, /_machine/export; a change only from this page). It replaces the
// Everything entry of EXPORT_OPTIONS, which hands a self-hosted Machine to the one it replaced. Made without a passphrase, it opens with an export code the control plane answers
// once: kept on this page only, until it reloads. Read every 3 s while it packs, only while Settings is open.
var hostEx={v:null,code:null,timer:null};
async function hostExCall(action,args){const body=action?{action,...args}:null;const r=await fetch('/_machine/export',{credentials:'same-origin',redirect:'manual',...(body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{})});
 let d=null;try{d=await r.json()}catch{}if(!r.ok)throw Error(t(d?.error&&d.error!=='signed out'?d.error:'Can’t reach your account right now.'));
 if(action==='start')hostEx.code=d.code||null;hostEx.v=d.export;return d}
async function hostExLoad(){clearTimeout(hostEx.timer);try{await hostExCall()}catch(err){errCaught(err)}renderExport();
 if(hostEx.v?.state==='running'&&!$('#settings').hidden)hostEx.timer=setTimeout(hostExLoad,3000)}
const hostOwn=EXPORT_OPTIONS.find(o=>o.id==='everything'),hostOr=(name,fn)=>(v,...a)=>v?.hosted?fn(v,...a):hostOwn[name](v,...a);
exportOption({...hostOwn,
 actions:hostOr('actions',()=>{const e=hostEx.v;if(e?.state==='running')return'';
  if(e?.state==='ready')return html`<a class="btn-link primary" href="${/^\/_export\//.test(e.download)?e.download:'#'}" download>${t('Download')}</a><button type="button" class="quiet" data-export-go="everything:delete">${t('Delete')}</button>`;
  return exportForm?'':html`<button type="button" class="head-link" data-export-go="everything:form">${t(e?.state==='failed'?'Try again':'Export')}</button>`}),
 line:hostOr('line',()=>{const e=hostEx.v;if(!e)return'';if(e.state==='running')return t('Exporting…');if(e.state==='failed')return t(e.error);
  return t('Ready, {}. Kept until {}.',e.size,exportWhen(e.until))}),
 body:hostOr('body',()=>{const e=hostEx.v;
  if(exportForm&&e?.state!=='running')return html`<form class="export-form" id="hexport-form"><label><span>${t('Passphrase')}</span><input type="password" id="export-pass" autocomplete="new-password" minlength="10" placeholder="${t('Optional, at least 10 characters')}"></label><small>${t('Without one, you get an export code.')}</small><label class="export-check"><input type="checkbox" id="export-keys"><span>${t('Include keys and tokens')}<small>${t('Saves connecting your sources again. Needs a passphrase.')}</small></span></label><div class="actions"><button type="submit" class="primary">${t('Start export')}</button><button type="button" class="ghost" data-export-go="everything:cancel">${t('Cancel')}</button></div></form>`;
  const box=hostEx.code?html`<div class="export-code"><strong>${t('Export code')}</strong><code translate="no">${hostEx.code}</code><small>${t('Write it down now. It isn’t shown again.')}</small></div>`:'';
  if(e?.state!=='ready')return box;
  const code=box||(e.with_code?html`<small class="export-fine">${t('It opens with the export code shown when it was made.')}</small>`:'');
  return html`${code}${e.includes_keys?html`<small class="export-fine">${t('Keys and tokens are in it. Keep the file safe.')}</small>`:''}${exportContents(e)}`}),
 go:(what,el,v)=>v?.hosted?hostGo(what):hostOwn.go(what,el,v)});
async function hostGo(what){if(what==='form'||what==='cancel'){exportForm=what==='form';renderExport();if(exportForm)$('#export-pass')?.focus();return}
  if(what==='delete'){await hostExCall('delete');hostEx.code=null;renderExport()}}
$('#settings-export').addEventListener('submit',async e=>{const f=e.target;if(f.id!=='hexport-form')return;const b=f.querySelector('[type=submit]');
 try{const pass=$('#export-pass').value,keys=$('#export-keys').checked;
  if(pass&&pass.length<10)throw Error(t('Pick a passphrase of at least {} characters, or none.',10));
  if(keys&&!pass)throw Error(t('Keys and tokens need a passphrase you pick.'));
  await hostExCall('start',{passphrase:pass,keys});exportForm=false;hostExLoad()}
 catch(err){errCaught(err);notice(err.message,true);b.disabled=false}});
