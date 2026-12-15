// A lazy part (dashboard_parts.LAZY 'aitools', drawn from renderAi in settings-ai.js; not in 'settings', which is at its
// budget). The coding tools, in a fold of their own (not on a phone: settings-ai-tools.css): one command each with the shared address, or
// this Machine's own. It shows one line; Copy takes all of it. Claude Code signs in with a second command, Codex by itself.
// VS Code's install link opens it with the server filled in; The Machine's desktop app opens only web and mail links, so
// there it is a command too. Cursor has no row: neither its command nor its link was seen to work.
function aiTools(url){
 if(!url)return '';
 const server=JSON.stringify({name:'the-machine',type:'http',url}),row=(name,command)=>
  `<div><span class="grow"><strong translate="no">${name}</strong><code class="ai-url ai-line" translate="no">${esc(command)}</code></span><button type="button" class="ghost" data-copy-command="${esc(command)}">Copy</button></div>`;
 return row('Claude Code',`claude mcp add --scope user --transport http the-machine ${url}; claude mcp login the-machine`)+row('Codex',`codex mcp add the-machine --url ${url}`)
  +(desktopApp?row('VS Code',`code --add-mcp ${JSON.stringify(server)}`)
   :`<div><span class="grow"><strong translate="no">VS Code</strong><small>Opens it with everything filled in. Press Install there.</small></span><a class="btn-link ghost" href="${esc('vscode:mcp/install?'+encodeURIComponent(server))}" data-ai-vscode>Add in VS Code</a></div>`)}
// The fold itself, made on its first draw under the official apps
function aiToolsDraw(url){const tools=aiTools(url);
 if(!$('#ai-tools-fold'))$('#ai-official').insertAdjacentHTML('afterend','<details class="connect-alt ai-fold" id="ai-tools-fold"><summary translate="no">Claude Code, Codex, VS Code</summary><div class="list settings-list" id="ai-tools"></div><p class="footnote">Run a command in a terminal, then sign in in your browser.</p></details>');
 $('#ai-tools').innerHTML=tools;$('#ai-tools-fold').hidden=!tools}
