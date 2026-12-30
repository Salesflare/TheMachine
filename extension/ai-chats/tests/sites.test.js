// What comes out of made-up answers of both sites (extension/ai-chats/sites.js). Run: node --test extension/ai-chats/tests/
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const {join, read, serviceOf} = require('../sites.js');
const {chatgpt, chatgptPart, claude, ID} = require('./samples.js');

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
