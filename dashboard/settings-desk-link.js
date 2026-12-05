// A to-do's link from a task app (task_sync's "Open in The Machine" or "Chat", #card=<id> or #chat=<id>), opened in a
// browser on a computer with the desktop app (its robot left 'desk' here, settings-device.js deskTaken): a toast offers
// to open that to-do in the app, computer.themachine.desktop://open?card=<id> (desktop/src/link.rs). Not on a phone,
// inside the desktop app, or on the robot's own ?desk= opening (the address the page was opened at: settings-device.js
// takes ?desk= off). Loaded only for a page opened at such a link (dashboard_parts.LAZY, desk), off the first load.
const deskAt=/^#((?:card|chat)=[a-f0-9]{16})$/.exec(location.hash)?.[1];
if(deskAt&&devStore.get('desk')&&!desktopApp&&!onPhone()&&!/[?&]desk=/.test(performance.getEntriesByType('navigation')[0]?.name||location.href)){
 DEVICE_ACTIONS.push({id:'desk-open',label:'Open in the desktop app',available:()=>true,run:()=>{location.href='computer.themachine.desktop://open?'+deskAt}});
 const offer=()=>toastAct('Open this to-do in the desktop app?',{id:'desk-open',label:'Open'});
 if(document.readyState==='complete')offer();else addEventListener('load',offer)}
