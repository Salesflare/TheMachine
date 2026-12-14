// Native transport with synthetic fetch responses. No browser, cookies, real account or network is used.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import {webcrypto} from 'node:crypto';

const source = readFileSync('integrations/linkedin_inbox.py', 'utf8');
const literal = name => source.split(name + ' = r"""')[1].split('"""')[0];
const OWNER = 'urn:li:fsd_profile:OWNER', MEMBER = 'urn:li:fsd_profile:ADA';
const CONV = `urn:li:msg_conversation:(${OWNER},C1)`;
const participant = who => ({entityUrn:`urn:li:participant:${who}`, participantType:{member:{firstName:who.endsWith('OWNER')?'Owner':'Ada', lastName:'Example'}}});
const conversation = {entityUrn:CONV, $type:'messenger.Conversation', groupChat:false,
  '*conversationParticipants':[`urn:li:participant:${OWNER}`,`urn:li:participant:${MEMBER}`]};
const message = (id, at, own=false) => ({entityUrn:`urn:li:msg_message:${id}`, $type:'messenger.Message',
  '*sender':`urn:li:participant:${own?OWNER:MEMBER}`, body:{text:id}, deliveredAt:at});

async function run(name, options={}) {
  const calls = [];
  const params = {mode:'initial-context', expectedOwner:OWNER, expectedRecipient:MEMBER, profile:'ada-example',
    ids:{conversation_pages:'conversation_pages',conversations:'conversations',message_pages:'message_pages',messages:'messages'},
    ...options.params};
  const fetch = async (url, opts={}) => {
    calls.push({url, opts});
    let body;
    if (opts.method === 'POST') body = {message: 'urn:li:msg_message:POST'};
    else if (url.endsWith('/me')) body = {data:{'*miniProfile':`urn:li:fs_miniProfile:${options.wrongOwner?'OTHER':'OWNER'}`}};
    else if (url.includes('identity/dash/profiles')) body = {included:[{entityUrn:MEMBER, publicIdentifier:'ada-example', firstName:'Ada',lastName:'Example'},
      ...(options.connected ? [{$type:'MemberRelationship',memberRelationshipUnion:{connection:{}}}] : [])]};
    else if (url.includes('queryId=conversation_pages')) {
      const inbox = url.includes('category:INBOX'), more = inbox && options.paged && !url.includes('nextCursor');
      body = {data:{messengerConversationsByCategory:{metadata:{nextCursor:options.stall?'same':more?'next':null}}},
        included:inbox && !more && !options.absent ? [{...conversation,groupChat:!!options.group},participant(OWNER),participant(MEMBER)] : []};
      if (options.malformed) body.data = {};
    } else if (url.includes('queryId=message_pages')) {
      const next = url.includes('nextCursor');
      body = {data:{messengerMessagesByConversation:{metadata:{nextCursor:next?null:'next-message'}}},
        included:[message(next?'later':'earlier', next?2:1),participant(OWNER),participant(MEMBER)]};
    } else if (url.includes('queryId=messages')) body = {included:[conversation,participant(OWNER),participant(MEMBER),message('tail',3,true)]};
    else if (url.includes('queryId=conversations')) body = {included:[{...conversation,groupChat:!!options.group},participant(OWNER),participant(MEMBER)]};
    else throw Error('unexpected request ' + url);
    return {ok:true,status:200,redirected:false,url,headers:{get:()=> 'application/json'},json:async()=>body,text:async()=>JSON.stringify(body)};
  };
  const context = vm.createContext({location:{host:'www.linkedin.com',origin:'https://www.linkedin.com',pathname:'/robots.txt'},
    document:{readyState:'complete',cookie:'JSESSIONID="synthetic"'},fetch,AbortSignal,Date,performance,crypto:webcrypto,
    encodeURIComponent,Uint8Array});
  return {result:await vm.runInContext(`(${literal(name).replace('__PARAMS__',JSON.stringify(params))})()`,context), calls};
}

let checks = 0;
{
  const {result,calls} = await run('JS',{paged:true});
  assert.equal(result.complete,true);
  assert.equal(result.owner,OWNER);
  assert.equal(result.conversation,CONV);
  assert.deepEqual(Array.from(result.messages,m=>m.text),['earlier','later','tail']);
  assert.ok(calls.every(c=>c.opts.method!=='POST'));
  assert.ok(calls.every(c=>!c.url.includes('markRead') && !c.url.includes('/messaging/')));
  checks++;
}
for (const options of [{wrongOwner:true},{group:true},{malformed:true},{stall:true}]) {
  const {result,calls} = await run('JS',options);
  assert.ok(result.error);
  assert.notEqual(result.complete,true);
  assert.ok(calls.every(c=>c.opts.method!=='POST'));
  checks++;
}
{
  const {result,calls} = await run('JS',{absent:true});
  assert.equal(result.complete,true);
  assert.equal(result.conversation,null);
  assert.equal(calls.filter(c=>c.url.includes('queryId=conversation_pages')).length,4);
  checks++;
}
for (const options of [{wrongOwner:true},{params:{expectedRecipient:'urn:li:fsd_profile:OTHER'}},{group:true}]) {
  const {result,calls} = await run('SEND_JS',{...options,params:{send:true,conversation:CONV,text:'Hi Ada',token:'one',...options.params}});
  assert.ok(result.error);
  assert.ok(calls.every(c=>c.opts.method!=='POST'));
  checks++;
}
for (const options of [{wrongOwner:true},{params:{expectedRecipient:'urn:li:fsd_profile:OTHER'}}]) {
  const {result,calls} = await run('INVITE_JS',{...options,params:{send:true,url:'/invite',note:'Hi Ada',...options.params}});
  assert.ok(result.error);
  assert.ok(calls.every(c=>c.opts.method!=='POST'));
  checks++;
}
{
  const {result,calls} = await run('INVITE_JS',{connected:true,params:{send:true,url:'/invite',note:'Hi Ada'}});
  assert.equal(result.sent,'skipped');
  assert.ok(calls.every(c=>c.opts.method!=='POST'));
  checks++;
}
console.log(`${checks} native initial checks passed`);
