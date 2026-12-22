"""Does the program give the published model's tokens and vectors? Against tokenizers and onnxruntime (the model's own
model.onnx: word table at 8 bits, the rest f32).

    python check_equal.py PROGRAM MODEL.tmv MODEL_DIR TEXTS.jsonl [how many]"""
import json
import subprocess
import sys

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer


def load(folder, most):
    """The tokenizer without its padding, cut at `most` tokens."""
    return Tokenizer.from_str(json.dumps({**json.load(open(folder + '/tokenizer.json')), 'padding': None, 'truncation': {'direction': 'Right', 'max_length': most, 'strategy': 'LongestFirst', 'stride': 0} if most else None}))


program, tmv, folder, texts, *n = sys.argv[1:]
rows = [json.loads(line) for line in open(texts)][:int(n[0]) if n else 400]
HARD = ['', ' ', 'a', '  two  spaces ', 'tab\there\n\nand lines\n', 'emoji 👩‍👩‍👧 𝔘𝔫𝔦 \u200b x', 'ﬁ ligature Å é e\u0301', '漢字かな交じり文。' * 40, '<eos> <mask> <table> </b>',
        'x' * 3000, '\u2581mark', 'العربية עברית हिन्दी ไทย', '🇧🇪' * 30, '\x00\x07 control', 'https://a.example/?q=1&b=%20' * 5]
texts = HARD + [(r['title'] + '\n' + r['body'])[:2300] for r in rows]
tok = load(folder, 512)
session = ort.InferenceSession(folder + '/model.onnx', providers=['CPUExecutionProvider'])
child = subprocess.Popen([program, 'embed', tmv], stdin=subprocess.PIPE, stdout=subprocess.PIPE)


def ask(**what):
    child.stdin.write(json.dumps(what).encode() + b'\n'); child.stdin.flush()
    return json.loads(child.stdout.readline())


same, close, bad = 0, [], []
whole = load(folder, 8192)
for t in texts:
    mine = ask(tokens=t)['tokens']
    if mine == whole.encode(t).ids:
        same += 1
    else:
        bad.append(t[:60])
    ids = np.array([tok.encode(t).ids])
    out = session.run(None, {'input_ids': ids, 'attention_mask': np.ones_like(ids)})
    hidden = next((o for o in out if o.ndim == 3), None)
    want = hidden[0].mean(0) if hidden is not None else out[-1][0]
    got = np.array(ask(texts=[t])['vectors'][0])
    close.append(float(want @ got / np.linalg.norm(want) / np.linalg.norm(got)))
print(f'tokens the same: {same} of {len(texts)}', bad[:10])
print(f'vectors: cosine lowest {min(close):.6f}, median {np.median(close):.6f}', [texts[i][:30] for i in np.argsort(close)[:3]])
