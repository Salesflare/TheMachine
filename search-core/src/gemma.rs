//! EmbeddingGemma (24 layers of Gemma 3, attention both ways) with 4-bit weights: the vectors the app has today, from a
//! mapped file. One text at a time, so its memory is that of one text.
use crate::file::ModelFile;
use crate::four::product;
use crate::math::{dot, exp, kind, Kind};

/// The memory of one text, used again for the next.
#[derive(Default)]
pub struct Room {
    x: Vec<f32>,
    y: Vec<f32>,
    a: Vec<f32>,
    b: Vec<f32>,
    c: Vec<f32>,
}

pub struct Gemma<'a> {
    kind: Kind,
    layers: usize,
    hidden: usize,
    heads: usize,
    head: usize,
    inner: usize,
    window: usize,
    every: usize,
    eps: f32,
    theta: [f32; 2], // local, global
    table: &'a [i8],
    steps: &'a [f32],
    norms: &'a [f32],
    weights: Vec<[&'a [u8]; 4]>,
}

impl<'a> Gemma<'a> {
    pub fn new(file: &'a ModelFile) -> Self {
        let layers = file.number("layers");
        let number = |name: &str| file.header[name].as_f64().unwrap_or(0.0) as f32;
        Gemma {
            kind: kind(), layers, hidden: file.number("hidden"), heads: file.number("heads"), head: file.number("head"), inner: file.number("inner"),
            window: file.number("window"), every: file.number("every"), eps: number("eps"), theta: [number("local_theta"), number("theta")],
            table: file.slice("table"), steps: file.slice("steps"), norms: file.slice("norms"),
            weights: (0..layers).map(|i| ["qkv", "o", "gu", "down"].map(|n| file.slice(&format!("l{i}.{n}")))).collect(),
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
    fn norm(&self, scale: &[f32], x: &[f32], out: &mut Vec<f32>) {
        out.clear();
        for row in x.chunks_exact(scale.len()) {
            let by = 1.0 / (dot(row, row) / scale.len() as f32 + self.eps).sqrt();
            out.extend(row.iter().zip(scale).map(|(v, s)| v * by * s));
        }
    }

    #[inline(always)]
    fn run(&self, tokens: &[u32], dims: usize, room: &mut Room) -> Vec<f32> {
        let (n, h) = (tokens.len(), self.hidden);
        let Room { x, y, a, b, c } = room;
        x.clear();
        for &t in tokens {
            let step = self.steps[t as usize] * (h as f32).sqrt();
            x.extend(self.table[t as usize * h..(t as usize + 1) * h].iter().map(|&v| v as f32 * step));
        }
        let (mut at, turns) = (0, [self.turns(self.theta[0], n), self.turns(self.theta[1], n)]);
        let mut scale = |size: usize| {
            at += size;
            &self.norms[at - size..at]
        };
        for l in 0..self.layers {
            let [qkv, o, gu, down] = self.weights[l];
            self.norm(scale(h), x, y);
            let wide = (self.heads + 2) * self.head;
            product(self.kind, y, h, qkv, wide, a);
            let (sq, sk) = (scale(self.head), scale(self.head));
            let all = l % self.every == self.every - 1;
            self.attend(a, wide, (sq, sk), &turns[all as usize], if all { n } else { self.window }, b);
            product(self.kind, b, h, o, h, c);
            self.norm(scale(h), c, y);
            x.iter_mut().zip(y.iter()).for_each(|(x, y)| *x += y);
            self.norm(scale(h), x, y);
            product(self.kind, y, h, gu, 2 * self.inner, a);
            b.clear();
            for row in a.chunks_exact(2 * self.inner) {
                let (gate, value) = row.split_at(self.inner);
                b.extend(gate.iter().zip(value).map(|(g, v)| gelu(*g) * v));
            }
            product(self.kind, b, self.inner, down, h, c);
            self.norm(scale(h), c, y);
            x.iter_mut().zip(y.iter()).for_each(|(x, y)| *x += y);
        }
        self.norm(scale(h), x, y);
        let mut out = vec![0f32; h];
        for row in y.chunks_exact(h) {
            out.iter_mut().zip(row).for_each(|(o, v)| *o += v);
        }
        out.truncate(dims.clamp(1, h));
        let size = dot(&out, &out).sqrt().max(1e-12);
        out.iter_mut().for_each(|v| *v /= size);
        out
    }

    /// Sine and cosine of every place and number.
    #[inline(always)]
    fn turns(&self, theta: f32, n: usize) -> Vec<(f32, f32)> {
        let half = self.head / 2;
        let by: Vec<f32> = (0..half).map(|i| theta.powf(-(i as f32) / half as f32)).collect();
        (0..n).flat_map(|at| by.iter().map(move |t| (at as f32 * t).sin_cos()).collect::<Vec<_>>()).collect()
    }

    /// Several heads of queries over one of keys and values.
    #[inline(always)]
    fn attend(&self, qkv: &mut [f32], wide: usize, scales: (&[f32], &[f32]), turns: &[(f32, f32)], window: usize, out: &mut Vec<f32>) {
        let (n, d, half) = (qkv.len() / wide, self.head, self.head / 2);
        let (mut keys, mut values) = (Vec::with_capacity(n * d), Vec::with_capacity(n * d));
        for (row, turn) in qkv.chunks_exact_mut(wide).zip(turns.chunks_exact(half)) {
            for (i, part) in row[..(self.heads + 1) * d].chunks_exact_mut(d).enumerate() {
                let by = 1.0 / (dot(part, part) / d as f32 + self.eps).sqrt();
                part.iter_mut().zip(if i < self.heads { scales.0 } else { scales.1 }).for_each(|(v, s)| *v *= by * s);
                let (one, two) = part.split_at_mut(half);
                for i in 0..half {
                    let (u, v, (s, c)) = (one[i], two[i], turn[i]);
                    one[i] = u * c - v * s;
                    two[i] = v * c + u * s;
                }
            }
            keys.extend_from_slice(&row[self.heads * d..(self.heads + 1) * d]);
            values.extend_from_slice(&row[(self.heads + 1) * d..]);
        }
        out.clear();
        out.resize(n * self.heads * d, 0.0);
        let scale = 1.0 / (d as f32).sqrt();
        let mut scores = vec![0f32; n];
        for (i, (row, to)) in qkv.chunks_exact(wide).zip(out.chunks_exact_mut(self.heads * d)).enumerate() {
            let (low, high) = (i.saturating_sub(window), (i + window + 1).min(n));
            for (query, to) in row[..self.heads * d].chunks_exact(d).zip(to.chunks_exact_mut(d)) {
                let part = &mut scores[low..high];
                let mut top = f32::MIN;
                for (s, key) in part.iter_mut().zip(keys[low * d..].chunks_exact(d)) {
                    *s = dot(query, key) * scale;
                    top = top.max(*s);
                }
                part.iter_mut().for_each(|s| *s = exp(*s - top));
                let sum: f32 = part.iter().sum();
                for (s, value) in part.iter().zip(values[low * d..].chunks_exact(d)) {
                    let s = *s / sum;
                    for k in 0..d {
                        to[k] += s * value[k];
                    }
                }
            }
        }
    }
}

/// The form of gelu Gemma was trained with: 0.5 * (1 + tanh(u)) is 1 / (1 + e^(-2u)).
#[inline(always)]
fn gelu(x: f32) -> f32 {
    x / (1.0 + exp(-1.595_769_1 * (x + 0.044_715 * x * x * x)))
}
