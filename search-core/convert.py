"""One file for the search program from a ModernBERT embedding model as published (hotchpotch/bekko-embedding-v1-a8m,
MIT): made to be mapped, so nothing of it has to be read into memory before the first message.

    python convert.py MODEL_DIR OUT.tmv        # needs numpy and safetensors; MODEL_DIR has model.safetensors, tokenizer.json, config.json

Layout (little-endian, every section at a multiple of 64 bytes):
  0      'TMV1', then u32 length of a JSON header; the header names each section {name: [offset, bytes]} and the sizes
  chars  sorted (u32 code point, u32 token)           byte tokens 'bytes': 256 u32
  heads  u32 per token + 1: where its merges start    pairs   u64 each: right token << 40 | rank << 18 | merged token
  added  JSON list of [text, token, lstrip]
  table  the word table at 8 bits: vocab * hidden i8, with 'steps' f32 per row
  l{i}.{wqkv,wo,wi,mo}  f16, in panels of 24 outputs: for each panel, for each input, 24 values
  norms  f32: embeddings.norm, then per layer attn_norm (ones for the first), mlp_norm, then final_norm"""
import json
import struct
import sys
from pathlib import Path

import numpy as np

PANEL = 24


def tensors(path):
    """safetensors without torch: BF16 widened by hand."""
    raw = np.memmap(path, np.uint8, 'r')
    size = struct.unpack('<Q', raw[:8].tobytes())[0]
    for name, t in json.loads(raw[8:8 + size].tobytes()).items():
        if name == '__metadata__':
            continue
        a, b = (8 + size + x for x in t['data_offsets'])
        data = raw[a:b]
        if t['dtype'] == 'BF16':
            data = (data.view(np.uint16).astype(np.uint32) << 16).view(np.float32)
        else:
            data = data.view({'F32': np.float32, 'F16': np.float16}[t['dtype']]).astype(np.float32)
        yield name, data.reshape(t['shape'])


def panels(w):
    """[outputs, inputs] to panels of PANEL outputs."""
    out, inp = w.shape
    assert out % PANEL == 0, w.shape
    return w.reshape(out // PANEL, PANEL, inp).transpose(0, 2, 1).astype(np.float16)


def main():
    folder, target = Path(sys.argv[1]), sys.argv[2]
    config, tok = json.loads((folder / 'config.json').read_text()), json.loads((folder / 'tokenizer.json').read_text())
    t = dict(tensors(folder / 'model.safetensors'))
    model, vocab = tok['model'], tok['model']['vocab']
    assert model['type'] == 'BPE' and model['byte_fallback'] and tok['pre_tokenizer']['type'] == 'Metaspace'
    layers, hidden = config['num_hidden_layers'], config['hidden_size']
    sections = {}
    chars = sorted((ord(s), i) for s, i in vocab.items() if len(s) == 1)
    sections['chars'] = np.array(chars, np.uint32)
    sections['bytes'] = np.array([vocab.get(f'<0x{b:02X}>', vocab.get(chr(b), vocab['<unk>'])) for b in range(256)], np.uint32)
    pairs = []
    for rank, (a, b) in enumerate(model['merges']):
        pairs.append((vocab[a], vocab[b], rank, vocab[a + b]))
    assert len(pairs) < 1 << 22 and len(vocab) <= 1 << 18
    pairs.sort()
    heads = np.zeros(len(vocab) + 1, np.uint32)
    for a, *_ in pairs:
        heads[a + 1] += 1
    sections['heads'] = np.cumsum(heads).astype(np.uint32)
    sections['pairs'] = np.array([(b << 40) | (rank << 18) | new for _, b, rank, new in pairs], np.uint64)
    sections['added'] = np.frombuffer(json.dumps([[x['content'], x['id'], x['lstrip']] for x in tok['added_tokens']], ensure_ascii=False).encode(), np.uint8)
    table = t['embeddings.tok_embeddings.weight']
    steps = np.maximum(np.abs(table).max(1), 1e-12) / 127
    sections['table'] = np.rint(table / steps[:, None]).astype(np.int8)
    sections['steps'] = steps.astype(np.float32)
    norms = [t['embeddings.norm.weight']]
    for i in range(layers):
        sections[f'l{i}.wqkv'] = panels(t[f'layers.{i}.attn.Wqkv.weight'])
        sections[f'l{i}.wo'] = panels(t[f'layers.{i}.attn.Wo.weight'])
        sections[f'l{i}.wi'] = panels(t[f'layers.{i}.mlp.Wi.weight'])
        sections[f'l{i}.mo'] = panels(t[f'layers.{i}.mlp.Wo.weight'])
        norms += [t.get(f'layers.{i}.attn_norm.weight', np.ones(hidden, np.float32)), t[f'layers.{i}.mlp_norm.weight']]
    sections['norms'] = np.stack(norms + [t['final_norm.weight']]).astype(np.float32)
    header = {'name': folder.name, 'layers': layers, 'hidden': hidden, 'heads': config['num_attention_heads'], 'inner': config['intermediate_size'],
              'vocab': len(vocab), 'theta': config['global_rope_theta'], 'local_theta': config['local_rope_theta'], 'window': config['local_attention'] // 2,
              'every': config['global_attn_every_n_layers'], 'eps': config['norm_eps'], 'bos': config['bos_token_id'], 'eos': config['eos_token_id'], 'sections': {}}
    room = 4096 + 128 * len(sections)
    at = room
    for name, data in sections.items():
        header['sections'][name] = [at, data.nbytes]
        at = -(-(at + data.nbytes) // 64) * 64
    head = json.dumps(header).encode()
    assert 8 + len(head) <= room
    with open(target, 'wb') as f:
        f.write(b'TMV1' + struct.pack('<I', len(head)) + head)
        for name, data in sections.items():
            f.seek(header['sections'][name][0]); f.write(data.tobytes())
        f.truncate(at)
    print(target, at, 'bytes')


main()
