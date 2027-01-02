"""pack.py stills [names] | sheets <brand folder> <robot-looks.json>: every picture the page needs of him in a talk, and the sheets and numbers made of them.
A pose's sheet has its way in from calm (4), itself, its small movements, and last the little things beside him. His face is drawn by the page."""
import io, re, ways, little, talk as T
from poses import ALL, B, P, between, copy, json; from ways import F, hand, step, sys; from film import Image, ORA, S, YEL, cv2, glass, np, os
OUT = P.HERE + '/out/talk/'; NAMES = ('listen', 'think', 'speak', 'read', 'type', 'on', 'done', 'yes', 'needs', 'hand', 'sorry')
DIRECT = (('listen', 'think'), ('think', 'speak'), ('listen', 'speak'), ('think', 'type'), ('type', 'read'), ('on', 'done')); STEPS = F.STEPS
def nudge(name, **d):
    """a small movement: joints a little further, and what he holds along with the hand that moves"""
    p = copy.deepcopy(ALL[name]); p['face'] = 'none'; w = d.pop('turnprop', 0)
    for k, v in d.items(): p[k] = [x + y for x, y in zip(p[k], v)]
    for q in p['props']:
        m = hand(p, q[0]) - hand(ALL[name], q[0])
        if q[0] != 2: q[1:4] = [float(a + b) for a, b in zip(q[1:4], m)]
        q[6] += w
    return p
ACTS = dict(listen=T.LIST, think=T.LIST, speak=T.LIST, yes=T.LIST)
MORE = dict(read=[dict(handL=(0, 1.6, 0), handR=(0, 1.6, 0), elbowL=(0, .6, 0), elbowR=(0, .6, 0)), dict(handL=(.8, -.8, 0), handR=(.8, -.8, 0), turnprop=-1.2)],
    type=[dict(handL=(0, 3.6, -1)), dict(handR=(0, 3.6, -1))], on=[dict(handR=(-.6, 1.4, 0), turnprop=6), dict(handR=(.5, -.8, 0), turnprop=-5)], needs=[dict(handR=(0, 2.6, 0), elbowR=(0, 1, 0)), dict(handR=(0, -1.4, 0))],
    hand=[dict(handR=(-2.2, .6, 0)), dict(handR=(2.2, -.4, 0))], sorry=[dict(handR=(0, 1.4, 0)), dict(handR=(0, -1.6, 0), turn=(.6, 0, 0))])
REST = ('wave', 'laugh', 'party', 'idea', 'sad', 'sleepy', 'love', 'working')  # not in a talk
MORE.update(wave=[dict(handR=(-4, 1.5, 0), elbowR=(-1, 0, 0)), dict(handR=(4, -1, 0), elbowR=(1, 0, 0))], laugh=[dict(at=(0, 2.4, 0), handL=(0, 2.5, 0), handR=(0, 2.5, 0)), dict(at=(0, -1.2, 0), turn=(1.2, 0, 0), handL=(0, -1.5, 0), handR=(0, -1.5, 0))],
    party=[dict(at=(0, 2, 0), handL=(-1, 3.5, 0), handR=(1, 3.5, 0)), dict(turn=(0, 0, -1.4), handL=(0, -2, 0), handR=(0, -2, 0))], idea=[dict(handR=(0, 2.4, 0), elbowR=(0, 1, 0)), dict(handR=(0, -1, 0), turnprop=3)],
    sad=[dict(turn=(1.4, 0, 0), at=(0, -.8, 0)), dict(turn=(0, 1.6, 0))], sleepy=[dict(at=(0, -1, 0), turn=(.8, 0, 0)), dict(at=(0, .6, 0), turn=(-.5, 0, 0))],
    love=[dict(handL=(1.2, .5, 0), handR=(-1.2, .5, 0)), dict(turn=(0, 0, 1.2))], working=[dict(handL=(0, 2.8, -1)), dict(handL=(1.5, 0, 0))])
LIST = {'calm': T.LIST['calm'], 'calm-': T.LIST['calm-']}
def many(n): return 3 if n in ('speak', 'yes', 'done') else 2
for n in NAMES + REST:
    for i, k in enumerate(STEPS): LIST[f'calm-{n}{i}'] = step(n, k)
    LIST[n] = nudge(n)
    for i in range(many(n)): LIST[f'{n}{i}'] = T.LIST[f'{n}{i}'] if n in ACTS else F.settle(n, i) if n == 'done' else nudge(n, **MORE[n][i])
q = LIST['calm-sleepy1']; q['leg'] = [14]; q['handR'] = [q['handR'][0] + 6, q['handR'][1], q['handR'][2] + 8]  # halfway down his leg stays under him and his hand in sight
def direct(a, b, k):
    p = between(ALL[a], ALL[b], k, 'none'); o = []
    for n, u in ((a, 1 - k / .5), (b, (k - .35) / .55)):  # the one goes small in the first half, the other comes in the second
        u = min(1, max(0, u))
        if k > 1 and n == a: u = 0
        if u < .15: continue
        u = .35 + .65 * u * u * (3 - 2 * u)
        for q in ALL[n]['props']: q = list(q); h, e = hand(p, q[0]), hand(ALL[n], q[0]); q[1:4] = [float(v) for v in h + (np.array(q[1:4]) - e) * u]; q[7] *= u; o.append(q)
    p['props'] = o; return p
LATER = [n for n in LIST if re.sub(r'^calm-', '', n).rstrip('0123') in REST]
for a, b in DIRECT:
    for i, k in enumerate(STEPS): LIST[f'{a}-{b}{i}'] = direct(a, b, k)
def seen(p):
    """the part of his screen nothing stands before, as a line round it, or nothing when all of it is free"""
    P.FACES['full'] = [(0, 0, 190, 150, 0)]; free = lambda p: (np.abs(q2(p, 'full') - q2(p, 'none')).sum(-1) > 60)
    q2 = lambda p, f: np.nan_to_num(P.raw(dict(p, face=f), dict(B, rays=0), S, 1, 0, 4)[..., :3]); m = free(p); bare = copy.deepcopy(p); bare['props'] = []; bare['bits'] = []
    for s, x in (('L', -1), ('R', 1)): bare['hand' + s] = [x * 100, -70, 10]; bare['elbow' + s] = [x * 97, -55, 8]
    if (free(bare) & ~m).sum() < 40: return None
    c = max(cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea); return [round(float(v) / S, 1) for v in cv2.approxPolyDP(c, .8, True).ravel()]
def numbers(n):
    f = OUT + 'numbers.json'; W = json.load(open(f)) if os.path.exists(f) else {}; W[n] = dict(at=glass(LIST[n]), seen=seen(LIST[n]) if re.search('think|read|type|sorry|love|working|sad', n) else None); json.dump(W, open(f + '.new', 'w')); os.replace(f + '.new', f)
def stills(only):
    for n in only or [n for n in LIST if n not in LATER] + LATER:
        P.FACES['none'] = []; f = OUT + n + '.npy'
        if not os.path.exists(f): np.save(f, P.smooth(np.nan_to_num(P.raw(LIST[n], dict(B, rays=6), S, 2, 0, 4))))
        W = json.load(open(OUT + 'numbers.json')) if os.path.exists(OUT + 'numbers.json') else {}
        if n not in W: numbers(n)
        print(n, flush=True)
CELL = (320, 268)
def small(a, premul=False, even=False):
    a = a.astype(np.float32).clip(0, 255)
    if not premul: a[..., :3] *= a[..., 3:] / 255
    if even: band = cv2.dilate(((a[..., 3] > 2) & (a[..., 3] < 253)).astype(np.uint8), np.ones((3, 3), np.uint8))[..., None] > 0; a = np.where(band, cv2.GaussianBlur(a, (0, 0), 1.1), a)  # only his outline: no steps where a held thing meets him
    a = cv2.resize(a, CELL, interpolation=cv2.INTER_AREA); al = np.maximum(a[..., 3:], 1); a[..., :3] = np.where(a[..., 3:] > 0, a[..., :3] * 255 / al, 0); return a.clip(0, 255).round().astype(np.uint8)
def bits(n):
    """the little things of a pose in one picture, and the box of each"""
    o = np.zeros((round(268 * S), round(320 * S), 4), np.float32); box = []
    for s, _ in little.parts(n, S): y, x = np.nonzero(s[..., 3] > 6); x0, y0, x1, y1 = x.min() // S - 1, y.min() // S - 1, x.max() // S + 2, y.max() // S + 2; box.append([int(v) for v in (x0, y0, x1 - x0, y1 - y0)]); o = s + o * (1 - s[..., 3:] / 255)
    return (small(o, True), box) if box else (None, [])
def sheets(folder, looks):
    W = json.load(open(OUT + 'numbers.json')); L = json.load(open(looks))
    have = lambda c: c if c in W and os.path.exists(OUT + c + '.npy') else 'calm' if os.environ.get('STAND_IN') else c; L['at'] = {}; total = 0
    def sheet(name, cells, extra=None):
        nonlocal total; a = [small(np.load(OUT + have(c) + '.npy'), even=name == 'done') for c in cells] + ([extra] if extra is not None else []); b = io.BytesIO(); Image.fromarray(np.hstack(a)).save(b, 'webp', quality=74, alpha_quality=84, method=6); open(f'{folder}/him-{name}.webp', 'wb').write(b.getvalue()); total += b.tell(); print(name, len(a), b.tell())
        L['at'][name] = [[round(v / S, k) for r in W[have(c)]['at'] for v, k in zip(r, (3, 3, 1))] + ([W[have(c)]['seen']] if W[have(c)]['seen'] else []) for c in cells]
    sheet('calm', ['calm', 'calm-'])
    for n in NAMES:
        x, box = bits(n); L['poses'][n].pop('bits', None); sheet(n, [f'calm-{n}{i}' for i in range(4)] + [n] + [f'{n}{i}' for i in range(many(n))], x)
        if box: L['poses'][n]['bits'] = box
    for a, b in DIRECT: sheet(f'{a}-{b}', [f'{a}-{b}{i}' for i in range(4)])
    s = json.dumps(L, separators=(',', ':'), ensure_ascii=False); open(looks, 'w').write(s + '\n'); js = os.path.dirname(os.path.dirname(looks)) + '/dashboard/robot-model.js'; c = open(js).read(); open(js, 'w').write(re.sub(r'^const ROBOT_MODEL=.*$', lambda _: 'const ROBOT_MODEL=' + s + ';', c, count=1, flags=re.M)); print('all', total)
def whole(c, L, mien, lid=0, bold=0., size=CELL, look=(0, 0), little_things=None):
    """him as the page draws him, as one picture (premultiplied): cell c with his face, and the little things of a pose"""
    a = np.nan_to_num(np.load(OUT + c + '.npy')).astype(np.float32).clip(0, 255); a[..., :3] *= a[..., 3:] / 255; W = json.load(open(OUT + 'numbers.json'))[c]; M = np.array(W['at']); F_ = L['faces'][mien]; h, w = a.shape[:2]; q = 3; lay = np.zeros((h * q, w * q, 4), np.float32); hx, hy = F_.get('home', (0, 0))
    def cells(l, much, d=(0, 0)):
        for x, y, ww, hh, *o in l:
            p = np.array([[x + d[0] + look[0] * much + u * (ww + bold) / 2, y + d[1] + look[1] * much + v * (hh + bold) / 2, 1] for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]) @ M.T; cv2.fillPoly(lay, [((p + .5) * q * 16 - 8).round().astype(np.int32)], (*(ORA if o else YEL), 255), shift=4)
    for j, e in enumerate(F_['eyes']):
        if lid and j != F_.get('stays'): x0, x1, y0, y1 = min(c[0] - c[2] / 2 for c in e), max(c[0] + c[2] / 2 for c in e), min(c[1] - c[3] / 2 for c in e), max(c[1] + c[3] / 2 for c in e); e = [((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, 5)]
        cells(e, 1)
    cells(F_['mouth'], .8); cells(L['cheeks'], .55, (hx, hy)); lay = cv2.resize(lay, (w, h), interpolation=cv2.INTER_AREA)
    if W['seen']: m = np.zeros((h * 4, w * 4), np.uint8); cv2.fillPoly(m, [(np.array(W['seen']).reshape(-1, 2) * S * 4).round().astype(np.int32)], 255); lay *= cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA)[..., None] / 255.
    glow = cv2.GaussianBlur(lay, (0, 0), 3 * w / 640); a[..., :3] = a[..., :3] + glow[..., :3] * .22 * a[..., 3:] / 255; a = lay + a * (1 - lay[..., 3:] / 255)
    for s, _ in (little.parts(little_things, S) if little_things else []): a = s + a * (1 - s[..., 3:] / 255)
    return cv2.resize(a, size, interpolation=cv2.INTER_AREA)
def out(a): al = np.maximum(a[..., 3:], 1); a = a.copy(); a[..., :3] = np.where(a[..., 3:] > 0, a[..., :3] * 255 / al, 0); return a.clip(0, 255).round().astype(np.uint8)
def small_sheet(f, looks, cell, across=25, down=2):
    """robot-small.webp's places as the page knows them: calm, the ways in, needs, sorry, then thinking, reading, typing and their blinks; bolder in the face, cut to 251 wide so that nothing touches the edge"""
    L = json.load(open(looks)); k = cell[0] / 251; size = (round(320 * k), round(268 * k)); cut = lambda a: a[size[1] - cell[1]:, (size[0] - cell[0]) // 2:][:, :cell[0]]; W = json.load(open(OUT + 'numbers.json')); there = lambda c: c if c in W else 'calm' if os.environ.get('STAND_IN') else c; g = lambda c, m, lid=0: out(cut(whole(there(c), L, m, lid, 2.6, size))); face = lambda n: L['poses'][n].get('face', 'calm'); o = [g('calm', 'calm')]
    for n in ('think', 'read', 'type', 'needs', 'sorry'):
        o += [g(f'calm-{n}{i}', 'calm' if i < 1 else face(n)) for i in (0, 1, 2)]
        if n in ('needs', 'sorry'): o.append(g(n, face(n)))
    for n, seq in (('think', '....0110.11.'), ('read', '.....0..0110'), ('type', '0.1.')): o += [g(n if c == '.' else n + c, face(n)) for c in seq]
    o += [g(n, face(n), 1) for n in ('think', 'read', 'type')]; o += [o[0] * 0] * (across * down - len(o)); Image.fromarray(np.vstack([np.hstack(o[i * across:(i + 1) * across]) for i in range(down)])).save(f, 'webp', quality=86, method=6); print('small', os.path.getsize(f))
if __name__ == '__main__': stills(sys.argv[2:]) if sys.argv[1] == 'stills' else stills([n for n in T.LIST if not os.path.exists(OUT + n + '.npy') or n not in json.load(open(OUT + 'numbers.json'))]) if sys.argv[1] == 'film' else small_sheet(sys.argv[2], sys.argv[3], (int(sys.argv[4]), int(sys.argv[5]))) if sys.argv[1] == 'small' else sheets(*sys.argv[2:4])
