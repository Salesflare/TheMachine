// The page that never got its parts: says so, and tries again
(()=>{const d=document,box=d.getElementById('load-failed');let at=0,again=()=>{if(self.appStarted||Date.now()-at<5e3||navigator.onLine===false)return;at=Date.now();location.reload()},fail=()=>{if(self.appStarted||!box.hidden)return;box.hidden=false;addEventListener('online',again);d.addEventListener('visibilitychange',()=>{if(!d.hidden)again()})};
box.querySelector('button').onclick=()=>location.reload();
addEventListener('load',fail);setTimeout(fail,30e3)})();
