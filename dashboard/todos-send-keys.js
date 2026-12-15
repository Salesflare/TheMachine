// A lazy part (dashboard_parts.LAZY 'sendkeys', with todos-send-keys.css), loaded with the send dialog (the peer of
// 'compose', shell-core.js lazyPeer): Ctrl+Enter (⌘Enter on a Mac) presses its Send now from anywhere in it, the message
// editor too, as in Gmail. Once: not while a send runs (Send now is disabled then), not held down, not while a word is
// being composed (IME), and not in Ask for changes' box, whose own Ctrl+Enter saves the changes. Esc there goes back
// to the draft (focus on Ask for changes) instead of closing the dialog. The key shows on Send now on a computer. It
// sets up after the page's script (queueMicrotask), when a test page has this part in it.
queueMicrotask(()=>{const d=$('#send-dialog'),b=$('#send-confirm');b.dataset.sendKey=kbText('mod+enter');b.setAttribute('aria-keyshortcuts',kbAria('mod+enter'));
 d.addEventListener('keydown',e=>{const ask=e.target.closest?.('#send-ask');if(e.isComposing||e.altKey)return;
  if(ask&&e.key==='Escape'){e.preventDefault();$('#send-ask-back').click();$('#send-ask-open').focus();return}
  if(e.key!=='Enter'||!(e.ctrlKey||e.metaKey)||ask)return;e.preventDefault();
  if(!e.repeat&&!b.hidden&&!b.disabled&&!$('#send-act').hidden)b.click()})})
