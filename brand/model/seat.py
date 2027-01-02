"""the two stickers he sits in: the big heart, the laptop"""
import poses as Q; from poses import ALL, P, arm, copy, face, place, wall
def at5(x, y): return .5 * x + 32 - 40, .5 * y + 31 - 40   # a place on the 512 wide sticker, in his picture
def sit(**kw):
    p = copy.deepcopy(ALL['sleepy']); p.update(face='calm', turn=[-12, 26, 9.5], at=[-10, 113, 0], froR=[0], shoR=[0, 0, 0], offR=[0], solw=[.6], shb=[13], leg=[11])
    for s, x, y, t in (('L', 212, 403, [-50, 42, 6]), ('R', 394, 388, [-50, 50, 0])): a, b = at5(x, y); p['foot' + s] = list(place(a + (3 if s == 'L' else 7), b + 9.5, (100 if s == 'L' else 52))); p['toe' + s] = t
    p.update(kw); return p
def w(x, y, z): return ('w', *at5(x, y), z)
love = sit(); working = sit(face=face('work', P.at([(-3, 3, 9, 13, 0), (1, 1, 9, 15, 0)], -27, -3) + P.at([(-3, 3, 9, 13, 0), (1, 1, 9, 15, 0)], 27, -3), [(0, -14, 12, 4.5, 0)]))
for p, hl in ((love, (217, 326, 112)), (working, (228, 335, 84))):
    arm(p, 'L', w(*hl), w(165, 328, 80 if p is working else 88), bend=0, fro=[1], sho=wall(p, *at5(122, 322)), off=[.1])
arm(love, 'R', w(371, 316, 104), w(402, 302, 82), bend=0, fro=[1], sho=wall(love, *at5(414, 282), 72)); arm(working, 'R', w(400, 300, 22), w(412, 292, 16), bend=0, fro=[1], sho=wall(working, *at5(424, 286), 76))
love['props'] = [[8, *place(*at5(287, 321), 104), 0, 0, 9, 1.85]]; working['props'] = [[9, *place(*at5(276, 378), 92), 0, 0, 0, 1]]
for p in (love, working):
    for s in 'LR': p['band' + s] = [1]; p['cuff' + s] = [0]; p['wrist' + s] = [8.2]
ALL.update(love=love, working=working)
