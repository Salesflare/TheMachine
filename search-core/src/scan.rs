//! The first step of a search: every stored vector scored from its two-bit code (bench/search/small.py has the reference
//! in Python and says how a code and the tables are made). The few best are then scored from their 8-bit values.

/// What each value of each code byte adds for this question, 256 bytes per four numbers, in one scale (small.py, tables:
/// the same steps in the same order, so the same whole numbers).
pub fn tables(asked: &[f32]) -> Vec<u8> {
    const LEVELS: [f64; 4] = [-1.5, -0.5, 0.5, 1.5];
    let mut raw = Vec::with_capacity(asked.len() * 64);
    for part in asked.chunks_exact(4) {
        for byte in 0..256usize {
            let add = |i: usize| part[i] as f64 * LEVELS[(byte >> (2 * i)) & 3];
            raw.push(add(0) + add(1) + add(2) + add(3));
        }
    }
    let low: Vec<f64> = raw.chunks_exact(256).map(|r| r.iter().copied().fold(f64::MAX, f64::min)).collect();
    let span = raw.chunks_exact(256).zip(&low).map(|(r, low)| r.iter().copied().fold(f64::MIN, f64::max) - low).fold(0.0, f64::max);
    let span = if span == 0.0 { 1.0 } else { span };
    raw.iter().enumerate().map(|(i, v)| ((v - low[i / 256]) * 255.0 / span + 0.5) as u8).collect()
}

/// (score, slot) of the `keep` highest, highest first, equal ones in slot order. `columns`: byte j of every slot, one
/// column after another. `tables`: 256 bytes per column, what each value of that byte adds.
pub fn best(columns: &[u8], tables: &[u8], slots: usize, keep: usize) -> Vec<(u16, u32)> {
    let width = tables.len() / 256;
    if slots == 0 || keep == 0 || width == 0 || width > 256 || tables.len() != width * 256 || columns.len() != width * slots {
        return Vec::new();
    }
    let mut sums = vec![0u16; slots]; // at most 256 * 255
    // some slots at a time, so their sums stay in the processor's nearest memory while the columns go by
    const PART: usize = 8192;
    for from in (0..slots).step_by(PART) {
        let to = (from + PART).min(slots);
        let sums = &mut sums[from..to];
        for (column, table) in columns.chunks_exact(slots).zip(tables.chunks_exact(256)) {
            for (sum, byte) in sums.iter_mut().zip(&column[from..to]) {
                *sum += table[*byte as usize] as u16;
            }
        }
    }
    // counted per score, so the cut is found without sorting a million slots
    let mut counts = vec![0usize; 65536];
    sums.iter().for_each(|s| counts[*s as usize] += 1);
    let (mut cut, mut have) = (65535, 0);
    while cut > 0 {
        have += counts[cut];
        if have >= keep {
            break;
        }
        cut -= 1;
    }
    let mut out: Vec<(u16, u32)> = sums.iter().enumerate().filter(|(_, s)| **s as usize >= cut).map(|(slot, s)| (*s, slot as u32)).collect();
    out.sort_unstable_by_key(|&(s, slot)| (std::cmp::Reverse(s), slot));
    out.truncate(keep);
    out
}

#[cfg(test)]
mod tests {
    use super::best;

    #[test]
    fn highest_first_equal_ones_in_slot_order() {
        let mut state = 7u64;
        let mut next = || { state ^= state << 13; state ^= state >> 7; state ^= state << 17; state };
        let (width, slots) = (8, 20_000);
        let columns: Vec<u8> = (0..width * slots).map(|_| next() as u8).collect();
        let tables: Vec<u8> = (0..width * 256).map(|_| next() as u8).collect();
        let mut want: Vec<(u16, u32)> = (0..slots).map(|s| ((0..width).map(|j| tables[j * 256 + columns[j * slots + s] as usize] as u16).sum(), s as u32)).collect();
        want.sort_by_key(|&(s, slot)| (std::cmp::Reverse(s), slot));
        for keep in [1, 400, slots, slots + 5] {
            assert_eq!(best(&columns, &tables, slots, keep), want[..keep.min(slots)]);
        }
        assert!(best(&columns, &tables, slots + 1, 5).is_empty() && best(&[], &tables, 0, 5).is_empty());
    }
}
