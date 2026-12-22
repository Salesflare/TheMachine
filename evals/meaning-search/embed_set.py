"""Vectors of the set's messages and questions from one model, to DIR/vec-NAME.npz (float32, whole size, normalized).

    python embed_set.py DIR NAME onnx MODEL_DIR [mean|cls]     # needs numpy, onnxruntime, tokenizers
    python embed_set.py DIR NAME http URL MODEL                # an OpenAI-compatible server; OPENAI_API_KEY when it needs one
    python embed_set.py DIR NAME model2vec MODEL_DIR
    python embed_set.py DIR NAME program FILE MODEL_FILE       # the prototype (engine-search embed), JSON lines

The text of a message is what The Machine embeds today (embeddings.document's cuts), with each model's own prompts."""
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import numpy as np

PROMPTS = {  # query, document
    'gemma': (lambda t: 'task: search result | query: ' + t, lambda t, b: f'title: {t or "none"} | text: {b}'),
    'e5s': (lambda t: 'query: ' + t, lambda t, b: f'passage: {t}\n{b}'),
}
PLAIN = (lambda t: t, lambda t, b: f'{t}\n{b}' if t else b)


def texts(folder, name):
    ask, doc = next((v for k, v in PROMPTS.items() if name.startswith(k)), PLAIN)
    flat = lambda s, n: re.sub(r'\s+', ' ', s).strip()[:n]
    messages = [json.loads(line) for line in open(folder / 'messages.jsonl')]
    questions = [json.loads(line) for line in open(folder / 'questions.jsonl')]
    return [doc(flat(m['title'], 300), flat(m['body'], 2000)) for m in messages], [ask(q['text']) if q['kind'] != 'related' else None for q in questions]


def tokenizer(model_dir, most=None):
    from tokenizers import Tokenizer
    return Tokenizer.from_str(json.dumps({**json.loads((Path(model_dir) / 'tokenizer.json').read_text()), 'padding': None, 'truncation': {'direction': 'Right', 'max_length': most, 'strategy': 'LongestFirst', 'stride': 0} if most else None}))


def onnx(model_dir, pooling='mean'):
    import onnxruntime as ort
    options = ort.SessionOptions(); options.intra_op_num_threads = 2
    session = ort.InferenceSession(str(Path(model_dir) / 'model.onnx'), options, providers=['CPUExecutionProvider'])
    tok = tokenizer(model_dir, 512)
    needs = {i.name for i in session.get_inputs()}
    print('inputs', needs, 'outputs', [o.name for o in session.get_outputs()])

    def embed(batch):
        enc = [tok.encode(t).ids for t in batch]
        n = max(map(len, enc))
        ids = np.zeros((len(enc), n), np.int64); mask = np.zeros_like(ids)
        for i, e in enumerate(enc):
            ids[i, :len(e)] = e; mask[i, :len(e)] = 1
        feed = {'input_ids': ids, 'attention_mask': mask, 'token_type_ids': np.zeros_like(ids)}
        out = session.run(None, {k: v for k, v in feed.items() if k in needs})
        hidden = next((o for o in out if o.ndim == 3), None)
        if hidden is None:
            return out[-1]
        return hidden[:, 0] if pooling == 'cls' else (hidden * mask[..., None]).sum(1) / mask.sum(1, keepdims=True)
    return embed


def http(url, model):
    def embed(batch):
        headers = {'Content-Type': 'application/json'}
        if os.environ.get('OPENAI_API_KEY') and 'azure' in url:
            headers['Authorization'] = os.environ['OPENAI_API_KEY']
        request = urllib.request.Request(url, json.dumps({'model': model, 'input': batch}).encode(), headers)
        for attempt in range(6):
            try:
                data = json.load(urllib.request.urlopen(request, timeout=600))
                return np.array([d['embedding'] for d in sorted(data['data'], key=lambda d: d['index'])], np.float32)
            except OSError as error:
                print('again', error); time.sleep(4 * 2 ** attempt)
        raise SystemExit('no answer')
    return embed


def model2vec(model_dir):
    from safetensors.numpy import load_file
    table = load_file(str(Path(model_dir) / 'model.safetensors'))
    print({k: v.shape for k, v in table.items()})
    weights = table.get('weights'); mapping = table.get('mapping'); rows = table['embeddings']
    tok = tokenizer(model_dir)

    def embed(batch):
        out = []
        for t in batch:
            ids = np.array(tok.encode(t, add_special_tokens=False).ids[:512] or [0])
            v = rows[mapping[ids] if mapping is not None else ids].astype(np.float32)
            out.append((v * weights[ids][:, None]).mean(0) if weights is not None else v.mean(0))
        return np.array(out)
    return embed


def program(file, model_file):
    child = subprocess.Popen([file, 'embed', model_file], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def embed(batch):
        child.stdin.write(json.dumps({'id': 1, 'texts': batch}).encode() + b'\n'); child.stdin.flush()
        return np.array(json.loads(child.stdout.readline())['vectors'], np.float32)
    return embed


def main():
    folder, name, kind, *rest = sys.argv[1:]
    docs, asks = texts(Path(folder), name)
    embed = {'onnx': onnx, 'http': http, 'model2vec': model2vec, 'program': program}[kind](*rest)
    size = 64 if kind == 'http' and 'azure' in rest[0] else 8

    def run(items):
        order = sorted(range(len(items)), key=lambda i: len(items[i]))  # alike lengths together: less padding
        out = [None] * len(items)
        for at in range(0, len(order), size):
            part = order[at:at + size]
            for i, v in zip(part, embed([items[i] for i in part])):
                out[i] = v
        out = np.array(out, np.float32)
        return out / np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-9)
    start = time.time(); d = run(docs); took = time.time() - start
    has = [i for i, t in enumerate(asks) if t is not None]
    q = np.zeros((len(asks), d.shape[1]), np.float32); q[has] = run([asks[i] for i in has])
    np.savez_compressed(Path(folder) / f'vec-{name}.npz', docs=d, asks=q)
    print(f'{name}: {len(docs)} messages, {d.shape[1]} numbers, {took:.0f} s, {len(docs) / took:.1f} a second')


main()
