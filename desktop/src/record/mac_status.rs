//! Recording coverage and its warning, independent of macOS devices and clocks.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub(super) enum Playback {
    Unsupported,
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
    PlaybackUnsupported,
    PlaybackUnavailable,
    PlaybackUnheard,
}

impl Warning {
    #[cfg(target_os = "macos")]
    pub fn code(self) -> &'static str {
        match self {
            Self::MicUnavailable => "record_mac_input_only_playback",
            Self::PlaybackUnsupported => "record_mac_output_unsupported",
            Self::PlaybackUnavailable => "record_mac_output_missing",
            Self::PlaybackUnheard => "record_mac_output_unheard",
        }
    }

    pub fn settings(self) -> Option<bool> {
        match self {
            Self::MicUnavailable => Some(false),
            Self::PlaybackUnsupported => None,
            Self::PlaybackUnavailable | Self::PlaybackUnheard => Some(true),
        }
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
            Playback::Unsupported => Some(Warning::PlaybackUnsupported),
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
        for playback in [Playback::Open, Playback::Missing, Playback::Unsupported] {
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
        let old_mac = Sources { playback: Playback::Unsupported, ..BOTH };
        assert_eq!(coverage.observe(old_mac, true, &[0; 10]), (Some(Warning::PlaybackUnsupported), true));
        assert_eq!(Warning::PlaybackUnsupported.settings(), None);
        assert_eq!(Warning::MicUnavailable.settings(), Some(false));
        assert_eq!(Warning::PlaybackUnavailable.settings(), Some(true));
        assert_eq!(Warning::PlaybackUnheard.settings(), Some(true));
    }
}
