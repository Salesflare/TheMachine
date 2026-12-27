// A lazy part (dashboard_parts.LAZY 'aitools', drawn from renderAi in settings-ai.js; not in 'settings', which is at its
// budget). The coding tools, in a fold of their own (not on a phone: settings-ai-tools.css): one command each with the shared address, or
// this Machine's own. It shows one line; Copy takes all of it. Claude Code signs in with a second command, Codex by itself.
// VS Code's install link opens it with the server filled in; The Machine's desktop app opens only web and mail links, so
// there it is a command too. Cursor has no row: neither its command nor its link was seen to work.
// OpenClaw on the Machine's own computer (`here`, App.ai_openclaw) comes with a key over that computer's own address, where the
// approval page doesn't exist; anywhere else it signs in like the others. The command asks for the key, so no shell's history keeps it.
let ocOpen=false,ocKey='';
const ocAdd=url=>`openclaw mcp add the-machine --transport streamable-http --url ${url}`;
const ocCommand=url=>`printf 'Key: '; read -rs K; ${ocAdd(url)} --header "Authorization=Bearer $K"; unset K`;
const ocPick=(id,label,list,now)=>`<select id="oc-${id}" aria-label="${label}">${list.map(([v,l])=>`<option value="${v}"${v===now?' selected':''}>${esc(t(l))}</option>`).join('')}</select>`;
const ocCopy=(title,line)=>`<div><span class="grow"><small>${title}</small><code class="ai-line" translate="no">${esc(line)}</code></span><button type="button" class="ghost" data-copy-command="${esc(line)}">Copy</button></div>`;
function ocRow(here){return `<div><span class="grow"><strong translate="no">OpenClaw</strong><small>On this computer. It uses a key instead of a sign-in.</small></span><button type="button" class="ghost" data-oc-open aria-expanded="${ocOpen}">Connect</button></div>`
 +(ocKey?ocCopy('First run this in a terminal. It asks for the key.',ocCommand(here))+ocCopy('Then paste this key there and press Enter. It won’t show again.',ocKey)
  :ocOpen?`<div><form id="oc-form">${ocPick('level','Access',AI_LEVELS.slice(1),'read')}${(aiView.areas||[]).length>1?ocPick('area','What it can see',AI_AREAS,'both'):''}${ocPick('expiry','For how long',[['1d','1 day'],['7d','7 days'],['30d','30 days'],['1y','1 year']],'1y')}<label><input type="checkbox" id="oc-messages">Messages</label><button type="submit">Make key</button></form></div>`:'')}
function aiTools(url,here){
 if(!url)return here?ocRow(here):'';
 const server=JSON.stringify({name:'the-machine',type:'http',url}),row=(name,command)=>
  `<div><span class="grow"><strong translate="no">${name}</strong><code class="ai-line" translate="no">${esc(command)}</code></span><button type="button" class="ghost" data-copy-command="${esc(command)}">Copy</button></div>`;
 return row('Claude Code',`claude mcp add --scope user --transport http the-machine ${url}; claude mcp login the-machine`)+row('Codex',`codex mcp add the-machine --url ${url}`)
  +(desktopApp?row('VS Code',`code --add-mcp ${JSON.stringify(server)}`)
   :`<div><span class="grow"><strong translate="no">VS Code</strong><small>Opens it with everything filled in. Press Install there.</small></span><a class="btn-link ghost" href="${esc('vscode:mcp/install?'+encodeURIComponent(server))}" data-ai-vscode>Add in VS Code</a></div>`)
  +(here?ocRow(here):row('OpenClaw',`${ocAdd(url)} --auth oauth; openclaw mcp login the-machine`))}
// The fold itself, made on its first draw under the official apps
function aiToolsDraw(url,here){const tools=aiTools(url,here);
 if(!$('#ai-tools-fold')){$('#ai-official').insertAdjacentHTML('afterend','<details class="connect-alt ai-fold" id="ai-tools-fold"><summary translate="no"></summary><div class="list settings-list" id="ai-tools"></div><p class="footnote">Run a command in a terminal, then sign in in your browser.</p></details>');
  $('#ai-tools').addEventListener('click',e=>{if(!e.target.closest('[data-oc-open]'))return;ocOpen=!ocOpen;ocKey='';renderAi()});
  $('#ai-tools').addEventListener('submit',async e=>{e.preventDefault();const f=e.target,b=f.querySelector('button');b.disabled=true;
   try{const r=await aiPost('ai_key',{name:'OpenClaw',level:f.querySelector('#oc-level').value,area:f.querySelector('#oc-area')?.value||'both',expiry:f.querySelector('#oc-expiry').value,messages:f.querySelector('#oc-messages').checked});aiView=r;ocKey=r.made.key;renderAi()}
   catch(err){errCaught(err);notice(err.message,true);b.disabled=false}})}
 $('#ai-tools-fold summary').textContent=url?'Claude Code, Codex, VS Code, OpenClaw':'OpenClaw';$('#ai-tools-fold .footnote').hidden=!url;
 $('#ai-tools').innerHTML=tools;$('#ai-tools-fold').hidden=!tools}
