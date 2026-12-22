"""One file for the search program from a published embedding model: made to be mapped, so nothing of it has to be read
into memory before the first message.

    python convert.py MODEL_DIR OUT.tmv              # a ModernBERT (hotchpotch/bekko-embedding-v1-a8m, MIT): model.safetensors
    python convert.py MODEL_DIR OUT.tmv MODEL.gguf   # EmbeddingGemma: ggml-org's Q4_0 of Google's own 4-bit training; needs gguf

MODEL_DIR has tokenizer.json and config.json. Layout (little-endian, every section at a multiple of 64 bytes):
  0      'TMV1', then u32 length of a JSON header; the header names each section {name: [offset, bytes]} and the sizes
  chars  sorted (u32 code point, u32 token)           byte tokens 'bytes': 256 u32
  heads  u32 per token + 1: where its merges start    pairs   u64 each: right token << 40 | rank << 18 | merged token
  added  JSON list of [text, token, lstrip]
  table  the word table at 8 bits: vocab * hidden i8, with 'steps' f32 per row
  norms  f32, in the order the layers use them
  l{i}.* the layers' weights, in the order their loops read them (math.rs: f16, four.rs: 4 bits)"""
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


def tokens(tok):
    """The tokenizer's sections (token.rs)."""
    model, vocab, sections = tok['model'], tok['model']['vocab'], {}
    assert model['type'] == 'BPE' and model['byte_fallback']
    sections['chars'] = np.array(sorted((ord(s), i) for s, i in vocab.items() if len(s) == 1), np.uint32)
    sections['bytes'] = np.array([vocab.get(f'<0x{b:02X}>', vocab.get(chr(b), vocab['<unk>'])) for b in range(256)], np.uint32)
    pairs = [(vocab[a], vocab[b], rank, vocab[a + b]) for rank, (a, b) in enumerate(model['merges'])]
    assert len(pairs) < 1 << 22 and len(vocab) <= 1 << 18
    pairs.sort()
    heads = np.zeros(len(vocab) + 1, np.uint32)
    for a, *_ in pairs:
        heads[a + 1] += 1
    sections['heads'] = np.cumsum(heads).astype(np.uint32)
    sections['pairs'] = np.array([(b << 40) | (rank << 18) | new for _, b, rank, new in pairs], np.uint64)
    sections['added'] = np.frombuffer(json.dumps([[x['content'], x['id'], x['lstrip']] for x in tok['added_tokens']], ensure_ascii=False).encode(), np.uint8)
    return sections


def rows8(table):
    """The word table at 8 bits, a step per row."""
    steps = np.maximum(np.abs(table).max(1), 1e-12) / 127
    return {'table': np.rint(table / steps[:, None]).astype(np.int8), 'steps': steps.astype(np.float32)}


def write(target, header, sections):
    at = room = 4096 + 128 * len(sections)
    header['sections'] = {}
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


def bert(folder, target, config, tok):
    t = dict(tensors(folder / 'model.safetensors'))
    assert tok['pre_tokenizer']['type'] == 'Metaspace'
    layers, hidden = config['num_hidden_layers'], config['hidden_size']
    sections = {**tokens(tok), **rows8(t['embeddings.tok_embeddings.weight'])}
    norms = [t['embeddings.norm.weight']]
    for i in range(layers):
        sections[f'l{i}.wqkv'] = panels(t[f'layers.{i}.attn.Wqkv.weight'])
        sections[f'l{i}.wo'] = panels(t[f'layers.{i}.attn.Wo.weight'])
        sections[f'l{i}.wi'] = panels(t[f'layers.{i}.mlp.Wi.weight'])
        sections[f'l{i}.mo'] = panels(t[f'layers.{i}.mlp.Wo.weight'])
        norms += [t.get(f'layers.{i}.attn_norm.weight', np.ones(hidden, np.float32)), t[f'layers.{i}.mlp_norm.weight']]
    sections['norms'] = np.stack(norms + [t['final_norm.weight']]).astype(np.float32)
    write(target, {'name': folder.name, 'layers': layers, 'hidden': hidden, 'heads': config['num_attention_heads'], 'inner': config['intermediate_size'],
                   'theta': config['global_rope_theta'], 'local_theta': config['local_rope_theta'], 'window': config['local_attention'] // 2,
                   'every': config['global_attn_every_n_layers'], 'eps': config['norm_eps'], 'bos': config['bos_token_id'], 'eos': config['eos_token_id']}, sections)


def four(*tensors):
    """GGUF Q4_0 tensors with the same inputs, their outputs one after another, as four.rs reads them. The numbers stay as published."""
    raw = np.concatenate([np.asarray(t.data).reshape(int(t.shape[1]), -1, 18) for t in tensors])  # outputs, parts, step + 16 bytes
    outputs, parts, _ = raw.shape
    assert outputs % 8 == 0 and all(t.tensor_type.name == 'Q4_0' for t in tensors)
    panel = raw.reshape(outputs // 8, 8, parts, 18).transpose(0, 2, 1, 3)
    steps = panel[..., :2].reshape(outputs // 8, parts, 16)
    # 16 bytes a part: input i low, input i + 16 high, counted from -8; by 4 inputs, then by output
    values = (panel[..., 2:] ^ 0x88).reshape(outputs // 8, parts, 8, 4, 4).transpose(0, 1, 3, 2, 4).reshape(outputs // 8, parts, 128)
    return np.concatenate([steps, values], 2)


def gemma(folder, target, config, tok, path):
    from gguf import GGUFReader
    from gguf.quants import dequantize
    t = {x.name: x for x in GGUFReader(path).tensors}
    plain = lambda name: dequantize(t[name].data, t[name].tensor_type).astype(np.float32)
    layers, sections = config['num_hidden_layers'], {**tokens(tok), **rows8(plain('token_embd.weight'))}
    norms = []
    for i in range(layers):
        part = lambda *names: four(*(t[f'blk.{i}.{n}.weight'] for n in names))
        sections |= {f'l{i}.qkv': part('attn_q', 'attn_k', 'attn_v'), f'l{i}.o': part('attn_output'), f'l{i}.gu': part('ffn_gate', 'ffn_up'), f'l{i}.down': part('ffn_down')}
        norms += [plain(f'blk.{i}.{n}.weight') for n in ('attn_norm', 'attn_q_norm', 'attn_k_norm', 'post_attention_norm', 'ffn_norm', 'post_ffw_norm')]
    sections['norms'] = np.concatenate([*norms, plain('output_norm.weight')])
    write(target, {'name': 'embeddinggemma-300m-q4', 'shape': 'gemma', 'whole': True, 'layers': layers, 'hidden': config['hidden_size'], 'heads': config['num_attention_heads'],
                   'head': config['head_dim'], 'inner': config['intermediate_size'], 'theta': config['rope_theta'], 'local_theta': config['rope_local_base_freq'],
                   'window': config['sliding_window'] // 2, 'every': config['_sliding_window_pattern'], 'eps': config['rms_norm_eps'],
                   'bos': config['bos_token_id'], 'eos': config['eos_token_id']}, sections)


folder, target, *more = Path(sys.argv[1]), *sys.argv[2:]
read = lambda name: json.loads((folder / name).read_text())
(gemma if more else bert)(folder, target, read('config.json'), read('tokenizer.json'), *more)
