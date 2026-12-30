// Runs in the site's own page, before its scripts: when the page asks its own server for a conversation, a copy of the
// answer goes to relay.js. It makes no request, changes none and reads no cookies or sign-in, and of the headers only the size
// and which account Claude's page asks for. The page gets its
// own answer untouched, whatever happens here. It reads nothing unless relay.js says yes at that very moment, and the background
// after it, right before the copy is read: once the switch is off, or the extension is gone, nobody says so any more.
(function () {
  'use strict';
  const own = window.fetch;
  if (typeof own !== 'function') return;
  const ID = '([0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12})';
  // ChatGPT's newer pages ask for conversations/<id>, the newest part, and conversations/<id>/messages?before=, an older
  // one. Their Delete has an address of its own
  const claude = location.hostname === 'claude.ai';
  const CHAT = new RegExp(claude ? '^/api/organizations/([0-9a-f-]{36})/chat_conversations/' + ID + '$'
    : '^/backend-api/()conversations?/' + ID + '(/messages)?$', 'i');
  const GONE = claude ? CHAT : new RegExp('^/backend-api/()conversation(?:s|/id)?/' + ID + '$', 'i');
  // Claude's newer pages ask for a chat as a stream that stays open. Which chat stands in what they send
  const STREAM = /^\/(?:claudeai-rpc|v1\/code\/rpc)\/[\w.]+\.ConversationService\/StreamTimeline$/;
  const ABOUT = new RegExp('/' + ID + '(?:/|$)', 'i');
  const MOST = 64 * 1024 * 1024;
  const pass = found => document.dispatchEvent(new CustomEvent('the-machine-chat', {detail: JSON.stringify(found)}));

  const wanted = () => !document.dispatchEvent(new CustomEvent('the-machine-chat-ask', {cancelable: true}));

  // The background's own word, for a page that hasn't heard yet that the switch went off. No answer is a no
  let asks = 0;
  const allowed = () => new Promise(resolve => {
    const mine = String(++asks);
    const done = event => {
      if (event && !String(event.detail).startsWith(mine + ' ')) return;
      document.removeEventListener('the-machine-chat-answer', done);
      clearTimeout(late);
      resolve(!!event && event.detail === mine + ' yes');
    };
    const late = setTimeout(done, 10000);
    document.addEventListener('the-machine-chat-answer', done);
    document.dispatchEvent(new CustomEvent('the-machine-chat-may', {detail: mine}));
  });

  const base64 = bytes => {
    let text = '';
    for (let at = 0; at < bytes.length; at += 32768) text += String.fromCharCode(...bytes.subarray(at, at + 32768));
    return btoa(text);
  };

  // The first part of the stream that holds more than a sign of life: the whole chat as it is now. What follows isn't read
  async function first(body) {
    const reader = body.getReader();
    const late = setTimeout(() => reader.cancel().catch(() => {}), 60000);
    let held = new Uint8Array(0);
    try {
      for (;;) {
        while (held.length >= 5) {
          const size = new DataView(held.buffer, held.byteOffset).getUint32(1);
          if (size > MOST) return null;
          if (held.length < 5 + size) break;
          if (size >= 64 || held[0] & 2) return held.slice(0, 5 + size);
          held = held.slice(5 + size);
        }
        const {done, value} = await reader.read();
        if (done) return null;
        const more = new Uint8Array(held.length + value.length);
        more.set(held);
        more.set(value, held.length);
        held = more;
      }
    } finally {
      clearTimeout(late);
      reader.cancel().catch(() => {});
    }
  }

  async function stream(request, init, answer) {
    const asked = init?.body ?? (request ? await request.clone().arrayBuffer().catch(() => null) : null);
    const bytes = asked instanceof Uint8Array ? asked : asked instanceof ArrayBuffer ? new Uint8Array(asked) : null;
    // a frame of 5 bytes, then its first field: the chat's id
    const found = bytes && new RegExp('^' + ID + '$', 'i').exec(String.fromCharCode(...bytes.subarray(7, 43)));
    const id = found && bytes[5] === 10 && bytes[6] === 36 ? found[1].toLowerCase() : '';
    if (!id) return pass({what: 'other', id: (ABOUT.exec(location.pathname) || [])[1]?.toLowerCase()});
    const who = String(new Headers(init?.headers || request?.headers).get('x-organization-uuid') || '').toLowerCase();
    const response = await answer;
    if (!wanted()) return;
    if (response.status === 403 || response.status === 429) return pass({what: 'refused', id});
    if (response.status === 401) return pass({what: 'signin', id});
    if (response.status === 404 || response.status === 410) return pass({what: 'missing', id});
    if (!response.ok || !response.body) return;
    const copy = response.clone();  // now: the page reads its own next
    if (!await allowed()) return copy.body.cancel();
    const frame = await first(copy.body);
    if (frame && wanted()) pass({what: 'chat', id, who, frame: base64(frame)});
  }

  async function look(input, init, answer) {
    const request = typeof input === 'object' && input !== null && 'url' in input ? input : null;
    const url = new URL(request ? request.url : String(input), location.href);
    if (url.origin !== location.origin || !wanted()) return;
    if (claude && STREAM.test(url.pathname)) return stream(request, init, answer);
    const method = String(init?.method || request?.method || 'GET').toUpperCase();
    const chat = (method === 'GET' ? CHAT : GONE).exec(url.pathname);
    if (!chat) {
      // An address this doesn't know, about a conversation: only that it answered, for older-page.js
      const about = ABOUT.exec(url.pathname);
      if (about && (await answer).ok && wanted()) pass({what: 'other', id: about[1].toLowerCase()});
      return;
    }
    const who = chat[1].toLowerCase();  // the account, as Claude has it in this address; ChatGPT's says nothing about it
    const id = chat[2].toLowerCase();
    if (method === 'GET') {
      const before = chat[3] ? url.searchParams.get('before') : '';
      if (chat[3] && !before) return pass({what: 'other', id});
      const response = await answer;
      if (!wanted()) return;
      if (response.status === 403 || response.status === 429) return pass({what: 'refused', id});
      if (response.status === 401) return pass({what: 'signin', id});
      if (response.status === 404 || response.status === 410) return pass({what: 'missing', id});
      if (!response.ok || Number(response.headers.get('content-length')) > MOST) return;
      const copy = response.clone();  // now: the page reads its own next
      if (!await allowed()) return copy.body?.cancel();
      const text = await copy.text();
      if (text.length <= MOST && wanted()) pass({what: 'chat', id, who, before, text});
    } else if (method === 'DELETE' || method === 'PATCH') {
      // The person's own Delete: Claude's is a DELETE, ChatGPT's hides the conversation
      const body = typeof init?.body === 'string' ? init.body : '';
      if (method === 'PATCH' && !/"is_visible"\s*:\s*false/.test(body)) return;
      if ((await answer).ok && wanted()) pass({what: 'gone', id});
    }
  }

  window.fetch = function (...args) {
    const answer = Reflect.apply(own, this, args);
    look(args[0], args[1], answer).catch(() => {});
    return answer;
  };
})();
