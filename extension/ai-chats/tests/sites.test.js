// What comes out of made-up answers of both sites (extension/ai-chats/sites.js). Run: node --test extension/ai-chats/tests/
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const {fits, join, read, serviceOf, stream} = require('../sites.js');
const {chatgpt, chatgptPart, claude, claudeFrame, frame, ID, mid, pack, TALK} = require('./samples.js');

const say = (service, data) => read(service, ID, typeof data === 'string' ? data : JSON.stringify(data));

test('ChatGPT: the shown branch, the person and the final answers only', () => {
  const {chat} = say('chatgpt', chatgpt());
  assert.equal(chat.title, 'Garden shed roof');
  assert.deepEqual(chat.messages.map(m => [m[1], m[2]]), [
    ['owner', 'How steep should the roof of a shed be?\n[File: shed plan.pdf]'],
    ['ai', 'Ten degrees is enough for felt.'],
    ['owner', 'And with tiles?'],
    ['ai', 'At least twenty degrees.'],
  ]);
  assert.equal(chat.messages[0][0], '2026-12-01T09:00:00.000Z');
});

test('ChatGPT in parts: the newest messages, then what stands above them', () => {
  let held = join(undefined, chatgptPart(12), '');
  let {chat} = say('chatgpt', held);
  assert.equal(chat.partial, true);
  assert.deepEqual([chat.title, chat.messages.length, chat.messages[0][2], chat.messages[9][2]], ['A long talk about sheds', 10, 'Question 8', 'Answer 12']);
  assert.equal(join(held, chatgptPart(12, 'u3'), 'u3'), null);  // doesn't stand right above
  held = join(held, chatgptPart(12, 'u8'), 'u8');
  held = join(held, chatgptPart(12, 'u3'), 'u3');
  chat = say('chatgpt', held).chat;
  assert.equal(chat.partial, undefined);
  assert.deepEqual(chat.messages.map(m => m[2]), Array.from({length: 12}, (_, n) => ['Question ' + (n + 1), 'Answer ' + (n + 1)]).flat());
  // The page asks again: a new message at the end, and nothing that was there is lost
  chat = say('chatgpt', join(held, chatgptPart(13), '')).chat;
  assert.deepEqual([chat.messages.length, chat.partial], [26, undefined]);
  // Nothing of it was there: only the newest
  assert.equal(say('chatgpt', join(held, chatgptPart(40), '')).chat.partial, true);
  assert.equal(join(undefined, chatgptPart(12, 'u8'), 'u8'), null);
  assert.equal(say('chatgpt', join(undefined, chatgptPart(3), '')).chat.partial, undefined);
  assert.throws(() => join(undefined, {messages: [], current_node: 'x'}, ''));
  const app = chatgptPart(3);
  app.messages[1].recipient = 'The_Machine.search';
  assert.deepEqual(say('chatgpt', app), {skip: 'ours'});
});

test('Claude: the shown branch, text only, files by name', () => {
  const {chat} = say('claude', claude());
  assert.equal(chat.title, 'Bread that rises');
  assert.deepEqual(chat.messages.map(m => [m[1], m[2]]), [
    ['owner', 'My dough stays flat.\n[File: recipe.txt]'], ['ai', 'Let it rest longer in a warm place.'], ['owner', 'How long?'], ['ai', 'Two hours.']]);
});

test('Claude as a stream: the same words, and no thinking or tools', async () => {
  for (const zip of [true, false]) {
    const {chat, rows} = await stream(ID, claudeFrame({zip}));
    assert.deepEqual([chat.id, chat.title, chat.partial], [ID, 'Bread that rises', undefined]);
    assert.deepEqual(chat.messages.map(m => [m[1], m[2]]), [['owner', 'My dough stays flat.\n[File: recipe.txt]'], ['ai', 'Let it rest **longer**.'], ['owner', 'How long?'], ['ai', 'Two hours.']]);
    assert.equal(chat.messages[0][0], '2026-12-01T09:00:00.316Z');
    assert.deepEqual(rows, [[mid(1), 'owner'], [mid(2), 'ai'], [mid(3), 'owner'], [mid(4), 'ai']]);
  }
  const words = async options => (await stream(ID, claudeFrame(options))).chat.messages.map(m => m[2]);
  // An edited question: only the branch the page shows. An answer still being written isn't there yet
  assert.deepEqual(await words({turns: [[1, 'One'], [2, 'Two'], [1, 'Old'], [1, 'New', {parent: 2}]]}), ['One', 'Two', 'New']);
  assert.deepEqual(await words({turns: [[1, 'One'], [2, 'Tw', {more: [[6, 0]]}]]}), ['One']);
  assert.equal((await stream(ID, claudeFrame({state: [[29, 'cursor']]}))).chat.partial, true);
  assert.deepEqual(await words({turns: [[1, 'Weather?'], [2, 'Rain.', {tool: 'Weather: Forecast'}]]}), ['Weather?', 'Rain.']);
});

test('Claude as a stream: what stays out, and what is changed', async () => {
  const of = options => stream(ID, claudeFrame(options));
  assert.deepEqual(await of({turns: [[1, 'To-dos?'], [2, 'None.', {tool: 'The Machine: List todos'}]]}), {skip: 'ours'});
  assert.deepEqual(await of({about: [[12, 1]]}), {skip: 'temporary'});
  assert.deepEqual(await of({turns: []}), {skip: 'empty'});
  assert.deepEqual(await of({whole: 0}), {wait: true});
  assert.deepEqual(await stream(ID, frame(pack([[1, [[6, [[1, 1]]]]]]))), {wait: true});
  for (const [code, why] of [['not_found', 'missing'], ['unauthenticated', 'signin'], ['permission_denied', 'refused'], ['resource_exhausted', 'refused'], ['internal', '']]) {
    assert.deepEqual(await stream(ID, frame(Buffer.from(JSON.stringify({error: {code}})), 2)), {refused: why});
  }
  const changed = {changed: true};
  assert.deepEqual(await stream(ID.replace('6b1f', '7c2a'), claudeFrame()), changed, 'another chat');
  assert.deepEqual(await of({leaf: 9}), changed, 'the last message is not there');
  assert.deepEqual(await of({turns: [[3, 'Hello']]}), changed, 'an unknown side');
  assert.deepEqual(await of({turns: [[2, 'Hello']]}), changed, 'nothing of the person');
  assert.deepEqual(await of({state: [[5, [[1, 'b'], [2, 'nowhere'], [9, 'x']]]]}), changed, 'words of nobody');
  for (const bytes of [frame(Buffer.from('<html>')), frame(Buffer.alloc(80, 255)), frame(claudeFrame({zip: false}).subarray(5, 200)), frame(Buffer.from('no gzip'), 1), frame(pack([[1, 'text']]))]) {
    assert.deepEqual(await stream(ID, bytes), changed);
  }
});

test('Claude as a stream, held against what the page shows', async () => {
  const got = await stream(ID, claudeFrame());
  const page = TALK.map(([role], n) => [mid(n + 1), role === 1 ? 'human' : 'assistant', n + 1, 4]);
  assert.equal(fits(got, page), true);
  assert.equal(fits(got, page.slice(2)), true);  // the page keeps only what is near
  assert.equal(fits(got, []), null);
  assert.equal(fits(got, page.map(([id, , n, of]) => [id, '', n, of])), true);
  assert.equal(fits(got, [...page.map(([id, who, n]) => [id, who, n, 5]), [mid(5), 'human', 5, 5]]), true);  // the person went on
  assert.equal(fits(got, page.map(([id, , n, of]) => [id, 'human', n, of])), false);
  assert.equal(fits(got, page.map(([id, who, n]) => [id, who, n + 2, 6])), false);
  assert.equal(fits(got, page.map(([id, who, n]) => [id, who, n, 3])), false);
  assert.equal(fits(got, [[mid(9), 'human', 1, 1]]), false);
  assert.equal(fits({...got, chat: {...got.chat, partial: true}}, page.map(([id, who, n]) => [id, who, n + 20, 24])), true);
});

test('temporary chats, empty ones and those that used The Machine stay out', () => {
  assert.deepEqual(say('chatgpt', {...chatgpt(), is_temporary_chat: true}), {skip: 'temporary'});
  assert.deepEqual(say('claude', {...claude(), is_temporary: true}), {skip: 'temporary'});
  assert.deepEqual(say('claude', {name: '', chat_messages: []}), {skip: 'empty'});
  const app = chatgpt();
  app.mapping.a2.message.recipient = 'The_Machine.search';
  assert.deepEqual(say('chatgpt', app), {skip: 'ours'});
  const tool = claude();
  tool.chat_messages[1].content.unshift({type: 'tool_use', name: 'search', integration_name: 'The Machine'});
  assert.deepEqual(say('claude', tool), {skip: 'ours'});
  const words = claude();
  words.chat_messages[0].content[0].text = 'What does the machine in the corner do?';
  assert.ok(say('claude', words).chat);  // only the app itself counts, never the words
});

test('anything it does not know is changed, never guessed', () => {
  for (const data of ['<html>', '[]', 'null', {}, {mapping: {}, current_node: 'x'}, {mapping: [], current_node: 'x'}]) {
    assert.deepEqual(say('chatgpt', data), {changed: true}, JSON.stringify(data));
  }
  for (const data of ['{', {}, {chat_messages: [{sender: 'robot', text: 'x', created_at: '2026-12-01T09:00:00Z'}]},
    {chat_messages: [{sender: 'human', text: 'x', created_at: 'soon'}]}, {chat_messages: [{sender: 'human', created_at: '2026-12-01T09:00:00Z'}]}]) {
    assert.deepEqual(say('claude', data), {changed: true}, JSON.stringify(data));
  }
  const loop = chatgpt();
  loop.mapping.u1.parent = 'a3';
  assert.deepEqual(say('chatgpt', loop), {changed: true});
  const renamed = chatgpt();
  delete renamed.mapping.u1.message.content.parts;
  assert.deepEqual(say('chatgpt', renamed), {changed: true});
});

test('only the two sites, on https', () => {
  assert.equal(serviceOf('https://chatgpt.com/c/' + ID), 'chatgpt');
  assert.equal(serviceOf('https://claude.ai/chat/' + ID), 'claude');
  for (const url of ['http://claude.ai/', 'https://claude.ai.example.com/', 'https://claude.ai:8443/', 'https://example.com/?https://chatgpt.com', 'x']) assert.equal(serviceOf(url), null, url);
});
