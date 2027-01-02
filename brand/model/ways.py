"""ways.py look <out.png> [poses] : the way from calm into each pose, small and quick, to see what goes wrong before the real pictures are made"""
import film as F
from poses import ALL, B, P, between, turned; from film import Image, np, sys
import seat
ALL.setdefault('love', seat.love); ALL.setdefault('working', seat.working)
STEP = (0, .22, .5, .8, 1.06, 1)
NAMES = ('think', 'speak', 'listen', 'read', 'type', 'on', 'wave', 'yes', 'done', 'needs', 'sorry', 'idea', 'laugh', 'party', 'sad', 'hand', 'sleepy', 'love', 'working')
TWO = (1, 2, 8, 9)  # held with both hands: it comes up between them
def hand(p, kind):
    """where he holds it: on the case for what is fixed to the case (the plug), else in the room"""
    h = [np.array(p['hand' + c], float) for c in ('LR' if kind in TWO else 'R')]; h = sum(h) / len(h); return h if kind == 3 else turned(p['turn']) @ h + np.array(p['at'])
def things(name, k):
    """what he holds comes with his hand: small in it at first, and full size as the hand arrives"""
    b = ALL[name]
    if k >= 1 or not b['props'] or k < .3: return b['props'] if k >= 1 else []
    u = min(1, (k - .3) / .55); u = .35 + .65 * u * u * (3 - 2 * u); p = between(ALL['calm'], b, k, 'none'); o = []
    for q in b['props']:
        q = list(q); h, e = hand(p, q[0]), hand(b, q[0]); q[1:4] = [float(v) for v in h + (np.array(q[1:4]) - e) * u]; q[7] *= u
        if q[0] in (4, 5, 7): q[6] += (1 - k) * -25
        o.append(q)
    return o
def step(name, k): return between(ALL['calm'], ALL[name], k, 'none' if k else 'calm', things(name, k))
if __name__ == '__main__':
    names = sys.argv[3].split(',') if len(sys.argv) > 3 else NAMES; s = .8; rows = []
    for n in names:
        r = []
        for k in STEP:
            a = np.nan_to_num(P.raw(step(n, k), dict(B, rays=3), s, 1, 0, 2)); al = np.clip(a[..., 3:], 0, 255) / 255; r.append((np.clip(a[..., :3], 0, 255) * al + 247 * (1 - al)).astype(np.uint8))
        rows.append(np.hstack(r))
    half = (len(rows) + 1) // 2; rows += [rows[0] * 0 + 247] * (2 * half - len(rows)); Image.fromarray(np.hstack([np.vstack(rows[:half]), np.vstack(rows[half:])])).save(sys.argv[2])
