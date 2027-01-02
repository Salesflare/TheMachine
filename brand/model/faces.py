"""faces.py <robot-model.json>: his faces as the page draws them: eyes apart, mouth, and how far the whole face stands from its usual place"""
import sys, json, pose as P, poses, seat
f = sys.argv[1]; L = json.load(open(f)); r = lambda c, d=(0, 0): [round(float(c[0] - d[0]), 1), round(float(c[1] - d[1]), 1), round(float(c[2]), 1), round(float(c[3]), 1)] + ([1] if c[4] else [])
L['cheeks'] = [r(c) for c in P.CHEEKS]; L['talk'] = [[r(c) for c in m] for m in poses.TALK]; L['faces'] = {}
for n in sorted({p.get('face', 'calm') for p in L['poses'].values()} | {'calm'}):
    c = P.FACES[n]; low = [q for q in c if q[4] and abs(q[2] - 3.1) < .2 and abs(q[3] - 6.2) < .2]; assert len(low) == 6, n
    x = sum(q[0] for q in low) / 6 - .5; y = low[0][1] + 20.4; rest = [q for q in c if q not in low]; mouth = [q for q in rest if abs(q[0] - x) < 11.5]; eyes = [q for q in rest if q not in mouth]
    o = dict(eyes=[[r(q) for q in eyes if q[0] < x], [r(q) for q in eyes if q[0] > x]], mouth=[r(q) for q in mouth])
    if abs(x) > .2 or abs(y) > .2: o['home'] = [round(x, 1), round(y, 1)]
    if n == 'wink': o['stays'] = 1  # the eye that winks doesn't blink
    L['faces'][n] = o; print(n, [len(e) for e in o['eyes']], len(mouth), o.get('home'))
L.pop('lid', 0); open(f, 'w').write(json.dumps(L, separators=(',', ':')) + '\n')
