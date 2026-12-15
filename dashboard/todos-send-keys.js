// A lazy part (dashboard_parts.LAZY 'keys', its styles in todos-clear-keys.js), loaded with the send dialog (sendShow asks
// for it as it opens): Ctrl+Enter (⌘Enter on a Mac) presses its Send now from anywhere in it, the message editor too, as
// in Gmail. Once: not while a send runs (Send now is disabled then), not held down, not while a word is being composed
// (IME), and not in Ask for changes' box. Back there puts focus on Ask for changes; Esc closes the dialog and keeps what
// was typed, as everywhere in it (todos-kept.js). The key shows on Send now on a computer. It sets up after the page's
// script (queueMicrotask), when a test page has this part in it.
queueMicrotask(()=>{const d=$('#send-dialog'),b=$('#send-confirm');b.dataset.sendKey=kbText('mod+enter');b.setAttribute('aria-keyshortcuts',kbAria('mod+enter'));
 $('#send-ask-back').addEventListener('click',()=>$('#send-ask-open').focus());
 d.addEventListener('keydown',e=>{if(e.isComposing||e.altKey||e.key!=='Enter'||!(e.ctrlKey||e.metaKey)||e.target.closest?.('#send-ask'))return;e.preventDefault();
  if(!e.repeat&&!b.hidden&&!b.disabled&&!$('#send-act').hidden)b.click()})})
