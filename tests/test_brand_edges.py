"""The robot's pictures in brand/ keep a clean edge, which shows on the dark theme. Each transparent picture is decoded
in headless Chromium (a page on this computer draws it on a canvas and sends what it measured back). It fails on:
- A light rim: the white outline of a sticker, a halo or fringe. The edge is the outer 3 pixels of the opaque part
  (alpha over 16). A rim pixel there is near-white and neutral (every channel over 215, within 25 of each other) and
  clearly lighter (by 15) than the lightest of the body 6 to 10 pixels further in, within 7 pixels. A white prop or a
  lit top is as light inside, so it is no rim. At most 5% of the edge; a sticker outline makes half of it or more.
- A rough edge: an outline cut out of a small picture leaves a chewed, stair-stepped silhouette. Counted on the robot's
  own parts (half-opaque parts at least a quarter of the largest; pixel-art letters and confetti have square corners on
  purpose): opaque pixels sticking out (3 or fewer opaque of their 8 neighbors) and clear pixels biting in (5 or more),
  as a share of the boundary. A smooth render stays near 1%; at most 1.5%. One under SMALL pixels high (the robot at work,
  drawn at the size it shows) has the same corners on a far shorter boundary: at most 3.5%.
- Loose specks: opaque bits under 30 pixels."""
import functools
import http.server
import json
import os
import shutil
import subprocess
import tempfile
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / 'brand'
CHROME = os.environ.get('CHROMIUM_PATH') or shutil.which('chromium') or shutil.which('google-chrome-stable') or shutil.which('chromium-browser')
RIM, ROUGH, SMALL, ROUGH_SMALL = 0.05, 0.015, 240, 0.035

PAGE = '''<!doctype html><meta charset="utf-8"><title>edges</title><script>
(async()=>{const out={};
for(const name of NAMES){
 const blob=await (await fetch(name)).blob();
 const bmp=await createImageBitmap(blob,{premultiplyAlpha:'none',colorSpaceConversion:'none'});
 const w=bmp.width,h=bmp.height,c=new OffscreenCanvas(w,h),g=c.getContext('2d');
 g.drawImage(bmp,0,0);
 const d=g.getImageData(0,0,w,h).data,n=w*h,solid=new Uint8Array(n);let clear=false;
 for(let i=0;i<n;i++){solid[i]=d[4*i+3]>16?1:0;if(d[4*i+3]<255)clear=true}
 if(!clear)continue;
 const erode=(m,times)=>{for(let k=0;k<times;k++){const next=new Uint8Array(n);
  for(let y=1;y<h-1;y++)for(let x=1;x<w-1;x++){const i=y*w+x;next[i]=m[i]&&m[i-1]&&m[i+1]&&m[i-w]&&m[i+w]?1:0}
  m=next}return m};
 const lum=new Float32Array(n);for(let i=0;i<n;i++)lum[i]=0.3*d[4*i]+0.59*d[4*i+1]+0.11*d[4*i+2];
 const in3=erode(solid,3),in6=erode(in3,3),in10=erode(in6,4),R=7;
 const row=new Float32Array(n).fill(-1),near=new Float32Array(n).fill(-1);
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){let v=-1;
  for(let k=Math.max(0,x-R);k<=Math.min(w-1,x+R);k++){const j=y*w+k;if(in6[j]&&!in10[j]&&lum[j]>v)v=lum[j]}
  row[y*w+x]=v}
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){let v=-1;
  for(let k=Math.max(0,y-R);k<=Math.min(h-1,y+R);k++)v=Math.max(v,row[k*w+x]);
  near[y*w+x]=v}
 let edge=0,rim=0;
 for(let i=0;i<n;i++)if(solid[i]&&!in3[i]){edge++;
  const lo=Math.min(d[4*i],d[4*i+1],d[4*i+2]);
  if(lo>215&&Math.max(d[4*i],d[4*i+1],d[4*i+2])-lo<25&&lum[i]>near[i]+15)rim++}
 const parts=m=>{const lab=new Int32Array(n),sizes=[0];
  for(let s=0;s<n;s++){if(!m[s]||lab[s])continue;
   const id=sizes.length,stack=[s];lab[s]=id;let size=0;
   while(stack.length){const i=stack.pop();size++;const x=i%w;
    for(const j of [x>0?i-1:-1,x<w-1?i+1:-1,i-w,i+w])if(j>=0&&j<n&&m[j]&&!lab[j]){lab[j]=id;stack.push(j)}}
   sizes.push(size)}
  return {lab,sizes}};
 const sp=parts(solid),specks=sp.sizes.filter((s,k)=>k&&s<30).length;
 const half=new Uint8Array(n);for(let i=0;i<n;i++)half[i]=d[4*i+3]>127?1:0;
 const hp=parts(half),top=Math.max(...hp.sizes);
 const big=new Uint8Array(n);for(let i=0;i<n;i++)big[i]=hp.lab[i]&&hp.sizes[hp.lab[i]]>=0.25*top?1:0;
 let bigd=big;for(let k=0;k<2;k++){const next=bigd.slice();
  for(let i=0;i<n;i++)if(bigd[i]){const x=i%w;if(x>0)next[i-1]=1;if(x<w-1)next[i+1]=1;if(i>=w)next[i-w]=1;if(i+w<n)next[i+w]=1}
  bigd=next}
 const at=(x,y)=>x>=0&&x<w&&y>=0&&y<h?half[y*w+x]:0;
 let boundary=0,rough=0;
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=y*w+x;if(!bigd[i])continue;
  if(big[i]&&!(at(x-1,y)&&at(x+1,y)&&at(x,y-1)&&at(x,y+1)))boundary++;
  let k=0;for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++)if((dx||dy)&&at(x+dx,y+dy))k++;
  if(big[i]?k<=3:!half[i]&&k>=5)rough++}
 out[name]={h,edge,rim,specks,rough:rough/Math.max(boundary,1)}}
await fetch('/result',{method:'POST',body:JSON.stringify(out)})})();
</script>'''


@unittest.skipUnless(CHROME, 'needs Chrome or Chromium')
class BrandEdges(unittest.TestCase):
    def test_the_robots_pictures_have_a_clean_smooth_edge(self):
        names = sorted(p.name for p in BRAND.iterdir() if p.suffix == '.webp')  # the robot's moods; the icons are opaque or a white badge
        with tempfile.TemporaryDirectory() as tmp:
            for name in names:
                (Path(tmp) / name).symlink_to(BRAND / name)
            (Path(tmp) / 'check.html').write_text(PAGE.replace('NAMES', json.dumps(names)))
            done = threading.Event()
            results = []
            handler = functools.partial(Quiet, directory=tmp, results=results, done=done)
            with http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler) as server:
                threading.Thread(target=server.serve_forever, daemon=True).start()
                chrome = subprocess.Popen([CHROME, '--headless=new', '--no-sandbox', '--disable-gpu', '--use-mock-keychain',
                                           f'--user-data-dir={tmp}/profile', f'http://127.0.0.1:{server.server_port}/check.html'],
                                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                try:
                    done.wait(180)
                finally:
                    chrome.kill()
                    chrome.wait()
                    server.shutdown()
        self.assertTrue(results, 'the page sent no measurements')
        measured = json.loads(results[0])
        self.assertIn('wave.webp', measured)
        bad = [f'{name}: rim {m["rim"]} of {m["edge"]} edge pixels, rough {100 * m["rough"]:.1f}%, {m["specks"]} specks'
               for name, m in sorted(measured.items()) if m['rim'] > RIM * m['edge'] or m['rough'] > (ROUGH_SMALL if m['h'] < SMALL else ROUGH) or m['specks']]
        self.assertEqual(bad, [], 'a light rim (a sticker outline or halo), a rough chewed edge or loose specks')


class Quiet(http.server.SimpleHTTPRequestHandler):
    """Serves the folder; the page posts what it measured to /result."""

    def __init__(self, *args, results, done, **kwargs):
        self.results, self.done = results, done
        super().__init__(*args, **kwargs)

    def do_POST(self):
        self.results.append(self.rfile.read(int(self.headers['Content-Length'])).decode())
        self.send_response(204)
        self.end_headers()
        self.done.set()

    def log_message(self, *args):
        pass


if __name__ == '__main__':
    unittest.main()
