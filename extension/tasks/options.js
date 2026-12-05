// The Tasks extension's settings: connect to a Machine by its address, or disconnect. The work runs in the background
// (background.js); a Machine of the person's own asks the browser for that one address first, from this click.
/* global Address */
'use strict';
const $ = id => document.getElementById(id);
const send = message => chrome.runtime.sendMessage(message);
const NOTES = {
  address: 'That isn’t a Machine’s address. It looks like name.app.themachine.computer, or your own https address.',
  permission: 'The browser didn’t allow that address.',
  offline: 'Your Machine couldn’t be reached. Check the address and try again.',
  machine: 'That address didn’t answer like a Machine. Check it and try again.',
};

async function show() {
  const {link} = await send({op: 'status'});
  $('connect').hidden = !!link;
  $('connected').hidden = !link;
  if (link) $('machine').textContent = link.machine;
}

function note(text, link) {
  const box = $('pair-note');
  box.textContent = text;
  if (link) {
    const open = document.createElement('a');
    open.href = link;
    open.target = '_blank';
    open.rel = 'noopener';
    open.textContent = 'Open your Machine';
    box.append(' ', open);
  }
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
