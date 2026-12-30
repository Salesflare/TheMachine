// The AI chats extension's settings: connect to a Machine, then one switch per site. The work runs in background.js; the
// browser's own question about a site is asked from the switch's press here.
/* global Address, AiChatSites */
'use strict';
const $ = id => document.getElementById(id);
const send = message => chrome.runtime.sendMessage(message);
const NOTES = {
  address: 'That isn’t a Machine’s address. It looks like name.app.themachine.computer, or your own https address.',
  permission: 'The browser didn’t allow that address.',
  offline: 'Your Machine couldn’t be reached. Check the address and try again.',
  machine: 'That address didn’t answer like a Machine. Check it and try again.',
  off: 'Your Machine doesn’t take these chats yet.',
};
// Both companies' terms restrict taking chats out by a program, also when it only keeps what the person opens
const RISK = {
  chatgpt: 'OpenAI’s terms restrict this, even for chats you open yourself. OpenAI could suspend your account. It can’t tell ChatGPT accounts apart: turn it off before someone else signs in here.',
  claude: 'Anthropic’s terms restrict this, even for chats you open yourself. Anthropic could suspend your account, also for Claude Code.',
};
const OLDER_RISK = {
  chatgpt: 'OpenAI’s terms forbid reading chats out by a program. OpenAI may suspend your account.',
  claude: 'Anthropic’s terms forbid reading chats out by a program. Anthropic may suspend your account. Claude Code runs on that same account and would stop too.',
};
const WHY = {
  refused: name => name + ' refused a page. Open ' + name + ' yourself first.',
  check: name => name + ' wanted to check that you’re a person.',
  notice: name => name + ' showed a message over the page, three times in a row.',
  elsewhere: name => name + ' showed another page, such as its sign-in.',
  silent: () => 'A chat didn’t load.',
  changed: name => name + ' changed how it loads chats.',
  signin: name => name + ' asked you to sign in.',
  account: name => 'Another ' + name + ' account or workspace is open in this browser.',
  nolist: () => 'Your list of chats wasn’t there. You may be signed out.',
};
const said = {};

const make = (tag, text, props = {}) => Object.assign(document.createElement(tag), {textContent: text || '', ...props});
const day = at => new Date(at).toLocaleDateString('en-US', {month: 'long', day: 'numeric'});

const count = n => n.toLocaleString('en-US');
const chats = n => (n === 1 ? '1 chat' : count(n) + ' chats');
const hours = ms => (ms < 5400000 ? Math.max(1, Math.round(ms / 60000)) + ' minutes' : Math.round(ms / 3600000) + ' hours');

function olderState(name, older) {
  if (older.cleared) return 'You deleted what was read, so older chats stay out.';
  if (older.why) return `Stopped on ${day(older.at)}. ${WHY[older.why](name)} It opens nothing until you turn it on again.`;
  const missing = older.full ? '' : ' It didn’t reach the end of your list, so older ones may be missing.';
  const partly = older.partly ? `, ${count(older.partly)} without the oldest messages` : '';
  if (older.done) return `Done: ${chats(older.read - older.out)} of the past year read${partly}.${missing}`;
  if (!older.on) return `It scrolls your list once, in a small window of its own, then opens the chats of the past year, one every 3 minutes in a background tab. Keep this browser open.`;
  if (!older.listed) return `Finding your chats: ${count(older.total)} so far. The small ${name} window closes by itself.`;
  const far = `${count(older.read)} of ${count(older.total)} read${partly}.`;
  return far + (older.paused ? ' Paused.' : ` At most ${hours(older.left)} to go.`) + missing;
}

function olderPart(service, name, older) {
  const box = make('div', '', {className: 'older'});
  const head = make('header');
  const press = make('input', '', {type: 'checkbox', className: 'switch', checked: older.on, disabled: older.cleared});
  press.setAttribute('role', 'switch');
  press.setAttribute('aria-label', 'Open my older ' + name + ' chats by itself');
  press.addEventListener('change', async () => {
    delete said[service + '-older'];
    const got = await send({op: 'older', service, on: press.checked});
    if (got.error) said[service + '-older'] = got.error === 'offline' ? 'Your Machine couldn’t be reached. Try again.' : 'Your Machine doesn’t take older chats.';
    show();
  });
  head.append(make('h3', 'Open older chats by itself'), press);
  const foot = make('footer');
  const state = make('p', said[service + '-older'] || olderState(name, older), {className: older.why ? 'stopped' : ''});
  state.setAttribute('role', 'status');
  foot.append(state);
  if (older.on && older.listed) {
    const pause = make('button', older.paused ? 'Continue' : 'Pause');
    pause.addEventListener('click', async () => {
      await send({op: 'pause', service, on: !older.paused});
      show();
    });
    foot.append(pause);
  }
  box.append(head, make('p', OLDER_RISK[service], {className: 'note'}), foot);
  return box;
}

function stateOf(name, site) {
  if (!site.on && site.why) return `Stopped on ${day(site.at)}. ${WHY[site.why](name)} It reads nothing until you turn it on again.`;
  if (site.until) return name + ' changed how it loads chats. It tries again after ' + day(site.until) + '.';
  if (!site.on) return 'Off';
  if (site.waiting) return site.waiting === 1 ? '1 chat waiting' : site.waiting + ' chats waiting';
  return site.last ? 'Last chat kept ' + day(site.last) : 'On. Reload ' + name + ' if it’s open.';
}

function card(service, site) {
  const {name, origin} = AiChatSites.SITES[service];
  const box = make('section', '', {className: 'site'});
  const head = make('header');
  const press = make('input', '', {type: 'checkbox', className: 'switch', checked: site.on});
  press.setAttribute('role', 'switch');
  press.setAttribute('aria-label', 'Keep my ' + name + ' chats');
  press.addEventListener('change', async () => {
    delete said[service];
    if (press.checked && !await chrome.permissions.request({origins: [origin]}).catch(() => false)) said[service] = 'The browser didn’t allow ' + name + '.';
    else await send({op: 'turn', service, on: press.checked});
    show();
  });
  head.append(make('h2', name), press);
  const foot = make('footer');
  const state = make('p', said[service] || stateOf(name, site), {className: !site.on && site.why ? 'stopped' : ''});
  state.setAttribute('role', 'status');
  const forget = make('button', 'Delete what was read');
  forget.addEventListener('click', async () => {
    if (!confirm(`Delete every ${name} chat that came in from your Machine, and what it learned from them? They won’t come in again.`)) return;
    const got = await send({op: 'forget', service});
    said[service] = got.forgotten ? 'Deleted, with what was learned from them. Those chats won’t come in again.' : 'Your Machine couldn’t be reached. Try again.';
    show();
  });
  foot.append(state, ...(site.on || site.last ? [forget] : []));  // off and nothing came in: nothing to delete
  box.append(head, make('p', RISK[service], {className: 'note'}), foot, ...(site.on && site.older.offered ? [olderPart(service, name, site.older)] : []));
  return box;
}

async function show() {
  const {machine, signedOut, sites} = await send({op: 'status'});
  $('connect').hidden = !!machine;
  $('connected').hidden = !machine;
  if (!machine) return;
  $('machine').textContent = new URL(machine).host;
  $('sign-in').href = machine;
  $('signed-out').hidden = !signedOut || signedOut === 'other';
  $('other-machine').hidden = signedOut !== 'other';
  $('sites').replaceChildren(...Object.keys(AiChatSites.SITES).map(service => card(service, sites[service])));
}

function note(text, link) {
  const box = $('pair-note');
  box.textContent = text;
  if (link) box.append(' ', make('a', 'Open your Machine', {href: link, target: '_blank', rel: 'noopener'}));
}

$('pair-form').addEventListener('submit', async event => {
  event.preventDefault();
  const machine = Address.machineAddress($('address').value);
  if (!machine) return note(NOTES.address);
  if (!machine.hosted && !await chrome.permissions.request({origins: [machine.origin + '/*']}).catch(() => false)) return note(NOTES.permission);
  note('Connecting…');
  const got = await send({op: 'pair', address: machine.url});
  if (got.error === 'signed_out') return note('Sign in to your Machine in this browser, then press Connect again.', got.machine);
  if (got.error) return note(NOTES[got.error] || NOTES.machine);
  note('');
  show();
  send({op: 'offer'});  // does it take older chats? The answer draws that switch
});

$('disconnect').addEventListener('click', async () => {
  await send({op: 'disconnect'});
  show();
});

// What is on the page stays true while it is open: how far it is, and whether the Machine takes older chats
chrome.storage.local.onChanged.addListener(() => show());
show().then(() => send({op: 'offer'}));
