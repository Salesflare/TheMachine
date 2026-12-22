// A lazy part (dashboard_parts.LAZY 'touch'): on a touch screen small controls get 44px to press, their looks unchanged
// (shell-touch.css; docs/design.md, Phone header bars). It loads once the page is quiet, and with the Inbox.
if(matchMedia('(pointer:coarse)').matches)document.documentElement.classList.add('m-touch');
