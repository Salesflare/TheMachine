"""Does the program give as many tokens as the published tokenizer and the vectors of llama-server on the same weights?

    python check.py PROGRAM MODEL.tmv TOKENIZER_DIR SERVER_URL TEXTS.jsonl [how many]"""
import json
import subprocess
import sys
import urllib.request

import numpy as np
from tokenizers import Tokenizer

program, tmv, folder, url, texts, *n = sys.argv[1:]
rows = [json.loads(line) for line in open(texts)][:int(n[0]) if n else 300]
HARD = [' ', 'a', '  two  spaces ', 'tab\there\n\nand lines\n', 'emoji 👩‍👩‍👧 𝔘𝔫𝔦 \u200b x', 'ﬁ ligature Å é e\u0301', '漢字かな交じり文。' * 40, '<eos> <mask> <table> </b>',
        'x' * 1500, '\u2581mark', 'العربية עברית हिन्दी ไทย', '🇧🇪' * 30, '\x07 control', 'https://a.example/?q=1&b=%20' * 5]
texts = HARD + ['title: none | text: ' + (r['title'] + '\n' + r['body'])[:2300] for r in rows]
tok = Tokenizer.from_file(folder + '/tokenizer.json')
tok.no_padding(); tok.no_truncation()
child = subprocess.Popen([program, 'embed', tmv], stdin=subprocess.PIPE, stdout=subprocess.PIPE)


def ask(**what):
    child.stdin.write(json.dumps(what).encode() + b'\n'); child.stdin.flush()
    return json.loads(child.stdout.readline())


same, close, bad = 0, [], []
for t in texts:
    with urllib.request.urlopen(urllib.request.Request(url, json.dumps({'input': [t]}).encode(), {'Content-Type': 'application/json'})) as r:
        want = np.array(json.load(r)['data'][0]['embedding'])
    answer = ask(texts=[t], dims=768, most=2048)
    if answer['tokens'][0] == len(tok.encode(t).ids):
        same += 1
    else:
        bad.append(t[:60])
    got = np.array(answer['vectors'][0])
    close.append(float(want @ got / np.linalg.norm(want) / np.linalg.norm(got)))
print(f'as many tokens: {same} of {len(texts)}', bad[:10])
print(f'vectors: cosine lowest {min(close):.5f}, 5% {np.percentile(close, 5):.5f}, median {np.median(close):.5f}', [(texts[i][:30], round(close[i], 4)) for i in np.argsort(close)[:6]])
