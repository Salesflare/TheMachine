"""film.py stills | film <out.mp4>: the pictures of two poses and their ways, and a short film made of them as the page would: whole pictures of the body, the face drawn in code, breathing as a small transform"""
import sys, os, math, subprocess as sp, cv2, numpy as np; from poses import ALL, B, P, between, copy, done, json; import signs as SG
S = 2; OUT = P.HERE + '/out/'; os.makedirs(OUT, exist_ok=True); P.FACES['none'] = []
STEPS = (.22, .5, .8, 1.06)
def still(name, k):
    a, b = ALL['calm'], ALL[name]; pr = []
    if name == 'done' and k > .3:
        q = list(done['props'][0]); m = min(1, max(0, (k - .1) / .8)); m = m * m * (3 - 2 * m); h = [a['handR'][i] + (b['handR'][i] - a['handR'][i]) * k for i in range(3)]
        for i in range(3): q[1 + i] += (h[i] - b['handR'][i]) * .9 - (0 if i != 1 else (1 - m) * 14)
        q[7] *= .25 + .75 * m; q[6] += (1 - k) * -25; pr = [q]
    return between(a, b, k, 'none', pr)
def settle(name, i):  # the small thing a pose does now and then: the thumb that settles, the sign that sways
    p = copy.deepcopy(ALL[name]); p['face'] = 'none'
    if name == 'yes': p['handR'] = [p['handR'][0] + (0, .3, .5)[i], p['handR'][1] + (1.2, 2.6, -1.0)[i], p['handR'][2]]; p['rotR'] = [0, 0, (-3, -7, 2)[i]]
    else:
        r = (1.6, 3.2, -1.8)[i]; q = list(p['props'][0]); q[6] += r; q[1] -= r * .45; p['props'] = [q]; p['handR'] = [p['handR'][0] - r * .12, *p['handR'][1:]]
    return p
LIST = {'calm': still('yes', 0), 'calm-': still('yes', -.07)}
for n in ('yes', 'done'):
    for i, k in enumerate(STEPS): LIST[f'{n}{i}'] = still(n, k)
    LIST[n] = still(n, 1)
    for i in range(3): LIST[f'{n}s{i}'] = settle(n, i)
DOTS = ((-25, -15), (25, -15), (0, 18))
def glass(p):
    q = lambda f: P.raw(dict(p, face=f), dict(B, rays=0), S, 1, 0, 4)[..., :3]; q2 = q; q = lambda f: np.nan_to_num(q2(f)); e = q('none'); to = []
    for i, (x, y) in enumerate(DOTS):
        P.FACES['dot'] = [(x, y, 6, 6, 0)]; d = np.abs(q('dot') - e).sum(-1); d[d < 120] = 0; yy, xx = np.mgrid[:d.shape[0], :d.shape[1]]; to.append((float((xx * d).sum() / d.sum()), float((yy * d).sum() / d.sum())))
    return cv2.getAffineTransform(np.float32(DOTS), np.float32(to)).tolist()
def regl():
    W = json.load(open(OUT + 'glass.json'))
    for n in W: W[n] = glass(LIST[n])
    json.dump(W, open(OUT + 'glass.json', 'w'))
def stills(only):
    W = json.load(open(OUT + 'glass.json')) if os.path.exists(OUT + 'glass.json') else {}
    for n in only or LIST:
        P.FACES['none'] = []; a = P.raw(LIST[n], dict(B, rays=14), S, 3, 0, 4); a = np.nan_to_num(a); np.save(OUT + n + '.npy', a); W[n] = glass(LIST[n]); json.dump(W, open(OUT + 'glass.json', 'w')); print(n, flush=True)

YEL, ORA = (255, 219, 72), (240, 118, 30)
def eyes(name, lid, bold):
    """his face as cells: eyes, mouth, cheeks apart, since they take a look along by more or less. lid 0 open to 1 shut"""
    arc = lambda x: P.at(P.ARC, x, 1.8); L = (arc(-29.2), arc(29.6)) if name == 'calm' else (P.at(P.ROUND, -25.8, -1.7), P.at(P.WINK, 25.4, -3.5)); o = []
    for i, e in enumerate(L):
        if lid and not (name == 'wink' and i):
            m = (min(c[0] - c[2] / 2 for c in e) + max(c[0] + c[2] / 2 for c in e)) / 2; w = max(c[0] + c[2] / 2 for c in e) - min(c[0] - c[2] / 2 for c in e); k = 1 - lid
            e = [(m, 1.5, w, 5, 0)] if lid > .8 else [(x, 1.5 + (y - 1.5) * k, a, max(5, b * k), c) for x, y, a, b, c in e]
        o.append(e)
    g = (lambda c: [(x, y, w + (1.2 if name == 'wink' else 2.6), h + (1.2 if name == 'wink' else 2.6), k) for x, y, w, h, k in c]) if bold else (lambda c: c)
    return [(g(o[0] + o[1]), 1), (g(P.SMILE), .8), (g(P.CHEEKS), .55)]
def face(img, M, name, lid, look, bold=False):
    h, w = img.shape[:2]; q = 4; M = np.array(M); dx, dy = look[0] * 9, -look[1] * 7; lay = np.zeros((h * q, w * q, 4), np.float32)
    for cells, much in eyes(name, lid, bold):
        for x, y, a, b, c in cells:
            pts = np.array([[x + dx * much + u * a / 2, y + dy * much + v * b / 2, 1] for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]) @ M.T; cv2.fillPoly(lay, [((pts + .5) * q * 16 - 8).round().astype(np.int32)], (*(ORA if c else YEL), 255), shift=4)
    lay = cv2.resize(lay, (w, h), interpolation=cv2.INTER_AREA); glow = cv2.GaussianBlur(lay, (0, 0), 3 * w / 640); a = img.copy(); a[..., :3] += glow[..., :3] * .22 * (img[..., 3:] / 255); k = lay[..., 3:] / 255; a[..., :3] = a[..., :3] * (1 - k) + lay[..., :3]; return a
def film(out):
    W = json.load(open(OUT + 'glass.json')); IM = {n: np.nan_to_num(np.load(OUT + n + '.npy')) for n in LIST}; FPS = 30; T = 12.6; rng = np.random.default_rng(3)
    for n in IM: IM[n][..., 3] = np.clip(IM[n][..., 3], 0, 255)
    SIGN = {n: SG.signs(n, S) for n in ('yes', 'done')}; SP = {}
    for n, s in SIGN.items(): yy, xx = np.nonzero(s[..., 3] > 128); SP[n] = (float(xx.min()), float(yy.max()))
    ms = 1 / 30.; way = lambda n: [('calm-', 2), (n + '0', 2), (n + '1', 2), (n + '2', 2), (n + '3', 4), (n, 1)]; back = lambda n: [(n + '3', 2), (n + '2', 2), (n + '1', 2), (n + '0', 2), ('calm-', 3), ('calm', 1)]
    nod = lambda n: [(n + 's0', 4), (n + 's1', 7), (n + 's0', 4), (n, 3), (n + 's2', 6), (n, 1)]
    cue = {3.0: way('yes'), 4.6: nod('yes'), 6.3: back('yes'), 7.5: way('done'), 9.0: nod('done'), 10.9: back('done')}; seq = []; now = 'calm'
    for f in range(round(T * FPS)):
        seq.append(now) if len(seq) <= f else None
        for t, c in cue.items():
            if round(t * FPS) == f:
                del seq[f:]
                for n, k in c: seq += [n] * k
                now = c[-1][0]
    seq = seq[:round(T * FPS)]
    # the eyes go first: a look toward the hand just before, with a blink in which the face changes
    LOOK = [(0, (0, 0)), (1.1, (-.75, .1)), (2.1, (0, 0)), (2.78, (.6, -.1)), (3.5, (.35, .05)), (4.2, (0, 0)), (6.05, (.3, .2)), (6.55, (0, 0)), (7.28, (.6, -.25)), (8.1, (0, 0)), (9.9, (-.5, .1)), (10.6, (0, 0))]; BL = [1.1, 3.05, 5.4, 6.38, 7.55, 9.9, 11.5]
    FACE = [(0, 'calm'), (3.1, 'wink'), (6.43, 'calm')]; ease = lambda u: 4 * u ** 3 if u < .5 else 1 - (2 - 2 * u) ** 3 / 2
    def look(t):
        a = (0, 0); b = (0, 0); s = -9
        for s1, v in LOOK:
            if t >= s1: a, b, s = b, v, s1
        u = ease(min(1, (t - s) / .2)); return tuple(x + (y - x) * u for x, y in zip(a, b))
    lid = lambda t: max([0] + [1 if .04 <= t - b < .11 else .55 if 0 <= t - b < .15 else 0 for b in BL])
    RAY = dict(yes=(3.38, 6.3), done=(7.88, 10.9)); CW, CH = 900, 600; cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{CW}x{CH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]
    pipe = sp.Popen(cmd, stdin=sp.PIPE); grab = []
    def place(img, width, box, br, tl, cx, by):
        """his 240 wide box drawn `width` pixels wide, standing at cx, by; breathing and weight as one small transform about his feet"""
        k = width / (240 * S); q = 4 if width < 100 else 1; sx = k * (1 - br * .5); sy = k * (1 + br); r = math.radians(tl); ox, oy = 160 * S, 262 * S; A = np.array([[sx * math.cos(r), sy * math.sin(r)], [-sx * math.sin(r), sy * math.cos(r)]]); m = img.copy(); m[..., :3] *= m[..., 3:] / 255
        if k < .5: n = k * 2; m = cv2.resize(m, None, fx=n, fy=n, interpolation=cv2.INTER_AREA); A = A / n; ox, oy = ox * n, oy * n
        t = np.array([cx - A[0] @ (ox, oy), by - A[1] @ (ox, oy)]); w = cv2.warpAffine(m, np.hstack([A, t[:, None]]).astype(np.float32), (CW, CH), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); return np.clip(w, 0, 255)
    for f, n in enumerate(seq):
        t = f / FPS; slow = math.floor(t * 15) / 15; br = .0075 * math.sin(slow * 2 * math.pi / 3.7); tl = .35 * math.sin(slow * 2 * math.pi / 8.3 + 1); fc = [v for s, v in FACE if t >= s][-1]; cv = np.full((CH, CW, 3), (248, 247, 243), np.float32)
        for bold, (w, cx, by) in ((False, (440, 360, 550)), (True, (52, 760, 550))):
            a = face(IM[n], W[n], fc, lid(t), look(t), bold)
            for p, (on, off) in RAY.items():
                if on <= t < off + .12:
                    g = min(1, (t - on) / .17); g = g + math.sin(g * math.pi) * .25 if t < off else max(0, 1 - (t - off) / .12); x, y = SP[p]; s = cv2.warpAffine(SIGN[p], np.float32([[g, 0, x * (1 - g)], [0, g, y * (1 - g)]]), (a.shape[1], a.shape[0])); k = s[..., 3:] / 255; pm = a.copy(); pm[..., :3] *= pm[..., 3:] / 255; pm = s + pm * (1 - k); al = np.maximum(pm[..., 3:], 1); pm[..., :3] *= 255 / al; a = pm
            l = place(a, w, None, br, tl, cx, by); cv = l[..., :3] + cv * (1 - l[..., 3:] / 255)
        u = cv.clip(0, 255).round().astype(np.uint8); pipe.stdin.write(u.tobytes())
        if f % 15 == 0: grab.append(cv2.resize(u, (CW // 4, CH // 4), interpolation=cv2.INTER_AREA))
        if len(sys.argv) > 3 and f == int(sys.argv[3]): Image.fromarray(u).save(OUT + 'frame.png')
    pipe.stdin.close(); pipe.wait(); grab += [grab[-1] * 0 + 255] * (-len(grab) % 5); Image.fromarray(np.vstack([np.hstack(grab[i:i + 5]) for i in range(0, len(grab), 5)])).save(OUT + 'sheet.png')
from PIL import Image
if __name__ == '__main__': stills(sys.argv[2:]) if sys.argv[1] == 'stills' else regl() if sys.argv[1] == 'glass' else film(sys.argv[2])
