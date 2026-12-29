// A lazy part (dashboard_parts.LAZY 'aisetup'): The Machine's own ChatGPT sign-in as a step of a hosted Machine's setup. The account's
// setup page sends people here (#connect=chatgpt_setup), because the sign-in and its one-time code stay on the Machine. So the sheet
// (shell-ai-signin.js) is then the whole page in setup's look: its step bar, its robot, one centered column (the cloud's
// static/app.css has the same). Every way out goes back to setup, and once the AI works that happens by itself.
// Its style comes with it
document.head.append(Object.assign(document.createElement('style'),{textContent:`
dialog#ai-sheet.as-setup[open]{width:100vw;max-width:none;height:100dvh;max-height:none;margin:0;padding:0!important;border:0;border-radius:0;box-shadow:none;background:var(--as-page)!important;color:var(--text);overflow:auto;animation:none;--as-page:#1b1c1f}
[data-theme=light] dialog#ai-sheet.as-setup[open]{--as-page:#f8f7f3}
.asu-top{border-bottom:1px solid var(--border)}.asu-wrap{max-width:720px;margin:0 auto;box-sizing:border-box;padding:max(14px,env(safe-area-inset-top)) 22px 0}
.asu-top svg.asu-logo{display:block;width:112px;height:auto;margin:12px 0 24px 4px;color:var(--text)}
.asu-bar{list-style:none;display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:8px;min-height:27px;margin:0;padding:2px 0 14px}
.asu-bar li{display:flex;flex-direction:column;gap:7px;min-width:0;color:var(--faint);font-size:12px;font-weight:500;line-height:1.2}
.asu-bar i{height:6px;border-radius:9px;background:linear-gradient(var(--mint),var(--mint)) 0/0 no-repeat var(--sunken)}
.asu-bar .done i{background-size:100%}.asu-bar .now i{background-size:45%}
.asu-bar .done{color:var(--muted)}.asu-bar .now{color:var(--text);font-weight:600}
.asu-bar span{display:flex;align-items:center;gap:3px;min-width:0;white-space:nowrap}
.asu-bar svg{flex:none;box-sizing:border-box;width:13px;height:13px;padding:2px;border-radius:50%;background:var(--mint);color:var(--as-page)}
.asu-main{width:100%;max-width:calc(30rem + 44px);margin:0 auto;padding:28px 22px max(48px,env(safe-area-inset-bottom));box-sizing:border-box;text-align:center}
.asu-main img{display:block;width:76px;height:76px;margin:0 auto 12px;object-fit:contain}.asu-main h1{margin:0 0 20px;font-size:30px;line-height:1.2;text-wrap:balance}
.asu-main .as-body{gap:14px;font-size:15px}.asu-main .as-body p{color:var(--muted);text-wrap:pretty}.asu-main .as-body p[role=alert]{color:var(--text)}.asu-main .as-body :is(.primary,.cg-go){font-size:15px;font-weight:500}.asu-main .as-more{justify-content:center}.asu-main .as-body .as-wait{display:block;text-wrap:balance}.asu-main .as-wait .spin{display:inline-block;margin-right:10px;vertical-align:-2px}
.asu-main :is(ol,label,dl){text-align:left}.asu-main .cg-go{justify-content:center;min-height:46px;margin:0}
@media(min-width:700px){.asu-bar{gap:12px}.asu-bar li{font-size:14px}.asu-bar i{height:7px}.asu-bar span{gap:6px}.asu-bar svg{width:16px;height:16px}.asu-main{padding-top:40px}.asu-wrap{max-width:764px}.asu-main img{width:112px;height:112px}.asu-main h1{font-size:38px}}`}));
const ASU_LOGO=raw('<svg class="asu-logo" role="img" aria-label="The Machine" viewBox="18 28 506 46" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 40v-7h7v-7h7v7h7v7M49 40v-7h7v-7h7v7h7v7M37 52v6h14v-6M90 30h28M104 30v40M133 30v40M161 30v40M133 50h28M204 30h-28v40h28M176 50h23M236 70v-40l14 21 14-21v40M279 70l14-40 14 40M285 54h16M350 33q-28-11-28 17t28 17M365 30v40M393 30v40M365 50h28M412 30h20M422 30v40M412 70h20M451 70v-40l28 40v-40M522 30h-28v40h28M494 50h23"/></svg>');
const ASU_TICK=raw('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>');
const asuPage=(s,title,body)=>html`<div class="asu-top"><div class="asu-wrap">${ASU_LOGO}<ol class="asu-bar" aria-hidden="true">${(s.bar||[]).map(x=>html`<li class="${x.state}"><i></i><span>${x.state==='done'?ASU_TICK:''}${x.label}</span></li>`)}</ol></div></div><div class="asu-main"><img src="brand/idea.webp" alt="" width="112" height="112"><h1 id="as-title">${title}</h1><div class="as-body">${body}</div></div>`;
// How setup stands: the bar's steps, and whether the account has heard that the AI works
const asuAsk=s=>asSoon(fetch('/_machine/setup-bar',{credentials:'same-origin',redirect:'manual',cache:'no-store'})).then(r=>r.ok?r.json():null).catch(()=>null).then(v=>{if(v?.steps&&aiSi===s){s.bar=v.steps;asDraw()}return v});
// Signed in, and the plan answered. Setup goes on once the account knows, else it would ask for an AI again: up to two minutes.
// In the desktop app setup is still open in the browser it was started in, and goes on there
const asuWorks=c=>c.signed_in&&c.plan&&!c.waiting&&!c.start;
const asuDone=()=>desktopApp?html`<p role="status">${t('Go on in your browser.')}</p>${asGo('close',t('Back to setup'))}`:asWait(t('Setup goes on by itself.'));
async function asuOn(s){if(s.on||desktopApp)return;s.on=1;for(let n=0;aiSi===s&&!s.gone&&n<40;n++){if((await asuAsk(s))?.ready)break;await new Promise(r=>setTimeout(r,3000))}if(aiSi===s&&!s.gone)asuLeave(s)}
function asuLeave(s){s.gone=1;asKept(null);clearTimeout(s.timer);asAway()}
