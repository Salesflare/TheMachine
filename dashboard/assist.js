// A lazy part (dashboard_parts.LAZY 'assist'), the Android app only: the phone's assistant gesture, and Settings' row for it.
// The gesture (or the icon's Talk) opens the app here (AssistActivity, machineAssist): Talk at once, or New to-do with the
// microphone where Talk isn't ready. here: the app was already on screen. Else Back ends it and leaves the app, to where the
// owner was (machineAssistBack, asked first by MainActivity).
let assist=null;
const assistReady=async(ok,ms)=>{for(const end=Date.now()+ms;!ok();await new Promise(r=>setTimeout(r,50)))if(Date.now()>end)return false;return true};
const assistTop=()=>modals.filter(d=>d.open).at(-1);
async function assistOpen(here){const mine=assist={here,at:''},part=lazyPart('talk').catch(()=>{});lazyPart('voice').catch(()=>{});  // its view needs the part in
 if(!await assistReady(()=>Array.isArray(state?.suggestions)&&csrfLive,60000)||assist!==mine)return;
 if(talkInfo.ready===null){talkLoad();await assistReady(()=>talkInfo.ready!==null,3000)}
 await part;
 // Never the microphone for someone who left; the gesture itself comes just before the page counts as visible
 if(!await assistReady(()=>!document.hidden,3000)||assist!==mine)return;
 const live=talk&&talk.state!=='error',todo=!talkOk();
 if(live&&!talk.main)return;  // a to-do's own Talk goes on
 for(let d;(d=assistTop())&&!(todo&&d.id==='new-card');){backCancel(d);if(d.open)return}  // something open that asks to stay
 drawerClose();
 if(todo){await Promise.all([lazyPart('newtodo'),lazyPart('voice')]);if(assist!==mine)return;ncOpen();const b=$('#new-card [data-mic]');if(b&&!mic)micStart(b,0)}
 else if(live)talkGoView();else{if(talk)talkEnd();talkMain();await assistReady(talkViewOn,3000)}
 mine.at=location.href}
// true: that was all of it, so the app goes to the background. Someone who went on in the app keeps the app's own Back.
window.machineAssistBack=()=>{const a=assist,top=assistTop();if(!a?.at||a.here)return false;
 if(location.href!==a.at){assist=null;return false}
 if(top){if(top.id!=='new-card')return false;backCancel(top);if(top.open)return false}
 assist=null;if(talkViewOn()){talkEnd();history.back()}
 return true};
// Settings, General, This device: whether The Machine is the phone's assistant app, and the way to Android's own list (no app
// may make itself the assistant)
let assistRowAt=null;
async function assistRow(){let s='';try{s=(await window.machinePhone.assistant()).state}catch{}
 if(!assistRowAt){if(s!=='on'&&s!=='off')return;assistRowAt=document.createElement('div');assistRowAt.id='device-assist';deviceRows.push.after(assistRowAt)}
 const on=s==='on',talks=talkOk();
 putHTML(assistRowAt,html`<span class="grow"><strong>${talks?t('Talk from any app'):t('Add a to-do from any app')}</strong><small>${on?t('On. Swipe in from a bottom corner, or hold the power button.'):t('Pick The Machine under Digital assistant app.')}</small></span><span class="device-act"><button type="button" data-assist-choose>${on?t('Change'):t('Choose')}</button></span>`)}
document.addEventListener('click',async e=>{if(!e.target.closest('[data-assist-choose]'))return;
 if((await window.machinePhone.assistant(true)).state==='none')toast(t('Open your phone’s settings and look for Digital assistant app.'),true)});
