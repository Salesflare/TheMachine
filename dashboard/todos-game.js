// Catch the Zzz: a 20-second round, offered on the fourth poke (todos-check.js).
// The game lives in its own dialog so the dashboard's refresh can't wipe a round. Its scene is drawn here, the first
// time this part runs, and styled by todos-game.css: a sky with chips for the score, time and best, a bar that drains,
// and a glass card for Start and the result.
let game=null;
const zzzBest=()=>+localStorage.getItem('zzz-best')||0;
{const d=$('#game-dialog');d.classList.add('zg-on');setHTML(d,html`<form method="dialog"><div class="snooze-heading"><h2 id="game-title">Catch the Zzz</h2><button aria-label="Close game">×</button></div></form><div id="game-field"
><i class="zg-stars"></i><i class="zg-moon"></i><i class="zg-hill"></i><i class="zg-cushion"></i><img id="game-bot" src="brand/sleepy.webp" alt=""
><div class="zg-hud"><span class="zg-chip"><b id="game-score">0</b><small>caught</small></span><span class="zg-chip zg-time"><b id="game-time">20</b><small>s left</small></span
><span class="zg-chip zg-best"><small>best</small><b id="game-best">0</b></span><div class="zg-bar" id="game-bar"><i></i></div></div
><div class="zg-card" id="game-card"><div class="zg-result" id="game-result" hidden><b id="game-final">0</b><small>caught</small><span class="zg-new" id="game-new" hidden>New best!</span></div
><p id="game-msg"></p><button id="game-start" class="primary" type="button">Start</button></div></div>`)}
// The bar shows the time left as a share of the round, gold for the last five seconds.
const zgBar=left=>{const b=$('#game-bar');b.firstChild.style.transform=`scaleX(${Math.max(0,Math.min(1,left))})`;b.classList.toggle('zg-low',left>0&&left<=.25)};
const zgClear=()=>$('#game-field').querySelectorAll('.zz,.zz-plus,.zg-burst,.zg-go').forEach(z=>z.remove());
// A short-lived bit of the scene (the points, a burst of sparks, Go!) that removes itself when its animation ends.
const zgFlash=(cls,text,x,y)=>{const s=document.createElement('span');s.className=cls;s.textContent=text;if(x!=null){s.style.left=x+'px';s.style.top=y+'px'}
 s.addEventListener('animationend',()=>s.remove());$('#game-field').append(s)};
function openGame(){stopGame();zgClear();$('#game-best').textContent=zzzBest();$('#game-score').textContent=0;$('#game-time').textContent=20;zgBar(1);$('#game-bot').src='brand/sleepy.webp';
$('#game-result').hidden=true;$('#game-msg').textContent='Tap the Z’s before they float away. Gold ones count three.';$('#game-start').textContent=t('Start (a button)');$('#game-card').hidden=false;
const d=$('#game-dialog');if(!d.open)d.showModal()}
// The rise and the hit area follow the board's height, so a Z is on screen as long on any board size.
function startGame(){openGame();const field=$('#game-field'),h=field.clientHeight;field.style.setProperty('--rise',Math.max(120,h-50)+'px');field.style.setProperty('--pad',Math.max(14,Math.round(h*.045))+'px');
game={score:0,best:zzzBest(),end:Date.now()+20000};$('#game-card').hidden=true;zgFlash('zg-go','Go!');
const spawn=()=>{if(!game)return;if(Date.now()>=game.end)return finishGame();const left=(game.end-Date.now())/20000,z=document.createElement('button');
z.type='button';z.className='zz'+(Math.random()<.12?' gold':'');z.append(Object.assign(document.createElement('span'),{textContent:'Z'}));z.setAttribute('aria-label','Z');z.style.left=Math.round(12+Math.random()*Math.max(0,field.clientWidth-64))+'px';
z.style.setProperty('--d',(1.5+left*1.6+Math.random()*.6).toFixed(2)+'s');z.style.setProperty('--w',Math.round((Math.random()-.5)*70)+'px');z.style.setProperty('--s',Math.round(22+Math.random()*14)+'px');
z.addEventListener('animationend',e=>{if(e.target===z)z.remove()});field.append(z);game.spawn=setTimeout(spawn,320+left*480)};
game.tick=setInterval(()=>{if(!game)return;const ms=Math.max(0,game.end-Date.now());$('#game-time').textContent=Math.ceil(ms/1000);zgBar(ms/20000)},200);spawn()}
// Best follows the score during a round and is kept when the round ends, also when it's closed early.
const keepBest=()=>{if(game&&game.score>zzzBest())localStorage.setItem('zzz-best',game.score)};
function finishGame(){const score=game.score,prev=game.best,record=score>prev;keepBest();stopGame();
$('#game-score').textContent=score;$('#game-best').textContent=Math.max(score,prev);$('#game-time').textContent=0;zgBar(0);$('#game-bot').src=record?'brand/party.webp':'brand/sleepy.webp';
$('#game-final').textContent=score;$('#game-new').hidden=!record;$('#game-result').hidden=false;
$('#game-msg').textContent=record?'Back to sleep now.':score?['Not bad for a sleepy robot.','The Z’s were quick tonight.','Your inbox would be proud.'][score%3]:'The Z’s got away. Again?';
$('#game-start').textContent='Play again';$('#game-card').hidden=false}
function stopGame(){if(!game)return;clearTimeout(game.spawn);clearInterval(game.tick);clearTimeout(game.bot);game=null}
// A catch: the Z pops where it is, with a ring of sparks and its points over it, and a tiny tick on a phone that buzzes.
$('#game-field').addEventListener('pointerdown',e=>{const z=e.target.closest('.zz');if(!z||!game||z.classList.contains('got'))return;e.preventDefault();
const pts=z.classList.contains('gold')?3:1;game.score+=pts;$('#game-score').textContent=game.score;$('#game-best').textContent=Math.max(game.score,game.best);z.style.transform=getComputedStyle(z).transform;z.classList.add('got');setTimeout(()=>z.remove(),300);
const f=e.currentTarget.getBoundingClientRect(),b=z.getBoundingClientRect(),x=b.left+b.width/2-f.left,y=b.top+b.height/2-f.top,gold=pts>1?' gold':'';
zgFlash('zg-burst'+gold,'',x,y);zgFlash('zz-plus'+gold,'+'+pts,x,y-b.height/2);try{navigator.vibrate?.(pts>1?[6,40,6]:6)}catch{}
const bot=$('#game-bot');bot.src='brand/laugh.webp';clearTimeout(game.bot);game.bot=setTimeout(()=>{bot.src='brand/sleepy.webp'},450)});
$('#game-start').onclick=startGame;
$('#game-dialog').addEventListener('close',()=>{keepBest();stopGame();zgClear()});
