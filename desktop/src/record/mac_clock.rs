//! Place packets from separate devices on the same 16 kHz host clock.
use super::{RATE, STEP};

/// The most 16 kHz samples of one packet: 400 ms, the longest AVAudioEngine gives and all a track holds.
pub(super) const PACKET: usize = 4 * STEP;

/// A packet this can take. AVAudioEngine's are 100 to 400 ms, so their frames grow with the device's rate.
pub(super) fn fits(count: usize, stride: usize, rate: f64) -> bool {
    count > 0 && (1..=32).contains(&stride) && (8_000.0..=384_000.0).contains(&rate)
        && count as f64 * f64::from(RATE) <= PACKET as f64 * rate
}

pub(super) fn frames(ns: u64) -> u64 {
    ((u128::from(ns) * u128::from(RATE) + 500_000_000) / 1_000_000_000) as u64
}

/// Volume average while downsampling. Round the absolute start and end, so packet boundaries
/// don't accumulate a fractional-frame error at rates such as 44.1 kHz.
pub(super) fn mono(
    ns: u64, rate: f64, input: &[f32], stride: usize, output: &mut [i16],
) -> (u64, usize) {
    let at = frames(ns);
    let len = input.len().div_ceil(stride);
    let duration = (len as f64 * 1e9 / rate).round() as u64;
    let count = ((frames(ns + duration) - at) as usize).min(output.len());
    for (i, out) in output[..count].iter_mut().enumerate() {
        let from = i * len / count;
        let end = ((i + 1) * len / count).max(from + 1);
        let sum: f32 = (from..end).map(|n| input[n * stride]).sum();
        *out = (sum * (32768.0 / (end - from) as f32)) as i16;
    }
    (at, count)
}

#[derive(Debug, PartialEq)]
pub(super) enum Gap {
    None,
    /// The recorder itself was late: go on from live sound, with the open devices.
    Stall,
    /// The Mac slept: open the devices again too.
    Sleep,
}

// mach_absolute_time stops in sleep. A growing difference with the continuous clock still shows it.
pub(super) fn gap(cursor: u64, at: u64, slept_before: u64, slept_now: u64) -> Gap {
    if slept_now.saturating_sub(slept_before) > 250_000_000 {
        Gap::Sleep
    } else if at.saturating_sub(cursor) > u64::from(RATE) / 2 {
        Gap::Stall
    } else {
        Gap::None
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn downmix_clock_does_not_lose_frames_at_fractional_packet_boundaries() {
        let mut next = frames(91_000_000_013);
        let origin = next;
        let input = [0.5, -1.0].repeat(511); // first channel of an interleaved input
        let mut step = [0; 500];
        for i in 0..4410 {
            let ns = 91_000_000_013 + (i * 511 * 1_000_000_000u64 + 22_050) / 44_100;
            let (at, n) = mono(ns, 44_100.0, &input, 2, &mut step);
            assert_eq!(at, next);
            assert!(step[..n].iter().all(|&s| s == 16384));
            next = at + n as u64;
        }
        assert_eq!(next - origin, 51_100 * 16);
    }

    #[test]
    fn only_sleep_reopens_devices_and_a_stall_goes_on_from_live_audio() {
        assert_eq!(gap(1000, 4200, 75_000, 100_000), Gap::None);
        assert_eq!(gap(1000, 44_000, 75_000, 100_000), Gap::Stall);
        assert_eq!(gap(1000, 4200, 75_000, 7_000_000_000), Gap::Sleep);
        assert_eq!(gap(1000, 44_000, 75_000, 7_000_000_000), Gap::Sleep);
    }

    #[test]
    fn packets_of_100_to_400_ms_fit_at_every_device_rate() {
        let mut block = [0; PACKET + 1];
        for rate in [8_000usize, 16_000, 24_000, 44_100, 48_000, 88_200, 96_000, 192_000, 384_000] {
            for tenths in [1, 4] {
                let input = vec![0.5; rate * tenths / 10];
                assert!(fits(input.len(), 1, rate as f64), "{rate} Hz, {tenths}00 ms");
                let (_, n) = mono(7_000_000_013, rate as f64, &input, 1, &mut block);
                assert!(n.abs_diff(STEP * tenths) <= 1);
                assert!(block[..n].iter().all(|&s| s == 16384));
            }
        }
        assert!(!fits(0, 1, 48_000.0) && !fits(4800, 0, 48_000.0) && !fits(4800, 1, f64::NAN) && !fits(48_000, 1, 48_000.0));
    }
}
