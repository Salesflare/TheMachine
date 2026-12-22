// A lazy part (dashboard_parts.LAZY 'goal', drawn through goalBox): tests of the owner's goals (machine/experiments). Its to-do shows the
// whole stored design, and its one button sends the digest that came with it, so what is approved is what was shown. On a
// goal (learning-goals.js): the option in its form, and what runs and was learned.
// What is open stays open when the list draws again: a page's text is read and copied for a while
const xpOpen=new Set();document.addEventListener('toggle',e=>{const k=e.target.dataset?.xpKey;if(k)xpOpen[e.target.open?'add':'delete'](k)},true);
const xpList=(key,title,rows)=>html`<details class="xp-fold" data-xp-key="${key}"${xpOpen.has(key)?html` open`:''}><summary>${title}</summary><div>${rows}</div></details>`,xpPct=v=>Math.round(v*100)+'%';
// A page's text as its website will show it: chatMarkdown (todos-chat-thread.js), with real headings for the CMS it's pasted in
const xpText=v=>v.split(/^(#{1,6} .+)$/m).map((x,i)=>{if(!(i%2))return chatMarkdown(x);const [,n,h]=/^(#+) +(.+)$/.exec(x),said=h.replace(/\*\*/g,'');return n==='#'?html`<h1>${said}</h1>`:n==='##'?html`<h2>${said}</h2>`:html`<h3>${said}</h3>`});
const xpPage=id=>(p,n)=>xpList(id+n,html`<span><strong translate="no">${p.title}</strong><small>${p.where?t('Improves {}',p.where.replace(/^https?:\/\//,'')):t('New page')} · <span translate="no">${p.topic}</span></small></span>`,
 html`<ul translate="no">${p.questions.map(q=>html`<li>${q}</li>`)}</ul><div class="xp-text" translate="no">${xpText(p.text)}</div><button type="button" class="ghost" data-xp-copy>${t('Copy')}</button>`);
function xpBox(s,x){const d=x.design;if(x.result)return html`<p>${s.body}</p>${closed(s)?'':html`<div class="actions"><button type="button" class="primary" data-xp-op="seen" data-id="${x.id}">${t('Done')}</button></div>`}`;
 if(closed(s))return x.state==='running'?html`<p class="note">${t('Started. How it goes shows on your goal.')}</p>`:'';
 const b=d.baseline,rest=[...new Set(Object.values(b.topics))].filter(k=>!b.changed.includes(k)),lot=d.kind==='randomized';
 return html`<p>${d.hypothesis}</p><div class="xp-pages">${d.change.map(xpPage(x.id))}</div><p class="note">${d.risks}</p>
 ${xpList(x.id+'saw',t('What I saw'),html`<ul>${d.evidence.map(e=>html`<li><span translate="no">${e.topic}</span>: ${t('{} is named in {} of the answers',b.brand,xpPct(e.share))}${e.rivals.length?html`<small>${t('Named instead: {}',e.rivals.join(', '))}</small>`:''}${e.cited?.length?html`<small>${t('Sites the answers cite: {}',e.cited.join(', '))}</small>`:''}</li>`)}</ul>`)}
 ${xpList(x.id+'how',t('How it’s judged'),html`<ul><li>${t('{} is named in {} of the answers now.',b.brand,xpPct(b.share))}</li><li>${t(lot?'The topics above were drawn by lot. The others stay as they are, to compare: {}.':'Compared with competitors and with the topics that stay as they are: {}.',rest.join(', '))}</li><li>${d.stop}</li>${d.guardrails.map(g=>html`<li>${g}</li>`)}<li>${t('Starting it only starts the measuring. I publish and send nothing.')}</li></ul>`)}
 <p>${t('Put the pages on your website first.')}</p><div class="actions"><button type="button" class="primary" data-xp-live="${x.id}" data-digest="${x.digest}">${t('It’s live')}</button><button type="button" class="ghost" data-xp-op="another" data-id="${x.id}">${t('Suggest another')}</button></div>`}
// In a goal's form, there and in Take care of this's sheet: on, with how much AI it may use
function xpOption(i){const x=i?.experiments,on=x&&x.state!=='off';
 return html`<label class="xp-on"><input type="checkbox" name="experiments"${on?html` checked`:''}><span>${t('Run experiments')}<small>${t('I look for what moves this goal and prepare tests. You start each one.')}</small></span></label>
 <label class="xp-ai"${on?'':html` hidden`}>${t('AI it may use')}<select name="budget">${[['low','A little'],['normal','Normal'],['high','A lot']].map(([v,l])=>html`<option value="${v}"${(x?.budget||'normal')===v?html` selected`:''}>${t(l)}</option>`)}</select></label>`}
const xpArgs=f=>f.elements.experiments?{experiments:f.elements.experiments.checked?f.elements.budget.value:''}:{};
document.addEventListener('change',e=>{if(e.target.name==='experiments')e.target.closest('form').querySelector('.xp-ai').hidden=!e.target.checked});
function xpGoal(i){const x=i.experiments;if(!x)return '';const paused=x.state==='paused',off=x.state==='off';
 return html`<div class="xp-goal"><div class="xp-head"><strong>${t(paused?'Experiments paused':'Experiments')}</strong>${off||x.blocked&&!paused?'':html`<button type="button" class="quiet" data-xp-op="${paused?'resume':'pause'}" data-goal="${i.id}">${t(paused?'Resume':'Pause')}</button>`}</div>${x.running.map(r=>html`<div class="xp-head"><span><span translate="no">${r.title}</span><small>${r.line}</small></span><button type="button" class="quiet" data-xp-op="end" data-id="${r.id}">${t('Stop')}</button></div>`)}
 ${x.waiting?html`<span><a href="#card=${x.waiting.id}">${x.waiting.title}</a><small>${t('Waiting for you')}</small></span>`:''}${x.line&&!paused?html`<span>${x.line}</span>`:''}
 ${x.more?.length?xpList(i.id+'more',t('Questions to track first'),html`<ul translate="no">${x.more.map(q=>html`<li>${q}</li>`)}</ul>`):''}
 ${x.learned.length?xpList(i.id+'learned',t('What I learned ({})',x.learned.length),x.learned.map(l=>html`<p><strong translate="no">${l.topics.join(', ')}</strong><br>${l.line}</p>`)):''}</div>`}
document.addEventListener('click',async e=>{const c=e.target.closest('[data-xp-copy]');if(c){const x=c.previousElementSibling,put=(type,v)=>({[type]:new Blob([v],{type})});
  try{try{await navigator.clipboard.write([new ClipboardItem({...put('text/html',x.innerHTML),...put('text/plain',x.innerText)})])}catch{await navigator.clipboard.writeText(x.innerText)}toast(t('Copied.'))}  // a WebView may take plain text only
  catch(err){errCaught(err);toast(t('Couldn’t copy automatically. Select the text to copy it.'),true)}return}
 const live=e.target.closest('[data-xp-live]'),b=live||e.target.closest('[data-xp-op]');if(!b)return;b.disabled=true;
 try{const r=await sharePost(live?'experiment_approve':'experiment_change',live?{id:live.dataset.xpLive,digest:live.dataset.digest}:{op:b.dataset.xpOp,...(b.dataset.goal?{goal:Number(b.dataset.goal)}:{id:b.dataset.id})});
  state.goals=r.goals;if(!b.closest('.card')&&typeof goalDraw==='function')goalDraw();if(r.goals.going)toast(r.goals.going);else if(live)toast(t('Started. I measure for 6 weeks and tell you what came of it.'));else if(b.dataset.xpOp==='another')toast(t('Set aside. I look for another one.'));await refresh()}
 catch(err){errCaught(err);b.disabled=false;toast(err.message,true)}});
