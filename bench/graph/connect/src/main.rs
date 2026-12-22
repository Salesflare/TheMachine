//! What only the way of connecting costs: every row opened and read as the kernel does, then as many bytes given back as
//! the kernel's summaries are. The two keys come first on stdin (never an argument, an environment variable or a file).
//!     connect pipe ANSWER_BYTES          rows on stdin: length, mail or not, text
//!     connect sqlite ANSWER_BYTES FILE   reads the rows from the database itself, read-only
#[allow(dead_code)]
#[path = "../../rust/src/rows.rs"]
mod rows;
#[allow(dead_code)]
#[path = "../../rust/src/seal.rs"]
mod seal;

use base64::Engine;
use serde::de::DeserializeSeed;
use std::io::{BufReader, Read, Write};
use std::time::Instant;

type Failed = Box<dyn std::error::Error>;

fn read(keys: &seal::Keys, text: &str, mail: bool) -> Result<rows::Meta, Failed> {
    let mut m = rows::Meta::default();
    rows::Fill { meta: &mut m, mail }.deserialize(&mut serde_json::Deserializer::from_str(text))?;
    if let Some(sealed) = m.sealed.take() {
        let raw = base64::engine::general_purpose::STANDARD.decode(sealed)?;
        let hidden = keys.open(&raw).ok_or("a sealed part did not open")?;
        rows::Fill { meta: &mut m, mail }.deserialize(&mut serde_json::Deserializer::from_str(&hidden))?;
    }
    Ok(m)
}

fn main() -> Result<(), Failed> {
    let args: Vec<String> = std::env::args().collect();
    let mut input = BufReader::with_capacity(1 << 20, std::io::stdin().lock());
    let mut both = [0u8; 64];
    input.read_exact(&mut both)?;
    let keys = seal::Keys { enc: both[..32].to_vec(), mac: both[32..].to_vec() };
    let (mut count, mut labels, mut working) = (0u64, 0usize, 0u128);
    let start = Instant::now();
    let mut one = |text: &str, mail: bool| -> Result<(), Failed> {
        let at = Instant::now();
        let m = read(&keys, text, mail)?;
        working += at.elapsed().as_nanos();
        labels += m.labels.len();
        count += 1;
        Ok(())
    };
    if args[1] == "pipe" {
        let mut head = [0u8; 5];
        let mut text = vec![];
        while input.read_exact(&mut head).is_ok() {
            text.resize(u32::from_le_bytes([head[0], head[1], head[2], head[3]]) as usize, 0);
            input.read_exact(&mut text)?;
            one(std::str::from_utf8(&text)?, head[4] == 1)?;
        }
    } else {
        let db = rusqlite::Connection::open_with_flags(&args[3], rusqlite::OpenFlags::SQLITE_OPEN_READ_ONLY)?;
        let mut found = db.prepare("SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE deleted=0 ORDER BY occurred_at,id")?;
        let mut rows = found.query([])?;
        while let Some(row) = rows.next()? {
            one(row.get_ref(4)?.as_str()?, row.get_ref(2)?.as_str()? == "gmail.message")?;
        }
    }
    let answer = format!("{{\"rows\":{count},\"labels\":{labels},\"working_ms\":{},\"all_ms\":{}}}\n", working / 1_000_000, start.elapsed().as_millis());
    let mut out = std::io::stdout().lock();
    out.write_all(answer.as_bytes())?;
    out.write_all(&vec![b'x'; args[2].parse()?])?;
    Ok(())
}
