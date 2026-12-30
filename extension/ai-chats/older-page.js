// In a site's pages only while older chats is on, and it only does something in the tab older.js opened: reads the site's
// list of chats, or waits until the page has the chat (page.js copies it, relay.js sends it) and says so. It presses and
// types nothing and asks the site for nothing. It scrolls the list, and the page itself loads more. Anything over the
// page, a check or another page than the one that was opened ends it; it never tries to get past one.
/* global AiChatSites */
(async function () {
  'use strict';
  const service = AiChatSites.serviceOf(location.href);
  if (!service) return;
  const SETTLE = 5, MOST = 60, AWAY = 15, STILL = 5;
  const got = {};
  const send = message => { try { return chrome.runtime.sendMessage(message).catch(() => ({})); } catch (e) { return Promise.resolve({}); } };
  const wait = seconds => new Promise(resolve => setTimeout(resolve, seconds * 1000));
  document.addEventListener('the-machine-chat', event => {
    try {
      const {id, what} = JSON.parse(event.detail);
      got[id] = what;
    } catch (e) { /* not page.js */ }
  });
  const job = await send({op: 'here'});
  if (!job?.chat && !job?.list) return;  // the person's own tab
  const halt = why => send({op: 'halt', why});

  const shown = element => {
    const box = element.getBoundingClientRect();
    return box.width > 30 && box.height > 30 && getComputedStyle(element).visibility !== 'hidden';
  };
  const sign = () => {
    const over = selector => [...document.querySelectorAll(selector)].some(shown);
    if (over('iframe[src*="challenges.cloudflare.com"], iframe[src*="arkoselabs.com"], iframe[src*="hcaptcha.com"], iframe[src*="/recaptcha/"]')) return 'check';
    return over('dialog[open], [role="dialog"], [role="alertdialog"]') ? 'notice' : '';
  };

  if (performance.getEntriesByType('navigation')[0]?.responseStatus >= 400) return halt('refused');

  if (job.chat) {
    const there = () => location.pathname.toLowerCase().includes(job.chat);
    let settled = 0;
    for (let n = 0; n < MOST; n++) {
      await wait(1);
      const why = sign();
      if (why) return halt(why);
      if (got[job.chat] === 'refused') return halt('refused');
      if (got[job.chat] === 'missing' && ++settled >= SETTLE) return send({op: 'read'});  // deleted there: the next one
      if (n >= AWAY && !there()) return halt('elsewhere');
      if (got[job.chat] === 'signin') return halt('signin');
      if (got[job.chat] === 'chat' && there() && ++settled >= SETTLE) return send({op: 'read'});
    }
    return halt('silent');
  }

  const path = location.pathname;
  const seen = new Set();
  let still = 0;
  while (still < STILL) {
    await wait(2);
    if (location.pathname !== path) return send({op: 'found', ids: [], end: true});  // the person went on in this tab
    if (document.hidden) {  // another tab is in front: it waits, and says that it is still here, or the list counts as missing after a while
      await send({op: 'here'});
      continue;
    }
    const why = sign();
    if (why) return halt(why);
    const links = [...document.querySelectorAll('a[href]')].filter(a => a.origin === location.origin && AiChatSites.chatOf(service, a.pathname));
    const fresh = [...new Set(links.map(a => AiChatSites.chatOf(service, a.pathname)))].filter(id => !seen.has(id));
    fresh.forEach(id => seen.add(id));
    await send({op: 'found', ids: fresh});
    still = fresh.length ? 0 : still + 1;
    const last = links[links.length - 1];
    last?.scrollIntoView({block: 'end'});
    // to the very end of the list, past the last chat: ChatGPT only loads more once what stands below it is in view
    for (let box = last?.parentElement; box; box = box.parentElement) {
      if (box.scrollHeight > box.clientHeight + 2 && /auto|scroll/.test(getComputedStyle(box).overflowY)) {
        box.scrollTop = box.scrollHeight;
        break;
      }
    }
  }
  return seen.size ? send({op: 'found', ids: [], end: true, full: true}) : halt('nolist');
})();
