//! The model file (convert.py), mapped: pages come in when they are first used, and the system may drop them again.
use memmap2::{Advice, Mmap};
use serde_json::Value;
use std::collections::HashMap;

pub struct ModelFile {
    map: Mmap,
    sections: HashMap<String, (usize, usize)>,
    pub header: Value,
}

impl ModelFile {
    pub fn open(path: &str) -> Result<Self, String> {
        let file = std::fs::File::open(path).map_err(|e| format!("{path}: {e}"))?;
        // Safety: the installer puts a model in place by renaming, never by writing over it
        let map = unsafe { Mmap::map(&file) }.map_err(|e| e.to_string())?;
        if map.len() < 8 || &map[..4] != b"TMV1" {
            return Err("not a model file".into());
        }
        let size = u32::from_le_bytes(map[4..8].try_into().unwrap()) as usize;
        let header: Value = serde_json::from_slice(map.get(8..8 + size).ok_or("cut short")?).map_err(|e| e.to_string())?;
        let mut sections = HashMap::new();
        for (name, at) in header["sections"].as_object().ok_or("no sections")? {
            let (a, n) = (at[0].as_u64().unwrap_or(0) as usize, at[1].as_u64().unwrap_or(0) as usize);
            if a % 64 != 0 || a.checked_add(n).map_or(true, |end| end > map.len()) {
                return Err(format!("section {name}"));
            }
            sections.insert(name.clone(), (a, n));
        }
        // looked up here and there: reading ahead would only bring in pages nobody needs
        for name in ["table", "pairs"] {
            if let Some(&(a, n)) = sections.get(name) {
                let _ = map.advise_range(Advice::Random, a, n);
            }
        }
        Ok(ModelFile { map, sections, header })
    }

    pub fn number(&self, name: &str) -> usize {
        self.header[name].as_u64().unwrap_or(0) as usize
    }

    /// A section as numbers of one plain type.
    pub fn slice<T: Plain>(&self, name: &str) -> &[T] {
        let &(a, n) = self.sections.get(name).unwrap_or_else(|| panic!("no section {name}"));
        let bytes = &self.map[a..a + n];
        // Safety: T is a plain number (Plain), the section starts at a multiple of 64 and mappings at a page
        unsafe { std::slice::from_raw_parts(bytes.as_ptr() as *const T, n / std::mem::size_of::<T>()) }
    }
}

pub trait Plain: Copy {}
impl Plain for u8 {}
impl Plain for i8 {}
impl Plain for u16 {}
impl Plain for u32 {}
impl Plain for u64 {}
impl Plain for f32 {}
