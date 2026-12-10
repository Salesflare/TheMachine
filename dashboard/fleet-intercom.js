async function fleetReadWatch(){clearTimeout(fleetReadWatch.timer);try{const r=await fleetPost('fleet_share_state');
 if(r.state==='started'||r.state==='connecting'){fleetReadWatch.timer=setTimeout(fleetReadWatch,2500);return}
 if(r.state==='done'){toast(t('Intercom shared with read-only access.')+(fleetReadWatch.old?' '+t('To revoke the old sign-in, uninstall The Machine in Intercom and reconnect to restore replies.'):''));if(!$('#fleet').hidden)await fleetView();await refresh()}
 else if(r.state==='failed')toast(r.error,true)}catch(err){errCaught(err)}}
async function fleetShare(btn,args={fleet:btn.dataset.fleet,account:btn.dataset.shareRo}){btn.disabled=true;try{const r=await fleetPost('fleet_share',args);
 if(r.url){const tab=DEV.phoneApp?null:window.open('about:blank','_blank');if(!tab)return location.assign(r.url);tab.opener=null;tab.location.href=r.url;fleetReadWatch.old=!args.members;fleetReadWatch();return}
 toast(`Shared with ${r.shared_with} ${r.shared_with===1?'Machine':'Machines'}.`);await fleetView()}catch(err){errCaught(err);toast(err.message,true)}finally{btn.disabled=false}}
