//! The ways to a model. Each file knows one provider's format and turns it into the shapes in model.rs.
mod responses;

use crate::model::{Failed, Provider};
use serde_json::Value;
use std::time::Duration;

/// The one a run's route names (machine/engine/route.py): `api`, and what that one needs (address, key, model).
pub fn provider(route: &Value, client: reqwest::Client) -> Result<Box<dyn Provider>, Failed> {
    match route["api"].as_str().unwrap_or("responses") {
        "responses" => Ok(Box::new(responses::Responses::new(client, route))),
        _ => Err("unknown_provider".into()),
    }
}

/// One for all runs: they share its open connection. HTTP/2 where the provider has it, looked after between runs.
pub fn client() -> reqwest::Client {
    reqwest::Client::builder()
        .redirect(reqwest::redirect::Policy::none())
        .connect_timeout(Duration::from_secs(20))
        .pool_idle_timeout(Duration::from_secs(300))
        .http2_keep_alive_interval(Duration::from_secs(30))
        .http2_keep_alive_timeout(Duration::from_secs(10))
        .http2_adaptive_window(true)
        .build()
        .expect("TLS is built in")
}

fn has(text: &str, words: &[&str]) -> bool {
    words.iter().any(|word| text.contains(word))
}

/// The provider's words are read here and go no further. Order matters: a rate limit can say "too many tokens" too.
fn code(status: Option<u16>, text: &str) -> &'static str {
    let text = &text.to_lowercase();
    let spent = has(text, &["insufficient_quota", "insufficient quota", "usage limit", "usage_limit", "quota exceeded", "credit balance", "billing"]);
    let busy = has(text, &["rate_limit", "rate limit", "too many requests"]);
    let long = has(text, &["context_length_exceeded", "context window", "context length", "too many tokens", "prompt is too long", "request_too_large"]);
    match status {
        Some(402) => "usage_limited",
        Some(429) if spent => "usage_limited",
        Some(429) => "rate_limited",
        Some(413) => "context_overflow",
        _ if long && !busy => "context_overflow",
        Some(401 | 403) => "auth_failed",
        Some(408 | 409) => "provider_error",
        Some(status) if status < 500 => "refused",
        _ if spent => "usage_limited",
        _ if busy => "rate_limited",
        _ => "provider_error",
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn why_there_is_no_answer() {
        for (status, text, expected) in [
            (Some(429), "{\"code\":\"rate_limit_exceeded\"}", "rate_limited"),
            (Some(429), "Too many tokens, please wait", "rate_limited"),
            (Some(429), "insufficient_quota", "usage_limited"),
            (Some(400), "{\"code\":\"context_length_exceeded\"}", "context_overflow"),
            (Some(413), "", "context_overflow"),
            (Some(400), "bad", "refused"),
            (Some(401), "", "auth_failed"),
            (Some(503), "overloaded", "provider_error"),
            (None, "{\"code\":\"rate_limit_exceeded\"}", "rate_limited"),
            (None, "Your input exceeds the context window of this model", "context_overflow"),
        ] {
            assert_eq!(code(status, text), expected, "{status:?} {text}");
        }
    }
}
