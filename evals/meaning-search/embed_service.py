"""The set's vectors from an AI service (made-up text only), without numpy: DIR/NAME.f32, and how many tokens it took.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 embed_service.py DIR NAME text-embedding-3-small 384
    python embed_service.py DIR NAME --pack 384      # then, with numpy: DIR/vec-NAME.npz"""
import array
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


def main():
    folder, name, model, dims = Path(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4])
    messages = [json.loads(line) for line in open(folder / 'messages.jsonl')]
    questions = [json.loads(line) for line in open(folder / 'questions.jsonl')]
    if model == '--pack':
        import numpy as np
        v = np.fromfile(folder / f'{name}.f32', np.float32).reshape(-1, dims)
        if len(v) != len(messages) + len(questions):
            raise SystemExit(f'{name}.f32 has {len(v)} vectors for {len(messages)} messages and {len(questions)} questions')
        np.savez_compressed(folder / f'vec-{name}.npz', docs=v[:len(messages)], asks=v[len(messages):])
        return
    flat = lambda s, n: re.sub(r'\s+', ' ', s).strip()[:n]
    texts = [flat(m['title'], 300) + '\n' + flat(m['body'], 2000) for m in messages] + [q.get('text') or 'none' for q in questions]
    out, used, waits = array.array('f'), 0, []
    for at in range(0, len(texts), 96):
        body = json.dumps({'model': model, 'input': texts[at:at + 96], 'dimensions': dims}).encode()
        for attempt in range(8):
            request = urllib.request.Request(os.environ['OPENAI_BASE_URL'] + '/embeddings', body, {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
            begin = time.perf_counter()
            try:
                data = json.load(urllib.request.urlopen(request, timeout=120))
                break
            except urllib.error.HTTPError as error:
                if error.code not in (429, 500, 502, 503, 504):
                    raise
            except OSError:
                pass
            time.sleep(3 * 2 ** attempt)
        else:
            sys.exit('no answer')
        waits.append(time.perf_counter() - begin); used += data['usage']['total_tokens']
        for item in sorted(data['data'], key=lambda d: d['index']):
            out.extend(item['embedding'])
    (folder / f'{name}.f32').write_bytes(out.tobytes())
    print(f'{len(texts)} texts, {used} tokens, median {sorted(waits)[len(waits) // 2]:.2f} s for 96')


main()
