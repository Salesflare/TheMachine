// Next to page.js, in the extension's own world: takes what the page got, keeps it only when it is the conversation in the
// address bar (never one the site fetched ahead), and hands its words to background.js.
/* global AiChatSites */
(function () {
  'use strict';
  const service = AiChatSites.serviceOf(location.href);
  if (!service) return;
  const ID = /^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/;
  const WAIT = 20;  // half seconds: the address may change just after the page asked
  const send = message => { try { chrome.runtime.sendMessage(message).catch(() => {}); } catch (e) { /* the extension was reloaded */ } };
  const opened = id => location.pathname.toLowerCase().includes(id) && !/[?&]temporary-chat=true/.test(location.search);

  document.addEventListener('the-machine-chat', async event => {
    let found;
    try { found = JSON.parse(event.detail); } catch (e) { return; }
    if (!ID.test(found?.id || '')) return;
    if (found.what === 'gone') return send({op: 'gone', id: found.id});
    for (let n = 0; !opened(found.id); n++) {
      if (n >= WAIT) return;
      await new Promise(resolve => setTimeout(resolve, 500));
    }
    if (found.what === 'refused') return send({op: 'stop', why: 'refused'});
    if (found.what !== 'chat') return;
    const got = AiChatSites.read(service, found.id, String(found.text || ''));
    if (got.changed) send({op: 'stop', why: 'changed'});
    else if (got.chat) send({op: 'chat', chat: got.chat});
  });
})();
