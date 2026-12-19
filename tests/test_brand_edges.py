"""The robot's pictures in brand/ keep a clean edge: no white sticker outline, halo or loose specks, which show on the
dark theme. Each transparent picture is decoded in headless Chromium (a page on this computer draws it on a canvas and
writes what it measured into the page). The edge is the outer 3 pixels of the opaque part (alpha over 16); a light pixel
there is near-white and neutral (every channel over 215, channels within 25 of each other). A cream hand or a lit
corner can be that light, so a few are fine: at most 2% of the edge. A sticker outline makes nearly all of it light."""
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
 let inner=solid;
 for(let k=0;k<3;k++){const next=new Uint8Array(n);
  for(let y=1;y<h-1;y++)for(let x=1;x<w-1;x++){const i=y*w+x;
   next[i]=inner[i]&&inner[i-1]&&inner[i+1]&&inner[i-w]&&inner[i+w]?1:0}
  inner=next}
 let edge=0,light=0;
 for(let i=0;i<n;i++)if(solid[i]&&!inner[i]){edge++;
  const lo=Math.min(d[4*i],d[4*i+1],d[4*i+2]);
  if(lo>215&&Math.max(d[4*i],d[4*i+1],d[4*i+2])-lo<25)light++}
 const seen=new Uint8Array(n);let specks=0;
 for(let s=0;s<n;s++){if(!solid[s]||seen[s])continue;
  const stack=[s];seen[s]=1;let size=0;
  while(stack.length){const i=stack.pop();size++;const x=i%w;
   for(const j of [x>0?i-1:-1,x<w-1?i+1:-1,i-w,i+w])if(j>=0&&j<n&&solid[j]&&!seen[j]){seen[j]=1;stack.push(j)}}
  if(size<30)specks++}
 out[name]={edge,light,specks}}
await fetch('/result',{method:'POST',body:JSON.stringify(out)})})();
</script>'''


@unittest.skipUnless(CHROME, 'needs Chrome or Chromium')
class BrandEdges(unittest.TestCase):
    def test_the_robots_pictures_have_no_light_rim(self):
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
                    done.wait(120)
                finally:
                    chrome.kill()
                    chrome.wait()
                    server.shutdown()
        self.assertTrue(results, 'the page sent no measurements')
        measured = json.loads(results[0])
        self.assertIn('wave.webp', measured)
        bad = [f'{name}: {m["light"]} of {m["edge"]} edge pixels near-white, {m["specks"]} specks'
               for name, m in sorted(measured.items()) if m['light'] > 0.02 * m['edge'] or m['specks']]
        self.assertEqual(bad, [], 'a light rim (a sticker outline or halo) or loose specks on the edge')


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
