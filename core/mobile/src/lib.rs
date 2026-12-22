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
}
