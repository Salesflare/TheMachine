// Runs in the site's own page, before its scripts: when the page asks its own server for a conversation, a copy of the
// answer goes to relay.js. It makes no request, changes none and reads no headers, cookies or sign-in. The page gets its
// own answer untouched, whatever happens here. It reads nothing unless relay.js says yes at that very moment, and the background
// after it, right before the copy is read: once the switch is off, or the extension is gone, nobody says so any more.
(function () {
  'use strict';
  const own = window.fetch;
  if (typeof own !== 'function') return;
  const ID = '([0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12})';
  const CHAT = new RegExp(location.hostname === 'claude.ai'
    ? '^/api/organizations/([0-9a-f-]{36})/chat_conversations/' + ID + '$'
    : '^/backend-api/()conversation/' + ID + '$', 'i');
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

  async function look(input, init, answer) {
    const request = typeof input === 'object' && input !== null && 'url' in input ? input : null;
    const url = new URL(request ? request.url : String(input), location.href);
    const chat = url.origin === location.origin && CHAT.exec(url.pathname);
    if (!chat || !wanted()) return;
    const who = chat[1].toLowerCase();  // the account, as Claude has it in this address; ChatGPT's says nothing about it
    const id = chat[2].toLowerCase();
    const method = String(init?.method || request?.method || 'GET').toUpperCase();
    if (method === 'GET') {
      const response = await answer;
      if (!wanted()) return;
      if (response.status === 403 || response.status === 429) return pass({what: 'refused', id});
      if (response.status === 401) return pass({what: 'signin', id});
      if (response.status === 404 || response.status === 410) return pass({what: 'missing', id});
      if (!response.ok || Number(response.headers.get('content-length')) > MOST) return;
      const copy = response.clone();  // now: the page reads its own next
      if (!await allowed()) return copy.body?.cancel();
      const text = await copy.text();
      if (text.length <= MOST && wanted()) pass({what: 'chat', id, who, text});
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
