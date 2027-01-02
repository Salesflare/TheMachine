"""His poses, as numbers. Every one starts from calm and says only what is other; blend(a, b, k) is any moment between two. render(pose, scale) gives the picture, 320 by 268 units."""
import copy, json, os, subprocess as sp, sys, tempfile
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); BIN = os.environ.get('ROBOT_BIN', HERE + '/robot')
CALM = dict(turn=[-8.4, 28, 8.1], at=[-14.6, 129.8, 0], pitch=[4],
    footL=[-34.5, 13, 62], toeL=[0, 40, 0], footR=[34.5, 14.7, 36], toeR=[-3, 40, 3],
    handL=[-104.5, -59.8, 25], elbowL=[-96, -50, 20], dirL=[-.09, -.89, .45], wristL=[1], rotL=[0, 0, 0],
    handR=[113, -58, 24], elbowR=[98, -50, 18], dirR=[.75, -.6, .45], wristR=[1], rotR=[0, 0, 0], thumbR=[0], gripR=[0], thumbL=[0], gripL=[0], cuffR=[0], cuffL=[0], glow=[1])
# what his screen shows: x, y from the middle of the glass, width, height, 1 for orange. Measured on the originals
SMILE = [(-7.4, -15.6, 5.5, 4.9, 0), (8.4, -15.6, 5.5, 4.9, 0), (.5, -20, 11.3, 4.8, 0)]
CHEEKS = [(s * 40.9 + .5 + i * 4.8, -20.4, 3.1, 6.2, 1) for s in (-1, 1) for i in (-1, 0, 1)]
ARC = [(s * x, y, w, h, 0) for s in (-1, 1) for x, y, w, h in ((11.2, -4.3, 5.5, 8.8), (6.9, 1.7, 5.3, 5))] + [(0, 5.8, 10.6, 5.3, 0)]
ROUND = [(0, 0, 20, 14.2, 0), (0, 0, 10.9, 22.4, 0)]
WINK = [(10.8, 8.6, 5.8, 4.9, 0), (5.1, 5.6, 5.7, 5.5, 0), (-.5, 3.1, 5.7, 5.4, 0), (-5.7, -.1, 5.7, 5.3, 0), (1.9, -4.3, 11.8, 5, 0), (7.7, -8.1, 11.4, 4.7, 0)]
def at(part, x, y): return [(px + x, py + y, w, h, c) for px, py, w, h, c in part]
FACES = dict(calm=at(ARC, -29.2, 1.8) + at(ARC, 29.6, 1.8) + SMILE + CHEEKS, wink=at(ROUND, -25.8, -1.7) + at(WINK, 25.4, -3.5) + SMILE + CHEEKS)
def pose(face='calm', props=(), **kw): p = copy.deepcopy(CALM); p.update({k: list(v) if hasattr(v, '__len__') else [v] for k, v in kw.items()}); p['face'] = face; p['props'] = [list(q) for q in props]; return p
def blend(a, b, k, face=None, props=()):
    o = {n: [x + (y - x) * k for x, y in zip(a[n], b[n])] for n in a if n not in ('face', 'props')}; o['face'] = face or (a if k < .5 else b)['face']; o['props'] = list(props); return o
def text(p, body): return '\n'.join([f"{k} {' '.join(map(str, v)) if isinstance(v, (list, tuple)) else v}" for k, v in body.items()] + [f"{k} {' '.join(map(str, v))}" for k, v in p.items() if k not in ('face', 'props', 'bits', 'sets')] + ['bit ' + ' '.join(f'{v:.4g}' for v in b) for b in p.get('bits', ())] + ['cell ' + ' '.join(map(str, c)) + ' 1' for c in FACES.get(p['face'], [])] + ['prop ' + ' '.join(map(str, q)) for q in p['props']])
def raw(p, body, scale, samples, what, threads=1):
    with tempfile.TemporaryDirectory() as d:
        open(d + '/p', 'w').write(text(p, body)); sp.run([BIN, d + '/p', d + '/o', str(scale), str(samples), str(what)], check=True, env=dict(os.environ, OMP_NUM_THREADS=str(threads))); w, h = round(320 * scale), round(268 * scale)
        return np.fromfile(d + '/o', np.float32).reshape(h, w, -1)
def smooth(a):
    """takes the grain of the light's rays out of flat places; edges and lines stay"""
    import cv2
    c = np.clip(a[..., :3], 0, 255).astype(np.float32); a = a.copy(); a[..., :3] = cv2.bilateralFilter(cv2.bilateralFilter(c, 9, 14, 3), 9, 10, 3); return a
POSES = dict(calm=pose(),
    yes=pose('wink', handR=[104, -45.3, 38], elbowR=[97, -45, 20], dirR=[-.25, .2, .94], wristR=[3], thumbR=1, cuffR=1),
    done=pose(turn=[-9.5, 29, 10.3], at=[-9, 135.7, 0], footL=[-26, 12.4, 56], toeL=[0, 28, 0], footR=[64, 30, 42], toeR=[-45, 50, 0],
        handL=[-96, -47, 35], elbowL=[-98, -46, 15], dirL=[-.30, -.20, .93], wristL=[1], handR=[90, -28, 61], elbowR=[90, -37, 36], dirR=[-.25, .6, .75], wristR=[9], gripR=1, zoom=1,
        props=[(5, 99, 136, 10, 0, 8, 2, 1.18)]))
