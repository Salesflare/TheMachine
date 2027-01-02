"""Every pose in the one body of state.json. The thumb pose decides the lean, the feet and the left arm; calm is that one with both arms down."""
import copy, json, math, os, pose as P
A = json.load(open(P.HERE + '/state.json')); L = json.load(open(P.HERE + '/light.json')); B = dict(A['body'], **L)
yes, done = A['yes'], A['done']
def own(p): return {k: v for k, v in p.items() if k in B}
calm = copy.deepcopy(yes); calm.update(face='calm', handR=[92, -74, 34], elbowR=[88, -52, 10], dirR=[.22, -.8, .5], wristR=[1.8], thumbR=[0], cuffR=[0], gripR=[0])
ALL = dict(calm=calm, yes=yes, done=done)
# what a pose says about the body itself (a hand's size, the check's shorter leg) is also on its way
def between(a, b, k, face, props=()):
    p = {}
    for n in set(a) | set(b):
        if n in ('face', 'props', 'bits', 'sets'): continue
        d = [B[n]] if n in B else {'zoom': [1], 'sizeL': [1], 'sizeR': [1], 'leg': [34], 'solw': [.68], 'soll': [0], 'solb': [.0055], 'nubL': [0, 0, 0], 'nubR': [0, 0, 0], 'twoL': [0], 'twoR': [0], 'offL': [0], 'offR': [0], 'flipL': [0], 'flipR': [0], 'froL': [0], 'froR': [0], 'shoL': [-80, B.get('ary', -41.5), B.get('arz', 14.5)], 'shoR': [80, B.get('ary', -41.5), B.get('arz', 14.5)], 'bandL': [0], 'bandR': [0]}.get(n); u, v = a.get(n, d), b.get(n, d); p[n] = [x + (y - x) * k for x, y in zip(u, v)]
    p['face'] = face; p['props'] = list(props); return p
# --- the other poses. A place is given as it stands in the 240 by 228 picture, with how far it lies toward us on the case
import numpy as np
def turned(t):
    c, s = (lambda d: np.cos(np.radians(d))), (lambda d: np.sin(np.radians(d))); x, y, z = t
    X = np.array([[1, 0, 0], [0, c(x), -s(x)], [0, s(x), c(x)]]); Y = np.array([[c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]]); Z = np.array([[c(z), -s(z), 0], [s(z), c(z), 0], [0, 0, 1]]); return Z @ Y @ X
UP = np.array([0, np.cos(np.radians(4)), -np.sin(np.radians(4))])
def spot(p, sx, sy, z):
    """the place on his case that is seen at sx, sy and lies z toward us"""
    R = turned(p['turn']); at = np.array(p['at']); A = np.array([R[0], UP @ R]); b = np.array([sx + 40 - 160 - at[0], 265 - (sy + 40) - UP @ at]) - A[:, 2] * z; x, y = np.linalg.solve(A[:, :2], b); return [round(float(v), 2) for v in (x, y, z)]
def seen(p, a): q = turned(p['turn']) @ np.array(a, float) + np.array(p['at']); return 160 + q[0] - 40, 265 - UP @ q - 40
def place(sx, sy, wz): return [round(float(v), 2) for v in (sx - 120, (225 - sy + wz * np.sin(np.radians(4))) / np.cos(np.radians(4)), wz)]  # seen at sx, sy and wz toward us
def deep(p, sx, sy, wz): return spot(p, sx, sy, (turned(p['turn']).T @ (np.array(place(sx, sy, wz)) - np.array(p['at'])))[2])
def wall(p, sx, sy, w=-81.):
    """the place on his side (w from the middle) seen at sx, sy"""
    a, b = (np.array(spot(p, sx, sy, z)) for z in (0, 10)); return spot(p, sx, sy, float((w - a[0]) / (b[0] - a[0]) * 10))
def arm(p, side, hand, elbow, wrist=None, bend=1, **kw):
    if wrist is None: wrist = 10.5 if kw.get('cuff') else 1.8
    kw.setdefault('two', [1]); h, e = (deep(p, *q[1:]) if q[0] == 'w' else spot(p, *q) for q in (hand, elbow)); d = np.array([-80 if side == 'L' else 80, B.get('ary', -41.5), B.get('arz', 14.5)]) - 4 * np.array(e) + 3 * np.array(h); k = np.array(h) - e; d = d / np.linalg.norm(d) * bend + k / np.linalg.norm(k) * (1 - bend); p.update({'hand' + side: h, 'elbow' + side: e, 'dir' + side: [round(float(v), 3) for v in d / np.linalg.norm(d)], 'wrist' + side: [wrist]}, **{k + side: v for k, v in kw.items()})
def prop(p, kind, place, turn=(0, 0, 0), size=1): p['props'] = p['props'] + [[kind, *spot(p, *place), *turn, size]]
def face(name, eyes, mouth, dx=0, dy=0): P.FACES[name] = P.at(eyes + mouth + P.CHEEKS, dx, dy); return name
ARCS = P.at(P.ARC, -29.2, 1.8) + P.at(P.ARC, 29.6, 1.8)
TALK = [[(.5, -17.5, 21, 6.5, 1)], [(.5, -16, 20, 5, 1), (.5, -20.5, 10.5, 5, 1)], [(.5, -14, 21, 6, 1), (.5, -19.5, 16, 6, 1), (.5, -24, 10.5, 5, 1)]]
def new(**kw): p = copy.deepcopy(calm); p.update(kw); return p
think = new(); arm(think, 'R', (142, 134.5, 75), (156.5, 144.5, 71), bend=0, nub=[-11.5, 12.5, 5], fro=[1], sho=spot(think, 167.5, 148, 65))
read = new(face=face('read', ARCS, P.SMILE, 5, -8)); arm(read, 'L', ('w', 73, 156, 108), ('w', 54, 169, 86), bend=0, fro=[1], sho=wall(read, 40, 149)); arm(read, 'R', ('w', 201, 136, 62), (210, 152, 30), bend=.3); read['props'] = [[1, *place(140, 129.7, 104), 0, 0, 0, 1]]
speak = new(face=face('speak', ARCS, TALK[1])); arm(speak, 'L', (29, 144, 40), (33, 158, 20)); arm(speak, 'R', (217, 92, 40), (208, 120, 10), bend=0)
listen = new(turn=[-12, 27.23, 10.5]); arm(listen, 'L', (33, 76, 52), (27, 111, 38), bend=0, nub=[19, 5, 4]); arm(listen, 'R', (217, 148, 34), (206, 128, 14))
ALL.update(think=think, read=read, speak=speak, listen=listen)
SAD = P.at([(-9.5, -5.5, 6, 5, 0), (-5, -.8, 6, 5, 0), (1, 4, 7, 5, 0), (7.5, 5.5, 6.5, 5, 0)], -27, 2); SAD += [(-x, *c) for x, *c in SAD]
type_ = new(face=face('type', ARCS, P.SMILE, 3, -10)); arm(type_, 'L', ('w', 102, 155, 104), ('w', 62, 164, 84), bend=0, fro=[1], sho=wall(type_, 39, 150)); arm(type_, 'R', ('w', 189, 141, 80), (202, 126, 50), bend=0); type_['props'] = [[2, *place(144.3, 165.5, 92), -54.3, 16, 13, 1]]
needs = new(face=face('needs', [(-28, -2, 11.5, 21, 0), (29, -2, 11.5, 21, 0)], [(.5, -18, 11, 5.5, 0)])); arm(needs, 'R', (214, 89, 44), (206, 120, 18), cuff=[1]); needs['props'] = [[6, *place(207.5, 40, 40), 0, 14, 2.5, 1.72]]
sorry = new(face=face('sorry', SAD, [(.5, -14.5, 11, 5, 0), (-7, -19.5, 5.5, 5, 0), (8, -19.5, 5.5, 5, 0)])); arm(sorry, 'R', (210, 142, 62), (222, 147, 36)); prop(sorry, 3, (186, 130, 84), (0, 0, 8), 1.58)
ALL.update(type=type_, needs=needs, sorry=sorry)
# --- the poses with an original of their own (fitpose.py found their joints); all of them stand on the one floor
if os.path.exists(P.HERE + '/found.json'):
    FOUND = json.load(open(P.HERE + '/found.json')); SHIFT = {}
    def world(p, a): return turned(p['turn']) @ np.array(a, float) + np.array(p['at'])
    def own_pose(n, dx=0, dy=None, **kw):
        p = copy.deepcopy(FOUND[n]['p']); p.pop('zoom', None); low = min(p['foot' + s][1] - p['foot' + s][2] * .07 for s in 'LR'); dy = 8.6 - low if dy is None else dy; SHIFT[n] = (dx, dy)
        for k in ('at', 'footL', 'footR'): p[k][0] += dx; p[k][1] += dy
        p.update({k: v if isinstance(v, (list, str)) else [v] for k, v in kw.items()}); ALL[n] = p; return p
    def mirror(c): return [(-x, *r) for x, *r in c]
    both = lambda c, dy=0, x=29.3: P.at(mirror(c), -x, dy) + P.at(c, x, dy)
    FROWN = [(.5, -14.5, 11, 5, 0), (-7, -19.5, 5.5, 5, 0), (8, -19.5, 5.5, 5, 0)]; LAUGH = [(.5, -14, 27, 15, 1), (.5, -23, 18, 6, 1), (.5, -27, 10, 5, 1)]
    wave = own_pose('wave', -8, face='calm', cuffR=1, wristR=10.5)
    on = own_pose('on', 2, face=face('on', both([(8, 7.6, 6.2, 6, 0), (3.4, 4, 6.2, 6, 0), (-1.2, .8, 6.2, 6, 0), (-5.3, -1.5, 5.6, 4.6, 0), (-7.2, -5.2, 8.2, 7.4, 0), (-4.5, -6.9, 12.6, 4.6, 0)], 2), P.SMILE, 0, 0), gripR=1, wristR=9, cuffR=0, grh=16.5); on['toeR'][0] = -10; on['toeL'][1] += 6; on['footL'][1] += 4; on['footR'][1] += 4; on['sizeL'] = on['sizeR'] = [1.08]; on['handR'][0] += 4
    on['at'][1] -= 2; on['grh'] = [14.6]; on['nubR'] = [-20, 7, 3]; on['gripR'] = [1]; w = world(on, on['handR'])[2]; on['handR'] = [float(v) for v in turned(on['turn']).T @ (np.array(place(221, 102.5, w - 4)) - np.array(on['at']))]; x, y, z = place(217.2, 88, w + 2); on['props'] = [[4, x, y - 2, z, 0, 0, -10, 1.17]]
    on['sizeL'] = [1.08]; on['sizeR'] = [1.06]; on['footL'][1] -= 1.5; on['footR'][1] -= 1; on['toeR'][1] += 8; on['toeL'][1] -= 14
    sleepy = own_pose('sleepy', 4, 21, face=face('sleepy', P.at([(-11, 2, 6, 5.5, 0), (0, -3.5, 18, 5.5, 0), (12, 2, 6, 5.5, 0)], -29, -5) + P.at([(-12, 2, 6, 5.5, 0), (0, -3.5, 18, 5.5, 0), (11, 2, 6, 5.5, 0)], 29, -5), [(.5, -20, 14, 5.5, 0)], 0, -2), soll=.75, sizeL=.97, sizeR=.97); sleepy['handL'][1] += 3; sleepy['footL'][1] += 3; sleepy['footR'][1] -= 5; sleepy['footR'][0] += 2; sleepy['leg'] = [17]; sleepy['toeL'] = [-62, 25, 6]; sleepy['footL'][0] -= 7; sleepy['footL'][1] -= 4; sleepy['footR'][0] -= 3; sleepy['sizeL'] = [.97]; sleepy['toeR'] = [-63, 50, -2]; sleepy['handR'] = [72, -45, -4]; sleepy['elbowR'] = [78, -43, 4]; sleepy['dirR'] = [-.4, -.4, -.8]; sleepy['froR'] = [1]; sleepy['shoR'] = [60, -43, 0]; sleepy['elbowR'] = [66, -44, -2]; sleepy['froL'] = [1]; sleepy['shoL'] = wall(sleepy, 64, 166, -82); h = spot(sleepy, 36, 187, 46); sleepy['handL'] = h; sleepy['elbowL'] = [(u + v) / 2 for u, v in zip(h, sleepy['shoL'])]; sleepy['sizeL'] = [1.1]; sleepy['sizeR'] = [1.12]; sleepy['footR'][0] -= 5; sleepy['footR'][1] -= 1; sleepy['toeR'][1] = 57; sleepy['leg'] = [19]
    laugh = own_pose('laugh', 0, face=face('laugh', both([(9, 11, 6.2, 6, 0), (3.4, 7.3, 6.6, 6, 0), (-2, 3.8, 6.6, 6, 0), (-7, 0, 6.6, 6.4, 0), (-2, -3.8, 6.6, 6, 0), (3.4, -7.3, 6.6, 6, 0), (9, -11, 6.2, 6, 0)], 7), P.at(LAUGH, 0, 3)), cuffR=1, wristR=10.5, cuffL=1, wristL=10.5)
    party = own_pose('party', 0, face=face('party', ARCS, LAUGH, 0, 6), cuffR=1, wristR=10.5, cuffL=1, wristL=10.5)
    def pic(n, x, y):  # a place on the original (456 wide), in his 240 by 228 picture
        k, X, Y = FOUND[n]['K']; f = 480 / 456 if n in ('idea', 'on') else 512 / 456; return x * f * k + X + SHIFT[n][0] - 40, y * f * k + Y - SHIFT[n][1] - 40
    idea = own_pose('idea', 8, face='calm', cuffR=1, wristR=10.5); idea['footL'][0] += 9; idea['at'][0] += 2; w = world(idea, idea['handR']); x, y = pic('idea', 347, 150); idea['props'] = [[7, x - 120, 225 - y, float(w[2]) - 6, 0, 0, -1, 1.46]]; idea['sizeL'] = [1.1]; idea['sizeR'] = [1.09]; idea['footL'][0] -= 4; idea['footL'][1] -= 4; idea['footL'][2] += 6
    for q in (laugh, party): q['elbowL'] = [(a + b) / 2 + c for a, b, c in zip(q['handL'], (-80, -42, 11), (-4, -5, 0))]; q['elbowR'] = [(a + b) / 2 + c for a, b, c in zip(q['handR'], (80, -42, 11), (4, -5, 0))]; q['twoL'] = q['twoR'] = [1]; q['footL'][2] -= 14; q['footR'][2] -= 24
    def side(p, s, dx, dy):  # the shoulder on his side, so far from the hand as on the original
        hx, hy = seen(p, p['hand' + s]); q = wall(p, hx + dx, hy + dy, -83.5 if s == 'L' else 74); h = p['hand' + s]; p.update({'sho' + s: q, 'fro' + s: [1], 'two' + s: [1], 'elbow' + s: [(u + v) / 2 for u, v in zip(q, h)], 'dir' + s: [v - u for u, v in zip(q, h)]})
    side(laugh, 'L', 23, 35); side(laugh, 'R', -38, 43); side(party, 'L', 21, 43); side(party, 'R', -37, 40)
    for q in (laugh, party): q['flipL'] = [1]
    for s in 'LR': laugh['foot' + s][1] -= 5; laugh['toe' + s][0] -= 8
    sad = own_pose('sad', 0, face=face('sad', both([(8, -3.5, 11, 5, 0), (0, 0, 6, 5, 0), (-5, 4.5, 5, 5, 0)], -2), FROWN))
    sad['footL'][2] = sad['footR'][2] = 26; sad['footL'][0] += 3
    arm(sad, 'L', (*pic('sad', 228, 318), 70), (*pic('sad', 196, 300), 62), bend=0); arm(sad, 'R', (*pic('sad', 287, 318), 70), (*pic('sad', 320, 305), 62), bend=0)
    sad['turn'][0] = 19; sad['at'][1] -= 5; sad['sizeL'] = [1.17]; sad['sizeR'] = [1.12]; sad['footL'][1] += 2; sad['footR'][1] += 2
    for s, hx, hy, sx, sy in (('L', 228, 320, 207, 293), ('R', 282, 322, 303, 301)): arm(sad, s, (*pic('sad', hx, hy), 84), (*pic('sad', (hx + sx) / 2, (hy + sy) / 2), 77), bend=0, fro=[1], two=[1.1], sho=spot(sad, *pic('sad', sx, sy), 66))
    sad['toeL'] = [5, 24, 6]; sad['toeR'] = [5, 30, 8]; sad['footR'][1] += 5; sad['footR'][0] += 4; sad['footL'][0] -= 2
hand = new(face=P.FACES and 'needs'); arm(hand, 'R', (214, 89, 44), (206, 120, 18), cuff=[1]); ALL['hand'] = hand

for n, p in ALL.items():  # the dark band is on every hand, as thick as on today's pictures
    for s in 'LR':
        if p.get('thumb' + s, [0])[0] or n == 'done' and s == 'R': continue
        if n in ('wave', 'on', 'idea', 'sleepy') and s == 'L': p['dirL'] = {'sleepy': [-.68, -.68, .25]}.get(n, [-.2, -.9, .3])
        p['band' + s] = [1]; p['cuff' + s] = [0]; p['wrist' + s] = [10 if p.get('grip' + s, [0])[0] else 8.2]
read['dirR'] = [-.3, .82, .5]; listen['dirR'] = [.3, -.9, .25]  # the band as wide as on the original
for n in ('needs', 'sorry', 'speak', 'on', 'wave', 'idea'):  # a closed joint at the shoulder that hangs
    if n in ALL: ALL[n].update(froL=[1], shoL=[-82, -31, 16])
# he is the same in every pose: one size of shoe, and the same bit of leg (5) between case and shoe (stand.json, made by even.py)
for n, p in ALL.items(): p['sizeL'] = [1]; p['sizeR'] = [1]; p['leg'] = [34]
on['grh'] = [17]
def ankle(p, s):  # how high the ankle is in the case's own measures
    x, y, z = (math.radians(v) for v in p['toe' + s]); c, d = math.cos, math.sin; l, m = B.get('ly', 0), B.get('lz', 0)
    v = np.array([0, l, m], float); v = np.array([c(z) * v[0] - d(z) * v[1], d(z) * v[0] + c(z) * v[1], v[2]]); v = np.array([v[0], c(x) * v[1] - d(x) * v[2], d(x) * v[1] + c(x) * v[2]]); v = np.array([c(y) * v[0] + d(y) * v[2], v[1], -d(y) * v[0] + c(y) * v[2]])
    return (turned(p['turn']).T @ (np.array(p['foot' + s], float) + v - p['at']))[1]
LEG = (ankle(calm, 'L') + ankle(calm, 'R')) / 2
def even(p, feet='LR'):
    """the same bit of leg between case and shoe as when he stands still"""
    for s in feet: p['foot' + s] = [float(a + b * (LEG - ankle(p, s))) for a, b in zip(p['foot' + s], turned(p['turn']) @ np.array([0, 1., 0]))]
for n in ('wave', 'on', 'laugh', 'party', 'idea', 'sad', 'done'): even(ALL[n])
on['shoL'] = [-82, -39, 16]; sleepy['leg'] = [17]; sleepy['offL'] = [.6]
for n, l, r in (('on', -1.2, 3), ('laugh', 3, 3.5), ('wave', -4, 3), ('done', 1.5, 0), ('party', 1, 0)):  # the last bit, as legs.py sees it
    for s, v in zip('LR', (l, r)): ALL[n]['foot' + s][1] -= v
for s in 'LR': sad['foot' + s][2] -= 30
even(sad)
ALL['speak'].update(froL=[1], shoL=[-80, -41.5, 14.5], offL=[0])
for n in ('calm', 'yes', 'done', 'think'):
    if max(ALL[n].get('thumbL', [0])[0], ALL[n].get('gripL', [0])[0]) == 0: ALL[n].update(froL=[1], shoL=[-82, -31, 16])
for n in ('calm', 'yes', 'done', 'think', 'needs', 'sorry', 'wave', 'idea', 'on', 'sleepy'):
    q = ALL[n]; q['twoL'] = [1]; q['elbowL'] = [(u + v) / 2 + (-3 if k == 0 else 0) for k, (u, v) in enumerate(zip(q['shoL'], q['handL']))]; q['offL'] = [.5]
wave['leg'] = [25]
for n in ('done', 'hand'):  # his left arm hangs as when he stands still
    for k in ('hand', 'elbow', 'dir', 'sho', 'fro', 'two', 'off', 'band', 'cuff', 'wrist'): ALL[n][k + 'L'] = list(ALL['calm'][k + 'L'])
listen.update(froL=[1], shoL=wall(listen, 35, 139, -82), offL=[.12]); done['grh'] = [16.3]
type_['dirR'] = [-.55, -.62, .45]
for k in ('at', 'footL', 'footR'): idea[k][1] += 3.5  # his shoe stays inside the picture
for k in ('ha', 'lr'): done.pop(k, None)  # his hand and leg as thick as in every other pose
sleepy.update(solw=[.64], shb=[13], toeL=[-54, 32, 6], toeR=[-52, 50, -2])
sad['turn'][0] = 9; sad['at'][1] += 2
done['zoom'] = [1]  # as big as everywhere else; signs.py lays its two rays along
idea['props'][0][7] = 1.36; idea['props'][0][2] += 5.5; idea['handR'][1] -= 1.5
sad['turn'][2] -= 3; sad['footL'][1] -= 5.8; sad['footR'][1] += 1.2  # both legs as long as everywhere
