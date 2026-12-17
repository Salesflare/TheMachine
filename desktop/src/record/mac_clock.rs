//! Place packets from separate devices on the same 16 kHz host clock.
use super::RATE;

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

// mach_absolute_time stops in sleep. A growing difference with the continuous clock still tells us to reopen.
pub(super) fn realign(cursor: u64, at: u64, slept_before: u64, slept_now: u64) -> bool {
    at.saturating_sub(cursor) > u64::from(RATE) / 2 || slept_now.saturating_sub(slept_before) > 250_000_000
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
    fn a_long_stall_or_sleep_restarts_from_live_audio() {
        assert!(!realign(1000, 4200, 75_000, 100_000));
        assert!(realign(1000, 44_000, 75_000, 100_000));
        assert!(realign(1000, 4200, 75_000, 7_000_000_000));
    }
}
