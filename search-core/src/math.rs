//! The model's arithmetic. `product` (rows of numbers times a mapped f16 matrix) is nearly all of the time: on Arm with
//! half-precision arithmetic (Neoverse N1, Raspberry Pi 5, Apple) it computes in f16, 8 at a time; on x86 with AVX2 in
//! f32; elsewhere in plain f32. The matrix stays f16 in the file, so nothing is unpacked into memory.

pub const PANEL: usize = 24;

#[derive(Clone, Copy, PartialEq, Debug)]
pub enum Kind {
    #[cfg(target_arch = "aarch64")]
    Half,
    #[cfg(target_arch = "x86_64")]
    Avx2,
    Plain,
}

pub fn kind() -> Kind {
    #[cfg(target_arch = "aarch64")]
    if std::env::var_os("SEARCH_PLAIN").is_none() && std::arch::is_aarch64_feature_detected!("fp16") {
        return Kind::Half;
    }
    #[cfg(target_arch = "x86_64")]
    if std::env::var_os("SEARCH_PLAIN").is_none() && is_x86_feature_detected!("avx2") && is_x86_feature_detected!("fma") && is_x86_feature_detected!("f16c") {
        return Kind::Avx2;
    }
    Kind::Plain
}

pub fn wide(h: u16) -> f32 {
    let (sign, exp, frac) = (((h & 0x8000) as u32) << 16, ((h >> 10) & 31) as u32, (h & 1023) as u32);
    match exp {
        0 => f32::from_bits(sign) + if sign != 0 { -1.0 } else { 1.0 } * frac as f32 / 16777216.0,
        31 => f32::from_bits(sign | 0x7f80_0000 | (frac << 13)),
        _ => f32::from_bits(sign | ((exp + 112) << 23) | (frac << 13)),
    }
}

/// out[row][o] = sum over i of x[row][i] * w[o][i], w in panels of PANEL outputs (convert.py).
pub fn product(kind: Kind, x: &[f32], inputs: usize, w: &[u16], outputs: usize, out: &mut Vec<f32>) {
    let rows = x.len() / inputs;
    assert!(x.len() == rows * inputs && w.len() == inputs * outputs && outputs % PANEL == 0);
    out.clear();
    out.resize(rows * outputs, 0.0);
    match kind {
        #[cfg(target_arch = "aarch64")]
        // Safety: the feature was detected (kind), the lengths were checked above
        Kind::Half => unsafe { half::product(x, rows, inputs, w, outputs, out) },
        #[cfg(target_arch = "x86_64")]
        Kind::Avx2 => unsafe { avx2::product(x, rows, inputs, w, outputs, out) },
        Kind::Plain => {
            for (row, to) in x.chunks_exact(inputs).zip(out.chunks_exact_mut(outputs)) {
                for (panel, sums) in w.chunks_exact(inputs * PANEL).zip(to.chunks_exact_mut(PANEL)) {
                    for (v, ws) in row.iter().zip(panel.chunks_exact(PANEL)) {
                        for (s, h) in sums.iter_mut().zip(ws) {
                            *s += v * wide(*h);
                        }
                    }
                }
            }
        }
    }
}

#[cfg(target_arch = "aarch64")]
mod half {
    use super::PANEL;
    use std::arch::asm;
    const ROWS: usize = 8;

    #[target_feature(enable = "neon,fp16")]
    pub unsafe fn product(x: &[f32], rows: usize, inputs: usize, w: &[u16], outputs: usize, out: &mut [f32]) {
        let mut packed = vec![0u16; inputs * ROWS];
        let mut line = vec![0u16; inputs + 4];
        let mut sums = [0u16; ROWS * PANEL];
        let mut wide = [0f32; ROWS * PANEL];
        for first in (0..rows).step_by(ROWS) {
            let n = ROWS.min(rows - first);
            if n < ROWS {
                packed.fill(0);
            }
            for r in 0..n {
                let row = &x[(first + r) * inputs..(first + r + 1) * inputs];
                narrow(row, &mut line);
                for (i, v) in line[..inputs].iter().enumerate() {
                    *packed.get_unchecked_mut(i * ROWS + r) = *v;
                }
            }
            for p in 0..outputs / PANEL {
                kernel(packed.as_ptr(), w.as_ptr().add(p * inputs * PANEL), inputs, sums.as_mut_ptr());
                widen(&sums, &mut wide);
                for r in 0..n {
                    let to = (first + r) * outputs + p * PANEL;
                    out[to..to + PANEL].copy_from_slice(&wide[r * PANEL..(r + 1) * PANEL]);
                }
            }
        }
    }

    #[target_feature(enable = "neon,fp16")]
    unsafe fn narrow(from: &[f32], to: &mut [u16]) {
        let whole = from.len() / 4 * 4;
        for i in (0..whole).step_by(4) {
            asm!("ldr q0, [{f}]", "fcvtn v0.4h, v0.4s", "str d0, [{t}]", f = in(reg) from.as_ptr().add(i), t = in(reg) to.as_mut_ptr().add(i), out("v0") _, options(nostack));
        }
        if whole < from.len() {
            let mut last = [0f32; 4];
            last[..from.len() - whole].copy_from_slice(&from[whole..]);
            asm!("ldr q0, [{f}]", "fcvtn v0.4h, v0.4s", "str d0, [{t}]", f = in(reg) last.as_ptr(), t = in(reg) to.as_mut_ptr().add(whole), out("v0") _, options(nostack));
        }
    }

    #[target_feature(enable = "neon,fp16")]
    unsafe fn widen(from: &[u16; ROWS * PANEL], to: &mut [f32; ROWS * PANEL]) {
        for i in (0..ROWS * PANEL).step_by(4) {
            asm!("ldr d0, [{f}]", "fcvtl v0.4s, v0.4h", "str q0, [{t}]", f = in(reg) from.as_ptr().add(i), t = in(reg) to.as_mut_ptr().add(i), out("v0") _, options(nostack));
        }
    }

    macro_rules! row {
        ($a:literal, $b:literal, $c:literal, $r:literal) => {
            concat!("fmla v", $a, ".8h, v1.8h, v0.h[", $r, "]\n", "fmla v", $b, ".8h, v2.8h, v0.h[", $r, "]\n", "fmla v", $c, ".8h, v3.8h, v0.h[", $r, "]\n")
        };
    }

    /// 8 rows by 24 outputs: 24 sums of 8 halves stay in registers while the inputs go by.
    #[target_feature(enable = "neon,fp16")]
    unsafe fn kernel(x: *const u16, w: *const u16, inputs: usize, out: *mut u16) {
        asm!(
            "movi v4.16b, #0", "movi v5.16b, #0", "movi v6.16b, #0", "movi v7.16b, #0",
            "movi v16.16b, #0", "movi v17.16b, #0", "movi v18.16b, #0", "movi v19.16b, #0",
            "movi v20.16b, #0", "movi v21.16b, #0", "movi v22.16b, #0", "movi v23.16b, #0",
            "movi v24.16b, #0", "movi v25.16b, #0", "movi v26.16b, #0", "movi v27.16b, #0",
            "movi v28.16b, #0", "movi v29.16b, #0", "movi v30.16b, #0", "movi v31.16b, #0",
            "movi v12.16b, #0", "movi v13.16b, #0", "movi v14.16b, #0", "movi v15.16b, #0",
            "2:",
            "ldr q0, [{x}], #16",
            "ldp q1, q2, [{w}]",
            "ldr q3, [{w}, #32]",
            "prfm pldl1keep, [{w}, #384]",
            "add {w}, {w}, #48",
            row!("4", "5", "6", "0"),
            row!("7", "16", "17", "1"),
            row!("18", "19", "20", "2"),
            row!("21", "22", "23", "3"),
            row!("24", "25", "26", "4"),
            row!("27", "28", "29", "5"),
            row!("30", "31", "12", "6"),
            row!("13", "14", "15", "7"),
            "subs {n}, {n}, #1",
            "b.ne 2b",
            "stp q4, q5, [{o}]", "stp q6, q7, [{o}, #32]", "stp q16, q17, [{o}, #64]", "stp q18, q19, [{o}, #96]",
            "stp q20, q21, [{o}, #128]", "stp q22, q23, [{o}, #160]", "stp q24, q25, [{o}, #192]", "stp q26, q27, [{o}, #224]",
            "stp q28, q29, [{o}, #256]", "stp q30, q31, [{o}, #288]", "stp q12, q13, [{o}, #320]", "stp q14, q15, [{o}, #352]",
            x = inout(reg) x => _, w = inout(reg) w => _, n = inout(reg) inputs => _, o = in(reg) out,
            out("v0") _, out("v1") _, out("v2") _, out("v3") _, out("v4") _, out("v5") _, out("v6") _, out("v7") _,
            out("v12") _, out("v13") _, out("v14") _, out("v15") _, out("v16") _, out("v17") _, out("v18") _, out("v19") _,
            out("v20") _, out("v21") _, out("v22") _, out("v23") _, out("v24") _, out("v25") _, out("v26") _, out("v27") _,
            out("v28") _, out("v29") _, out("v30") _, out("v31") _, options(nostack));
    }
}

#[cfg(target_arch = "x86_64")]
mod avx2 {
    use super::PANEL;
    use std::arch::x86_64::*;
    const ROWS: usize = 4;

    #[target_feature(enable = "avx2,fma,f16c")]
    pub unsafe fn product(x: &[f32], rows: usize, inputs: usize, w: &[u16], outputs: usize, out: &mut [f32]) {
        let mut spare = [0f32; ROWS * PANEL];
        for p in 0..outputs / PANEL {
            let panel = w.as_ptr().add(p * inputs * PANEL);
            for first in (0..rows).step_by(ROWS) {
                if rows - first >= ROWS {
                    kernel::<ROWS>(x.as_ptr().add(first * inputs), panel, inputs, out.as_mut_ptr().add(first * outputs + p * PANEL), outputs);
                } else {
                    for r in first..rows {
                        kernel::<1>(x.as_ptr().add(r * inputs), panel, inputs, spare.as_mut_ptr(), PANEL);
                        let to = r * outputs + p * PANEL;
                        out[to..to + PANEL].copy_from_slice(&spare[..PANEL]);
                    }
                }
            }
        }
    }

    #[inline]
    #[target_feature(enable = "avx2,fma,f16c")]
    unsafe fn kernel<const R: usize>(x: *const f32, w: *const u16, inputs: usize, out: *mut f32, stride: usize) {
        let mut sums = [[_mm256_setzero_ps(); 3]; R];
        for i in 0..inputs {
            let at = w.add(i * PANEL);
            let ws = [_mm256_cvtph_ps(_mm_loadu_si128(at as _)), _mm256_cvtph_ps(_mm_loadu_si128(at.add(8) as _)), _mm256_cvtph_ps(_mm_loadu_si128(at.add(16) as _))];
            for r in 0..R {
                let v = _mm256_broadcast_ss(&*x.add(r * inputs + i));
                for c in 0..3 {
                    sums[r][c] = _mm256_fmadd_ps(v, ws[c], sums[r][c]);
                }
            }
        }
        for r in 0..R {
            for c in 0..3 {
                _mm256_storeu_ps(out.add(r * stride + c * 8), sums[r][c]);
            }
        }
    }
}

#[inline(always)]
pub fn dot(a: &[f32], b: &[f32]) -> f32 {
    let mut sums = [0f32; 16];
    let (a16, b16) = (a.chunks_exact(16), b.chunks_exact(16));
    let rest: f32 = a16.remainder().iter().zip(b16.remainder()).map(|(x, y)| x * y).sum();
    for (x, y) in a16.zip(b16) {
        for i in 0..16 {
            sums[i] += x[i] * y[i];
        }
    }
    sums.iter().sum::<f32>() + rest
}

/// e^x for x in about -87..88, within a few parts in ten million; written so the compiler does several at once.
#[inline(always)]
pub fn exp(x: f32) -> f32 {
    let x = x.clamp(-87.0, 88.0);
    let n = (x * std::f32::consts::LOG2_E + 12582912.0) - 12582912.0;
    let r = (x - n * 0.693_359_4) + n * 2.121_944_4e-4;
    let p = 1.0 + r * (1.0 + r * (0.5 + r * (0.166_666_67 + r * (0.041_666_66 + r * (0.008_333_33 + r * 0.001_388_89)))));
    p * f32::from_bits(((n as i32 + 127) as u32) << 23)
}

/// x * Phi(x), exact form (erf by Abramowitz and Stegun 7.1.26, within 1.5e-7).
#[inline(always)]
pub fn gelu(x: f32) -> f32 {
    let z = x.abs() * std::f32::consts::FRAC_1_SQRT_2;
    let t = 1.0 / (1.0 + 0.327_591_1 * z);
    let tail = 0.5 * t * (0.254_829_6 + t * (-0.284_496_74 + t * (1.421_413_7 + t * (-1.453_152 + t * 1.061_405_4)))) * exp(-z * z);
    if x >= 0.0 { x * (1.0 - tail) } else { x * tail }
}
