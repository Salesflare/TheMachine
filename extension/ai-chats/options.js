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
  chatgpt: 'OpenAI’s terms restrict this, even for chats you open yourself. OpenAI could suspend your account.',
  claude: 'Anthropic’s terms restrict this, even for chats you open yourself. Anthropic could suspend your account, also for Claude Code.',
};
const said = {};

const make = (tag, text, props = {}) => Object.assign(document.createElement(tag), {textContent: text || '', ...props});
const day = at => new Date(at).toLocaleDateString('en-US', {month: 'long', day: 'numeric'});

function stateOf(name, site) {
  if (site.until) return (site.why === 'refused' ? name + ' refused a page.' : name + ' changed its pages.') + ' It tries again after ' + day(site.until) + '.';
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
  const state = make('p', said[service] || stateOf(name, site));
  state.setAttribute('role', 'status');
  const forget = make('button', 'Forget what came in');
  forget.addEventListener('click', async () => {
    const got = await send({op: 'forget', service});
    said[service] = got.forgotten ? 'Forgotten. Those chats won’t come in again.' : 'Your Machine couldn’t be reached. Try again.';
    show();
  });
  foot.append(state, ...(site.on || site.last ? [forget] : []));  // off and nothing came in: nothing to forget
  box.append(head, make('p', RISK[service], {className: 'note'}), foot);
  return box;
}

async function show() {
  const {machine, signedOut, sites} = await send({op: 'status'});
  $('connect').hidden = !!machine;
  $('connected').hidden = !machine;
  if (!machine) return;
  $('machine').textContent = new URL(machine).host;
  $('sign-in').href = machine;
  $('signed-out').hidden = !signedOut;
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
});

$('disconnect').addEventListener('click', async () => {
  await send({op: 'disconnect'});
  show();
});

show();
