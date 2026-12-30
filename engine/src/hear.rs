//! `the-machine-engine hear <folder> <threads>`: the speech model on this computer (TinyASR, https://github.com/dkaraush/tinyasr). It
//! reads requests on stdin and answers on stdout, one at a time, until stdin closes (machine/voice/tiny.py):
//!
//!     request:  one JSON line {"bytes": n, "language": "nl" or null, "languages": ["en", "nl", …], "packs": {"nl": "file", …}}, then n
//!               bytes of 16 kHz mono 16-bit PCM
//!     answer:   one JSON line {"text": "…", "language": "nl", "words": [["…", from, to in seconds,
//!               joined to the one before], …]}, {"missing": "nl"} for a language whose pack isn't here, or {"error": "…"}
//!
//! The sound is only ever in memory. It opens files in that folder and nothing else: no connection, no port.
use serde_json::{json, Value};
use std::io::{BufRead, Read, Write};
use std::path::Path;
use tinyasr::{lid, Models, Transcription};

const MOST: usize = 16_000 * 2 * 60 * 15; // bytes: a quarter of an hour
const VOICE: &str = "silero_vad.onnx";

struct Ears<'a> {
    folder: &'a Path,
    threads: usize,
    tongue: lid::Model, // which language it is
    pack: Option<(String, Models)>,
}

pub fn command(folder: &str, threads: usize) -> bool {
    let folder = Path::new(folder);
    let Some(mut ears) = Ears::new(folder, threads.clamp(1, 8)) else { return false };
    let (mut given, mut out) = (std::io::stdin().lock(), std::io::stdout().lock());
    if writeln!(out, "{}", json!({"ready": true})).and_then(|_| out.flush()).is_err() {
        return false;
    }
    let mut line = String::new();
    loop {
        line.clear();
        if given.read_line(&mut line).unwrap_or(0) == 0 {
            return true;
        }
        let Ok(asked) = serde_json::from_str::<Value>(&line) else { return false };
        let Some(size) = asked["bytes"].as_u64().map(|size| size as usize).filter(|&size| size <= MOST) else { return false };
        let mut raw = vec![0; size];
        if given.read_exact(&mut raw).is_err() {
            return false;
        }
        let sound: Vec<f32> = raw.as_chunks::<2>().0.iter().map(|two| i16::from_le_bytes(*two) as f32 / 32_768.0).collect();
        let said = ears.answer(&asked, &sound).unwrap_or_else(|error| json!({"error": error}));
        if writeln!(out, "{said}").and_then(|_| out.flush()).is_err() {
            return false;
        }
    }
}

impl<'a> Ears<'a> {
    fn new(folder: &'a Path, threads: usize) -> Option<Self> {
        let mut tongue = lid::Model::from_bytes(&std::fs::read(folder.join("tinylid.bin")).ok()?).ok()?;
        tongue.set_vad(&std::fs::read(folder.join(VOICE)).ok()?).ok()?; // it tells by the speech alone
        tongue.set_threads(threads);
        Some(Ears { folder, threads, tongue, pack: None })
    }

    fn answer(&mut self, asked: &Value, sound: &[f32]) -> Result<Value, &'static str> {
        let named: Vec<&str> = asked["languages"].as_array().into_iter().flatten().filter_map(Value::as_str).collect();
        let language = match asked["language"].as_str() {
            Some(language) => language.to_string(),
            None => match self.tongue.detect(sound, &named) {
                Some((language, _)) => language,
                None => return Ok(json!({"text": "", "language": null})), // nobody spoke
            },
        };
        let Some(file) = asked["packs"][&language].as_str().filter(|file| !file.contains(['/', '\\'])) else {
            return Ok(json!({"missing": language}));
        };
        if self.pack.as_ref().is_none_or(|(name, _)| name != file) {
            self.pack = None; // one at a time in memory
            let mut models = Models::load_file(self.folder.join(file), self.folder.join(VOICE)).map_err(|_| "pack")?;
            models.set_threads(self.threads);
            self.pack = Some((file.to_string(), models));
        }
        let Some((_, models)) = &self.pack else { return Err("pack") };
        let mut heard = Transcription::new(models, &language, tinyasr::DEFAULT_BEAM).map_err(|_| "language")?;
        heard.push(sound);
        heard.finish();
        let (mut text, mut words) = (String::new(), Vec::new());
        for word in heard.flatten() {
            if !text.is_empty() && !word.join {
                text.push(' ');
            }
            text.push_str(&word.text);
            words.push(json!([word.text, word.start, word.end, word.join]));
        }
        Ok(json!({"text": text, "language": language, "words": words}))
    }
}
