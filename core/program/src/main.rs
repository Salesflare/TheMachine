//! One question at a time: a letter, the length (4 bytes, little-endian) and the bytes; the answer: 0 or 1 (refused),
//! the length and the bytes. Lists of texts are each a length and its bytes. Its stdin closed means the app is gone.
//! v version, f fold a list, n new vectors (dims), a add rows, s scores for a probe
use std::io::{self, BufReader, BufWriter, Read, Write};

fn number(bytes: &[u8]) -> Option<usize> {
    Some(u32::from_le_bytes(bytes.get(..4)?.try_into().ok()?) as usize)
}

fn texts(mut rest: &[u8]) -> Option<Vec<&str>> {
    let mut out = Vec::new();
    while !rest.is_empty() {
        let end = 4 + number(rest)?;
        out.push(std::str::from_utf8(rest.get(4..end)?).ok()?);
        rest = &rest[end..];
    }
    Some(out)
}

fn answer(kind: u8, body: &[u8], vectors: &mut Option<machine_core::Vectors>) -> Option<Vec<u8>> {
    match kind {
        b'v' => Some(env!("CARGO_PKG_VERSION").as_bytes().to_vec()),
        b'f' => {
            let mut out = Vec::with_capacity(body.len());
            for text in texts(body)? {
                let folded = machine_core::fold(text);
                out.extend((folded.len() as u32).to_le_bytes());
                out.extend(folded.as_bytes());
            }
            Some(out)
        }
        b'n' => {
            *vectors = Some(machine_core::Vectors::new(number(body)?)?);
            Some(Vec::new())
        }
        b'a' => vectors.as_mut()?.add(body).then(Vec::new),
        b's' => {
            let probe: Vec<i8> = body.iter().map(|b| *b as i8).collect();
            Some(vectors.as_ref()?.scores(&probe)?.iter().flat_map(|s| s.to_le_bytes()).collect())
        }
        _ => None,
    }
}

fn main() -> io::Result<()> {
    let (mut input, mut output) = (BufReader::new(io::stdin().lock()), BufWriter::new(io::stdout().lock()));
    let mut vectors = None;
    let mut head = [0u8; 5];
    while input.read_exact(&mut head).is_ok() {
        let mut body = vec![0u8; u32::from_le_bytes([head[1], head[2], head[3], head[4]]) as usize];
        input.read_exact(&mut body)?;
        let found = answer(head[0], &body, &mut vectors);
        output.write_all(&[u8::from(found.is_none())])?;
        let found = found.unwrap_or_default();
        output.write_all(&(found.len() as u32).to_le_bytes())?;
        output.write_all(&found)?;
        output.flush()?;
    }
    Ok(())
}
