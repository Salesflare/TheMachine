import assert from 'node:assert/strict';
import {execFileSync, spawnSync} from 'node:child_process';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';

// What a browser gets from a Machine carries no comments (machine/web/comments.py), license notices aside, and runs the
// same program as the source. Every script is parsed before and after with the parser inside Node, and what is really
// served (the page, its scripts, the service worker, the AI apps) is read once more for a comment that came back.
if(!process.execArgv.includes('--expose-internals')){
  const run=spawnSync(process.execPath,['--expose-internals',fileURLToPath(import.meta.url)],{stdio:'inherit'});
  process.exit(run.status??1);
}
const acorn=createRequire(import.meta.url)('internal/deps/acorn/acorn/dist/acorn');
const read=code=>JSON.parse(execFileSync('python3',['-c',code],{cwd:fileURLToPath(new URL('..',import.meta.url)),encoding:'utf8',maxBuffer:1<<28}));
const program=source=>JSON.stringify(acorn.parse(source,{ecmaVersion:'latest',allowReturnOutsideFunction:true}),(k,v)=>k==='start'||k==='end'?undefined:typeof v==='bigint'?String(v):v);
const NOTICE=/^!|@licen[sc]e|@preserve|copyright|SPDX-/i;

// Each source file: the same program, the same rules
const sources=read(`
import json, re
from pathlib import Path
import dashboard_parts as d
from machine.web import comments
out = []
for path in [*d.files(), Path('sw.js'), *sorted(Path('apps').glob('*.*'))]:
    text = path.read_text(encoding='utf-8')
    if path.suffix != '.html':
        out.append([path.name, path.suffix[1:], text, comments.clean(path.name, text)])
        continue
    clean = comments.clean(path.name, text)
    assert comments.ELEMENT.sub('', text) == comments.ELEMENT.sub('', clean), path
    for n, (a, b) in enumerate(zip(comments.ELEMENT.finditer(text), comments.ELEMENT.finditer(clean), strict=True)):
        if 'type=' not in a[2]:
            out.append([f'{path.name} {n}', 'js' if a[1] == 'script' else 'css', a[3], b[3]])
print(json.dumps(out))`);
assert.ok(sources.length>250,'the dashboard\'s files');
const rules=css=>css.replace(/\/\*[^]*?\*\//g,'').replace(/\s+/g,' ').replace(/ ?([{}:;,]) ?/g,'$1').trim();
for(const[name,kind,before,after]of sources){
  if(kind==='js')assert.equal(program(after),program(before),name+': another program without its comments');
  else assert.equal(rules(after),rules(before),name+': other rules without their comments');
}

// What is served
const [page,files,sw,apps]=read(`
import json
from pathlib import Path
from machine.ai import apps as ai_apps
from machine.web import comments
from machine.web.serving import dashboard_files
print(json.dumps([*dashboard_files('token', 'owner', '/'), comments.cleaned('sw.js', Path('sw.js').read_text(encoding='utf-8')),
                  [ai_apps._page(name, app) for name, app in ai_apps.APPS.items()]]))`);
const found=[],say=(where,text)=>found.push(where+': '+text.trim().slice(0,90));
const script=(where,js)=>{acorn.parse(js,{ecmaVersion:'latest',onComment:(block,text)=>{if(!NOTICE.test(text))say(where,text)}});text(where,js)};
// a comment in a text the script writes out (a style of its own) goes to the browser too
const text=(where,all)=>{for(const m of all.matchAll(/^[ \t]*(?:\/\/(?!\/).*|\/\*.*)$/gm))if(!NOTICE.test(m[0]))say(where,m[0])};
const style=(where,css)=>{for(const m of css.matchAll(/\/\*([^]*?)\*\//g))if(!NOTICE.test(m[1]))say(where,m[1])};
const markup=(where,all)=>{const rest=all.replace(/<(script|style)\b([^>]*)>([^]*?)<\/\1>/g,(m,tag,attrs,body)=>{if(tag==='style')style(where,body);else if(!/type=/.test(attrs))script(where,body);return ''});
  for(const m of rest.matchAll(/<!--([^]*?)-->/g))say(where,m[1])};
markup('the page',page);
for(const[name,js]of Object.entries(files)){script(name,js);
  const css=/^for\(const \[n,c\] of (\[\[.*\]\])\)\{const s=/.exec(js.split('\n',1)[0]);if(css)for(const[part,rules]of JSON.parse(css[1]))style(part,rules)}
script('sw.js',sw);
for(const app of apps)markup('an AI app',app);
assert.deepEqual([...new Set(found)],[],'comments reach the browser: keep them outside templates and styles written by a script, and serve new files through machine/web/comments.py');
console.log('served comments ok:',sources.length,'files');
