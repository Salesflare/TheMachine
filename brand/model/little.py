"""little.py: the loose things beside him (marks, zzz, stars, confetti), each part apart, lifted from the originals in the same place, color and size. Places are on the 320 by 268 canvas."""
import cv2, numpy as np
from poses import ALL, FOUND, P, SHIFT
import seat
from PIL import Image
import os, signs as SG
B2 = os.path.join(P.HERE, '..', '')
EAR = np.array([72., 103.])  # the middle of his hand behind the ear
def sound(t, j, ms=2800):
    """how far the mark j is at t seconds: it comes up from the ear, the one after the other, and fades softly; never quite gone"""
    u = (t * 1000 / ms - j * .14) % 1; e = lambda x: x * x * (3 - 2 * x); return .22 + .78 * (e(u / .2) if u < .2 else 1 if u < .42 else 1 - e((u - .42) / .58))
def parts(n, S):
    """[(premultiplied layer, (x, y) of its middle)] from left to right"""
    if n == 'listen':  # the waving rays' own family (their length, thickness, taper, color and gap), three of them evenly round his hand at the ear, the middle one longest
        o = []; g = 4 * S
        for a, l in ((29, 20.5), (57, 25), (85, 20.5)):
            d = np.array([-np.sin(np.radians(a)), -np.cos(np.radians(a))]); v = np.array([-d[1], d[0]]); r = 2.3; c = EAR + d * (28.5 + l / 2); m = np.zeros((round(268 * S) * 4, round(320 * S) * 4), np.float32)
            q = np.array([(c + k * (l / 2 - r) * d + h * (b / 2 - r) * v) * g for k, h, b in ((-1, -1, 8.6), (1, -1, 11.4), (1, 1, 11.4), (-1, 1, 8.6))]).round().astype(np.int32); cv2.fillConvexPoly(m, q, 1); cv2.polylines(m, [q], True, 1, round(2 * r * g), cv2.LINE_AA)
            m = cv2.resize(m, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)[..., None].clip(0, 1); o.append((np.dstack([m * k for k in (247, 180, 3, 255)]), tuple(c)))
        return o
    if n in ('love', 'working'): a = np.asarray(Image.open(B2 + 'sticker-' + n + '.webp').convert('RGBA')); k, x, y = .5, 32, 31
    elif n in SG.ORI: f, k, x, y = SG.ORI[n]; a = np.asarray(Image.open(f).convert('RGBA'))
    elif n in SHIFT and n != 'idea' or n == 'idea':
        a = np.asarray(Image.open(SG.SRC + 'wrench.webp' if n == 'on' else B2 + n + '.webp').convert('RGBA')); k, x, y = FOUND[n]['K']; x += SHIFT[n][0]; y -= SHIFT[n][1]
    else: return []
    c, l, st, mid = cv2.connectedComponentsWithStats((a[..., 3] > 8).astype(np.uint8), connectivity=8); him = 1 + st[1:, 4].argmax(); o = []
    for j in range(1, c):
        if j == him or st[j, 4] < 60: continue
        m = cv2.dilate((l == j).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; b = a.copy(); b[~m | (l == him)] = 0; o.append((SG.lay(b, k, x, y, S), (k * mid[j][0] + x, k * mid[j][1] + y)))
    return sorted(o, key=lambda p: p[1][0])
HAS = [n for n in ALL if n in ('listen', 'yes', 'done', 'on', 'wave', 'sleepy', 'laugh', 'party', 'idea', 'love')]
def add(a, n, S):
    """his picture (straight alpha) with the little things on it"""
    a = a.copy(); a[..., 3] = np.clip(a[..., 3], 0, 255); a[..., :3] = np.clip(a[..., :3], 0, 255) * a[..., 3:] / 255
    for s, _ in parts(n, S): a = s + a * (1 - s[..., 3:] / 255)
    al = np.maximum(a[..., 3:], 1e-3); a[..., :3] *= 255 / al; return a
if __name__ == '__main__':
    for n in HAS:
        for s, m in parts(n, 2):
            y, x = np.nonzero(s[..., 3] > 8); print(n, 'middle', [round(v, 1) for v in m], 'box', x.min() / 2, y.min() / 2, x.max() / 2, y.max() / 2, '' if x.min() > 1 and y.min() > 1 and x.max() < 638 and y.max() < 534 else '  CUT OFF')
