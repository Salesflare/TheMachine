// Copied as it is from stream S (branch core-search, search-core/src/scan.rs), which owns it.
#![allow(unsafe_code)] // one call into code for a chip feature that was asked for first
//! The closest vectors, in two steps: all of them by one bit per number (how many signs differ), then the few that are
//! left by their 8-bit values. Exact order comes from the second step only.

/// Slots of the `keep` codes with the fewest bits other than `probe`, nearest first, equal ones in slot order.
/// `codes`: one code of probe.len() bytes (a multiple of 8) per slot. `skip`: slots that hold nothing, one byte each, or empty.
pub fn nearest(codes: &[u8], probe: &[u8], skip: &[u8], keep: usize) -> Vec<(u32, u32)> {
    let width = probe.len();
    if width == 0 || width % 8 != 0 || codes.len() % width != 0 || keep == 0 {
        return Vec::new();
    }
    let slots = codes.len() / width;
    let mut far = vec![0u16; slots];
    distances(codes, probe, &mut far);
    // counted per distance, so the cut is found without sorting a million slots
    let mut counts = vec![0usize; width * 8 + 1];
    let gone = |slot: usize| skip.get(slot).is_some_and(|s| *s != 0);
    for (slot, d) in far.iter().enumerate() {
        if skip.is_empty() || !gone(slot) {
            counts[*d as usize] += 1;
        }
    }
    let (mut cut, mut sum) = (0, 0);
    for (d, n) in counts.iter().enumerate() {
        cut = d;
        sum += n;
        if sum >= keep {
            break;
        }
    }
    let mut out: Vec<(u32, u32)> = far.iter().enumerate().filter(|(slot, d)| **d as usize <= cut && !gone(*slot)).map(|(slot, d)| (*d as u32, slot as u32)).collect();
    out.sort_unstable();
    out.truncate(keep);
    out
}

fn distances(codes: &[u8], probe: &[u8], far: &mut [u16]) {
    #[cfg(target_arch = "x86_64")]
    if is_x86_feature_detected!("avx2") && is_x86_feature_detected!("popcnt") {
        // Safety: the features were detected
        return unsafe { distances_x86(codes, probe, far) };
    }
    plain(codes, probe, far)
}

#[cfg(target_arch = "x86_64")]
#[target_feature(enable = "avx2,popcnt")]
unsafe fn distances_x86(codes: &[u8], probe: &[u8], far: &mut [u16]) {
    plain(codes, probe, far)
}

#[inline(always)]
fn plain(codes: &[u8], probe: &[u8], far: &mut [u16]) {
    match probe.len() {
        // the usual sizes with their length known, so the loop inside unrolls
        32 => sized::<32>(codes, probe, far),
        48 => sized::<48>(codes, probe, far),
        width => {
            for (code, to) in codes.chunks_exact(width).zip(far) {
                *to = code.iter().zip(probe).map(|(a, b)| (a ^ b).count_ones() as u16).sum();
            }
        }
    }
}

#[inline(always)]
fn sized<const W: usize>(codes: &[u8], probe: &[u8], far: &mut [u16]) {
    let probe: &[u8; W] = probe.try_into().unwrap();
    for (code, to) in codes.chunks_exact(W).zip(far) {
        let mut sum = 0;
        for i in 0..W / 8 {
            let word = |b: &[u8]| u64::from_le_bytes(b[8 * i..8 * i + 8].try_into().unwrap());
            sum += (word(code) ^ word(probe)).count_ones();
        }
        *to = sum as u16;
    }
}

/// sum of a * b over 8-bit values.
pub fn dot8(a: &[i8], b: &[i8]) -> i32 {
    a.iter().zip(b).map(|(x, y)| *x as i32 * *y as i32).sum()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn nearest_first_and_nothing_from_an_empty_slot() {
        let mut state = 7u64;
        let mut next = || { state ^= state << 13; state ^= state >> 7; state ^= state << 17; state };
        for width in [8usize, 32, 40, 48] {
            let codes: Vec<u8> = (0..width * 500).map(|_| next() as u8).collect();
            let probe: Vec<u8> = (0..width).map(|_| next() as u8).collect();
            let skip: Vec<u8> = (0..500).map(|_| (next() % 5 == 0) as u8).collect();
            let mut want: Vec<(u32, u32)> = (0..500).filter(|s| skip[*s] == 0)
                .map(|s| (codes[s * width..(s + 1) * width].iter().zip(&probe).map(|(a, b)| (a ^ b).count_ones()).sum(), s as u32)).collect();
            want.sort();
            want.truncate(20);
            assert_eq!(nearest(&codes, &probe, &skip, 20), want);
        }
        assert!(nearest(&[0; 32], &[0; 32], &[1], 5).is_empty());
    }
}
