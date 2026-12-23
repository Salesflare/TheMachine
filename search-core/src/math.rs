//! Which arithmetic this processor has, and the small sums the model needs. The products are in four.rs.

#[derive(Clone, Copy, PartialEq, Debug)]
pub enum Kind {
    #[cfg(target_arch = "aarch64")]
    Dot,
    #[cfg(target_arch = "x86_64")]
    Avx2,
    Plain,
}

/// Plain gives the same vectors, but 10 to 20 times slower: only tests use it (main.rs refuses such a processor).
pub fn kind() -> Kind {
    #[cfg(target_arch = "aarch64")]
    if std::arch::is_aarch64_feature_detected!("dotprod") {
        return Kind::Dot;
    }
    #[cfg(target_arch = "x86_64")]
    if is_x86_feature_detected!("avx2") && is_x86_feature_detected!("fma") && is_x86_feature_detected!("f16c") {
        return Kind::Avx2;
    }
    Kind::Plain
}

/// A half-precision number as f32.
pub fn wide(h: u16) -> f32 {
    let (sign, exp, frac) = (((h & 0x8000) as u32) << 16, ((h >> 10) & 31) as u32, (h & 1023) as u32);
    match exp {
        0 => f32::from_bits(sign) + if sign != 0 { -1.0 } else { 1.0 } * frac as f32 / 16777216.0,
        31 => f32::from_bits(sign | 0x7f80_0000 | (frac << 13)),
        _ => f32::from_bits(sign | ((exp + 112) << 23) | (frac << 13)),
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
