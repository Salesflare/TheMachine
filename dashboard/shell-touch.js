// A lazy part (dashboard_parts.LAZY 'touch'): on a touch screen small controls get 44px to press, their looks unchanged
// (shell-touch.css; docs/design.md, Phone header bars). It loads once the page is quiet, and with the Inbox. Not an m- class: those say
// what the page shows and stand on <html> and <body> alike; this says what the screen is, once.
if(matchMedia('(pointer:coarse)').matches)document.documentElement.classList.add('on-touch');
