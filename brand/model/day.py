"""day.py <out folder> [names] : the everyday poses (coffee, music, the plant ...). The body is calm's; the things are made of simple parts."""
import sys; import seat; from poses import *
DAY = {}; EXTRA = {}
def rot(t): return turned(t)
class Thing:
    """parts round one middle; put() lays them at a place, turned and as big as you like"""
    def __init__(s): s.p = []
    def add(s, kind, at, turn, dims, col, k=1): s.p.append((kind, np.array(at, float), rot(turn), (list(dims) + [0] * 4)[:4], col)); return s
    def put(s, p, at, turn=(0, 0, 0), size=1, own=0):
        R = rot(turn); b = p.setdefault('bits', [])
        for k, a, r, (A, B_, C, D), col in s.p:
            M = (R @ r).T; q = np.array(at, float) + R @ a * size; d = [A * size, B_ * size, C * size, D * size]
            far = {0: max(d[:3]), 1: np.hypot(np.hypot(d[0], d[1]), d[2]), 2: d[0] + max(d[1], d[2]), 3: np.hypot(d[0], d[1]), 4: d[0] + d[1], 5: np.hypot(d[0], d[1]), 6: max(d[0], d[1]) + 3, 7: np.hypot(d[0], d[1]) + d[2], 8: np.hypot(d[0], d[1]) + d[2]}[k]
            b.append([k, own, *q, *M.ravel(), *d, *col, far + .5])
        return s
def W(p, s, d=(0, 0, 0)): return turned(p['turn']) @ np.array(p['hand' + s], float) + np.array(p['at']) + np.array(d, float)
def base(n='calm', **kw): p = copy.deepcopy(ALL[n]); p['bits'] = []; p['props'] = []; p.update({k: v if isinstance(v, (list, str)) else [v] for k, v in kw.items()}); return p
def R(p, hand, elbow, **kw): kw.setdefault('bend', .2); arm(p, 'R', hand, elbow, **kw); fin(p, 'R')
def Lf(p, hand, elbow, **kw): kw.setdefault('bend', 0); kw.setdefault('fro', [1]); kw.setdefault('sho', wall(p, 39, 149)); kw.setdefault('off', [.1]); arm(p, 'L', hand, elbow, **kw); fin(p, 'L')
def fin(p, s): p['band' + s] = [1]; p['cuff' + s] = [0]; p['wrist' + s] = [8.2]
def lean(p, dz=0, dy=0, dx=0):
    c, d = np.cos(np.radians(dy)), np.sin(np.radians(dy)); X, Z = p['at'][0], p['at'][2]
    for s in 'LR':  # his feet turn along with him
        f = p['foot' + s]; x, z = f[0] - X, f[2] - Z; f[0] = X + c * x + d * z; f[2] = Z - d * x + c * z; p['toe' + s][1] += dy
    p['turn'] = [p['turn'][0] + dx, p['turn'][1] + dy, p['turn'][2] + dz]
WHITE, BLUE_, RED_, YEL, DARKC, GREEN, TERRA, PINK, PURP, WOOD, GREY = (246, 244, 238), (88, 116, 214), (214, 82, 66), (250, 190, 52), (62, 60, 66), (104, 168, 92), (196, 104, 74), (236, 128, 140), (134, 104, 190), (190, 138, 88), (176, 178, 184)
ROUNDS = P.at(P.ROUND, -28, -1) + P.at(P.ROUND, 28, -1)
SHUT = [c for c in P.FACES['sleepy'] if c[4] == 0 and abs(c[0]) > 10 and c[1] > -19]
open_ = face('open', ROUNDS, P.SMILE); shut = face('shut', P.at([(-9, 3, 6, 5.5, 0), (0, -2.5, 14, 5.5, 0), (9, 3, 6, 5.5, 0)], -28, 0) + P.at([(-9, 3, 6, 5.5, 0), (0, -2.5, 14, 5.5, 0), (9, 3, 6, 5.5, 0)], 28, 0), P.SMILE); yawn_ = face('yawn', P.at([(-9, 3, 6, 5.5, 0), (0, -2.5, 14, 5.5, 0), (9, 3, 6, 5.5, 0)], -28, 6) + P.at([(-9, 3, 6, 5.5, 0), (0, -2.5, 14, 5.5, 0), (9, 3, 6, 5.5, 0)], 28, 6), [(0, -15, 13, 20, 1), (0, -15, 19, 13, 1)]); blow = face('blow', ARCS, [(.5, -17, 8, 9, 1)]); side_ = face('side', P.at([(0, 0, 10, 19, 0)], -20, -1) + P.at([(0, 0, 10, 19, 0)], 36, -1), P.SMILE)
up = lambda p: face('up%d' % len(P.FACES), P.at(ROUNDS, 4, 5), P.at(P.SMILE, 3, 4))
def pose_(n, title):
    def f(g): p = base(); q = g(p) or p; DAY[n] = q; TITLES[n] = title; return g
    return f
TITLES = {}
# --- the things
mug = Thing().add(5, (0, 0, 0), (0, 0, 0), (13, 14.5, 2.2, 2), BLUE_).add(4, (14.5, 0, 0), (0, 0, 0), (7.5, 2.7), BLUE_).add(3, (0, 9, 0), (0, 0, 0), (11, .8, 0, .3), (96, 62, 44))
phones = Thing().add(7, (0, 0, 0), (0, 0, 0), (91, 91, 4.2, 38), RED_).add(3, (-97, -6, 0), (0, 0, 90), (25, 8, 0, 5), RED_).add(3, (91, -6, 0), (0, 0, 90), (25, 8, 0, 5), RED_)
def paper(fold=0):
    t = Thing()
    for s, a in ((-1, 14), (1, -20 + fold)):
        r = rot((0, a, 0)); X = lambda x, y, z: r @ np.array([x, y, z])
        t.add(1, X(s * 25, 0, 0), (0, a, 0), (25, 27, 1, .6), WHITE); t.add(1, X(s * 25, 19, 1), (0, a, 0), (20, 3.4, .5, .3), (96, 96, 98))
        for i in range(4): t.add(1, X(s * 25 + (9 if s < 0 else 0), 9 - 7.5 * i, 1), (0, a, 0), (10 if s < 0 else 20, 1.4, .5, .3), (140, 140, 142))
        if s < 0: t.add(1, X(-36, -1, 1), (0, a, 0), (8.5, 10, .5, .3), (128, 130, 136))
    return t
def plant(open=1):
    t = Thing().add(2, (0, 6, 0), (0, 0, 0), (16, 11, 14), TERRA).add(3, (0, 24, 0), (0, 0, 0), (17, 4, 0, 1.5), TERRA).add(3, (0, 27, 0), (0, 0, 0), (14, 2, 0, .5), (92, 62, 48)).add(2, (0, 26, 0), (0, 0, 0), (26, 2, 2), GREEN).add(0, (-10, 35, 0), (0, 0, 28), (10, 4.4, 2.6), GREEN).add(0, (10, 37, 0), (0, 0, -28), (10, 4.4, 2.6), GREEN); r = 6.5 * open
    for i in range(6): a = np.radians(60 * i); t.add(0, (r * 1.15 * np.sin(a), 58 + r * 1.15 * np.cos(a), 1), (0, 0, -60 * i), (r * .72, r * .95, 3), YEL)
    return t.add(0, (0, 58, 3), (0, 0, 0), (r * .6, r * .6, 3.4), (190, 104, 48))
can = Thing().add(3, (0, 0, 0), (0, 0, 0), (15, 13, 0, 3), BLUE_).add(2, (13, -6, 0), (0, 0, -48), (27, 4.4, 3), BLUE_).add(2, (33.5, 12.5, 0), (0, 0, -48), (3, 5, 7), BLUE_).add(4, (-15, 1, 0), (0, 0, 0), (9.5, 2.5), BLUE_)
def fly(a=35): return Thing().add(0, (0, 0, 0), (0, 0, 0), (2, 10, 2), (110, 66, 40)).add(0, (-10, 6, 0), (0, -a, 38), (8, 12, 1.8), (246, 158, 52)).add(0, (10, 6, 0), (0, a, -38), (8, 12, 1.8), (246, 158, 52)).add(0, (-8, -7, 0), (0, -a, -35), (6.5, 8.5, 1.8), (238, 138, 40)).add(0, (8, -7, 0), (0, a, 35), (6.5, 8.5, 1.8), (238, 138, 40)).add(2, (1, 9, 0), (0, 0, -22), (8, .8, .8), (110, 66, 40)).add(2, (-1, 9, 0), (0, 0, 22), (8, .8, .8), (110, 66, 40))
hat = Thing().add(2, (0, 0, 0), (0, 0, 0), (34, 15, 1.5), PURP).add(0, (0, 37, 0), (0, 0, 0), (5.5, 5.5, 5.5), RED_)
for y, r in ((4, 13.6), (14, 9.7), (24, 5.7)): hat.add(4, (0, y, 0), (90, 0, 0), (r, 1.7), YEL)
def nightcap(c=(108, 124, 204), b=WHITE, r=26):
    t = Thing().add(4, (0, 0, 0), (90, 0, 0), (r, 6.5), b); q = [(0, 2, 0, r - 2), (-5, 16, 0, r * .72), (-17, 27, 1, r * .5), (-32, 31, 3, r * .32), (-45, 25, 6, r * .2)]
    for u, v in zip(q, q[1:]):
        d = np.array(v[:3], float) - u[:3]; L = np.linalg.norm(d); d /= L; M = np.linalg.svd(np.outer(d, [0, 1, 0]))[0]; t.p.append((2, np.array(u[:3], float), basis(d), [L, u[3], v[3], 0], c))
    return t.add(0, (-48, 20, 7), (0, 0, 0), (8, 8, 8), b)
def basis(d): x = np.cross(d, [0, 0, 1.]); x /= np.linalg.norm(x); return np.stack([x, d, np.cross(x, d)], 1)
def rod(t, a, b, r0, r1, c): a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); t.p.append((2, a, basis(d / L), [L, r0, r1, 0], c)); return t
wand = Thing().add(2, (0, -14, 0), (0, 0, 0), (24, 2, 2), PINK).add(4, (0, 19, 0), (0, 0, 0), (8.5, 2), PINK)
plane = Thing().add(8, (-7.5, 0, 0), (0, -24, 9), (25, 9, .7), (168, 208, 246)).add(8, (7.5, 0, 0), (0, 24, -9), (25, 9, .7), (134, 184, 234)).add(8, (0, 0, 3.5), (0, 0, 0), (25, 2.6, .8), (78, 132, 200))
console = Thing().add(1, (0, 0, 0), (0, 0, 0), (35, 17, 5, 5), (232, 92, 82)).add(1, (0, 1, 4.6), (0, 0, 0), (18, 12.5, 1, 1), DARKC).add(1, (-26, 0, 5), (0, 0, 0), (6, 2, 1.6, .6), WHITE).add(1, (-26, 0, 5), (0, 0, 0), (2, 6, 1.6, .6), WHITE).add(0, (24, -3, 5), (0, 0, 0), (3, 3, 2), YEL).add(0, (30, 4, 5), (0, 0, 0), (3, 3, 2), YEL)
for x, y, c in ((-9, -5, GREEN), (-3, -5, GREEN), (3, -5, GREEN), (9, -5, GREEN), (-3, 1, YEL), (8, 5, PINK)): console.add(1, (x, y, 5.5), (0, 0, 0), (2.6, 2.6, .5, .3), c)
disk = lambda c: Thing().add(1, (0, 0, 0), (0, 0, 0), (13, 13, 1.5, 1), c).add(1, (1.5, 9, 1), (0, 0, 0), (7, 4, 1.1, .4), GREY).add(1, (4.5, 9, 1.7), (0, 0, 0), (1.5, 2.8, .8, .2), DARKC).add(1, (0, -4.5, 1), (0, 0, 0), (9, 7, 1, .4), WHITE)
cat = Thing().add(0, (0, 11, 0), (0, 0, 0), (20, 12, 13), (236, 152, 76)).add(0, (17, 21, 5), (0, 0, 0), (13, 11, 11), (240, 160, 84)).add(2, (9.5, 28, 5), (0, 0, 14), (9, 5, 1), (236, 152, 76)).add(2, (24, 28, 5), (0, 0, -14), (9, 5, 1), (236, 152, 76)).add(0, (17, 18.5, 14), (0, 0, 0), (5, 3.6, 3), WHITE).add(0, (17, 20.5, 16.6), (0, 0, 0), (1.5, 1.1, 1), PINK).add(1, (12, 23.5, 15), (0, 0, 0), (2.6, .8, .8, .3), DARKC).add(1, (22, 23.5, 15), (0, 0, 0), (2.6, .8, .8, .3), DARKC); rod(cat, (-17, 8, 2), (-31, 13, 8), 4, 3.8, (236, 152, 76)); rod(cat, (-31, 13, 8), (-34, 25, 10), 3.8, 3.2, (214, 126, 56))
bird = Thing().add(0, (0, 11, 0), (0, 0, 12), (14, 11, 10), (92, 150, 226)).add(0, (11, 20, 1), (0, 0, 0), (9, 9, 8.5), (92, 150, 226)).add(2, (18, 19, 2), (0, 0, -95), (8, 3, .6), YEL).add(0, (13.5, 22, 8.5), (0, 0, 0), (1.7, 1.9, 1.3), DARKC).add(0, (-3, 11, 9), (0, 0, 18), (10, 6, 3), (64, 116, 196)).add(0, (4, 7, 5), (0, 0, 0), (9, 6, 7), (250, 226, 190)).add(0, (-15, 12, 0), (0, 0, 24), (9, 2.6, 4), (64, 116, 196))
# --- calm, in five ways
@pose_('calm-foot', 'Weight on one foot')
def _(p): lean(p, -7, -4); p['at'][0] += 5; p['at'][1] -= 1; p['footR'] = [42, 15, 28]; p['toeR'] = [6, 58, 0]; p['leg'] = [20]; R(p, (202, 143, 42), (224, 142, 8), bend=0)
@pose_('calm-back', 'Hands on his back')
def _(p):
    lean(p, 0, 0, -3); p['face'] = 'calm'
    for s, x in (('L', -1), ('R', 1)): p['fro' + s] = [0]; p['two' + s] = [1]; p['hand' + s] = [x * 74, -50, -40]; p['elbow' + s] = [x * 101, -52, -8]; p['dir' + s] = [-x * .6, 0, -.8]
@pose_('calm-sit', 'Sitting, legs out')
def _(p):
    q = base('sleepy', face='open'); q['froR'] = [1]; return q
@pose_('calm-look', 'Leaning, looking round')
def _(p): lean(p, 6, -20, 1); p['face'] = side_; p['at'][0] += 3; p['leg'] = [20]
@pose_('calm-wiggle', 'A little wiggle')
def _(p): lean(p, -10, 2); p['at'][1] += 5; p['footR'] = [50, 24, 20]; p['toeR'] = [-18, 48, 12]; p['leg'] = [18]; R(p, (222, 118, 34), (208, 130, 14)); Lf(p, (28, 128, 34), (34, 150, 20), fro=[0])
# --- coffee, music, newspaper, plant
STEAM = lambda x, y: [('steam', x, y)]
@pose_('coffee', 'Coffee: a sip')
def _(p): p['face'] = blow; R(p, (168, 120, 80), (196, 140, 52), bend=0); lean(p, 0, 0, -3); mug.put(p, W(p, 'R', (-6, 10, 16)), (14, 20, 20), 1.15); EXTRA['coffee'] = STEAM(172, 98)
@pose_('coffee-warm', 'Coffee: warm hands')
def _(p): p['face'] = shut; Lf(p, ('w', 103, 150, 104), ('w', 66, 166, 88)); R(p, ('w', 160, 142, 94), ('w', 196, 150, 62), bend=0); mug.put(p, place(131, 145, 116), (10, 60, 0), 1.3); EXTRA['coffee-warm'] = STEAM(147, 126)
@pose_('music', 'Music: taps his foot')
def _(p): phones.put(p, (1, 0, -6), own=1); p['toeR'] = [-24, 44, 3]; p['footR'][1] += 3; EXTRA['music'] = [('note', 234, 46, 0), ('note', 252, 78, 1)]
@pose_('music-sway', 'Music: eyes closed, sways')
def _(p): lean(p, -9); p['at'][0] += 4; p['face'] = shut; phones.put(p, (1, 0, -6), own=1); R(p, (224, 128, 30), (208, 132, 14)); EXTRA['music-sway'] = [('note', -2, 24, 1), ('note', 246, 60, 0)]
def reading(p, fold=0): p['face'] = P.FACES and 'read'; Lf(p, ('w', 76, 158, 108), ('w', 54, 169, 86)); R(p, ('w', 200, 142, 72), (210, 152, 30), bend=.3); paper(fold).put(p, place(138, 142, 112), (-14, 18, 7), 1.14)
pose_('paper', 'Newspaper: reads')(lambda p: reading(p))
pose_('paper-turn', 'Newspaper: turns the page')(lambda p: (reading(p), Thing().add(1, (17, 0, 10), (0, -58, 0), (20, 27, .8, .4), (234, 232, 226)).put(p, place(138, 142, 112), (-14, 18, 7), 1.14), R(p, ('w', 176, 128, 118), ('w', 205, 148, 66), bend=0)) and None)
@pose_('plant', 'Plant: waters it')
def _(p): R(p, (205, 104, 46), (205, 126, 18), bend=0); p['at'][0] -= 10; p['footL'][0] -= 10; p['footR'][0] -= 10; can.put(p, W(p, 'R', (12, 16, 12)), (0, 0, -24), .95); plant(.75).put(p, (132, 0, 20), size=.98); EXTRA['plant'] = [('drops', 252, 112)]
@pose_('plant-proud', 'Plant: the flower opened')
def _(p):
    p['at'][0] -= 12; p['footL'][0] -= 12; p['footR'][0] -= 12; lean(p, -5, 8); p['face'] = up(p); Lf(p, ('w', 78, 142, 92), ('w', 52, 160, 78)); R(p, ('w', 170, 146, 74), ('w', 186, 152, 50), bend=0); plant(1.6).put(p, (122, 0, 24), size=1.15); EXTRA['plant-proud'] = [('shine', 242, 86)]
@pose_('stretch', 'Stretch: arms up')
def _(p): p['face'] = shut; lean(p, 0, 0, -6); p['at'][1] += 2; R(p, (212, 42, 20), (212, 84, 10), bend=0); Lf(p, (22, 54, 20), (22, 98, 12), sho=wall(p, 34, 132))
@pose_('stretch-side', 'Stretch: to the side')
def _(p): p['face'] = shut; lean(p, -14); p['at'][0] += 4; Lf(p, (30, 38, 20), (20, 84, 12), sho=wall(p, 30, 128)); R(p, (205, 150, 44), (222, 140, 10), bend=0)
@pose_('yawn', 'Yawn: hand to his mouth')
def _(p): p['face'] = yawn_; lean(p, 0, 0, -5); R(p, ('w', 168, 118, 106), ('w', 198, 142, 66), bend=0)
@pose_('yawn-big', 'Yawn: a big one')
def _(p): p['face'] = yawn_; lean(p, 4, 0, -10); R(p, (216, 96, 30), (212, 124, 12), bend=0); Lf(p, (24, 150, 30), (30, 158, 18), fro=[0])
# --- on his head
@pose_('butterfly', 'Butterfly')
def _(p): p['face'] = up(p); fly().put(p, (-40, 99, 22), (-30, -14, 14), 1.35, own=1)
@pose_('party', 'Party hat')
def _(p): hat.put(p, (-34, 76, 8), (0, 0, 12), 1.3, own=1); R(p, (220, 112, 36), (206, 128, 14))
@pose_('santa', 'Christmas hat')
def _(p): nightcap(RED_, WHITE, 25).put(p, (-44, 80, 4), (4, 0, 10), 1.05, own=1)
@pose_('cat', 'A cat on his head')
def _(p): p['face'] = up(p); cat.put(p, (-22, 77, 10), (0, 10, 0), 1.25, own=1)
@pose_('bird', 'A bird on his head')
def _(p): p['face'] = up(p); bird.put(p, (-30, 78, 12), (0, 0, 0), 1.3, own=1); EXTRA['bird'] = [('note', 104, 4, 0)]
# --- busy with nothing
@pose_('bubbles', 'Soap bubbles')
def _(p): p['face'] = blow; R(p, (190, 124, 70), (206, 138, 34), bend=0); wand.put(p, W(p, 'R', (2, 14, 12)), (0, 10, -12), 1.1); EXTRA['bubbles'] = [('bubble', 226, 74, 15), ('bubble', 252, 40, 20), ('bubble', 222, 24, 9), ('bubble', 262, 88, 8)]
@pose_('plane', 'Paper plane')
def _(p): p['face'] = up(p); lean(p, 3); R(p, (212, 88, 46), (206, 118, 18), bend=0); plane.put(p, W(p, 'R', (26, 34, 10)), (-8, 10, -58), 1.25); EXTRA['plane'] = []
@pose_('polish', 'Polishes his own screen')
def _(p): p['face'] = shut; R(p, ('w', 170, 88, 108), ('w', 204, 120, 66), bend=0); Thing().add(0, (0, 0, 0), (0, 0, 0), (24, 18, 5), (250, 206, 92)).add(0, (-10, -14, 1), (0, 0, 24), (13, 11, 4.5), (244, 196, 80)).put(p, W(p, 'R', (-4, 0, -9)), (-6, 28, 10), 1.05); EXTRA['polish'] = [('shine', 92, 62)]
@pose_('console', 'Small game console')
def _(p): p['face'] = 'type'; Lf(p, ('w', 90, 156, 106), ('w', 58, 166, 86)); R(p, ('w', 184, 146, 84), (206, 140, 40), bend=0); console.put(p, place(138, 149, 116), (-26, 14, 5), 1.16)
@pose_('dance', 'Dancing')
def _(p): p['face'] = 'laugh' if 0 else 'party'; lean(p, -13, 6); p['at'][1] += 9; p['footL'][0] += 4; p['footR'] = [62, 32, 20]; p['toeR'] = [-28, 62, 14]; p['leg'] = [18]; R(p, (222, 78, 36), (214, 112, 14), bend=0); Lf(p, (20, 138, 40), (26, 152, 20), fro=[0]); EXTRA['dance'] = [('note', -6, 40, 0), ('note', 256, 120, 1)]
@pose_('paint', 'Paints a picture')
def _(p):
    for k in ('at', 'footL', 'footR'): p[k][0] -= 20
    p['face'] = side_; t = Thing(); rod(t, (-20, 2, 10), (-3, 104, -4), 2.6, 2.4, WOOD); rod(t, (26, 2, 10), (6, 104, -4), 2.6, 2.4, WOOD); t.add(1, (2, 66, 6), (-8, 0, 0), (29, 25, 2, 1), WHITE).add(1, (2, 38, 8), (0, 0, 0), (31, 2.4, 4, 1), WOOD).add(0, (-10, 74, 9), (0, 0, 0), (6, 6, 1), YEL).add(0, (-8, 52, 9.5), (0, 0, 12), (17, 8, 1), GREEN).add(0, (14, 52, 9.3), (0, 0, -8), (15, 10, 1), (76, 140, 84)); t.put(p, (108, 0, 30), (0, -14, 0), 1.06)
    R(p, ('w', 184, 126, 96), ('w', 186, 148, 62), bend=0); b = Thing(); h = W(p, 'R'); rod(b, (-8, -10, 8), (20, 18, 6), 1.8, 1.8, WOOD); rod(b, (20, 18, 6), (26, 24, 6), 3, 1, RED_); b.put(p, h); Thing().add(0, (0, 6, 0), (0, 0, 0), (36, 11, 28), RED_).add(0, (0, 17, 0), (0, 0, 0), (3, 4, 3), RED_).put(p, (-40, 78, 4), (4, 0, 14), 1, own=1)
@pose_('juggle', 'Juggles floppy disks')
def _(p):
    p['face'] = up(p); R(p, (218, 112, 50), (210, 134, 20), bend=0); Lf(p, (26, 120, 54), (30, 146, 32), sho=wall(p, 36, 140)); p['at'][1] -= 3
    for c, x, y, a in ((BLUE_, 22, 62, 24), (YEL, 116, 2 - 16, -14), (PINK, 224, 46, 18)): disk(c).put(p, place(x, y, 50), (0, 12, a), 1.1)
@pose_('knit', 'Knitting')
def _(p):
    q = base('sleepy', face='calm'); k = ('w', 108, 150, 116), ('w', 160, 146, 112); Lf(q, k[0], ('w', 74, 162, 96), sho=wall(q, 50, 158)); R(q, k[1], ('w', 190, 158, 74), bend=0); t = Thing()
    for i in range(5): t.add(1, (0, -3 - 7 * i, 2 + 2.2 * i), (-16, 0, 0), (19, 4.2, 2.4, 2), (PINK, WHITE)[i % 2])
    rod(t, (-26, -6, 0), (17, 21, 4), 1.7, 1.5, GREY); rod(t, (26, -6, 0), (-17, 21, 2), 1.7, 1.5, GREY); t.put(q, place(135, 142, 132), (0, 6, 2), 1.05); y = Thing().add(0, (0, 0, 0), (0, 0, 0), (15, 15, 15), PINK)
    for a in (-40, 0, 40): y.add(4, (0, 0, 0), (20, a, 50), (14.6, 1.2), (214, 104, 120))
    y.put(q, (118, 15, 60)); return q
@pose_('umbrella', 'Under an umbrella')
def _(p):
    R(p, (196, 130, 74), (210, 140, 34), bend=0); h = W(p, 'R', (0, 0, 6)); t = Thing(); top = np.array([-48., 152, -62]); rod(t, (2, -16, 0), top, 2.2, 2, WOOD); rod(t, (2, -16, 0), (9, -20, 2), 2.4, 2.4, WOOD)
    m = np.array([-.12, 1, -.1]); m /= np.linalg.norm(m); c = top - m * 32; t.p.append((6, c, basis(m), [98, 32, 0, 0], RED_)); rod(t, top, top + m * 7, 2.4, 1.2, WOOD); t.put(p, h); EXTRA['umbrella'] = [('rain',)]
@pose_('telescope', 'Looks at the stars')
def _(p):
    for k in ('at', 'footL', 'footR'): p[k][0] -= 18
    p['face'] = up(p); t = Thing(); a, b = np.array([-26., 62, 26]), np.array([34., 112, 0]); rod(t, a, a + (b - a) * .5, 6, 7.5, DARKC); rod(t, a + (b - a) * .42, b, 9, 10.5, BLUE_); k = (b - a) / np.linalg.norm(b - a); t.p.append((3, b - k * 3, basis(k), [14, 4, 0, 1], YEL)); t.p.append((3, b + k * 1.5, basis(k), [11, .8, 0, .3], (150, 196, 240)))
    for x, z in ((-22, 14), (22, 20), (8, -26)): rod(t, (x + 4, 2, z), (4, 84, 12), 2.4, 2.4, WOOD)
    t.put(p, (100, 0, 30), size=1); R(p, ('w', 190, 126, 78), ('w', 190, 146, 50), bend=0); EXTRA['telescope'] = [('star', 196, 8, 6), ('star', 262, 20, 9), ('star', 228, -14, 5), ('star', 10, 6, 6)]
@pose_('nightcap', 'Asleep with a cap')
def _(p): q = base('sleepy'); nightcap().put(q, (-36, 80, 0), (4, 0, 8), 1.15, own=1); EXTRA['nightcap'] = [('zzz',)]; return q
def extras(n, S):
    """the little things that are light or air, drawn flat: steam, notes, bubbles, drops, stars"""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter; K = 3; im = Image.new('RGBA', (round(320 * S * K), round(268 * S * K)), (0, 0, 0, 0)); k = S * K; X = lambda x, y: ((x + 40) * k, (y + 40) * k)
    for e in EXTRA.get(n, []):
        l = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(l); t = e[0]
        if t == 'steam':
            for dx, h in ((-7, 20), (4, 26)):
                q = [X(e[1] + dx + 3.5 * np.sin(u * 6), e[2] - h * u) for u in np.linspace(0, 1, 30)]
                for i, (x, y) in enumerate(q): r = 1.9 * k; d.ellipse((x - r, y - r, x + r, y + r), fill=(186, 190, 196, int(235 * np.sin(np.pi * (i + 3) / 36))))
        if t == 'note':
            x, y = X(*e[1:3]); u = k * 1.05; c = ((88, 116, 214), (236, 128, 140))[e[3]]; d.ellipse((x - 6 * u, y + 11 * u, x + 3 * u, y + 18 * u), fill=c); d.rectangle((x + .4 * u, y - 7 * u, x + 3 * u, y + 15 * u), fill=c); d.polygon([(x + .4 * u, y - 7 * u), (x + 12 * u, y - 2 * u), (x + 12 * u, y + 4 * u), (x + .4 * u, y)], fill=c)
        if t == 'bubble':
            x, y = X(*e[1:3]); r = e[3] * k; d.ellipse((x - r, y - r, x + r, y + r), fill=(196, 224, 248, 70), outline=(120, 176, 226, 230), width=round(1.5 * k)); d.arc((x - r * .68, y - r * .68, x + r * .68, y + r * .68), 190, 255, fill=(255, 255, 255, 255), width=round(2.2 * k)); d.arc((x - r * .8, y - r * .8, x + r * .8, y + r * .8), 20, 70, fill=(246, 180, 214, 220), width=round(1.6 * k))
        if t == 'drops':
            for dx, dy in ((0, 0), (5, 12), (-3, 20), (3, 32)): x, y = X(e[1] + dx, e[2] + dy); d.ellipse((x - 1.9 * k, y - 3.2 * k, x + 1.9 * k, y + 3.2 * k), fill=(96, 158, 232, 255))
        if t == 'rain':
            for x0, y0 in ((-28, 30), (-22, 84), (-32, 130), (262, 24), (254, 74), (268, 122), (250, 160), (14, -28), (232, -26)): x, y = X(x0, y0); d.line((x, y, x - 3 * k, y + 11 * k), fill=(110, 166, 232, 255), width=round(2.4 * k))
        if t in ('star', 'shine'):
            x, y = X(*e[1:3]); r = (e[3] if t == 'star' else 9) * k; d.polygon([(x + (r if i % 2 == 0 else r * .3) * np.sin(i * np.pi / 4), y - (r if i % 2 == 0 else r * .3) * np.cos(i * np.pi / 4)) for i in range(8)], fill=(250, 190, 52, 255) if t == 'star' or 1 else None)
        if t == 'zzz':
            for x0, y0, r in ((196, 52, 7), (214, 34, 9), (236, 10, 12)): x, y = X(x0, y0); q = r * k; d.line([(x - q * .7, y - q), (x + q * .7, y - q), (x - q * .7, y + q), (x + q * .7, y + q)], fill=(84, 130, 220, 255), width=round(.42 * q), joint='curve')
        im.alpha_composite(l)
    return np.asarray(im.resize((round(320 * S), round(268 * S)), Image.LANCZOS)).astype(np.float32)
def shot(n, S=1, samples=2, rays=5, threads=2):
    a = P.smooth(np.nan_to_num(P.raw(DAY[n], dict(B, rays=rays), S, samples, 0, threads))); a[..., 3] = a[..., 3].clip(0, 255); e = extras(n, S); f = e[..., 3:] / 255; g = a[..., 3:] / 255 * (1 - f); o = f + g; return np.dstack([(e[..., :3] * f + a[..., :3].clip(0, 255) * g) / np.maximum(o, 1e-3), o * 255])
if __name__ == '__main__':
    D = sys.argv[1]; os.makedirs(D, exist_ok=True)
    for n in (sys.argv[2].split(',') if len(sys.argv) > 2 else DAY): np.save(D + '/' + n + '.npy', shot(n)); print(n, flush=True)
