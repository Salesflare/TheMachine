// A lazy part (dashboard_parts.LAZY 'clearlive', with todos-clear-live.css), loaded with Go through's dialog
// (todos-clear-run.js openClearRun): the run kept current, its saves behind the screen, and Ask for changes' box.
// Its counts: those in For you still being prepared, said at the end of the run (Do it and Ask for changes start a
// preparation too). The run goes on to them once they are ready.
// Asked for changes here, and its new draft not in yet: it shows Rewriting… (crRedoBox) with the changes asked
const crRedo=id=>{const w=cr.w.get(id);return !!w?.text&&!(w.on>1)};
const crPrep=()=>(crFuv?.foryou||[]).filter(s=>plainTodo(s)&&TODO.PREPARING.includes(s.status)&&s.preparation_status!=='blocked').length;
// Every 1.5 s while the dialog is open (crTimer), on the page's own copy of the status: a to-do that joined For you
// joins the run at the end, and one acted on here whose result is ready again (its save landed, on 1, and it was
// seen being prepared since, p: the page's copy can still hold the old draft) is marked
// New draft (on 2) and joins too, once per result; the one on screen shows its new draft where it is. At the end,
// the run goes on to what joined, and the count of those still being prepared stays true.
function crTick(){if(!cr||cr.busy)return;const id=cr.ids[cr.at],was=crRedo(id),end=!crNow();let n=0;
 for(const[k,v]of cr.w)if(v.on==1&&!crKind(crOf(k)))v.p=1;
 for(const x of crList(crFuv||{},'foryou')){const i=cr.ids.lastIndexOf(x.id),v=cr.w.get(x.id);if(v?.p&&v.on<2)v.on=2;else if(i>=0)continue;if(i<cr.at)cr.ids.push(x.id),n++}
 if(end?n||crPrep()!==cr.prep:id!==cr.ids[cr.at]||was!==crRedo(id))crDraw();else if(n)crCount()}
// Done, Do it and Ask for changes go on at once and save behind the screen, as the to-dos do (decideAtOnce): a slow
// Machine never holds the run (a status read or a decision could take most of a minute on a busy one). Ask for
// changes stays on its to-do (w.text), which shows Rewriting… until the owner moves on (Next) or the new draft is in.
// Its save starts before the draw, so a to-do it closes at once (decideAtOnce) counts at the end.
// One that isn't saved comes back at the end, with the error; the typed changes stay in its box (data-keep).
async function crLater(id,w,f){if(!w.text)cr.left.push(id),cr.at++;cr.asking=false;cr.w.set(id,w);const p=f();crDraw();
 try{await p;w.on=1}catch(e){errCaught(e);toast(e.message,true);if(!cr)return;cr.w.delete(id);cr.left=cr.left.filter(x=>x!==id);if(cr.ids[cr.at]!==id)cr.ids.push(id);crDraw()}}
// Ask for changes (Answer, on a to-do that asks something) opens its box in the dialog's action row, its buttons keyed
// like the rest: Ctrl+Enter (⌘Enter) sends, Esc goes back. The box keeps one height focused or not and grows with
// what is typed (todos-clear-live.css).
const crAskBar=(s,q,ask,b)=>html`<textarea id="cr-ask" spellcheck="true" autocapitalize="sentences" data-keep="ask|${s.id}|" rows="2" placeholder="${t(q?'Your answer':'Tell me what to change')}" aria-label="${ask}"></textarea>${b('ask-save',t(q?'Send answer':'Send changes'),kbText('mod+enter'),1)}${b('ask-back',t('Back'),'Esc')}`;
// Its box, and the run's other drawing of its own (crRedoBox, crNew): todos-clear-run.js draws them in
const crRedoBox=w=>html`<div class="draft cr-redo" role="status"><p class="dm">${t('Rewriting…')}</p><blockquote translate="no">${w.text}</blockquote></div>`;
const crBox=()=>$('#cr-ask'),crNew=w=>w?.on==2?html`<span class="cr-new">${t('New draft')}</span>`:'';
function crAskSave(s){const text=crBox().value.trim();if(!text)return crBox().focus();crLater(s.id,{text},()=>saveDecision(s.id,'other',text,!!(needsAsk(s)||s.needs_owner)))}
