//! The model file this program maps, made from the published one: `embeddinggemma-300M-qat-Q4_0.gguf` of
//! ggml-org/embeddinggemma-300M-qat-q4_0-GGUF, Google's EmbeddingGemma 300M with the 4 bits it was trained for. Nothing
//! is computed anew: the 4-bit weights stay as published and only lie in another order (four.rs), the word table goes
//! from 8 bits with a step per 32 numbers to 8 bits with a step per word, and the tokenizer's merges become tables
//! (token.rs). The same input gives the same bytes on every computer, so the app can check the result by its sum.
//!
//! The file (little-endian, every section at a multiple of 64 bytes):
//!   0      'TMV1', then the u32 length of a JSON header with the sizes and each section {name: [offset, bytes]}
//!   chars  sorted (u32 code point, u32 token)           bytes  u32 token per byte, for what has no token of its own
//!   heads  u32 per token + 1: where its merges start    pairs  u64 each: right token << 40 | rank << 18 | merged token
//!   added  JSON list of [text, token, false]: found in a text before any merge
//!   table  words * 768 i8, with `steps` f32 per word     l{i}.* the layers' weights     norms f32, as the layers use them
use std::collections::HashMap;
use std::fmt::Write as _;
use std::io::{BufWriter, Seek, SeekFrom, Write};

use crate::math::wide;

const LAYERS: usize = 24;
const HIDDEN: usize = 768;
const WORDS: usize = 262_144;
const PLAIN: i32 = 1; // the tokenizer's own kinds of token
const CONTROL: i32 = 3;
const SPECIAL: i32 = 4;
type Pair = (u32, u32, u64, u32); // left, right, rank, merged

/// Reads the published file, never past its end.
struct Bytes<'a>(&'a [u8]);

impl<'a> Bytes<'a> {
    fn take(&mut self, n: u64) -> Result<&'a [u8], String> {
        let n = usize::try_from(n).ok().filter(|n| *n <= self.0.len()).ok_or("the model file is cut short")?;
        let (taken, rest) = self.0.split_at(n);
        self.0 = rest;
        Ok(taken)
    }
    fn u32(&mut self) -> Result<u32, String> {
        Ok(u32::from_le_bytes(self.take(4)?.try_into().unwrap()))
    }
    fn u64(&mut self) -> Result<u64, String> {
        Ok(u64::from_le_bytes(self.take(8)?.try_into().unwrap()))
    }
    fn text(&mut self) -> Result<&'a str, String> {
        let n = self.u64()?;
        std::str::from_utf8(self.take(n)?).map_err(|e| e.to_string())
    }
    /// A value of this kind, passed by.
    fn skip(&mut self, kind: u32) -> Result<(), String> {
        match kind {
            0 | 1 | 7 => self.take(1).map(|_| ()),
            2 | 3 => self.take(2).map(|_| ()),
            4..=6 => self.take(4).map(|_| ()),
            10..=12 => self.take(8).map(|_| ()),
            8 => self.text().map(|_| ()),
            9 => {
                let (of, n) = (self.u32()?, self.u64()?);
                if of == 9 {
                    return Err("a list of lists".into());
                }
                (0..n).try_for_each(|_| self.skip(of))
            }
            _ => Err(format!("a value of kind {kind}")),
        }
    }
}

struct Published<'a> {
    words: Vec<String>,
    kinds: Vec<i32>,
    tensors: HashMap<&'a str, (u32, u64)>, // kind, offset
    data: &'a [u8],
}

impl<'a> Published<'a> {
    fn read(all: &'a [u8]) -> Result<Self, String> {
        let mut at = Bytes(all);
        if at.take(4)? != b"GGUF" || at.u32()? != 3 {
            return Err("not a GGUF file".into());
        }
        let (tensors, values) = (at.u64()?, at.u64()?);
        let (mut words, mut kinds, mut shape) = (Vec::new(), Vec::new(), "");
        for _ in 0..values {
            let (name, kind) = (at.text()?, at.u32()?);
            match name {
                "general.architecture" if kind == 8 => shape = at.text()?,
                "tokenizer.ggml.tokens" | "tokenizer.ggml.token_type" if kind == 9 => {
                    let (of, n) = (at.u32()?, at.u64()?);
                    match of {
                        8 => words = (0..n).map(|_| at.text().map(str::to_string)).collect::<Result<_, _>>()?,
                        5 => kinds = (0..n).map(|_| at.u32().map(|v| v as i32)).collect::<Result<_, _>>()?,
                        _ => return Err(format!("{name} of kind {of}")),
                    }
                }
                _ => at.skip(kind)?,
            }
        }
        if shape != "gemma-embedding" || words.len() != WORDS || kinds.len() != WORDS {
            return Err("not EmbeddingGemma".into());
        }
        // runs of spaces are written as spaces there, and as the model's mark everywhere else
        for (word, _) in words.iter_mut().zip(&kinds).filter(|(_, kind)| **kind == SPECIAL) {
            *word = word.replace(' ', "\u{2581}");
        }
        let mut found = HashMap::new();
        for _ in 0..tensors {
            let name = at.text()?;
            for _ in 0..at.u32()? {
                at.u64()?;
            }
            found.insert(name, (at.u32()?, at.u64()?));
        }
        let start = (all.len() - at.0.len()).next_multiple_of(32);
        Ok(Published { words, kinds, tensors: found, data: all.get(start..).ok_or("the model file is cut short")? })
    }

    /// One tensor's bytes, when it is of this kind (0: f32, 2: 4 bits, 8: 8 bits) and size.
    fn tensor(&self, name: &str, kind: u32, size: usize) -> Result<&'a [u8], String> {
        let &(is, at) = self.tensors.get(name).ok_or_else(|| format!("no {name}"))?;
        if is != kind {
            return Err(format!("{name} of kind {is}"));
        }
        usize::try_from(at).ok().and_then(|at| self.data.get(at..at.checked_add(size)?)).ok_or_else(|| format!("{name} is cut short"))
    }

    /// Tensors with the same inputs, their outputs one after another, as four.rs reads them.
    fn four(&self, layer: usize, names: &[(&str, usize)], inputs: usize) -> Result<Vec<u8>, String> {
        let row = inputs / 32 * 18; // per 32 numbers: a step (f16), then 16 bytes
        let mut all = Vec::new();
        for (name, outputs) in names {
            all.extend_from_slice(self.tensor(&format!("blk.{layer}.{name}.weight"), 2, outputs * row)?);
        }
        let mut out = Vec::with_capacity(all.len());
        for panel in all.chunks_exact(8 * row) {
            for part in (0..row).step_by(18) {
                for output in 0..8 {
                    out.extend_from_slice(&panel[output * row + part..][..2]);
                }
                for group in 0..4 {
                    for output in 0..8 {
                        // input i low, input i + 16 high, counted from -8 there and signed here
                        out.extend(panel[output * row + part + 2 + group * 4..][..4].iter().map(|b| b ^ 0x88));
                    }
                }
            }
        }
        Ok(out)
    }
}

/// The merges, first to last. The published file has the tokens but not the merges' order (its scores are empty). It is the
/// tokenizer's own: runs of one white space first, longest first, and among them the first ordinary token, which has the
/// same score there; then by token, each in its longest left part first.
fn merges(words: &[String], kinds: &[i32]) -> Vec<Pair> {
    let tokens: HashMap<&str, u32> = words.iter().enumerate().map(|(n, w)| (w.as_str(), n as u32)).collect();
    let mut found = Vec::new(); // (plain, by, by, by), left, right, merged
    let mut top = None; // the first ordinary token made of others
    for (n, word) in words.iter().enumerate() {
        let size = word.chars().count() as i64;
        for (left, (cut, _)) in word.char_indices().enumerate().skip(1) {
            if let (Some(&a), Some(&b)) = (tokens.get(&word[..cut]), tokens.get(&word[cut..])) {
                let (left, id) = (left as i64, n as i64);
                let order = if kinds[n] == PLAIN && *top.get_or_insert(n) != n { (1, id, -left, 0) } else { (0, -left, left - size, id) };
                found.push((order, a, b, n as u32));
            }
        }
    }
    found.sort_unstable();
    found.into_iter().enumerate().map(|(rank, (_, a, b, new))| (a, b, rank as u64, new)).collect()
}

fn le<const N: usize, T>(values: impl IntoIterator<Item = T>, bytes: impl Fn(T) -> [u8; N]) -> Vec<u8> {
    values.into_iter().flat_map(bytes).collect()
}

fn tokenizer(from: &Published) -> Result<Vec<(String, Vec<u8>)>, String> {
    let mut chars: Vec<(u32, u32)> = from.words.iter().enumerate().filter_map(|(n, word)| {
        let mut chars = word.chars();
        chars.next().filter(|_| chars.next().is_none()).map(|c| (c as u32, n as u32))
    }).collect();
    chars.sort_unstable();
    let named: HashMap<&str, u32> = from.words.iter().enumerate().map(|(n, w)| (w.as_str(), n as u32)).collect();
    let bytes = (0..256).map(|b| named.get(format!("<0x{b:02X}>").as_str()).copied().ok_or("a byte without a token")).collect::<Result<Vec<_>, _>>()?;
    let mut pairs = merges(&from.words, &from.kinds);
    if pairs.len() >= 1 << 22 {
        return Err("too many merges".into());
    }
    pairs.sort_unstable();
    let mut heads = vec![0u32; WORDS + 1];
    pairs.iter().for_each(|p| heads[p.0 as usize + 1] += 1);
    (0..WORDS).for_each(|n| heads[n + 1] += heads[n]);
    let mut added: Vec<String> = Vec::new();
    for (n, word) in from.words.iter().enumerate().filter(|(n, _)| matches!(from.kinds[*n], CONTROL | SPECIAL)) {
        added.push(format!("[{}, {n}, false]", serde_json::to_string(word).map_err(|e| e.to_string())?));
    }
    added.push(format!("[\"<image_soft_token>\", {WORDS}, false]")); // the tokenizer's own list ends with it; the model has no such word
    Ok(vec![
        ("chars".into(), le(chars.iter().flat_map(|c| [c.0, c.1]), u32::to_le_bytes)),
        ("bytes".into(), le(bytes, u32::to_le_bytes)),
        ("heads".into(), le(heads, u32::to_le_bytes)),
        ("pairs".into(), le(pairs.iter().map(|&(_, b, rank, new)| (b as u64) << 40 | rank << 18 | new as u64), u64::to_le_bytes)),
        ("added".into(), format!("[{}]", added.join(", ")).into_bytes()),
    ])
}

/// The word table with one step per word: gives the values a word at a time, and returns the steps.
fn table(from: &Published, mut put: impl FnMut(&[u8]) -> Result<(), String>) -> Result<Vec<u8>, String> {
    const ROW: usize = HIDDEN / 32 * 34; // per 32 numbers: a step (f16), then 32 bytes
    let (mut row, mut values, mut steps) = ([0f32; HIDDEN], [0u8; HIDDEN], Vec::with_capacity(WORDS * 4));
    for word in from.tensor("token_embd.weight", 8, WORDS * ROW)?.chunks_exact(ROW) {
        for (part, to) in word.chunks_exact(34).zip(row.chunks_exact_mut(32)) {
            let step = wide(u16::from_le_bytes([part[0], part[1]]));
            to.iter_mut().zip(&part[2..]).for_each(|(v, b)| *v = step * (*b as i8) as f32);
        }
        let step = row.iter().fold(0f32, |top, v| top.max(v.abs())).max(1e-12) / 127.0;
        values.iter_mut().zip(&row).for_each(|(b, v)| *b = (v / step).round_ties_even() as i8 as u8);
        put(&values)?;
        steps.extend(step.to_le_bytes());
    }
    Ok(steps)
}

pub fn convert(from: &str, to: &str) -> Result<(), String> {
    let file = std::fs::File::open(from).map_err(|e| format!("{from}: {e}"))?;
    // Safety: the app checked this file by its sum and nothing writes to it
    let map = unsafe { memmap2::Mmap::map(&file) }.map_err(|e| e.to_string())?;
    let from = Published::read(&map)?;
    let part = format!("{to}.part");
    write(&from, &part).and_then(|_| std::fs::rename(&part, to).map_err(|e| e.to_string())).inspect_err(|_| {
        let _ = std::fs::remove_file(&part); // a full disk leaves nothing behind
    })
}

/// The file while it is written, one section after another.
struct Sections {
    out: BufWriter<std::fs::File>,
    at: usize,
    list: String,
}

impl Sections {
    /// Where the next section goes; its bytes follow.
    fn begin(&mut self, name: &str, size: usize) -> Result<(), String> {
        let _ = write!(self.list, "{}\"{name}\": [{}, {size}]", if self.list.is_empty() { "" } else { ", " }, self.at);
        self.out.seek(SeekFrom::Start(self.at as u64)).map_err(|e| e.to_string())?;
        self.at = (self.at + size).next_multiple_of(64);
        Ok(())
    }
    fn add(&mut self, name: &str, data: &[u8]) -> Result<(), String> {
        self.begin(name, data.len())?;
        self.out.write_all(data).map_err(|e| e.to_string())
    }
}

fn write(from: &Published, to: &str) -> Result<(), String> {
    let names = ["chars", "bytes", "heads", "pairs", "added", "table", "steps"].len() + 4 * LAYERS + 1;
    let start = 4096 + 128 * names;
    let mut out = Sections { out: BufWriter::new(std::fs::File::create(to).map_err(|e| format!("{to}: {e}"))?), at: start, list: String::new() };
    for (name, data) in tokenizer(from)? {
        out.add(&name, &data)?;
    }
    out.begin("table", WORDS * HIDDEN)?;
    let steps = table(from, |word| out.out.write_all(word).map_err(|e| e.to_string()))?;
    out.add("steps", &steps)?;
    let mut norms = Vec::new();
    for i in 0..LAYERS {
        out.add(&format!("l{i}.qkv"), &from.four(i, &[("attn_q", 768), ("attn_k", 256), ("attn_v", 256)], HIDDEN)?)?;
        out.add(&format!("l{i}.o"), &from.four(i, &[("attn_output", 768)], HIDDEN)?)?;
        out.add(&format!("l{i}.gu"), &from.four(i, &[("ffn_gate", 1152), ("ffn_up", 1152)], HIDDEN)?)?;
        out.add(&format!("l{i}.down"), &from.four(i, &[("ffn_down", 768)], 1152)?)?;
        for (name, size) in [("attn_norm", 768), ("attn_q_norm", 256), ("attn_k_norm", 256), ("post_attention_norm", 768), ("ffn_norm", 768), ("post_ffw_norm", 768)] {
            norms.extend_from_slice(from.tensor(&format!("blk.{i}.{name}.weight"), 0, size * 4)?);
        }
    }
    norms.extend_from_slice(from.tensor("output_norm.weight", 0, HIDDEN * 4)?);
    out.add("norms", &norms)?;
    let Sections { mut out, at, list } = out;
    let head = format!("{{\"name\": \"embeddinggemma-300m-q4\", \"shape\": \"gemma\", \"whole\": true, \"layers\": {LAYERS}, \"hidden\": {HIDDEN}, \"heads\": 3, \"head\": 256, \"inner\": 1152, \
                        \"theta\": 1000000.0, \"local_theta\": 10000.0, \"window\": 256, \"every\": 6, \"eps\": 1e-06, \"bos\": 2, \"eos\": 1, \"sections\": {{{list}}}}}");
    if 8 + head.len() > start {
        return Err("the header is too long".into());
    }
    out.seek(SeekFrom::Start(0)).and_then(|_| out.write_all(b"TMV1")).and_then(|_| out.write_all(&(head.len() as u32).to_le_bytes()))
        .and_then(|_| out.write_all(head.as_bytes())).and_then(|_| out.flush()).map_err(|e| e.to_string())?;
    let file = out.into_inner().map_err(|e| e.to_string())?;
    file.set_len(at as u64).and_then(|_| file.sync_all()).map_err(|e| e.to_string())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn merges_in_the_tokenizers_order() {
        let words: Vec<String> = ["a", "b", " ", "  ", "   ", "ab", "aba", "abab"].map(String::from).into();
        let kinds = [PLAIN, PLAIN, PLAIN, SPECIAL, SPECIAL, PLAIN, PLAIN, PLAIN];
        let order: Vec<(u32, u32, u32)> = merges(&words, &kinds).iter().map(|p| (p.0, p.1, p.3)).collect();
        // three spaces in both ways, the longer left part first; two spaces and the first ordinary token; then by token
        assert_eq!(order, [(3, 2, 4), (2, 3, 4), (2, 2, 3), (0, 1, 5), (5, 0, 6), (6, 1, 7), (5, 5, 7)]);
    }

    #[test]
    fn a_wrong_or_cut_file_is_refused() {
        assert!(Published::read(b"GGUF").is_err());
        assert!(Published::read(b"TMV1\x03\0\0\0").is_err());
        let mut long = b"GGUF\x03\0\0\0".to_vec();
        long.extend([0; 8]);
        long.extend([255; 8]); // values without end
        long.extend([255; 8]); // a name without end
        assert!(Published::read(&long).is_err());
    }
}
