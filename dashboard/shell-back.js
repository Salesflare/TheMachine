// Phone back closes the top dialog or sheet: each adds a history step; closed otherwise, back skips that step
let backLayers=[],backSeq=0,backSkip=0;
const backURL=h=>new URL(h,location);
const backLive=l=>l.el.isConnected&&l.el.open,backIn=id=>backLayers.some(l=>l.id===id);
function backOpen(el,close){if(DESK.matches||el.ibJump||backLayers.some(l=>l.el===el))return;backSeq=Math.max(backSeq+1,Date.now());
 history.replaceState({...history.state,under:backSeq},'');backLayers.push({el,close,id:backSeq,url:location.href});const s=history.state;
 history.pushState({layer:backSeq,...s?.graphFrom&&{graphFrom:s.graphFrom,graphAt:s.graphAt+1}},'')}
const backShut=el=>{backLayers=backLayers.filter(l=>l.el!==el)};
function backCancel(d){if(d.dispatchEvent(new Event('cancel',{cancelable:true}))&&d.open)d.close();if(d.open)backOpen(d,()=>backCancel(d))}  // as Esc
// Every modal window opens here; the last one opened is on top: the toast goes into it (shell-toast.js)
let modals=[];
{const show=HTMLDialogElement.prototype.showModal;
 HTMLDialogElement.prototype.showModal=function(){this.slid?.();const was=this.open;if(!was)this.typed=0;show.call(this);this.removeAttribute('data-line');headLine(this);if(!was&&this.open)backOpen(this,()=>backCancel(this));modals=[...modals.filter(d=>d!==this),this];toastStay()}}
// A form with something typed in it asks once before it closes unsaved: Esc, a phone's back, its ×, its Cancel or a way out of it
const LEAVE='#project-dialog,#record-dialog,#board-dialog,#cal-dialog,#contact-share,[data-leave]';
const LEAVE_BY='[data-pj-close],[data-rec-close],[data-ed-close],[data-cal-close],[data-care-close],[data-cs-close],#cal-f-see-notes,form[method=dialog] button';
// typed 2: its save is on its way (or was refused, and its button is there again)
const leaveOK=d=>!d?.typed||d.typed>1&&!!d.querySelector('.primary:disabled')||confirm(t('Close without saving your changes?'))&&!(d.typed=0);
document.addEventListener('input',e=>{const d=e.target.closest?.(LEAVE);if(d)d.typed=1},true);
document.addEventListener('submit',e=>{const d=e.target.closest(LEAVE);if(d?.typed)d.typed=2},true);
for(const on of ['cancel','click'])document.addEventListener(on,e=>{const x=e.target,d=on==='cancel'||x.matches?.('[data-leave=out]')?x.matches(LEAVE)&&x:x.closest?.(LEAVE_BY)?.closest(LEAVE);
 if(d&&!leaveOK(d)){e.preventDefault();e.stopImmediatePropagation()}},true);
document.addEventListener('close',e=>{const d=e.target;if(!d.open)backShut(d);toastStay()},true);
document.addEventListener('toggle',e=>{const d=e.target;if(!(d instanceof HTMLDetailsElement)||!d.matches('.card .more-actions,.card-dots .more-actions'))return;
 if(!d.open)backShut(d);else if(matchMedia('(max-width:560px)').matches)backOpen(d,()=>{d.open=false})},true);
if(history.state?.under)history.replaceState({...history.state,under:0},'');
// the first popstate handler (shell-core.js)
function backPop(e){if(drawerPopping)return;const s=history.state||{},at=s.layer||0,skip=backSkip;backSkip=0;let shut;
 while(backLayers.at(-1)?.id>at){const l=backLayers.pop();if(backLive(l)){l.close();shut=l;if(backLive(l))break}}  // one they keep open (No) is asked about once
 if(shut){if(location.href===shut.url)e.stopImmediatePropagation()}
 else if(at&&!backIn(at)||!skip&&s.under){e.stopImmediatePropagation();backSkip=1;history.back();return}
 if(s.under)history.replaceState({...s,under:0},'')}
window.machineBack=()=>{const l=backLayers.findLast(backLive);l?.close();return !!l};
