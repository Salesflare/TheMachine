//! `the-machine-engine pcm <most seconds>`: a voice note (Ogg with Opus in it, as WhatsApp and Telegram send them) on stdin, the same
//! sound as 16 kHz mono 16-bit PCM on stdout, for the speech model on this computer (machine/voice/voice_notes.py). Strangers send these, so
//! they are read here, in a program of its own that ends, by a decoder without `unsafe`, and never by the app or the speech model.
//! Written out while it is read: a small file that claims hours of sound stops at the most seconds, and nothing of it counts then.
use opuscule::{sample_to_i16, Channels, Decoder, SampleRate};
use std::io::{Read, Write};

const GIVEN: u64 = 25_000_000; // bytes, the most a provider takes too
const RATE: u32 = 16_000;
const LONGEST: usize = 16_000 * 120 / 1000; // samples of one packet: 120 ms

pub fn command(seconds: usize) -> bool {
    let mut given = Vec::new();
    if std::io::stdin().lock().take(GIVEN + 1).read_to_end(&mut given).is_err() || given.len() as u64 > GIVEN {
        return false;
    }
    let mut out = std::io::BufWriter::new(std::io::stdout().lock());
    pcm(&given, seconds, &mut out).is_some() && out.flush().is_ok()
}

/// None: not one of these, damaged, or longer than that.
fn pcm(given: &[u8], seconds: usize, out: &mut impl Write) -> Option<()> {
    let (packets, end) = packets(given)?;
    let (head, sound) = (packets.first()?, packets.get(2..)?); // the second one has only the name of the program that made it
    // RFC 7845, 5.1: a version, the channels, how much of the start is left out (at 48 kHz), and more than two channels say so
    if !head.starts_with(b"OpusHead") || head.len() < 19 || head[8] >> 4 != 0 || !matches!(head[9], 1 | 2) || head[18] != 0 {
        return None;
    }
    let skip = u16::from_le_bytes([head[10], head[11]]) as u64;
    let mut left_out = (skip / 3) as usize;
    let mut left = (end.checked_sub(skip)? / 3) as usize; // where the last page says it ends: the last packet has more
    if left == 0 || left > seconds * RATE as usize {
        return None;
    }
    let mut decoder = Decoder::new(SampleRate::Hz16000, Channels::Mono); // stereo comes out as one
    let mut made = [0f32; LONGEST];
    for packet in sound {
        let count = decoder.decode(Some(packet), &mut made, false).ok()?;
        let from = left_out.min(count);
        left_out -= from;
        let samples = &made[from..count.min(from + left)];
        left -= samples.len();
        for &sample in samples {
            out.write_all(&sample_to_i16(sample).to_le_bytes()).ok()?;
        }
        if left == 0 {
            break;
        }
    }
    Some(())
}

/// The packets of the first stream in the file, and where its last page says it ends (samples at 48 kHz).
type Stream = (Vec<Vec<u8>>, u64);

fn packets(mut given: &[u8]) -> Option<Stream> {
    let (mut found, mut open, mut stream, mut end) = (Vec::new(), Vec::new(), None, 0);
    while !given.is_empty() {
        let head = given.get(..27)?;
        if &head[..5] != b"OggS\0" {
            return None;
        }
        let sizes = given.get(27..27 + head[26] as usize)?;
        let mut from = 27 + sizes.len();
        let next = from + sizes.iter().map(|&size| size as usize).sum::<usize>();
        let page = given.get(..next)?;
        if checksum(page) != u32::from_le_bytes(head[22..26].try_into().ok()?) {
            return None;
        }
        if *stream.get_or_insert(&head[14..18]) == &head[14..18] {
            for &size in sizes {
                open.extend_from_slice(&page[from..from + size as usize]);
                from += size as usize;
                if size < 255 {
                    found.push(std::mem::take(&mut open));
                }
            }
            let at = u64::from_le_bytes(head[6..14].try_into().ok()?);
            if at != u64::MAX {
                end = at;
            }
        }
        given = &given[next..];
    }
    open.is_empty().then_some((found, end))
}

/// Ogg's own (RFC 3533, 6): CRC-32 without turning the bits around, over the page with its checksum as zeros.
fn checksum(page: &[u8]) -> u32 {
    page.iter().enumerate().fold(0u32, |sum, (at, &byte)| {
        let byte = if (22..26).contains(&at) { 0 } else { byte };
        (0..8).fold(sum ^ (byte as u32) << 24, |sum, _| sum << 1 ^ if sum >> 31 == 1 { 0x04c1_1db7 } else { 0 })
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    /// Half a second of a 440 Hz tone (ffmpeg, libopus, 48 kHz, 20 ms packets), and the same in stereo.
    const MONO: &[u8] = include_bytes!("tests/tone.ogg");
    const STEREO: &[u8] = include_bytes!("tests/tone-stereo.ogg");

    fn heard(given: &[u8], seconds: usize) -> Option<Vec<i16>> {
        let mut out = Vec::new();
        pcm(given, seconds, &mut out)?;
        Some(out.chunks(2).map(|two| i16::from_le_bytes([two[0], two[1]])).collect())
    }

    #[test]
    fn a_tone_comes_out_as_that_tone() {
        for given in [MONO, STEREO] {
            let made = heard(given, 600).unwrap();
            assert_eq!(made.len(), 8000);
            let turns = made.windows(2).filter(|two| two[0] < 0 && two[1] >= 0).count();
            assert!((218..=222).contains(&turns), "{turns}"); // 440 a second
            assert!((3000..12_000).contains(made.iter().max().unwrap()));
        }
    }

    #[test]
    fn what_is_damaged_or_something_else_gives_nothing() {
        assert!(heard(b"", 600).is_none());
        assert!(heard(b"RIFF....WAVE", 600).is_none());
        for cut in 1..MONO.len() {
            let _ = heard(&MONO[..cut], 600); // never a panic
        }
        assert!(heard(&MONO[..MONO.len() - 1], 600).is_none());
        for at in 0..MONO.len() {
            let mut other = MONO.to_vec();
            other[at] ^= 0x40;
            assert!(heard(&other, 600).is_none(), "{at}"); // every page has a checksum
        }
    }

    #[test]
    fn a_file_that_claims_hours_gives_nothing() {
        let mut long = MONO.to_vec();
        let last = (0..long.len() - 4).rev().find(|&at| &long[at..at + 4] == b"OggS").unwrap();
        long[last + 6..last + 14].copy_from_slice(&(48_000u64 * 7200).to_le_bytes());
        let sum = checksum(&long[last..]).to_le_bytes();
        long[last + 22..last + 26].copy_from_slice(&sum);
        assert!(heard(&long, 600).is_none());
        assert!(heard(&long, 7200).unwrap().len() < 9000); // allowed that long: only what is there
    }
}
