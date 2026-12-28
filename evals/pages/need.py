"""Which messages each known request that is answered from message texts needs, by hand from the made-up world's rows. Key: the sentence as typed."""
import glob, json
S, B, Q, P = [413, 414, 415], list(range(423, 434)), [410, 411, 412], [420, 421]
OWED, C, T27, T26 = [400, 401], [406, 407, 408], [404, 405, 418, 419], [403, 416, 417]
W = 'wishes'
BY = {
 'requests': {17: Q, 18: B, 19: S, 20: OWED, 22: [404, 418], 23: [405, 419], 26: [406, 407], 27: P, 6: W},
 'requests-fresh': {104: Q, 107: OWED, 108: P, 110: T27, 115: S},
 'requests-fresh-2': {205: W},
 'requests-fresh-3': {204: OWED, 205: [417], 207: [406], 208: [422], 211: B, 218: S},
 'requests-final': {304: T26, 307: Q, 308: P, 310: S, 317: [405, 419], 329: W, 330: [404, 418], 342: W, 344: [402], 347: [410, 411], 351: B, 353: [417], 357: [416, 403]},
 'requests-final-2': {403: B, 408: [401], 410: [407], 411: [405, 419], 414: W, 418: [416], 423: OWED, 424: [406], 427: [422], 428: [404, 418], 433: [417], 434: [428, 429, 430], 435: [410], 438: W, 444: [411, 412], 445: [416], 451: [434, 436, 437], 454: [413, 415], 456: [428, 429], 458: [405]},
 'requests-blind-3': {601: T27, 602: Q, 605: W, 606: OWED, 607: [406, 407, 408], 609: B, 617: S, 619: P, 626: [404, 405], 632: T26, 633: B, 636: [409], 637: [418, 419], 651: W, 656: [410], 659: [404], 660: [433, *S], 615: Q, 657: []},
 'requests-blind-4': {702: Q, 704: B, 707: T27, 710: Q, 712: OWED, 714: P, 718: [406, 407], 720: W, 725: [404, 405], 726: S, 731: [418, 419], 734: [432, 433], 739: [406, 407, 400, 401, 402, 409], 747: W, 748: T26, 751: [401], 757: [420]},
}
def cases(folder):
    out = []
    for name, wanted in BY.items():
        for x in json.load(open(f'{folder}/{name}.json')):
            if wanted.get(x.get('n')):
                out.append(dict(set=name, n=x['n'], lang=x.get('lang'), say=x['say'], need=wanted[x['n']]))
    return out
