// Next to page.js, in the extension's own world: takes what the page got, keeps it only when it is the conversation in the
// address bar (never one the site fetched ahead), and hands its words to background.js.
/* global AiChatSites */
(function () {
  'use strict';
  const service = AiChatSites.serviceOf(location.href);
  if (!service) return;
  const ID = /^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/;
  const WAIT = 20;  // half seconds: the address may change just after the page asked
  const send = message => { try { return chrome.runtime.sendMessage(message).catch(() => {}); } catch (e) { /* the extension was reloaded */ } };
  const opened = id => location.pathname.toLowerCase().includes(id) && !/[?&]temporary-chat=true/.test(location.search);

  // page.js reads nothing without a yes from here. No yes once the switch is off (background.js says so to every open tab),
  // nor after the extension was removed or loaded again: this script then has no extension any more
  let live = true;
  document.addEventListener('the-machine-chat-ask', event => { if (live && chrome.runtime?.id) event.preventDefault(); });
  chrome.runtime.onMessage.addListener(message => { if (message?.op === 'live' && message.service === service) live = message.on === true; });
  // And right before it reads a copy, whether the switch is still on: a page can be behind on what it was told
  document.addEventListener('the-machine-chat-may', async event => {
    const on = live && (await Promise.resolve().then(() => chrome.runtime.sendMessage({op: 'live'})).catch(() => null))?.on === true;
    document.dispatchEvent(new CustomEvent('the-machine-chat-answer', {detail: event.detail + (on && live ? ' yes' : ' no')}));
  });
  // A page the browser kept while it was away may have missed that
  window.addEventListener('pageshow', async event => {
    if (!event.persisted) return;
    live = false;
    live = (await chrome.runtime.sendMessage({op: 'live'}).catch(() => null))?.on === true;
  });

  // The site refuses, or asks for a sign-in: that ends it until the person turns it on again
  if ([401, 403, 429].includes(performance.getEntriesByType('navigation')[0]?.responseStatus)) send({op: 'stop', why: 'refused'});
  else if (/^\/(?:login|auth)(?:\/|$)/.test(location.pathname)) send({op: 'stop', why: 'signin'});

  // Claude's stream, held against what the page shows: how many messages, in which place and by whom. It can take a moment to show them
  const shown = () => [...document.querySelectorAll('[role="feed"] [role="article"][data-of]')].map(row => [row.dataset.of,
    ['human', 'assistant'].includes(row.dataset.perfRow) ? row.dataset.perfRow : '', Number(row.getAttribute('aria-posinset')), Number(row.getAttribute('aria-setsize'))]);
  async function streamed(found) {
    const got = await AiChatSites.stream(found.id, Uint8Array.from(atob(found.frame), c => c.charCodeAt(0)));
    if (got.refused === 'refused' || got.refused === 'signin') return send({op: 'stop', why: got.refused});
    if (got.changed) return send({op: 'stop', why: 'changed'});
    if (got.skip || got.refused === 'missing') done[found.id] = true;
    if (!got.chat) return;
    let fit = null;
    for (let n = 0; n < WAIT && !fit; n++) {
      await new Promise(resolve => setTimeout(resolve, 500));
      if (!opened(found.id)) break;  // the person went on
      fit = AiChatSites.fits(got, shown());
    }
    if (fit === false && opened(found.id)) return send({op: 'stop', why: 'changed'});
    await send({op: 'chat', chat: got.chat, who: found.who});
    done[found.id] = true;
  }

  // The parts of each conversation this page got so far
  // older-page.js, in the same world, sees there whether more of it stands above, and which ones were read and passed on
  const parts = self.aiChatParts = {}, done = self.aiChatDone = {};
  document.addEventListener('the-machine-chat', async event => {
    let found;
    try { found = JSON.parse(event.detail); } catch (e) { return; }
    if (!ID.test(found?.id || '')) return;
    if (found.what === 'gone') return send({op: 'gone', id: found.id});
    if (found.what === 'refused' || found.what === 'signin') return send({op: 'stop', why: found.what});
    for (let n = 0; !opened(found.id); n++) {
      if (n >= WAIT) return;
      await new Promise(resolve => setTimeout(resolve, 500));
    }
    if (found.what !== 'chat') return;
    if (found.frame) return streamed(found);
    let whole;
    try {
      whole = AiChatSites.join(parts[found.id], JSON.parse(found.text), found.before);
    } catch (e) {
      whole = {};  // not as expected: read says so
    }
    if (!whole) return;
    parts[found.id] = whole;
    const got = AiChatSites.read(service, found.id, whole);
    if (got.skip) delete parts[found.id];  // nothing more of it is needed
    if (got.changed) send({op: 'stop', why: 'changed'});
    else {
      if (got.chat) await send({op: 'chat', chat: got.chat, who: found.who});
      done[found.id] = true;
    }
  });
})();
