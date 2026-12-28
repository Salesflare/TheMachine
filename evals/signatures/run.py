"""Email signatures eval: are the details in people's signatures read right, and never put on someone else? signatures.json is made up:
senders in many countries, with what their newest own signature says of them, and traps (forwarded mail, an assistant, two offices,
event banners, bank details, legal footers). It goes through the app's own finder, prompt and reader; nothing is sent but to the model.

Bar: 95% of the details right (found and right of all there are, and of all that were kept), and none on the wrong person.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/signatures/run.py --model <model> [--cases file.json] [--orgs file.json] [--out results.json]
    python3 evals/signatures/run.py --replies results.json   # the same replies again, no model
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'evals')]
import fence  # noqa: E402

fence.close()

from machine.people import signature_block, signature_details, signature_shared  # noqa: E402
from machine.sources import detail_rules  # noqa: E402

BATCH, CAP = signature_details.BATCH, 200_000  # signatures a call; tokens
FREE = 'freemail.example'


def ask(model, prompt, used):
    if sum(used) > CAP:
        sys.exit('The token cap is reached')
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': 'low'}}
    request = urllib.request.Request(os.environ['OPENAI_BASE_URL'] + '/responses', json.dumps(body).encode(),
                                     {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
    with urllib.request.urlopen(request, timeout=180) as response:
        found = json.loads(response.read())
    used[0] += found['usage']['input_tokens']
    used[1] += found['usage']['output_tokens']
    return ''.join(c.get('text', '') for o in found['output'] if o['type'] == 'message' for c in o['content'])


def plain(text):
    return re.sub(r'\W', '', str(text or '').casefold())


def same_number(want, got):
    """Written at home or with its country's code, and with an extension or without: the digits say it."""
    a, b = (re.sub(r'\D', '', re.sub(r'\(0\)', '', x)) for x in (want, got))
    a = a.lstrip('0')
    starts = [a] + ([a[1:]] if a[0] in '78' else [])
    return any(b.endswith(x[:len(x) - cut]) for x in starts for cut in range(5) if len(x) - cut >= 7)


def wanted(expect):
    """{(field, value)} of a case, an address part each."""
    out = [('phone', p['value'], p.get('place')) for p in expect.get('phones') or ()]
    out += [(f, expect[f], None) for f in ('title', 'company', 'website', 'linkedin_url') if expect.get(f)]
    adds = expect.get('address') or expect.get('addresses') or []
    return out, adds if isinstance(adds, list) else [adds]


def score(case, got):
    """(right, wrong, missed) details of one case, each a readable line."""
    right, wrong, missed = [], [], []
    want, adds = wanted(case['expect'])
    phones = list(got.get('phones') or ())
    for field, value, place in want:
        if field == 'phone':
            hit = next((p for p in phones if same_number(value, p[0])), None)
            if hit:
                phones.remove(hit)
                (right if hit[1] == place or place is None or hit[1] is None else wrong).append(f'phone {value} {place} got {hit}')
            else:
                missed.append(f'phone {value}')
            continue
        have = got.get(field)
        if not have:
            missed.append(f'{field} {value}')
        elif field in ('website', 'linkedin_url'):
            (right if detail_rules.same(field, value, have) else wrong).append(f'{field} {value} got {have}')
        else:
            (right if plain(value) == plain(have) or field == 'company' and detail_rules.same(field, value, have) else wrong).append(f'{field} {value} got {have}')
    wrong += [f'extra phone {p}' for p in phones]
    wrong += [f'extra {f} {got[f]}' for f in ('title', 'company', 'website', 'linkedin_url') if got.get(f) and not case['expect'].get(f)]
    have = list(got.get('addresses') or ())
    for a in adds:
        hit = next((h for h in have if plain(h.get('postal')) == plain(a.get('postal')) and a.get('postal')), None) or next((h for h in have if plain(h.get('street')) == plain(a.get('street'))), None)
        if not hit:
            missed.append(f"address {a['line']}")
            continue
        have.remove(hit)
        for part in ('street', 'number', 'postal', 'city', 'region', 'country'):
            if a.get(part) and not hit.get(part):
                missed.append(f'address.{part} {a[part]} of {hit}')
            elif a.get(part):
                (right if plain(a[part]) == plain(hit[part]) else wrong).append(f'address.{part} {a[part]} got {hit[part]}')
    wrong += [f'extra address {h}' for h in have]
    return right, wrong, missed


def main():
    args = argparse.ArgumentParser()
    args.add_argument('--model')
    args.add_argument('--cases', default=str(HERE / 'signatures.json'))
    args.add_argument('--orgs')
    args.add_argument('--replies')
    args.add_argument('--out')
    args.add_argument('--quiet', action='store_true')
    args = args.parse_args()
    cases, used, took = json.loads(Path(args.cases).read_text()), [0, 0], 0
    kept = json.loads(Path(args.replies).read_text()) if args.replies else {}
    found = {}
    for case in cases:
        began = time.perf_counter()
        mails = sorted(case['mails'], key=lambda m: m['days_ago'])
        got = signature_block.newest(mails, case['sender']) if signature_shared.a_person(case['sender']) else None
        took += time.perf_counter() - began
        if got:
            found[case['id']] = got
    ids, said = [c for c in cases if c['id'] in found], dict(kept.get('said') or {})
    for _ in range(0 if args.replies else signature_details.TRIES):  # as the app: what got no answer is asked again
        left = [c for c in ids if c['id'] not in said]
        for at in range(0, len(left), BATCH):
            part = left[at:at + BATCH]
            text = ask(args.model, signature_block.prompt([signature_block.item(n, found[c['id']], c['sender']) for n, c in enumerate(part, 1)]), used)
            reply = signature_block.read(text, range(1, len(part) + 1))
            if len(reply or ()) < len(part):
                print(f'A reply with {len(reply or ())} of {len(part)} items')
            said.update({part[n - 1]['id']: s for n, s in (reply or {}).items()})
    details = {c['id']: signature_block.details(found[c['id']], said[c['id']], c['sender'], public=c['sender']['email'].endswith('@' + FREE)) if c['id'] in said else {} for c in cases}
    people, places = signature_shared.apart([(c['id'], c['sender']['email'], details[c['id']]) for c in cases], lambda domain: domain == FREE)
    total, other, lost = [0, 0, 0], [], []
    for case in cases:
        right, wrong, missed = score(case, people[case['id']])
        total = [a + len(b) for a, b in zip(total, (right, wrong, missed))]
        if people[case['id']] and not wanted(case['expect'])[0] and not wanted(case['expect'])[1]:
            other.append(case['id'])
        if (wrong or missed) and not args.quiet:
            print(case['id'], case.get('trap') or '', *[f'\n   WRONG {w}' for w in wrong], *[f'\n   missed {m}' for m in missed])
    if args.orgs:
        for org in json.loads(Path(args.orgs).read_text()):
            got = places.get(org['domain']) or {}
            want = {**org['expect']}
            right, wrong, missed = score({'expect': want}, {**got, 'addresses': [a for a, _ in got.get('addresses') or ()]})
            for a in want.get('addresses') or ():
                who = next((w for h, w in got.get('addresses') or () if plain(h.get('postal')) == plain(a.get('postal'))), None)
                if who is not None and a.get('seen_for'):
                    (right if set(who) == set(a['seen_for']) else wrong).append(f"seen for {sorted(a['seen_for'])} got {sorted(who)}")
            total = [a + len(b) for a, b in zip(total, (right, wrong, missed))]
            if (wrong or missed) and not args.quiet:
                print(org['domain'], *[f'\n   WRONG {w}' for w in wrong], *[f'\n   missed {m}' for m in missed])
    right, wrong, missed = total
    print(f'{len(cases)} senders, {len(ids)} signatures asked: {right} right, {wrong} wrong, {missed} missed; found {right / max(1, right + wrong + missed):.1%}, '
          f'of what is kept {right / max(1, right + wrong):.1%} right; something kept where nothing is theirs: {other or 0}')
    print(f'{1000 * took / len(cases):.2f} ms a sender by code; tokens {used}')
    if args.out:
        Path(args.out).write_text(json.dumps({'said': said, 'tokens': used}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
