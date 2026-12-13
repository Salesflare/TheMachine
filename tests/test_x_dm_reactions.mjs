// The X reader's DM reactions against synthetic DM inbox replies, in the shape X's web endpoints answer with
// supports_reactions=true (checked on a real account: message_reactions on each message, a reaction_key and, for newer
// ones, emoji_reaction). No browser or network.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
const root=dirname(dirname(fileURLToPath(import.meta.url)));
const js=execFileSync('python3',['-c',`import importlib.util,sys
s=importlib.util.spec_from_file_location('test_x',sys.argv[1]);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);print(m.JS)`,resolve(root,'integrations/x_inbox.py')],{encoding:'utf8'});
globalThis.location={host:'x.com'};
globalThis.document={readyState:'complete',cookie:'ct0=synthetic; twid=%22u%3D1%22'};
const T=1792131000000;
const rx=(message_id,sender_id,reaction_key,emoji_reaction)=>({id:'r'+message_id+sender_id,time:String(T+5),conversation_id:'1-2',message_id,
  reaction_key,...(emoji_reaction?{emoji_reaction}:{}),sender_id});
const message=(id,sender_id,text,reactions)=>({message:{id,time:String(T),conversation_id:'1-2',request_id:'q'+id,
  message_data:{id,time:String(T),sender_id,recipient_id:sender_id==='1'?'2':'1',text},...(reactions?{message_reactions:reactions}:{})}});
const users={'1':{name:'Owner',screen_name:'owner'},'2':{name:'Ada',screen_name:'ada'}};
const conversations={'1-2':{conversation_id:'1-2',type:'ONE_TO_ONE',participants:[{user_id:'1'},{user_id:'2'}],trusted:true}};
let initial,updates,thread,calls=[];
globalThis.fetch=async url=>{
  let json={},text='';
  calls.push(url);
  if(url==='/')text='<script src="https://abs.twimg.com/responsive-web/client-web/main.abc.js"></script>';
  else if(url.startsWith('https://abs.twimg.com'))text='"'+'A'.repeat(32)+'"';
  else if(url.includes('account/multi/list'))json={users:[{user_id:'1',screen_name:'Owner',name:'Owner'}]};
  else if(url.includes('notifications/mentions'))json={globalObjects:{tweets:{},users:{}},timeline:{}};
  else if(url.includes('dm/inbox_initial_state'))json={inbox_initial_state:{entries:initial,users,conversations,cursor:'c1'}};
  else if(url.includes('dm/user_updates'))json={user_events:{entries:updates,users,conversations,cursor:'c2'}};
  else if(url.includes('dm/conversation/'))json={conversation_timeline:{entries:thread,users,conversations,status:'AT_END'}};
  else throw Error('Unexpected synthetic request: '+url);
  return {ok:true,text:async()=>text,json:async()=>json};
};
const run=(state={})=>eval('('+js.replace('__PARAMS__',JSON.stringify({mode:'sync',handle:'Owner',primary:'Owner',state,since:T-1000}))+')')();

// The first read: each message with its reactions; named ones as X shows them, the owner's own marked.
initial=[message('11','2','Deal?',[rx('11','1','agree'),rx('11','2','like'),rx('11','3','agree')]),
         message('12','1','Yes',[rx('12','2','emoji','🎉')]),message('13','2','Great')];
const first=await run({mention_since_id:'1'});
assert.equal(first.error,undefined,first.detail);
assert.deepEqual(Object.fromEntries(first.dms.map(m=>[m.id,m.reactions])),
  {'11':[['👍',2,true],['❤️',1,false]],'12':[['🎉',1,false]],'13':[]});
assert.ok(calls.filter(u=>u.includes('/dm/')).every(u=>u.includes('supports_reactions=true')),'X sends reactions only when asked');

// Later, a reaction taken back on a message read before comes without its message: that message is read again from its
// conversation (once for the conversation), never one from before the window, and never a conversation of X Chat.
calls=[];
updates=[{reaction_delete:rx('11','3','agree')},{reaction_create:rx('12','1','emoji','😂')},{reaction_create:rx('9','2','like')},
         {reaction_create:{...rx('5','2','like'),conversation_id:'e-encrypted'}}];
thread=[message('11','2','Deal?',[rx('11','1','agree'),rx('11','2','like')]),message('12','1','Yes',[rx('12','2','emoji','🎉'),rx('12','1','emoji','😂')]),
        message('13','2','Great'),{message:{...message('9','2','Old').message,time:String(T-5000),message_data:{id:'9',time:String(T-5000),sender_id:'2',text:'Old'}}}];
const later=await run(first.state);
assert.equal(later.error,undefined,later.detail);
assert.deepEqual(Object.fromEntries(later.dms.map(m=>[m.id,[m.with,m.reactions]])),
  {'11':['Ada',[['👍',1,true],['❤️',1,false]]],'12':['Ada',[['🎉',1,false],['😂',1,true]]]});
assert.equal(calls.filter(u=>u.includes('dm/conversation/')).length,1);
assert.equal(later.state.dm_cursor,'c2');

// A reaction on a message that is itself in the update needs no second read.
calls=[];
updates=[message('14','2','New one',[rx('14','1','funny')]),{reaction_create:rx('14','1','funny')}];
const fresh=await run(later.state);
assert.deepEqual(fresh.dms.map(m=>[m.id,m.reactions]),[['14',[['😂',1,true]]]]);
assert.equal(calls.filter(u=>u.includes('dm/conversation/')).length,0);
console.log('X DM reactions: counts with the owner marked, re-read on a change, no extra read otherwise passed.');
