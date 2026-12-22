//! The core for Swift and Kotlin.
use std::sync::{Arc, RwLock};

uniffi::setup_scaffolding!();

#[derive(Debug, uniffi::Error)]
pub enum Refused {
    Size,
}

impl std::fmt::Display for Refused {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "another size than these vectors have")
    }
}

impl std::error::Error for Refused {}

#[uniffi::export]
pub fn fold(text: String) -> String {
    machine_core::fold(&text)
}

/// The closest slots by one bit a number: (place, bits that differ as the score), nearest first.
#[uniffi::export]
pub fn nearest(codes: Vec<u8>, probe: Vec<u8>, skip: Vec<u8>, keep: u32) -> Vec<Hit> {
    machine_core::scan::nearest(&codes, &probe, &skip, keep as usize).into_iter().map(|(bits, place)| Hit { place, score: bits as i32 }).collect()
}

#[derive(uniffi::Record)]
pub struct Hit {
    pub place: u32,
    pub score: i32,
}

#[derive(uniffi::Object)]
pub struct Vectors(RwLock<machine_core::Vectors>);

#[uniffi::export]
impl Vectors {
    #[uniffi::constructor]
    pub fn new(dims: u32) -> Result<Arc<Self>, Refused> {
        machine_core::Vectors::new(dims as usize).map(|v| Arc::new(Self(RwLock::new(v)))).ok_or(Refused::Size)
    }

    pub fn add(&self, rows: Vec<u8>) -> Result<(), Refused> {
        self.0.write().unwrap().add(&rows).then_some(()).ok_or(Refused::Size)
    }

    pub fn scores(&self, probe: Vec<i8>) -> Result<Vec<i32>, Refused> {
        self.0.read().unwrap().scores(&probe).ok_or(Refused::Size)
    }

    /// The same numbers as bytes (little-endian): one copy, where a list is read number by number.
    pub fn scores_packed(&self, probe: Vec<i8>) -> Result<Vec<u8>, Refused> {
        Ok(self.scores(probe)?.iter().flat_map(|s| s.to_le_bytes()).collect())
    }

    pub fn best(&self, probe: Vec<i8>, most: u32) -> Result<Vec<Hit>, Refused> {
        let found = self.0.read().unwrap().best(&probe, most as usize).ok_or(Refused::Size)?;
        Ok(found.into_iter().map(|(place, score)| Hit { place, score }).collect())
    }
}
