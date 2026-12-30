// What a conversation of each site holds, in one place for relay.js and the tests: {id, title, messages: [[time, 'owner' |
// 'ai', words]]} with the person's words and the AI's answers of the branch the page shows. Program steps, thinking, tool
// output and hidden messages stay out; files and pictures by name only. Neither site documents these answers: anything
// that isn't as expected here is 'changed', never guessed.
(function (root) {
  'use strict';

  const SITES = {
    chatgpt: {name: 'ChatGPT', host: 'chatgpt.com', origin: 'https://chatgpt.com/*', list: 'https://chatgpt.com/', chat: 'https://chatgpt.com/c/'},
    claude: {name: 'Claude', host: 'claude.ai', origin: 'https://claude.ai/*', list: 'https://claude.ai/recents', chat: 'https://claude.ai/chat/'},
  };
  const OURS = /the[ _-]?machine\b/i;  // The Machine's own app in ChatGPT or Claude: that conversation is on the Machine already
  const STEPS = 20000;

  class Changed extends Error {}
  const need = (ok, what) => { if (!ok) throw new Changed(what); };
  const plain = value => !!value && typeof value === 'object' && !Array.isArray(value);
  const files = names => names.filter(n => typeof n === 'string' && n).map(n => '[File: ' + n.slice(0, 200) + ']');
  const words = parts => parts.filter(p => p && p.trim()).join('\n').trim();

  function serviceOf(url) {
    try {
      const parsed = new URL(url);
      return Object.keys(SITES).find(s => parsed.protocol === 'https:' && parsed.host === SITES[s].host) || null;
    } catch (e) {
      return null;
    }
  }

  // The conversation an address of the site is about, also one inside a project
  function chatOf(service, path) {
    const found = /\/(c|chat)\/([0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12})$/i.exec(path);
    return found && found[1].toLowerCase() === {chatgpt: 'c', claude: 'chat'}[service] ? found[2].toLowerCase() : null;
  }

  // The chain of messages from the newest shown one up to the first, oldest first
  function branch(start, at, parentOf) {
    const out = [];
    const seen = new Set();
    for (let id = start; id; id = parentOf(at(id))) {
      const node = at(id);
      if (!node) break;
      need(!seen.has(id) && seen.size < STEPS, 'loop');
      seen.add(id);
      out.push(node);
    }
    return out.reverse();
  }

  // ChatGPT's newer answer holds a part of the shown branch, oldest first: the newest messages, or with `before` the ones that
  // come before a part. The parts of one conversation that a page got, as one: null when this one doesn't fit
  const isPart = data => plain(data) && Array.isArray(data.messages) && !data.mapping;
  function join(held, part, before) {
    if (!isPart(part)) return before ? null : part;
    const info = part.page_info;
    need(plain(info) && typeof info.has_previous_page === 'boolean' && part.messages.every(m => plain(m) && typeof m.id === 'string'), 'part');
    if (before) {
      if (!isPart(held) || held.page_info.start_cursor !== before) return null;
      const have = new Set(held.messages.map(m => m.id));
      return {...held, page_info: info, messages: [...part.messages.filter(m => !have.has(m.id)), ...held.messages]};
    }
    const at = isPart(held) && part.messages.length ? held.messages.findIndex(m => m.id === part.messages[0].id) : -1;
    return at > 0 ? {...part, page_info: held.page_info, messages: [...held.messages.slice(0, at), ...part.messages]} : part;
  }

  function chatgpt(data) {
    if (isPart(data)) {
      need(plain(data.page_info) && (!data.messages.length || data.messages.some(m => m?.id === data.current_node)), 'shape');
      const mapping = {};
      data.messages.forEach((message, n) => { mapping[message.id] = {message, parent: n ? data.messages[n - 1].id : null}; });
      if (!data.messages.length) return {skip: 'empty'};
      const got = chatgpt({...data, messages: undefined, mapping});
      return data.page_info.has_previous_page ? {...got, partial: true} : got;
    }
    need(plain(data.mapping) && typeof data.current_node === 'string' && Object.hasOwn(data.mapping, data.current_node), 'shape');
    if (data.is_temporary_chat === true) return {skip: 'temporary'};
    const at = id => (Object.hasOwn(data.mapping, id) && plain(data.mapping[id]) ? data.mapping[id] : null);
    const messages = [];
    let last = Number(data.create_time) || 0;
    for (const {message} of branch(data.current_node, at, node => node.parent)) {
      if (!message) continue;
      need(plain(message.author) && typeof message.author.role === 'string' && plain(message.content), 'message');
      const meta = plain(message.metadata) ? message.metadata : {};
      const role = message.author.role;
      const to = String(message.recipient || 'all');
      if (OURS.test([message.author.name, to, role === 'tool' ? JSON.stringify(meta) : ''].join(' '))) return {skip: 'ours'};
      last = Number(message.create_time) || last;
      if (!['user', 'assistant'].includes(role) || to !== 'all' || meta.is_visually_hidden_from_conversation) continue;
      if (role === 'assistant' && message.channel && message.channel !== 'final') continue;
      if (!['text', 'multimodal_text'].includes(message.content.content_type)) continue;
      need(Array.isArray(message.content.parts), 'parts');
      const attached = Array.isArray(meta.attachments) ? meta.attachments.map(a => a?.name) : [];
      const pictures = message.content.parts.filter(p => p?.content_type === 'image_asset_pointer').length;
      const text = words([...message.content.parts.filter(p => typeof p === 'string'), ...files(attached),
        ...(pictures && !attached.length ? ['[Picture]'] : [])]);
      if (!text) continue;
      need(last > 0, 'time');
      messages.push([new Date(last * 1000).toISOString(), role === 'user' ? 'owner' : 'ai', text]);
    }
    return {title: data.title, messages};
  }

  function claude(data) {
    need(Array.isArray(data.chat_messages), 'shape');
    if (data.is_temporary === true) return {skip: 'temporary'};
    const byId = new Map(data.chat_messages.map(m => [m?.uuid, m]));
    const shown = typeof data.current_leaf_message_uuid === 'string' && byId.has(data.current_leaf_message_uuid)
      ? branch(data.current_leaf_message_uuid, id => byId.get(id), m => m.parent_message_uuid) : data.chat_messages;
    const messages = [];
    for (const message of shown) {
      need(plain(message) && ['human', 'assistant'].includes(message.sender) && !Number.isNaN(Date.parse(message.created_at)), 'message');
      need(Array.isArray(message.content) || typeof message.text === 'string', 'words');
      const blocks = Array.isArray(message.content) ? message.content.filter(plain) : [];
      if (blocks.some(b => /^tool_/.test(b.type) && OURS.test([b.name, b.integration_name, b.mcp_server_url].join(' ')))) return {skip: 'ours'};
      const said = blocks.filter(b => b.type === 'text' && typeof b.text === 'string').map(b => b.text);
      const text = words([...(said.length ? said : [message.text || '']),
        ...files([...(message.attachments || []), ...(message.files || [])].map(f => f?.file_name))]);
      if (text) messages.push([new Date(message.created_at).toISOString(), message.sender === 'human' ? 'owner' : 'ai', text]);
    }
    return {title: data.name, messages};
  }

  // Claude's newer answer is a stream of protobuf messages without names. These numbers were taken from its page's own code and
  // from a test account on December 30, 2026. Anything that doesn't fit them is 'changed'
  const utf8 = bytes => new TextDecoder('utf-8', {fatal: true}).decode(bytes);
  function fields(bytes) {
    need(bytes instanceof Uint8Array, 'field');
    const out = new Map();
    let at = 0;
    const number = () => {
      let value = 0;
      for (let power = 1, n = 0; ; power *= 128, n++) {
        need(at < bytes.length && n < 10, 'number');
        const byte = bytes[at++];
        value += (byte & 127) * power;
        if (byte < 128) return value;
      }
    };
    while (at < bytes.length) {
      const tag = number(), kind = tag % 8, name = Math.floor(tag / 8);
      let value;
      if (kind === 0) value = number();
      else {
        const size = kind === 2 ? number() : {1: 8, 5: 4}[kind];
        need(size !== undefined && at + size <= bytes.length, 'kind');
        value = bytes.subarray(at, at += size);
      }
      if (!out.has(name)) out.set(name, []);
      out.get(name).push(value);
    }
    return out;
  }
  const one = (from, name) => from.get(name)?.at(-1);
  const all = (from, name) => (from.get(name) || []).map(fields);
  const say = (from, name) => (from.has(name) ? utf8(one(from, name)) : '');

  // The first frame of the stream: {chat, rows}, {skip}, {wait: true} for one that doesn't hold the chat, or {refused: what}
  async function stream(id, frame) {
    try {
      let body = frame.subarray(5);
      if (frame[0] & 1) body = new Uint8Array(await new Response(new Blob([body]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
      if (frame[0] & 2) {
        const code = JSON.parse(utf8(body)).error?.code;
        return {refused: {not_found: 'missing', unauthenticated: 'signin', permission_denied: 'refused', resource_exhausted: 'refused'}[code] || ''};
      }
      const event = one(fields(body), 1);
      need(event, 'event');
      const update = one(fields(event), 1);
      if (!update) return {wait: true};
      const state = fields(update);
      if (one(state, 1) !== 1) return {wait: true};  // only what is new, not the chat as it is
      const about = fields(one(state, 2));
      need(say(about, 1).toLowerCase() === id, 'id');
      if (one(about, 12)) return {skip: 'temporary'};
      const byId = new Map(all(state, 3).map(m => [say(m, 1), m]));
      if (!byId.size) return {skip: 'empty'};
      const groups = new Map(all(state, 4).map(g => [say(g, 1), {message: say(g, 2), index: one(g, 3) || 0, style: one(g, 4)}]));
      const said = new Map([...byId.keys()].map(key => [key, []]));
      for (const block of all(state, 5)) {
        const group = groups.get(say(block, 2));
        need(group && said.has(group.message), 'block');
        const tool = block.has(41) || block.has(15);
        if (tool && OURS.test([5, 15].map(n => say(block, n)).join(' '))) return {skip: 'ours'};
        if (tool || block.has(5) || block.has(21) || group.style !== 1 || !block.has(9)) continue;  // steps and thinking
        said.get(group.message).push([group.index, one(block, 3) || 0, say(block, 9)]);
      }
      const last = say(about, 7);
      need(byId.has(last), 'last');
      const messages = [], rows = [];
      const now = Date.now() / 1000;
      for (const message of branch(last, key => byId.get(key), m => say(m, 11))) {
        const role = {1: 'owner', 2: 'ai'}[one(message, 3)], at = message.has(9) ? one(fields(one(message, 9)), 1) : 0;
        need(role && say(message, 2).toLowerCase() === id && at > 1672531200 && at < now + 86400, 'message');
        if (message.has(33)) continue;  // not shown
        rows.push([say(message, 1), role]);
        if (role === 'ai' && !one(message, 6)) continue;  // still being written
        const text = words([...said.get(say(message, 1)).sort((a, b) => a[0] - b[0] || a[1] - b[1]).map(b => b[2]), ...files(all(message, 12).map(f => say(f, 32) || say(f, 2)))]);
        if (text) messages.push([new Date(at * 1000 + Math.floor((one(fields(one(message, 9)), 2) || 0) / 1e6)).toISOString(), role, text]);
      }
      need(messages.some(m => m[1] === 'owner'), 'words');
      return {rows, chat: {id, title: say(about, 2).slice(0, 300), messages, ...(state.has(29) && {partial: true})}};
    } catch (e) {
      return {changed: true};
    }
  }

  // The same chat as Claude's page shows it: [[message, 'human' | 'assistant', place, of how many]] of the rows that are there.
  // true: it fits. false: it doesn't. null: nothing to hold it against
  function fits({rows, chat}, shown) {
    const known = shown.filter(([key]) => rows.some(r => r[0] === key));
    if (!shown.length) return null;
    return known.length > 0 && known.every(([key, who, place, total]) => {
      const n = rows.findIndex(r => r[0] === key);
      return (!who || (who === 'human') === (rows[n][1] === 'owner')) && (chat.partial || !place || (place === n + 1 && total >= rows.length));
    });
  }

  // A conversation as the site's page got it, its text or what join made of it: {chat}, {skip: why} or {changed: true}.
  // `partial`: the page has only its newest messages
  function read(service, id, text) {
    try {
      const data = typeof text === 'string' ? JSON.parse(text) : text;
      need(plain(data), 'shape');
      const got = {chatgpt, claude}[service](data);
      if (got.skip) return got;
      if (!got.messages.length) return {skip: 'empty'};
      return {chat: {id, title: typeof got.title === 'string' ? got.title.slice(0, 300) : '', messages: got.messages, ...(got.partial && {partial: true})}};
    } catch (e) {
      return {changed: true};
    }
  }

  const api = {SITES, serviceOf, chatOf, join, read, stream, fits};
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.AiChatSites = api;
})(typeof self !== 'undefined' ? self : this);
