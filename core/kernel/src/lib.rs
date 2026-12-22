//! Two real pieces of the app, the same on every platform: `fold` is machine/folding.py's fold (names compared without
//! case or accents), `Vectors` is the scoring under embeddings.py's Index.lanes (8 bits a value, whole-number sums, so
//! every platform gives exactly the same answer).
pub mod scan;

use icu_casemap::CaseMapper;
use icu_normalizer::{ComposingNormalizerBorrowed, DecomposingNormalizerBorrowed};

/// Accents and vowel points a name is the same without: ACCENTS in machine/folding.py.
fn accent(c: char) -> bool {
    matches!(c, '\u{300}'..='\u{36f}' | '\u{591}'..='\u{5bd}' | '\u{5bf}'..='\u{5c7}'
        | '\u{610}'..='\u{61a}' | '\u{64b}'..='\u{65f}' | '\u{670}')
}

/// A name or line without case or accents, in any script.
pub fn fold(text: &str) -> String {
    if text.is_ascii() {
        return text.to_ascii_lowercase();
    }
    let apart: String = DecomposingNormalizerBorrowed::new_nfkd().normalize(text).chars().filter(|c| !accent(*c)).collect();
    let whole = ComposingNormalizerBorrowed::new_nfc().normalize(&apart);
    let small = CaseMapper::new().fold_string(&whole);
    let mut out = String::with_capacity(small.len());
    for c in small.chars() {
        match c {
            'ø' => out.push('o'),
            'æ' => out.push_str("ae"),
            'œ' => out.push_str("oe"),
            'ł' => out.push('l'),
            'đ' | 'ð' => out.push('d'),
            'þ' => out.push_str("th"),
            'ı' => out.push('i'),
            _ => out.push(c),
        }
    }
    out
}

/// Vectors at 8 bits a value (stored + 128, as embeddings.py keeps them), one after another.
pub struct Vectors {
    dims: usize,
    rows: Vec<u8>,
}

impl Vectors {
    pub fn new(dims: usize) -> Option<Self> {
        (1..=4096).contains(&dims).then(|| Self { dims, rows: Vec::new() })
    }

    /// Whole vectors added at the end; false (and nothing added) when the bytes aren't whole vectors.
    pub fn add(&mut self, rows: &[u8]) -> bool {
        let whole = rows.len() % self.dims == 0;
        if whole {
            self.rows.extend_from_slice(rows);
        }
        whole
    }

    pub fn count(&self) -> usize {
        self.rows.len() / self.dims
    }

    /// Per vector the sum of probe * (stored - 128), exactly. None when the probe has another length.
    pub fn scores(&self, probe: &[i8]) -> Option<Vec<i32>> {
        if probe.len() != self.dims {
            return None;
        }
        let wide: Vec<i16> = probe.iter().map(|q| i16::from(*q)).collect();
        Some(self.rows.chunks_exact(self.dims).map(|row| dot(row, &wide)).collect())
    }
}

impl Vectors {
    /// The `most` highest sums, (place, sum), the highest first and the earliest first among equals: what a caller across
    /// a border wants, instead of a number for every vector. By the whole-number sums only: search weighs each by its
    /// vector's own step too, which is stream S's to add.
    pub fn best(&self, probe: &[i8], most: usize) -> Option<Vec<(u32, i32)>> {
        let mut order: Vec<(u32, i32)> = self.scores(probe)?.into_iter().enumerate().map(|(i, s)| (i as u32, s)).collect();
        let first = |a: &(u32, i32), b: &(u32, i32)| b.1.cmp(&a.1).then(a.0.cmp(&b.0));
        if most < order.len() {
            order.select_nth_unstable_by(most, first);
            order.truncate(most);
        }
        order.sort_unstable_by(first);
        Some(order)
    }
}

fn dot(row: &[u8], probe: &[i16]) -> i32 {
    row.iter().zip(probe).map(|(s, q)| i32::from(i16::from(*s) - 128) * i32::from(*q)).sum()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn folds_as_the_app_does() {
        for (from, to) in [("Café", "cafe"), ("РОМАШКА", "ромашка"), ("さくら商事", "さくら商事"), ("Ørsted", "orsted"), ("Straße", "strasse"), ("", "")] {
            assert_eq!(fold(from), to);
        }
    }

    #[test]
    fn scores_exactly() {
        let mut v = Vectors::new(3).unwrap();
        assert!(v.add(&[128, 129, 127, 255, 1, 128]));
        assert!(!v.add(&[1]));
        assert_eq!(v.scores(&[1, 2, 3]).unwrap(), vec![-1, 127 - 254]);
        assert!(v.scores(&[1]).is_none());
        assert_eq!(v.best(&[1, 2, 3], 1).unwrap(), vec![(0, -1)]);
        assert_eq!(v.best(&[1, 2, 3], 9).unwrap(), vec![(0, -1), (1, -127)]);
    }
}
