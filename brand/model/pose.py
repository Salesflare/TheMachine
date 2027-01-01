"""The Machine's robot as one 3D model. Nothing here runs on a Machine: it makes the pictures in brand/.

robot.cpp draws one body, pose.py holds every pose as numbers, signs.py adds the flat stars and rays from the originals.
Every pose starts from calm and says only what is different, so the size, the shoes and the shoulder are the same in all
of them; blend(a, b, k) is any moment between two. Build and draw (needs numpy, Pillow and OpenCV):
    g++ -std=c++17 -O3 -ffast-math -fopenmp robot.cpp -o /tmp/robot
    ROBOT=/tmp/robot SAMPLES=3 python pose.py <pictures a unit> <folder> calm yes done"""
import copy, os, subprocess as sp, sys, tempfile
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); BIN = os.environ.get('ROBOT', HERE + '/robot')
CALM = dict(turn=[-8.4, 28, 8.1], at=[-14.6, 129.8, 0], pitch=[4],
    footL=[-35, 9, 40], toeL=[0, 40, 0], footR=[34.5, 12, 14], toeR=[-3, 40, 3], hipL=[-48, -76, 23], hipR=[31, -74, 9], shoulderL=[-80, -41.5, 14.5], shoulderR=[80, -41.5, 14.5],
    handL=[-104.5, -59.8, 25], elbowL=[-100.3, -47.4, 17], dirL=[-.09, -.89, .45], wristL=[1], rotL=[0, 0, 0],
    handR=[113, -58, 24], elbowR=[101, -50, 16], dirR=[.75, -.6, .45], wristR=[1], rotR=[0, 0, 0], thumbR=[0], gripR=[0], thumbL=[0], gripL=[0], glow=[1])
# what his screen shows: x, y from the middle of the glass, width, height, 1 for orange. Measured on the originals
SMILE = [(-7.4, -16.8, 5.5, 4.9, 0), (8.4, -16.8, 5.5, 4.9, 0), (.5, -21.2, 11.3, 4.8, 0)]
CHEEKS = [(s * 40.9 + .5 + i * 4.8, -22.2, 3.1, 6.2, 1) for s in (-1, 1) for i in (-1, 0, 1)]
ARC = [(s * x, y, w, h, 0) for s in (-1, 1) for x, y, w, h in ((11.2, -4.3, 5.5, 8.8), (6.9, 1.7, 5.3, 5))] + [(0, 5.8, 10.6, 5.3, 0)]
ROUND = [(0, 0, 20, 14.2, 0), (0, 0, 10.9, 22.4, 0)]
WINK = [(10.8, 8.6, 5.8, 4.9, 0), (5.1, 5.6, 5.7, 5.5, 0), (-.5, 3.1, 5.7, 5.4, 0), (-5.7, -.1, 5.7, 5.3, 0), (1.9, -4.3, 11.8, 5, 0), (7.7, -8.1, 11.4, 4.7, 0)]
def at(part, x, y): return [(px + x, py + y, w, h, c) for px, py, w, h, c in part]
FACES = dict(calm=at(ARC, -29.2, -1.2) + at(ARC, 30.2, -1.2) + SMILE + CHEEKS, wink=at(ROUND, -26.4, -3.1) + at(WINK, 24.8, -4) + SMILE + CHEEKS)
def pose(face='calm', props=(), **kw): p = copy.deepcopy(CALM); p.update({k: list(v) if hasattr(v, '__len__') else [v] for k, v in kw.items()}); p['face'] = face; p['props'] = list(props); return p
def blend(a, b, k, face=None, props=()):
    o = {n: [x + (y - x) * k for x, y in zip(a[n], b[n])] for n in a if n not in ('face', 'props')}; o['face'] = face or (a if k < .5 else b)['face']; o['props'] = list(props); return o
def text(p): return '\n'.join([f"{k} {' '.join(map(str, v))}" for k, v in p.items() if k not in ('face', 'props')] + ['cell ' + ' '.join(map(str, c)) + ' 1' for c in FACES.get(p['face'], [])] + ['prop ' + ' '.join(map(str, q)) for q in p['props']])
def render(p, scale=2, samples=2):
    with tempfile.TemporaryDirectory() as d:
        open(d + '/p', 'w').write(text(p)); sp.run([BIN, d + '/p', d + '/o', str(scale), str(samples)], check=True); w, h = round(320 * scale), round(268 * scale)
        return Image.fromarray(np.fromfile(d + '/o', np.uint8).reshape(h, w, 4), 'RGBA')
POSES = dict(calm=pose(),
    yes=pose('wink', handR=[104, -45.3, 38], elbowR=[99, -49, 8], dirR=[-.25, .2, .94], rotR=[0, 0, 0], wristR=[6], thumbR=1),
    done=pose(turn=[-9.5, 29, 10.3], at=[-9, 135.7, 0], hipL=[-38, -67, 12], hipR=[41, -74, 12], footL=[-25, 8, 34], toeL=[0, 28, 0], footR=[67, 30, 22], toeR=[-45, 50, 0],
        handL=[-97, -46, 40], elbowL=[-101, -45, 7], dirL=[-.30, -.20, .93], wristL=[1], handR=[90, -28, 61], elbowR=[100, -49, 22], dirR=[-.25, .6, .75], wristR=[9], gripR=1,
        props=[(5, 99, 136, 10, 0, 8, 2, 1.18)]))
if __name__ == '__main__':
    import signs
    for n in sys.argv[3:]:
        o = render(POSES[n], float(sys.argv[1]), int(os.environ.get("SAMPLES", 2))); (signs.add(o, n) if n in signs.ORI else o).save(f'{sys.argv[2]}/{n}.png')
