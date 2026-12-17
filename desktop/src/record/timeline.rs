//! Align independent devices to one clock, using each packet's timestamp rather than counting device samples.
#[cfg(any(windows, test))]
use super::RATE;
use super::STEP;

const CAPACITY: usize = 4 * STEP;

#[cfg(any(windows, test))]
pub(super) fn frames(qpc_100ns: u64) -> u64 {
    // Round to the nearest 16 kHz sample. Use one origin for every device.
    ((u128::from(qpc_100ns) * u128::from(RATE) + 5_000_000) / 10_000_000) as u64
}

/// A match to a mic session beats ordinary desktop sound. An explicitly selected, non-default
/// endpoint is considered only if it matches. The caller breaks ties in default role order.
#[cfg(any(windows, test))]
pub(super) fn output_rank(mic: &[u32], output: &[u32], is_default: bool) -> Option<u8> {
    if output.iter().any(|p| *p != 0 && mic.contains(p)) {
        Some(0)
    } else {
        is_default.then_some(if output.is_empty() { 2 } else { 1 })
    }
}

pub(super) struct Track {
    first: u64,
    samples: Vec<i16>,
}

impl Track {
    pub fn new(first: u64) -> Self {
        Self { first, samples: vec![0; CAPACITY] }
    }

    pub fn reset(&mut self, first: u64) {
        self.first = first;
        self.samples.fill(0);
    }

    pub fn put(&mut self, at: u64, input: &[i16]) {
        let first = self.first.max(at);
        let end = (self.first + CAPACITY as u64).min(at + input.len() as u64);
        if first < end {
            let input = &input[(first - at) as usize..(end - at) as usize];
            let index = first as usize % CAPACITY;
            let tail = input.len().min(CAPACITY - index);
            self.samples[index..index + tail].copy_from_slice(&input[..tail]);
            self.samples[..input.len() - tail].copy_from_slice(&input[tail..]);
        }
    }

    pub fn take(&mut self, into: &mut [i16]) {
        let index = self.first as usize % CAPACITY;
        let tail = into.len().min(CAPACITY - index);
        let (end, start) = into.split_at_mut(tail);
        let (end_ring, start_ring) = self.samples.split_at_mut(index);
        let end_ring = &mut end_ring[..start.len()];
        let start_ring = &mut start_ring[..tail];
        end.copy_from_slice(start_ring);
        start.copy_from_slice(end_ring);
        start_ring.fill(0);
        end_ring.fill(0);
        self.first += into.len() as u64;
    }
}

/// Try the endpoints in preference order, keeping the open stream if it still wins.
/// In particular, keep using a working fallback if the preferred device still won't open.
#[cfg(any(windows, test))]
pub(super) fn choose<K: PartialEq, S, E>(
    stream: &mut Option<(K, S)>, order: impl IntoIterator<Item = K>,
    mut open: impl FnMut(&K) -> Result<S, E>,
) -> Result<bool, Option<E>> {
    let mut error = None;
    for key in order {
        if stream.as_ref().is_some_and(|(id, _)| *id == key) {
            return Ok(false);
        }
        match open(&key) {
            Ok(next) => {
                *stream = Some((key, next));
                return Ok(true);
            }
            Err(e) => {
                if error.is_none() {
                    error = Some(e);
                }
            }
        }
    }
    *stream = None;
    Err(error)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn no_playback_packets_means_silence_then_sound_resumes_at_its_timestamp() {
        let mut track = Track::new(20_000);
        track.put(20_000 + STEP as u64 + 2, &[123, -321]);
        let mut block = [99; STEP];
        track.take(&mut block);
        assert_eq!(block, [0; STEP]);
        track.take(&mut block);
        assert_eq!(block[..5], [0, 0, 123, -321, 0]);
        track.take(&mut block);
        assert_eq!(block, [0; STEP]);
    }

    #[test]
    fn opposite_device_clock_rates_stay_in_step_over_two_hours() {
        let mut mic = Track::new(0);
        let mut output = Track::new(0);
        let mut block = [0; STEP];
        let mut both = [0; STEP];
        let mut peaks = [0; 2];
        for second in 0..7200u64 {
            for tenth in 0..10 {
                let t = second * 10_000_000 + tenth * 1_000_000;
                let at = frames(t);
                // Fast vs. slow clocks at +/-625 ppm: packet length differs from wall time.
                // Both blocks begin at the same timestamp, all the way to the end.
                mic.put(at, &[1; STEP + 1]);
                output.put(at, &[2; STEP - 1]);
                mic.take(&mut block);
                output.take(&mut both);
                assert!(block[..STEP - 1].iter().all(|&s| s == 1));
                assert!(both[..STEP - 1].iter().all(|&s| s == 2));
                peaks[0] += usize::from(block[0] == 1);
                peaks[1] += usize::from(both[0] == 2);
            }
        }
        assert_eq!(peaks, [72_000; 2]);
    }

    #[test]
    fn switching_devices_discards_old_packets_and_falls_back_when_needed() {
        let mut stream = None;
        let open = |id: &&'static str| if *id == "unavailable" { Err("lost") } else { Ok(*id) };
        assert_eq!(choose(&mut stream, ["unavailable", "built-in"], open), Ok(true));
        assert_eq!(choose(&mut stream, ["unavailable", "built-in"], open), Ok(false));
        assert_eq!(choose(&mut stream, ["headset", "built-in"], open), Ok(true));
        assert_eq!(stream, Some(("headset", "headset")));
        let mut track = Track::new(0);
        track.put(0, &[99; STEP]);
        track.reset(40);
        track.put(38, &[1, 2, 3, 4]);
        let mut out = [0; STEP];
        track.take(&mut out);
        assert_eq!(out[..3], [3, 4, 0]);
        assert_eq!(choose(&mut stream, ["unavailable"], open), Err(Some("lost")));
        assert_eq!(stream, None);
    }

    #[test]
    fn the_call_headset_wins_over_unrelated_desktop_sound() {
        let mic = [11];
        assert!(output_rank(&mic, &[11], false) < output_rank(&mic, &[42], true));
        assert_eq!(output_rank(&mic, &[42], false), None);
        assert_eq!(output_rank(&mic, &[], true), Some(2));
        assert_eq!(output_rank(&[0], &[0], true), Some(1)); // a system session isn't an app match
    }
}
