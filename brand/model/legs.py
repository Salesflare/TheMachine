"""legs.py [pose,...]: how much of each leg is seen between case and shoe (median height of the dark, in picture units), the shoe's size and its place"""
import copy, sys; import numpy as np; import pose as P; import seat; from poses import ALL, B, UP
import cv2
def legs(p, S=2):
    q = copy.deepcopy(p); q['props'] = []; q['face'] = 'none'
    for s in 'LR': q['hand' + s] = [(-1 if s == 'L' else 1) * 95, 60, -60]; q['elbow' + s] = [(-1 if s == 'L' else 1) * 90, 20, -40]; q['band' + s] = [0]; q['fro' + s] = [0]; q['cuff' + s] = [0]; q['thumb' + s] = [0]
    a = np.nan_to_num(P.raw(q, dict(B, rays=0), S, 1, 1, 4)); a = a / max(1e-6, a[..., 3].max()); m = (a[..., 3] > .5) & (a[..., :3].sum(-1) < .5); o = []
    for s in 'LR':
        f = p['foot' + s]; x = (160 + f[0]) * S; y = (265 - UP @ np.array(f)) * S; z = float(p.get('size' + s, [1])[0]); h = []
        for X in range(round(x - 9 * S), round(x + 10 * S)):
            c = m[max(0, round(y - 70 * S)):round(y - 18 * S), X]
            r = b = 0
            for v in c[::-1]:
                r = r + 1 if v else 0; b = max(b, r)
            h.append(b / S)
        o.append(float(np.median(h)))
    return o
if __name__ == '__main__':
    P.FACES['none'] = []
    for n in (sys.argv[1].split(',') if len(sys.argv) > 1 else ALL):
        p = ALL[n]; l = legs(p); print(f"{n:9s} leg {l[0]:5.1f} {l[1]:5.1f}   size {p.get('sizeL',[1])[0]:.2f} {p.get('sizeR',[1])[0]:.2f}  leg r {p.get('leg',[0])[0]}  foot {[round(v) for v in p['footL']]} {[round(v) for v in p['footR']]} toe {[round(v) for v in p['toeL']]} {[round(v) for v in p['toeR']]} turn {[round(v) for v in p['turn']]} at {[round(v) for v in p['at']]}", flush=True)
