//! The core for the dashboard's own page.
use wasm_bindgen::prelude::*;

#[wasm_bindgen]
pub fn fold(text: &str) -> String {
    machine_core::fold(text)
}

#[wasm_bindgen]
pub struct Vectors(machine_core::Vectors);

#[wasm_bindgen]
impl Vectors {
    #[wasm_bindgen(constructor)]
    pub fn new(dims: usize) -> Result<Vectors, String> {
        machine_core::Vectors::new(dims).map(Self).ok_or_else(|| "dims".into())
    }

    pub fn add(&mut self, rows: &[u8]) -> bool {
        self.0.add(rows)
    }

    pub fn scores(&self, probe: &[i8]) -> Option<Vec<i32>> {
        self.0.scores(probe)
    }

    /// The best `most`: place, sum, place, sum, ...
    pub fn best(&self, probe: &[i8], most: usize) -> Option<Vec<i32>> {
        Some(self.0.best(probe, most)?.into_iter().flat_map(|(place, score)| [place as i32, score]).collect())
    }
}

/// The closest slots by one bit a number: bits, place, bits, place, ...
#[wasm_bindgen]
pub fn nearest(codes: &[u8], probe: &[u8], skip: &[u8], keep: usize) -> Vec<u32> {
    machine_core::scan::nearest(codes, probe, skip, keep).into_iter().flat_map(|(bits, place)| [bits, place]).collect()
}
