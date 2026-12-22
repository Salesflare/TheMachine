//! Weights of 4 bits (GGUF's Q4_0: 32 numbers share a step) times rows brought to 8 bits, 32 at a time too. In the file
//! the weights already lie as the loops below read them, so they stay mapped and nothing is unpacked into memory.
//!
//! A panel is 8 outputs. Per 32 inputs it has 8 steps (f16), then 4 times 32 bytes: 4 inputs of each of the 8 outputs in
//! the low halves, the inputs 16 further in the high ones (two's complement).
use crate::math::{wide, Kind};

pub const OUT: usize = 8;
const ROWS: usize = 4;
const PART: usize = 16 + 128;

/// Four rows, 32 inputs: how the kernels read them.
#[repr(C, align(16))]
#[derive(Clone, Copy)]
struct Rows {
    step: [f32; ROWS],
    sum: [i32; ROWS],
    values: [[i8; 16]; 8], // four inputs of each row
}

/// out[row][o] = sum over i of x[row][i] * w[o][i].
#[inline(always)]
pub fn product(kind: Kind, x: &[f32], inputs: usize, w: &[u8], outputs: usize, out: &mut Vec<f32>) {
    let (rows, parts) = (x.len() / inputs, inputs / 32);
    assert!(inputs % 32 == 0 && outputs % OUT == 0 && x.len() == rows * inputs && w.len() == parts * PART * outputs / OUT);
    out.clear();
    out.resize(rows * outputs, 0.0);
    // all rows packed first, then panel by panel: a panel stays in the nearest cache while every row passes
    let turns = rows.div_ceil(ROWS);
    let mut packed = vec![Rows { step: [0.0; ROWS], sum: [0; ROWS], values: [[0; 16]; 8] }; turns * parts];
    for (at, row) in x.chunks_exact(inputs).enumerate() {
        let r = at % ROWS;
        for (part, to) in row.chunks_exact(32).zip(packed[at / ROWS * parts..].iter_mut()) {
            let mut tops = [0f32; 8];
            for eight in part.chunks_exact(8) {
                for i in 0..8 {
                    tops[i] = if eight[i].abs() > tops[i] { eight[i].abs() } else { tops[i] };
                }
            }
            let top = tops.iter().copied().fold(0.0, f32::max);
            let by = if top > 0.0 { 127.0 / top } else { 0.0 };
            let mut eight = [0i8; 32];
            for i in 0..32 {
                eight[i] = (part[i] * by).round_ties_even() as i8;
            }
            to.step[r] = top / 127.0;
            to.sum[r] = eight.iter().map(|&v| v as i32).sum();
            for g in 0..8 {
                to.values[g][r * 4..r * 4 + 4].copy_from_slice(&eight[g * 4..g * 4 + 4]);
            }
        }
    }
    let mut sums = [0f32; ROWS * OUT];
    #[cfg(target_arch = "aarch64")]
    let quick = kind == Kind::Half && std::arch::is_aarch64_feature_detected!("dotprod");
    for (p, panel) in w.chunks_exact(parts * PART).enumerate() {
        for (turn, packed) in packed.chunks_exact(parts).enumerate() {
            match kind {
                #[cfg(target_arch = "aarch64")]
                // Safety: the feature was detected, the lengths were checked above
                Kind::Half if quick => unsafe { arm(packed.as_ptr(), panel.as_ptr(), parts, sums.as_mut_ptr()) },
                #[cfg(target_arch = "x86_64")]
                // Safety: the features were detected (kind), the lengths were checked above
                Kind::Avx2 => unsafe { avx2(packed, panel.as_ptr(), &mut sums) },
                _ => plain(packed, panel, &mut sums),
            }
            for r in 0..ROWS.min(rows - turn * ROWS) {
                let to = (turn * ROWS + r) * outputs + p * OUT;
                out[to..to + OUT].copy_from_slice(&sums[r * OUT..(r + 1) * OUT]);
            }
        }
    }
}

fn plain(x: &[Rows], panel: &[u8], sums: &mut [f32; ROWS * OUT]) {
    sums.fill(0.0);
    for (x, w) in x.iter().zip(panel.chunks_exact(PART)) {
        for o in 0..OUT {
            let step = wide(u16::from_le_bytes([w[2 * o], w[2 * o + 1]]));
            for r in 0..ROWS {
                let mut sum = 0i32;
                for g in 0..4 {
                    for i in 0..4 {
                        let b = w[16 + g * 32 + o * 4 + i];
                        sum += ((b << 4) as i8 >> 4) as i32 * x.values[g][r * 4 + i] as i32 + (b as i8 >> 4) as i32 * x.values[g + 4][r * 4 + i] as i32;
                    }
                }
                sums[r * OUT + o] += sum as f32 * step * x.step[r];
            }
        }
    }
}

#[cfg(target_arch = "aarch64")]
#[target_feature(enable = "neon,dotprod")]
unsafe fn arm(x: *const Rows, w: *const u8, parts: usize, out: *mut f32) {
    use std::arch::asm;
    macro_rules! row {
        ($a:literal, $b:literal, $r:literal) => {
            concat!("sdot v", $a, ".4s, v18.16b, v22.4b[", $r, "]\n", "sdot v", $b, ".4s, v19.16b, v22.4b[", $r, "]\n",
                    "sdot v", $a, ".4s, v20.16b, v23.4b[", $r, "]\n", "sdot v", $b, ".4s, v21.16b, v23.4b[", $r, "]\n")
        };
    }
    macro_rules! step {
        ($low:literal, $high:literal) => {
            concat!("ldp q16, q17, [{w}], #32\n", "ldr q22, [{x}, #", $low, "]\n", "ldr q23, [{x}, #", $high, "]\n",
                    "shl v18.16b, v16.16b, #4\n", "shl v19.16b, v17.16b, #4\n", "and v20.16b, v16.16b, v24.16b\n", "and v21.16b, v17.16b, v24.16b\n",
                    row!("0", "1", "0"), row!("2", "3", "1"), row!("4", "5", "2"), row!("6", "7", "3"))
        };
    }
    macro_rules! add {
        ($i:literal, $j:literal, $f:literal, $g:literal, $r:literal) => {
            concat!("scvtf v", $i, ".4s, v", $i, ".4s, #4\n", "scvtf v", $j, ".4s, v", $j, ".4s, #4\n", // the weights were 16 times too large
                    "fmul v27.4s, v25.4s, v29.s[", $r, "]\n", "fmul v28.4s, v26.4s, v29.s[", $r, "]\n",
                    "fmla v", $f, ".4s, v", $i, ".4s, v27.4s\n", "fmla v", $g, ".4s, v", $j, ".4s, v28.4s\n")
        };
    }
    asm!(
        "movi v24.16b, #0xf0",
        "movi v8.16b, #0", "movi v9.16b, #0", "movi v10.16b, #0", "movi v11.16b, #0",
        "movi v12.16b, #0", "movi v13.16b, #0", "movi v14.16b, #0", "movi v15.16b, #0",
        "2:",
        "ldr q25, [{w}], #16", "ldr q29, [{x}]",
        "prfm pldl1keep, [{w}, #576]", "prfm pldl1keep, [{w}, #640]",
        "movi v0.16b, #0", "movi v1.16b, #0", "movi v2.16b, #0", "movi v3.16b, #0",
        "movi v4.16b, #0", "movi v5.16b, #0", "movi v6.16b, #0", "movi v7.16b, #0",
        step!("32", "96"), step!("48", "112"), step!("64", "128"), step!("80", "144"),
        "fcvtl2 v26.4s, v25.8h", "fcvtl v25.4s, v25.4h",
        add!("0", "1", "8", "9", "0"), add!("2", "3", "10", "11", "1"), add!("4", "5", "12", "13", "2"), add!("6", "7", "14", "15", "3"),
        "add {x}, {x}, #160",
        "subs {n}, {n}, #1",
        "b.ne 2b",
        "stp q8, q9, [{o}]", "stp q10, q11, [{o}, #32]", "stp q12, q13, [{o}, #64]", "stp q14, q15, [{o}, #96]",
        x = inout(reg) x => _, w = inout(reg) w => _, n = inout(reg) parts => _, o = in(reg) out,
        out("v0") _, out("v1") _, out("v2") _, out("v3") _, out("v4") _, out("v5") _, out("v6") _, out("v7") _,
        out("v8") _, out("v9") _, out("v10") _, out("v11") _, out("v12") _, out("v13") _, out("v14") _, out("v15") _,
        out("v16") _, out("v17") _, out("v18") _, out("v19") _, out("v20") _, out("v21") _, out("v22") _, out("v23") _,
        out("v24") _, out("v25") _, out("v26") _, out("v27") _, out("v28") _, out("v29") _, options(nostack));
}

#[cfg(target_arch = "x86_64")]
#[target_feature(enable = "avx2,fma,f16c")]
unsafe fn avx2(x: &[Rows], w: *const u8, out: &mut [f32; ROWS * OUT]) {
    use std::arch::x86_64::*;
    let (low, flip, ones) = (_mm256_set1_epi8(15), _mm256_set1_epi8(0x88u8 as i8), _mm256_set1_epi16(1));
    let mut sums = [_mm256_setzero_ps(); ROWS];
    for (n, x) in x.iter().enumerate() {
        let w = w.add(n * PART);
        // the weights plus 8 (0 to 15) times the inputs: 8 pairs of at most 2 * 15 * 127 stay within 16 bits
        let mut part = [_mm256_setzero_si256(); ROWS];
        for g in 0..4 {
            let both = _mm256_xor_si256(_mm256_loadu_si256(w.add(16 + g * 32) as _), flip);
            let (one, two) = (_mm256_and_si256(both, low), _mm256_and_si256(_mm256_srli_epi16::<4>(both), low));
            for r in 0..ROWS {
                let a = _mm256_set1_epi32((x.values[g].as_ptr() as *const i32).add(r).read());
                let b = _mm256_set1_epi32((x.values[g + 4].as_ptr() as *const i32).add(r).read());
                part[r] = _mm256_add_epi16(part[r], _mm256_add_epi16(_mm256_maddubs_epi16(one, a), _mm256_maddubs_epi16(two, b)));
            }
        }
        let steps = _mm256_cvtph_ps(_mm_loadu_si128(w as _));
        for r in 0..ROWS {
            let whole = _mm256_sub_epi32(_mm256_madd_epi16(part[r], ones), _mm256_set1_epi32(8 * x.sum[r]));
            sums[r] = _mm256_fmadd_ps(_mm256_cvtepi32_ps(whole), _mm256_mul_ps(steps, _mm256_set1_ps(x.step[r])), sums[r]);
        }
    }
    for r in 0..ROWS {
        _mm256_storeu_ps(out.as_mut_ptr().add(r * OUT), sums[r]);
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn quick_and_plain_agree() {
        let mut seed = 7u32;
        let mut next = || { seed = seed.wrapping_mul(1664525).wrapping_add(1013904223); seed >> 8 };
        let (inputs, outputs, rows) = (96, 24, 7);
        let x: Vec<f32> = (0..rows * inputs).map(|_| next() as f32 / 8388608.0 - 1.0).collect();
        let w: Vec<u8> = (0..outputs / OUT * 3 * PART).map(|i| if i % PART < 16 { if i % 2 == 0 { next() as u8 } else { 0x28 | (next() as u8 & 0x83) } } else { next() as u8 }).collect();
        let (mut quick, mut slow) = (Vec::new(), Vec::new());
        product(crate::math::kind(), &x, inputs, &w, outputs, &mut quick);
        product(Kind::Plain, &x, inputs, &w, outputs, &mut slow);
        for (a, b) in quick.iter().zip(&slow) {
            assert!((a - b).abs() < 1e-4 * (1.0 + b.abs()), "{a} {b}");
        }
    }
}
