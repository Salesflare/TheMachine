import assert from 'node:assert/strict';

// The toast can be seen: what is drawn at its place is the toast, not a window (a modal dialog) or its backdrop over
// it. Read from a screenshot, because the toast outside a modal dialog is inert and no element lookup finds it there.
//
//   await toastOnTop(page,'That board changed.');          // waits for it, and fails when something covers it
//   await toastOnTop(page,'That board changed.',path);     // and writes a screenshot
export async function toastOnTop(page,text,path){
 await page.waitForFunction(s=>{const t=document.querySelector('#toast');return t.classList.contains('show')&&t.textContent.includes(s)&&getComputedStyle(t).opacity==='1'&&t.getAnimations().length===0},text);
 if(path)await page.screenshot({path});
 const at=await page.evaluate(()=>{const t=document.querySelector('#toast'),r=t.getBoundingClientRect();return {x:r.left,y:r.top,width:r.width,height:r.height,color:getComputedStyle(t).backgroundColor}});
 assert.ok(at.x>=0&&at.y>=0&&at.width>20&&at.height>10,`the toast is on the screen ${JSON.stringify(at)}`);
 // a strip in its left padding, halfway down: only its own background there
 const png=await page.screenshot({clip:{x:at.x+4,y:at.y+at.height/2-2,width:4,height:4}}),reader=await page.context().newPage();
 try{const seen=await reader.evaluate(async data=>{const i=new Image();i.src='data:image/png;base64,'+data;await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const g=c.getContext('2d');g.drawImage(i,0,0);return [...g.getImageData(i.width>>1,i.height>>1,1,1).data].slice(0,3)},png.toString('base64'));
  const own=at.color.match(/[\d.]+/g).slice(0,3).map(Number);
  assert.ok(own.every((v,i)=>Math.abs(v-seen[i])<=6),`something covers the toast “${text}”: ${seen} is drawn there, its own color is ${own}`)}
 finally{await reader.close()}}
