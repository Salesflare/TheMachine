// Made-up answers in the form both sites are known to give their own page. Never checked against a real account yet.
'use strict';
const ID = '6b1f0c2e-1111-4222-8333-444455556666';
const at = minutes => Date.parse('2026-12-01T09:00:00Z') / 1000 + minutes * 60;

function chatgpt() {
  const node = (id, parent, role, text, minutes, more = {}) => ({id, parent, children: [], message: {id, author: {role}, create_time: at(minutes),
    content: {content_type: 'text', parts: [text]}, recipient: 'all', channel: role === 'assistant' ? 'final' : null, metadata: {}, ...more}});
  const mapping = {
    root: {id: 'root', parent: null, children: ['s'], message: null},
    s: node('s', 'root', 'system', 'You are a helpful assistant', 0, {metadata: {is_visually_hidden_from_conversation: true}}),
    u1: node('u1', 's', 'user', 'How steep should the roof of a shed be?', 0, {metadata: {attachments: [{name: 'shed plan.pdf'}]}}),
    t1: node('t1', 'u1', 'assistant', '', 0.2, {content: {content_type: 'thoughts', thoughts: [{summary: 'Secret steps'}]}}),
    a1: node('a1', 't1', 'assistant', 'Ten degrees is enough for felt.', 0.5),
    old: node('old', 'a1', 'user', 'An edited question', 1),
    u2: node('u2', 'a1', 'user', 'And with tiles?', 2),
    a2: node('a2', 'u2', 'assistant', 'search("tiles")', 2.1, {recipient: 'web', channel: 'commentary'}),
    x2: node('x2', 'a2', 'tool', 'A page of results', 2.2, {author: {role: 'tool', name: 'web'}}),
    a3: node('a3', 'x2', 'assistant', 'At least twenty degrees.', 3),
  };
  return {title: 'Garden shed roof', create_time: at(0), current_node: 'a3', mapping};
}

function claude() {
  const message = (uuid, parent, sender, text, minutes, more = {}) => ({uuid, parent_message_uuid: parent, sender, text: '',
    created_at: new Date(at(minutes) * 1000).toISOString(), content: [{type: 'text', text}], attachments: [], files: [], ...more});
  return {uuid: ID, name: 'Bread that rises', current_leaf_message_uuid: 'm4', chat_messages: [
    message('m1', '00000000-0000-4000-8000-000000000000', 'human', 'My dough stays flat.', 0, {attachments: [{file_name: 'recipe.txt', extracted_content: 'flour, water'}]}),
    message('m2', 'm1', 'assistant', 'Let it rest longer in a warm place.', 1, {content: [{type: 'thinking', thinking: 'Hidden'}, {type: 'text', text: 'Let it rest longer in a warm place.'}]}),
    message('m2b', 'm1', 'assistant', 'An answer that was replaced', 1),
    message('m3', 'm2', 'human', 'How long?', 2),
    message('m4', 'm3', 'assistant', 'Two hours.', 3),
  ]};
}

module.exports = {ID, chatgpt, claude};
