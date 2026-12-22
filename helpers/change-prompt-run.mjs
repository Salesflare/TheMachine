// One short-lived sender using the existing OpenClaw account, cache and transport.
// SQLite owns admission; a private receipt survives a lost stdout/binding response.
import {open,rename,mkdir} from 'node:fs/promises';
import {join,isAbsolute} from 'node:path';
import {OPENCLAW} from './openclaw-root.mjs';
console.log=console.info=console.warn=console.error;  // OpenClaw's own notes ("outbound send ok") go to stderr: stdout is the answer
let sending=false;
// The receipt folder is the service's own, set in the environment and never taken from the request: an absolute,
// already normal path (no . or .. parts), or no send.
const RECEIPTS=process.env.ASSISTANT_PROMPT_RECEIPTS||'';
const RECEIPTS_OK=isAbsolute(RECEIPTS)&&!RECEIPTS.split(/[\\/]/).slice(1).some(x=>x===''||x==='.'||x==='..');
try{
 let input='';for await(const chunk of process.stdin)input+=chunk;
 const request=JSON.parse(input);
 if(!/^[a-f0-9]{64}$/.test(request.receipt_key)||!/^\d+$/.test(request.card_id)||typeof request.text!=='string'||!RECEIPTS_OK||!/^-?\d+$/.test(String(request.target||'')))throw Error('Invalid prompt request');
 // Loaded here, not statically: after an OpenClaw/Node update a missing module must be
 // reported as "not sent" (the service then sends its plain prompt), not as a silent crash.
 const [{getRuntimeConfig},{sendChangePrompt}]=await Promise.all([
  import(`${OPENCLAW}/dist/plugin-sdk/runtime-config-snapshot.js`),import('../openclaw-plugin/change-prompt.ts')]);
 const cfg=getRuntimeConfig();
 sending=true;  // sendChangePrompt classifies its own failures from here on
 const id=await sendChangePrompt(cfg,request.card_id,request.text,async messageId=>{
  await mkdir(RECEIPTS,{recursive:true,mode:0o700});
  const dest=join(RECEIPTS,request.receipt_key+'.json'),temp=dest+'.tmp';  // the key is 64 hex characters: one file, straight in it
  const file=await open(temp,'w',0o600);
  try{await file.writeFile(JSON.stringify({messageId}));await file.sync();}finally{await file.close();}
  await rename(temp,dest);
 },String(request.target),process.env.ASSISTANT_TELEGRAM_ACCOUNT||'default');
 process.stdout.write(JSON.stringify({messageId:id}));
}catch(error){
 process.stdout.write(JSON.stringify({error:'prompt_unconfirmed',
  definitely_not_sent:!sending||error?.definitelyNotSent===true}));
 process.exitCode=1;
}
