// The earlier looks, for a while (base-looks.css): ?look=current (before the wash), glass-soft and glass (two glass
// tries on top of it) and glass-earth (the wash with sand for lavender). Kept on this device; ?look=default forgets it.
// A part that loads when asked for (dashboard_parts.LAZY; shell-core.js asks for it at the start).
{try{let l=/look=([\w-]+)/.exec(location.search)?.[1];l?l=='default'?localStorage.removeItem('look'):localStorage.look=l:l=localStorage.look;const c=document.documentElement.classList;c.toggle('look-current',/^(current|glass(-soft)?)$/.test(l));c.toggle('look-glass',/^glass(-soft)?$/.test(l));c.toggle('look-vivid',l=='glass');c.toggle('look-earth',l=='glass-earth')}catch{}}
