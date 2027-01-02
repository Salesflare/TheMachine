"""talk.py stills [names] | film <out.mp4>: a talk. Listening, thinking, speaking, thumb up; then a change that is cut off halfway and two quick ones after each other. Whole pictures of the body, the face and the little things drawn in code."""
import film as F, little
from poses import ALL, B, P, TALK, between, copy, json; from film import Image, S, STEPS, cv2, glass, math, np, os, sp, sys
OUT = P.HERE + '/out/talk/'; os.makedirs(OUT, exist_ok=True); F.OUT = OUT
def way(a, b, k): p = between(ALL[a], ALL[b], k, 'none'); return p
def act(n, **d):  # a small thing a pose does: its joints a little further
    p = copy.deepcopy(ALL[n]); p['face'] = 'none'
    for k, v in d.items(): p[k] = [x + y for x, y in zip(p[k], v)]
    return p
LIST = {n: act(n) for n in ('calm', 'listen', 'think', 'speak', 'yes')}; LIST['calm-'] = way('calm', 'yes', -.07)
for a, b in (('calm', 'listen'), ('listen', 'think'), ('think', 'speak'), ('calm', 'speak'), ('calm', 'think'), ('calm', 'yes')):
    for i, k in enumerate(STEPS): LIST[f'{a}-{b}{i}'] = way(a, b, k)
for i, (x, y) in enumerate(((0, 2.5), (1.5, 5), (-1.5, -2))): LIST[f'speak{i}'] = act('speak', handR=(x, y, 0), elbowR=(x * .4, y * .3, 0), handL=(0, -y * .4, 0))
for i, y in enumerate((1.2, 2.4)): LIST[f'think{i}'] = act('think', handR=(-y * .5, y, 0), turn=(0, 0, y * .25))
for i, y in enumerate((1.0, 2.0)): LIST[f'listen{i}'] = act('listen', handL=(y * .8, y * .4, y * .6), turn=(0, 0, y * .4))
for i in range(3): LIST[f'yes{i}'] = F.settle('yes', i)
F.LIST = LIST
def stills(only):
    W = json.load(open(OUT + 'glass.json')) if os.path.exists(OUT + 'glass.json') else {}
    for n in only or LIST:
        P.FACES['none'] = []; np.save(OUT + n + '.npy', P.smooth(np.nan_to_num(P.raw(LIST[n], dict(B, rays=18), S, 2, 0, 4)))); W[n] = glass(LIST[n]); json.dump(W, open(OUT + 'glass.json', 'w')); print(n, flush=True)
keep = F.eyes
def eyes(name, lid, bold):
    if name[:4] != 'talk': return keep(name, lid, bold)
    o = keep('calm', lid, bold); m = TALK[int(name[4])]; o[1] = ([(x, y, w + 2.6, h + 2.6, k) for x, y, w, h, k in m] if bold else m, .8); return o
F.eyes = eyes
def film(out, short=False):
    W = {n: v['at'] for n, v in json.load(open(OUT + 'numbers.json')).items()}; IM = {n: np.load(OUT + n + '.npy') for n in LIST if not short or n[:6] in ('calm', 'calm-', 'listen', 'calm-l') and 'think' not in n and 'speak' not in n}; FPS = 30; T = 23.0
    for n in IM: IM[n][..., 3] = np.clip(IM[n][..., 3], 0, 255)
    go = lambda a, b: [(f'{a}-{b}{i}', (2, 2, 2, 4)[i]) for i in range(4)] + [(b, 1)]; back = lambda a, b: [(f'{a}-{b}{i}', 2) for i in (3, 2, 1, 0)] + [('calm-', 3), ('calm', 1)]
    bob = [('speak0', 3), ('speak1', 6), ('speak0', 3), ('speak', 5), ('speak2', 5), ('speak', 1)]
    cue = {1.2: [('calm-', 2)] + go('calm', 'listen'), 2.9: [('listen0', 3), ('listen1', 12), ('listen0', 3), ('listen', 1)], 4.6: go('listen', 'think'), 6.0: [('think0', 3), ('think1', 6), ('think0', 3), ('think', 3), ('think0', 3), ('think1', 6), ('think0', 3), ('think', 1)], 7.9: go('think', 'speak'),
           8.7: bob, 10.0: bob, 11.3: bob, 12.5: [(f'calm-speak{i}', 2) for i in (2, 1, 0)] + go('calm', 'yes'), 13.9: [('yes0', 4), ('yes1', 7), ('yes0', 4), ('yes', 3), ('yes2', 6), ('yes', 1)], 15.6: back('calm', 'yes'),
           17.2: [('calm-', 2), ('calm-speak0', 2), ('calm-speak1', 2), ('calm-speak2', 2), ('calm-speak1', 2), ('calm-speak0', 2), ('calm', 1)],  # cut off: turns around from where it is
           19.0: [('calm-', 2), ('calm-listen0', 2), ('calm-listen1', 2), ('calm-listen2', 2), ('calm-listen1', 2), ('calm-listen0', 2), ('calm', 2)] + go('calm', 'think'), 21.2: back('calm', 'think')}
    if short: T = 10.0; cue = {1.2: [('calm-', 2)] + go('calm', 'listen'), 3.6: [('listen0', 3), ('listen1', 12), ('listen0', 3), ('listen', 1)], 6.4: [('listen0', 3), ('listen1', 10), ('listen0', 3), ('listen', 1)], 8.6: back('calm', 'listen')}
    N = round(T * FPS); seq = ['calm'] * N
    for t, c in sorted(cue.items()):
        f = round(t * FPS)
        for n, k in c: seq[f:f + k] = [n] * min(k, N - f); f += k
        seq[f:] = [c[-1][0]] * (N - f)
    LOOK = [(0, (0, 0)), (1.05, (-.6, .15)), (1.9, (-.2, .05)), (3.6, (0, 0)), (4.45, (.35, .45)), (5.6, (-.35, .5)), (7.0, (.2, .4)), (7.75, (0, 0)), (9.2, (.3, 0)), (10.2, (0, 0)), (12.4, (.6, -.1)), (13.1, (.3, .05)), (13.9, (0, 0)), (15.4, (.3, .2)), (15.9, (0, 0)), (17.05, (.5, .1)), (17.45, (0, 0)), (18.85, (-.6, .15)), (19.3, (.35, .45)), (20.9, (0, 0))]
    if short: LOOK = [(0, (0, 0)), (1.05, (-.6, .15)), (1.9, (-.2, .05)), (4.4, (0, 0)), (6.2, (.25, 0)), (7.2, (0, 0))]
    BL = [1.25, 3.4, 4.65, 6.6, 7.95, 10.7, 12.75, 15.7, 17.5, 19.35, 21.25]; WINK = (12.8, 15.75); ease = lambda u: 4 * u ** 3 if u < .5 else 1 - (2 - 2 * u) ** 3 / 2; rng = np.random.default_rng(5); say = []
    while len(say) < 60: say += [1, 2, 1, 0] if rng.random() < .6 else [1, 0, 2, 1]
    def look(t):
        a = b = (0, 0); s = -9
        for s1, v in LOOK:
            if t >= s1: a, b, s = b, v, s1
        u = ease(min(1, (t - s) / .2)); return tuple(x + (y - x) * u for x, y in zip(a, b))
    lid = lambda t: max([0] + [1 if .04 <= t - b < .11 else .55 if 0 <= t - b < .15 else 0 for b in BL])
    def mood(t):
        if WINK[0] <= t < WINK[1]: return 'wink'
        if 8.1 <= t < 12.35: u = t - 8.1; return 'calm' if 2.35 < u < 2.7 else f'talk{say[int(u / .12)]}'
        return 'calm'
    LT = {n: little.parts(n, S) for n in ('listen', 'yes')}
    def near(n, seqn):  # how far he is in the pose, so its little things come and go with it
        if seqn == n or seqn[:-1] == n: return 1.
        if seqn[:-1].endswith('-' + n): return (0, 0, .35, 1)[int(seqn[-1])]
        return 0.
    CW, CH = 900, 600; cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{CW}x{CH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]; pipe = sp.Popen(cmd, stdin=sp.PIPE); grab = []; show = dict(listen=0., yes=0.); since = {}
    def place(img, width, br, tl, cx, by):
        k = width / (240 * S); sx = k * (1 - br * .5); sy = k * (1 + br); r = math.radians(tl); ox, oy = 160 * S, 262 * S; A = np.array([[sx * math.cos(r), sy * math.sin(r)], [-sx * math.sin(r), sy * math.cos(r)]]); m = img
        if k < .5: n = k * 2; m = cv2.resize(m, None, fx=n, fy=n, interpolation=cv2.INTER_AREA); A = A / n; ox, oy = ox * n, oy * n
        t = np.array([cx - A[0] @ (ox, oy), by - A[1] @ (ox, oy)]); return np.clip(cv2.warpAffine(m, np.hstack([A, t[:, None]]).astype(np.float32), (CW, CH), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC), 0, 255)
    for f, n in enumerate(seq):
        t = f / FPS; slow = math.floor(t * 15) / 15; br = .0075 * math.sin(slow * 2 * math.pi / 3.7); tl = .35 * math.sin(slow * 2 * math.pi / 8.3 + 1); cv = np.full((CH, CW, 3), (248, 247, 243), np.float32)
        for p in show:
            g = near(p, n); show[p] += max(-.25, min(.2, g - show[p]))
            if show[p] <= 0: since.pop(p, None)
        for bold, (w, cx, by) in ((False, (440, 360, 550)), (True, (52, 760, 550))):
            a = F.face(IM[n], W[n], mood(t), lid(t), look(t), bold); a[..., :3] *= a[..., 3:] / 255
            for p, g in show.items():
                if g <= 0: continue
                for i, (s, (x, y)) in enumerate(LT[p]):
                    u = math.sin(t * 2 * math.pi / 1.5 - i * 1.1); z = (1 + .1 * max(0, u) ** 3) * (.55 + .45 * g); al = g; sx = sy = 0
                    if p == 'listen':
                        if bold: continue  # at 26 pixels they are too small to read
                        on = little.sound(t - since.setdefault(p, t), i); d = np.array((x, y)) - little.EAR; d /= np.hypot(*d); z = .8 + .2 * on; al = g * on; sx, sy = d * (on - 1) * 7 * S
                    x *= S; y *= S
                    s = cv2.warpAffine(s, np.float32([[z, 0, x * (1 - z) + sx], [0, z, y * (1 - z) + sy]]), (a.shape[1], a.shape[0])) * al; a = s + a * (1 - s[..., 3:] / 255)
            l = place(a, w, br, tl, cx, by); cv = l[..., :3] + cv * (1 - l[..., 3:] / 255)
        u = cv.clip(0, 255).round().astype(np.uint8); pipe.stdin.write(u.tobytes())
        if f % 12 == 0: grab.append(cv2.resize(u, (CW // 3, CH // 3), interpolation=cv2.INTER_AREA))
    pipe.stdin.close(); pipe.wait(); grab += [grab[-1] * 0 + 255] * (-len(grab) % 8); Image.fromarray(np.vstack([np.hstack(grab[i:i + 8]) for i in range(0, len(grab), 8)])).save(OUT + 'sheet.png')
if __name__ == '__main__': stills(sys.argv[2:]) if sys.argv[1] == 'stills' else film(sys.argv[2], len(sys.argv) > 3)
