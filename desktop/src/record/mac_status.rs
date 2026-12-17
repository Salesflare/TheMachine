//! Recording coverage and its warning, and when to open a device again, independent of macOS devices and clocks.
use std::time::Duration;

/// A device that just opened gets this long for its first packet: a Bluetooth headset needs a moment.
const SETTLE: Duration = Duration::from_secs(3);

pub(super) fn reopen(open: bool, changed: bool, delivers: bool, age: Duration) -> bool {
    changed || !open || !delivers && age >= SETTLE
}

/// A tap opened before the person allowed system audio can go on giving zeros. Until any sound was heard, open another:
/// often in the first minute, while macOS asks, then now and then (allowed later, in System Settings).
pub(super) fn retry_silent_tap(heard: bool, recording: Duration, age: Duration) -> bool {
    !heard && age >= Duration::from_secs(if recording < Duration::from_secs(60) { 5 } else { 30 })
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub(super) enum Playback {
    Denied,
    Missing,
    Open,
}

impl Playback {
    pub fn needs_confirmation(self) -> bool {
        self == Self::Denied
    }
}

#[derive(Clone, Copy)]
pub(super) struct Sources {
    pub mic: bool,
    pub playback: Playback,
}

impl Sources {
    pub fn can_record(self) -> bool {
        self.mic || self.playback == Playback::Open
    }
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub(super) enum Warning {
    MicUnavailable,
    PlaybackUnavailable,
    PlaybackUnheard,
}

impl Warning {
    #[cfg(target_os = "macos")]
    pub fn code(self) -> &'static str {
        match self {
            Self::MicUnavailable => "record_mac_input_only_playback",
            Self::PlaybackUnavailable => "record_mac_output_missing",
            Self::PlaybackUnheard => "record_mac_output_unheard",
        }
    }

    /// Which settings help: system audio, or else the microphone.
    pub fn system_audio(self) -> bool {
        self != Self::MicUnavailable
    }
}

#[derive(Default)]
pub(super) struct Coverage {
    heard: bool,
    quiet_frames: usize,
    warned_quiet: bool,
    previous: Option<Warning>,
}

impl Coverage {
    pub fn new(initial: Playback) -> Self {
        // The start dialog has already explained an explicit refusal.
        Self { previous: initial.needs_confirmation().then_some(Warning::PlaybackUnavailable), ..Self::default() }
    }

    pub fn observe(&mut self, sources: Sources, recorded: bool, playback: &[i16]) -> (Option<Warning>, bool) {
        let limit = 120 * super::RATE as usize;
        let warning = match sources.playback {
            Playback::Missing | Playback::Denied => Some(Warning::PlaybackUnavailable),
            Playback::Open => {
                if recorded && !self.heard {
                    // Core Audio can start successfully and then supply exact zeros after a privacy refusal.
                    // A packet, or sound from the microphone, is not evidence of computer sound.
                    self.heard = playback.iter().any(|&sample| sample != 0);
                    self.quiet_frames = limit.min(self.quiet_frames + playback.len());
                }
                if !self.heard && self.quiet_frames >= limit {
                    Some(Warning::PlaybackUnheard)
                } else if !sources.mic {
                    Some(Warning::MicUnavailable)
                } else {
                    None
                }
            }
        };
        let changed = std::mem::replace(&mut self.previous, warning) != warning;
        let show = match warning {
            Some(Warning::PlaybackUnheard) => !std::mem::replace(&mut self.warned_quiet, true),
            Some(_) => changed,
            None => false,
        };
        (warning, show)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    const SEC: usize = super::super::RATE as usize;
    const BOTH: Sources = Sources { mic: true, playback: Playback::Open };

    #[test]
    fn only_a_refusal_needs_confirmation_before_recording() {
        assert!(Playback::Denied.needs_confirmation());
        for playback in [Playback::Open, Playback::Missing] {
            assert!(!playback.needs_confirmation());
        }
    }

    #[test]
    fn starts_silent_and_warns_after_two_minutes_of_recorded_silence() {
        let mut coverage = Coverage::default();
        for _ in 0..119 {
            assert_eq!(coverage.observe(BOTH, true, &[0; SEC]), (None, false));
        }
        assert_eq!(coverage.observe(BOTH, false, &[4; SEC]), (None, false)); // paused: neither sound nor time counts
        assert_eq!(coverage.observe(BOTH, true, &[0; SEC]), (Some(Warning::PlaybackUnheard), true));
        assert_eq!(coverage.observe(BOTH, true, &[0; SEC]), (Some(Warning::PlaybackUnheard), false));
        let lost = Sources { playback: Playback::Missing, ..BOTH };
        assert_eq!(coverage.observe(lost, true, &[0; SEC]), (Some(Warning::PlaybackUnavailable), true));
        assert_eq!(coverage.observe(BOTH, true, &[0; SEC]), (Some(Warning::PlaybackUnheard), false));
        assert_eq!(coverage.observe(BOTH, true, &[4]), (None, false)); // audio starts arriving
        for _ in 0..120 {
            assert_eq!(coverage.observe(BOTH, true, &[0; SEC]), (None, false));
        }
    }

    #[test]
    fn either_source_can_carry_on_until_the_other_returns() {
        let mic_only = Sources { mic: true, playback: Playback::Missing };
        let playback_only = Sources { mic: false, playback: Playback::Open };
        let neither = Sources { mic: false, playback: Playback::Missing };
        let mut coverage = Coverage::default();
        assert!(mic_only.can_record() && playback_only.can_record());
        assert!(!neither.can_record());
        for (sources, warning) in [(mic_only, Some(Warning::PlaybackUnavailable)), (BOTH, None),
                                   (playback_only, Some(Warning::MicUnavailable)), (BOTH, None),
                                   (mic_only, Some(Warning::PlaybackUnavailable))] {
            assert_eq!(coverage.observe(sources, true, &[0; 10]), (warning, warning.is_some()));
        }
        let denied = Sources { playback: Playback::Denied, ..BOTH };
        assert_eq!(Coverage::new(Playback::Denied).observe(denied, true, &[0; 10]),
                   (Some(Warning::PlaybackUnavailable), false)); // the start dialog already said it
        assert!(!Warning::MicUnavailable.system_audio());
        assert!(Warning::PlaybackUnavailable.system_audio() && Warning::PlaybackUnheard.system_audio());
    }

    #[test]
    fn a_device_slow_to_start_is_not_closed_before_its_first_packet() {
        let s = Duration::from_secs;
        assert!(!reopen(true, false, false, s(2)));
        assert!(reopen(true, false, false, s(3)));
        assert!(!reopen(true, false, true, s(600)));
        assert!(reopen(true, true, true, s(0)) && reopen(false, false, false, s(0)));
    }

    #[test]
    fn a_silent_tap_is_opened_again_until_sound_was_heard_once() {
        let s = Duration::from_secs;
        assert!(!retry_silent_tap(false, s(4), s(4)));
        assert!(retry_silent_tap(false, s(5), s(5))); // macOS's question was just answered
        assert!(!retry_silent_tap(false, s(90), s(5)));
        assert!(retry_silent_tap(false, s(90), s(30)));
        assert!(!retry_silent_tap(true, s(5), s(5)) && !retry_silent_tap(true, s(900), s(900)));
    }
}
