// Split fences before paragraphs, and keep code separate from prose. Also included by the connected AI app (ai_apps.py).
// The same syntax in Python is in machine/text.py.
function codeBlocks(v){const text=String(v??'').replace(/\r\n?/g,'\n'),parts=[];let at=0;
 for(const m of text.matchAll(/(?:^[ \t]*)?```([^\n]*?)```|^[ \t]*```([^\n]*)(?:\n([\s\S]*?)(^[ \t]*```[ \t]*$|(?![\s\S])))?/gm)){
  const [,one,head,rest,end]=m,body=end?rest.slice(0,-1):rest;
  parts.push(text.slice(at,m.index),{code:one??(body==null?head:/^\s*([a-z][\w+-]*)?\s*$/i.test(head)?body:head+'\n'+body)});at=m.index+m[0].length}
 return [...parts,text.slice(at)]}
const INLINE_CODE=/`([^`\n]+)`/g,withoutStrayFences=v=>v.replace(/`{3,}/g,'');
const inlineCode=(v,prose,code)=>withoutStrayFences(v).split(INLINE_CODE).map((x,i)=>i%2?code(x):prose(x));
const codeText=v=>codeBlocks(v).map(p=>typeof p==='string'?withoutStrayFences(p).replace(INLINE_CODE,'$1'):p.code).join('');
