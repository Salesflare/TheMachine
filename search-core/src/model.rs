//! A ModernBERT encoder (4 layers for bekko a8m), one text at a time at its own length: no padding, no batch, and the
//! memory of one text. Its result is the mean over the tokens, normalized, cut to the size asked and normalized again.
use crate::file::ModelFile;
use crate::math::{dot, exp, gelu, kind, product, Kind};

pub struct Model<'a> {
    kind: Kind,
    layers: usize,
    hidden: usize,
    heads: usize,
    inner: usize,
    window: usize,
    every: usize,
    eps: f32,
    theta: [f32; 2], // global, local
    table: &'a [i8],
    steps: &'a [f32],
    norms: &'a [f32],
    weights: Vec<[&'a [u16]; 4]>,
}

#[derive(Default)]
pub struct Room {
    pub x: Vec<f32>,
    pub y: Vec<f32>,
    pub a: Vec<f32>,
    pub b: Vec<f32>,
    pub c: Vec<f32>,
}

impl<'a> Model<'a> {
    pub fn new(file: &'a ModelFile) -> Self {
        let layers = file.number("layers");
        Model {
            kind: kind(), layers, hidden: file.number("hidden"), heads: file.number("heads"), inner: file.number("inner"),
            window: file.number("window"), every: file.number("every"), eps: file.header["eps"].as_f64().unwrap_or(1e-5) as f32,
            theta: [file.header["theta"].as_f64().unwrap_or(1e4) as f32, file.header["local_theta"].as_f64().unwrap_or(1e4) as f32],
            table: file.slice("table"), steps: file.slice("steps"), norms: file.slice("norms"),
            weights: (0..layers).map(|i| ["wqkv", "wo", "wi", "mo"].map(|n| file.slice(&format!("l{i}.{n}")))).collect(),
        }
    }

    pub fn embed(&self, tokens: &[u32], dims: usize, room: &mut Room) -> Vec<f32> {
        match self.kind {
            #[cfg(target_arch = "x86_64")]
            // Safety: the features were detected (kind)
            Kind::Avx2 => unsafe { self.embed_avx2(tokens, dims, room) },
            _ => self.run(tokens, dims, room),
        }
    }

    #[cfg(target_arch = "x86_64")]
    #[target_feature(enable = "avx2,fma")]
    unsafe fn embed_avx2(&self, tokens: &[u32], dims: usize, room: &mut Room) -> Vec<f32> {
        self.run(tokens, dims, room)
    }

    #[inline(always)]
    fn norm(&self, at: usize, x: &[f32], out: &mut Vec<f32>) {
        let scale = &self.norms[at * self.hidden..(at + 1) * self.hidden];
        out.clear();
        out.resize(x.len(), 0.0);
        for (row, to) in x.chunks_exact(self.hidden).zip(out.chunks_exact_mut(self.hidden)) {
            let mean = row.iter().sum::<f32>() / self.hidden as f32;
            let spread = row.iter().map(|v| (v - mean) * (v - mean)).sum::<f32>() / self.hidden as f32;
            let by = 1.0 / (spread + self.eps).sqrt();
            for i in 0..self.hidden {
                to[i] = (row[i] - mean) * by * scale[i];
            }
        }
    }

    #[inline(always)]
    fn run(&self, tokens: &[u32], dims: usize, room: &mut Room) -> Vec<f32> {
        let (n, h) = (tokens.len(), self.hidden);
        let Room { x, y, a, b, c } = room;
        y.clear();
        for &t in tokens {
            let step = self.steps[t as usize];
            y.extend(self.table[t as usize * h..(t as usize + 1) * h].iter().map(|&v| v as f32 * step));
        }
        self.norm(0, y, x);
        for l in 0..self.layers {
            let [wqkv, wo, wi, mo] = self.weights[l];
            let source = if l == 0 { &*x } else { self.norm(1 + 2 * l, x, y); &*y };
            product(self.kind, source, h, wqkv, 3 * h, a);
            self.attend(a, n, l % self.every == 0, b);
            product(self.kind, b, h, wo, h, c);
            x.iter_mut().zip(c.iter()).for_each(|(x, c)| *x += c);
            self.norm(2 + 2 * l, x, y);
            product(self.kind, y, h, wi, 2 * self.inner, a);
            b.clear();
            for row in a.chunks_exact(2 * self.inner) {
                let (value, gate) = row.split_at(self.inner);
                b.extend(value.iter().zip(gate).map(|(v, g)| gelu(*v) * g));
            }
            product(self.kind, b, self.inner, mo, h, c);
            x.iter_mut().zip(c.iter()).for_each(|(x, c)| *x += c);
        }
        self.norm(2 * self.layers + 1, x, y);
        let mut out = vec![0f32; h];
        for row in y.chunks_exact(h) {
            out.iter_mut().zip(row).for_each(|(o, v)| *o += v);
        }
        out.truncate(dims.clamp(1, h));
        let size = dot(&out, &out).sqrt().max(1e-12);
        out.iter_mut().for_each(|v| *v /= size);
        out
    }

    /// Attention over all tokens, or over those within `window` places.
    #[inline(always)]
    fn attend(&self, qkv: &mut [f32], n: usize, all: bool, out: &mut Vec<f32>) {
        let (h, d) = (self.hidden, self.hidden / self.heads);
        let half = d / 2;
        let theta = self.theta[!all as usize];
        let turns: Vec<f32> = (0..half).map(|i| theta.powf(-(2.0 * i as f32) / d as f32)).collect();
        for (at, row) in qkv.chunks_exact_mut(3 * h).enumerate() {
            let turn: Vec<(f32, f32)> = turns.iter().map(|t| (at as f32 * t).sin_cos()).collect();
            for part in row[..2 * h].chunks_exact_mut(d) {
                let (one, two) = part.split_at_mut(half);
                for i in 0..half {
                    let (u, v, (s, c)) = (one[i], two[i], turn[i]);
                    one[i] = u * c - v * s;
                    two[i] = v * c + u * s;
                }
            }
        }
        out.clear();
        out.resize(n * h, 0.0);
        let scale = 1.0 / (d as f32).sqrt();
        let mut scores = vec![0f32; n];
        for head in 0..self.heads {
            // one head's keys and values next to each other, so the loops below read straight on
            let (mut keys, mut values) = (Vec::with_capacity(n * d), Vec::with_capacity(n * d));
            for row in qkv.chunks_exact(3 * h) {
                keys.extend_from_slice(&row[h + head * d..h + (head + 1) * d]);
                values.extend_from_slice(&row[2 * h + head * d..2 * h + (head + 1) * d]);
            }
            for i in 0..n {
                let (low, high) = if all { (0, n) } else { (i.saturating_sub(self.window), (i + self.window + 1).min(n)) };
                let query = &qkv[i * 3 * h + head * d..i * 3 * h + (head + 1) * d];
                let part = &mut scores[low..high];
                let mut top = f32::MIN;
                for (s, key) in part.iter_mut().zip(keys[low * d..high * d].chunks_exact(d)) {
                    *s = dot(query, key) * scale;
                    top = top.max(*s);
                }
                let mut sum = 0.0;
                for s in part.iter_mut() {
                    *s = exp(*s - top);
                }
                for s in part.iter() {
                    sum += *s;
                }
                let to = &mut out[i * h + head * d..i * h + (head + 1) * d];
                for (s, value) in part.iter().zip(values[low * d..high * d].chunks_exact(d)) {
                    let s = *s / sum;
                    for k in 0..d {
                        to[k] += s * value[k];
                    }
                }
            }
        }
    }
}
