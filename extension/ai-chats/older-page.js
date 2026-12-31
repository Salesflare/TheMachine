// In a site's pages only while older chats is on, and it only does something in the tab older.js opened: reads the site's
// list of chats, or waits until the page has the chat (page.js copies it, relay.js sends it) and says so. It presses and
// types nothing and asks the site for nothing. It scrolls the list, and up in a long chat, and the page itself loads more. Anything over the
// page, a check or another page than the one that was opened ends it; it never tries to get past one. A message of the site's
// own is never pressed away: another chat is tried later, and the third in a row ends it.
/* global AiChatSites */
(async function () {
  'use strict';
  const service = AiChatSites.serviceOf(location.href);
  if (!service) return;
  const SETTLE = 5, STILL = 5, ENDS = 15;  // ENDS: half a minute without another chat in the list, as a busy computer can take 10 seconds for more
  const LATE = 90000, AWAY = 15000, ASLEEP = 90000;
  const LOADS = 9;  // of about 10 messages each, above the first: a longer chat comes in without its beginning
  const got = {}, others = new Set();
  const send = message => { try { return chrome.runtime.sendMessage(message).catch(() => ({})); } catch (e) { return Promise.resolve({}); } };
  const wait = seconds => new Promise(resolve => setTimeout(resolve, seconds * 1000));
  document.addEventListener('the-machine-chat', event => {
    try {
      const {id, what} = JSON.parse(event.detail);
      if (what === 'other') others.add(id);
      else got[id] = what;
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

  // To the top of what the page shows of the chat: the largest part of it that scrolls, outside the menu
  const up = () => {
    const area = e => e.clientWidth * e.clientHeight;
    const box = [...document.querySelectorAll('main, main *, [role="region"], [role="log"]')].filter(e => !e.closest('nav, aside')
      && e.scrollHeight > e.clientHeight + 2 && /auto|scroll/.test(getComputedStyle(e).overflowY)).sort((a, b) => area(b) - area(a))[0];
    if (!box) return;
    if (!box.scrollTop) box.scrollTop = 40;
    box.scrollTop = -box.scrollHeight;
  };

  if (performance.getEntriesByType('navigation')[0]?.responseStatus >= 400) return halt('refused');

  if (job.chat) {
    const there = () => location.pathname.toLowerCase().includes(job.chat);
    // By the clock, not by rounds: Chrome slows a tab in the background down
    let begin = Date.now(), before = begin, told = begin, settled = 0, notice = 0, scrolls = 0, had = 0, loads = 0;
    for (;;) {
      await wait(1);
      const now = Date.now();
      if (now - before > ASLEEP) begin = now;  // the computer slept
      before = now;
      if (now - told > 60000) {
        told = now;
        await send({op: 'here'});
      }
      const why = sign();
      if (why === 'check') return halt(why);
      const what = got[job.chat];
      // The site's own message over the page, such as an advert: it may have the chat all the same. Otherwise a later try
      if (why) notice ||= now;
      if (notice && !what && now - notice > AWAY) return halt('notice');
      const read = () => send({op: 'read', notice: !!notice});
      if (what === 'refused') return halt('refused');
      if (what === 'missing' && ++settled >= SETTLE) return read();  // deleted there: the next one
      if (now - begin > AWAY && !there()) return halt('elsewhere');
      if (what === 'signin') return halt('signin');
      const kept = what === 'chat' && self.aiChatDone?.[job.chat];
      if (kept && there() && ++settled >= SETTLE) {
        const part = self.aiChatParts?.[job.chat];
        // In a tab behind another one the page loads nothing above the newest messages: those are what comes in
        if (document.hidden || notice || !part?.page_info?.has_previous_page || loads >= LOADS || scrolls >= STILL) return read();
        if (part.messages.length !== had) {
          loads += had ? 1 : 0;
          had = part.messages.length;
          scrolls = 0;
        }
        scrolls++;
        up();
        await wait(3);
      }
      if (!kept && what !== 'missing' && now - begin > LATE) {
        if (what || others.has(job.chat)) return halt('changed');  // the page did get answers about this chat, from addresses page.js doesn't know
        if (now - begin > LATE * 2) return halt('silent');
      }
    }
  }

  const path = location.pathname;
  const seen = new Set();
  let still = 0;
  while (still < ENDS) {
    await wait(2);
    if (location.pathname !== path) return send({op: 'found', ids: [], end: true});  // the person went on in this tab
    if (document.hidden) {  // another tab is in front: it waits, and says that it is still here, or the list counts as missing after a while
      await send({op: 'here'});
      continue;
    }
    if (sign() === 'check') return halt('check');  // a message of the site's own may stay over the list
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
  return seen.size ? send({op: 'found', ids: [], end: true, full: true, seen: seen.size}) : halt('nolist');
})();
