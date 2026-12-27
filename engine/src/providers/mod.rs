//! The ways to a model. Each file knows one provider's format and turns it into the shapes in model.rs.
//!
//! Adding a provider:
//! - It speaks a way that is in WAYS: one row in PROVIDERS in machine/engine/route.py, nothing here.
//! - It speaks its own way: one file here with a `Format` (what to send) and a `Reader` (what one event means), its row in
//!   WAYS, and the row in route.py. Then its row in SPEAKS in tests/test_engine_providers.py, which puts it through the
//!   same tests as all others: tool calls, pictures, limits, and every kind of broken stream.
//! - Then a few real calls, and their day and outcome in CHECKED in route.py: until that is there, OpenClaw does its work.
mod completions;
mod messages;
mod ollama;
mod responses;
mod stream;

use crate::model::{Failed, Provider};
use completions::At;
use reqwest::header::HeaderMap;
use serde_json::Value;
use std::time::{Duration, SystemTime, UNIX_EPOCH};
use stream::{Format, Streamed};

/// Where a run's model is, as the app says it. No Debug: the key is never printed.
pub struct Route {
    base_url: String,
    key: String,
    sees: bool, // the model takes pictures in a tool's answer, says the app (machine/engine/tools/documents.py)
    pictures: bool, // and in a message; so unless the app says not
    headers: Vec<(String, String)>, // more of them; without a key, one of these has it
    model: String,
    window: u64,
    of: String, // whose an item's own part is: only the same way and model take it back
}

/// `api` in a run's route, and who speaks it.
const WAYS: &[(&str, fn(Route) -> Box<dyn Format>)] = &[
    ("responses", |route| Box::new(responses::Responses { route, plan: false })),
    ("chatgpt", |route| Box::new(responses::Responses { route, plan: true })), // the owner's ChatGPT plan, over their own official sign-in
    ("messages", |route| Box::new(messages::Messages { route })),
    ("completions", |route| Box::new(completions::Completions { route, at: At::Other })),
    ("gemini", |route| Box::new(completions::Completions { route, at: At::Gemini })),
    ("mistral", |route| Box::new(completions::Completions { route, at: At::Mistral })),
    ("openrouter", |route| Box::new(completions::Completions { route, at: At::OpenRouter })),
    ("ollama", |route| Box::new(ollama::Ollama { route })),
];

/// The one a run's route names (machine/engine/route.py).
pub fn provider(route: &Value, client: reqwest::Client) -> Result<Box<dyn Provider>, Failed> {
    let api = route["api"].as_str().unwrap_or("responses");
    let (_, way) = WAYS.iter().find(|(name, _)| *name == api).ok_or("unknown_provider")?;
    Ok(Box::new(Streamed { client, format: way(Route::read(route, api)) }))
}

impl Route {
    fn read(route: &Value, api: &str) -> Route {
        let text = |key: &str| route[key].as_str().unwrap_or_default().to_string();
        Route {
            base_url: text("base_url").trim_end_matches('/').to_string(),
            key: text("key"),
            sees: route["sees"].as_bool() == Some(true),
            pictures: route["pictures"].as_bool() != Some(false),
            headers: route["headers"].as_object().into_iter().flatten().filter_map(|(name, value)| Some((name.clone(), value.as_str()?.to_string()))).collect(),
            model: text("model"),
            window: route["window"].as_u64().unwrap_or(200_000),
            of: format!("{api} {} {}", text("model"), text("base_url").trim_end_matches('/')), // another provider can't read them
        }
    }

    #[cfg(test)]
    fn of(api: &str, model: &str) -> Route {
        Route::read(&serde_json::json!({"model": model}), api)
    }

    /// The key in `name` as this way has it, if there is one (a model at home needs none), and the others.
    fn heads(&self, name: &'static str, key: String) -> Vec<(&str, String)> {
        let key = (!self.key.is_empty()).then_some((name, key));
        key.into_iter().chain(self.headers.iter().map(|(name, value)| (name.as_str(), value.clone()))).collect()
    }

    fn bearer(&self) -> Vec<(&str, String)> {
        self.heads("Authorization", format!("Bearer {}", self.key))
    }
}

/// One for all runs: they share its open connection. HTTP/2 where the provider has it, looked after between runs.
pub fn client() -> reqwest::Client {
    reqwest::Client::builder()
        .user_agent("the-machine")
        .redirect(reqwest::redirect::Policy::none())
        .connect_timeout(Duration::from_secs(20))
        .pool_idle_timeout(Duration::from_secs(300))
        .http2_keep_alive_interval(Duration::from_secs(30))
        .http2_keep_alive_timeout(Duration::from_secs(10))
        .http2_adaptive_window(true)
        .build()
        .expect("TLS is built in")
}

/// A call's id as every provider takes it: they are each other's in a session that changed provider.
fn id(id: &str) -> String {
    if id.len() <= 64 && id.bytes().all(|b| b.is_ascii_alphanumeric() || b == b'_' || b == b'-') {
        return id.to_string();
    }
    format!("call_{:016x}", hash(id))
}

fn hash(text: &str) -> u64 {
    text.bytes().fold(0xcbf29ce484222325, |hash, b| (hash ^ u64::from(b)).wrapping_mul(0x100000001b3)) // FNV-1a
}

/// An id for a call that came without one: unlike all others of its session.
fn fresh(at: usize) -> String {
    let now = SystemTime::now().duration_since(UNIX_EPOCH).unwrap_or_default().as_nanos();
    format!("call_{:016x}", hash(&format!("{now} {at}")))
}

/// A call's arguments for a provider that wants them as an object, also when the model wrote something else.
fn object(arguments: &str) -> Value {
    serde_json::from_str(arguments).ok().filter(Value::is_object).unwrap_or_else(|| Value::Object(serde_json::Map::new()))
}

/// The same as the nine letters and digits that Mistral's older models want.
fn nine(id: &str) -> String {
    if id.len() == 9 && id.bytes().all(|b| b.is_ascii_alphanumeric()) {
        return id.to_string();
    }
    format!("{:09x}", hash(id) & 0xf_ffff_ffff)
}

/// A message or a tool's answer as this route can have it: its words and the pictures that go along. `takes`: it can hold
/// them here and the model sees them. One left out is said so: a run can move here from a model that was shown it.
fn given<'a>(output: &str, images: &'a [String], takes: bool) -> (String, Vec<&'a String>) {
    let shown: Vec<_> = images.iter().filter(|image| takes && picture(image).is_some()).collect();
    let left_out = if shown.len() < images.len() { "\n[You can't be shown the picture here. Don't guess what is in it.]" } else { "" };
    (format!("{output}{left_out}"), shown)
}

/// A picture (`data:image/png;base64,...`) as its kind and its base64.
fn picture(url: &str) -> Option<(&str, &str)> {
    url.strip_prefix("data:")?.split_once(";base64,")
}

fn number(value: &Value) -> u64 {
    value.as_u64().unwrap_or(0)
}

fn has(text: &str, words: &[&str]) -> bool {
    words.iter().any(|word| text.contains(word))
}

/// An error in an answer that had begun with a 200, in whatever shape: some put the status they meant in it.
fn failed(error: &Value) -> Failed {
    let text = error.to_string();
    let status = error["code"].as_u64().filter(|code| (400..600).contains(code)).map(|code| code as u16);
    Failed { code: code(status, &text), wait: wait_of(&HeaderMap::new(), &text), began: true }
}

/// The provider's words are read here and go no further. Order matters: a rate limit can say "too many tokens" too, and
/// "check your plan and billing details" is what Gemini says of its limit per minute.
fn code(status: Option<u16>, text: &str) -> &'static str {
    let text = &text.to_lowercase();
    let spent = has(text, &["insufficient_quota", "insufficient quota", "usage limit", "usage_limit", "spend_limit", "credit balance", "billing_error", "budget exceeded", "budget_exceeded", "key limit exceeded", "perday", "included_ai_cap"]);
    let busy = has(text, &["rate_limit", "rate limit", "too many requests", "resource_exhausted"]);
    let long = has(text, &["context_length", "context window", "context length", "too many tokens", "maximum number of tokens", "prompt is too long", "request_too_large"]);
    let gone = has(text, &["model_not_found", "model_not_allowed", "model not found", "not_found_error", "not a valid model", "no endpoints found", "must have data retention enabled"]) || (text.contains("model") && text.contains("does not exist"));
    match status {
        Some(402) => "usage_limited",
        Some(429) if spent => "usage_limited",
        Some(429) => "rate_limited",
        Some(413) => "context_overflow",
        _ if has(text, &["user_not_eligible", "route_not_supported", "chatpass_v2_"]) => "not_eligible",
        _ if has(text, &["valid api key", "api key not valid", "api_key_invalid", "invalid_api_key", "authentication_error", "invalid_user"]) => "auth_failed",
        _ if long && !busy => "context_overflow",
        Some(404) => "no_model",
        Some(400..=403) if spent => "usage_limited",
        Some(403) if has(text, &["flagged", "moderation"]) => "refused",
        Some(401 | 403) => "auth_failed",
        Some(408 | 409) => "provider_error",
        Some(400..=499) if gone => "no_model",
        Some(status) if status < 500 => "refused",
        _ if spent => "usage_limited",
        _ if busy => "rate_limited",
        _ if gone => "no_model",
        _ => "provider_error",
    }
}

/// Seconds until it can work again, where the provider says so: in a header, or in Gemini's answer ("retryDelay": "34s").
fn wait_of(headers: &HeaderMap, text: &str) -> Option<u64> {
    let header = |name: &str| headers.get(name)?.to_str().ok()?.trim().parse::<f64>().ok();
    let reset = || {
        let at = header("x-ratelimit-reset").filter(|at| *at > 1e12)?; // OpenRouter: the moment, in milliseconds
        Some(at / 1000.0 - SystemTime::now().duration_since(UNIX_EPOCH).ok()?.as_secs_f64())
    };
    let delay = || text.split_once("\"retryDelay\"")?.1.split('"').nth(1)?.strip_suffix('s')?.parse::<f64>().ok();
    let wait = header("retry-after").or_else(reset).or_else(delay)?;
    Some(wait.max(0.0).ceil() as u64)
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
            (Some(429), "You exceeded your current quota, please check your plan and billing details. RESOURCE_EXHAUSTED GenerateRequestsPerMinutePerProjectPerModel", "rate_limited"),
            (Some(429), "You exceeded your current quota. GenerateRequestsPerDayPerProjectPerModel-FreeTier", "usage_limited"),
            (Some(429), "{\"type\":\"rate_limit_error\",\"details\":{\"error_code\":\"enforced_spend_limit_reached\"}}", "usage_limited"),
            (Some(429), "subscription_sharing_usage_limit_exceeded", "usage_limited"),
            (None, "subscription_sharing_usage_limit_exceeded", "usage_limited"),
            (None, "subscription_sharing_usage_unavailable", "provider_error"),
            (Some(403), "subscription_sharing_user_not_eligible", "not_eligible"),
            (Some(401), "subscription_sharing_invalid_user", "auth_failed"),
            (Some(400), "You have reached your specified API usage limits.", "usage_limited"),
            (Some(400), "Your credit balance is too low to access the Anthropic API", "usage_limited"),
            (Some(400), "{\"code\":\"context_length_exceeded\"}", "context_overflow"),
            (Some(400), "The input token count (1200000) exceeds the maximum number of tokens allowed (1048576).", "context_overflow"),
            (Some(400), "prompt is too long: 210000 tokens > 200000 maximum", "context_overflow"),
            (Some(413), "", "context_overflow"),
            (Some(400), "thinking.enabled.budget_tokens: must be larger", "refused"),
            (Some(403), "Key limit exceeded (monthly limit)", "usage_limited"),
            (Some(400), "API key not valid. Please pass a valid API key.", "auth_failed"),
            (Some(400), "{\"code\":400,\"message\":\"Please pass a valid API key\",\"status\":\"INVALID_ARGUMENT\"}", "auth_failed"),
            (Some(400), "bad", "refused"),
            (Some(400), "nobody/nothing-9:free is not a valid model ID", "no_model"),
            (Some(400), "The model `x` does not exist or you do not have access to it.", "no_model"),
            (Some(404), "", "no_model"),
            (Some(400), "In order to access this model, your organization or workspace must have data retention enabled.", "no_model"),
            (Some(401), "", "auth_failed"),
            (Some(403), "Your input was flagged", "refused"),
            (Some(503), "overloaded", "provider_error"),
            (Some(529), "overloaded_error", "provider_error"),
            (None, "{\"code\":\"rate_limit_exceeded\"}", "rate_limited"),
            (None, "Your input exceeds the context window of this model", "context_overflow"),
        ] {
            assert_eq!(code(status, text), expected, "{status:?} {text}");
        }
    }

    #[test]
    fn how_long_to_wait() {
        let of = |name: &'static str, value: &str| {
            let mut headers = HeaderMap::new();
            headers.insert(name, value.parse().unwrap());
            wait_of(&headers, "")
        };
        assert_eq!(of("retry-after", "7"), Some(7));
        assert_eq!(of("retry-after", "0.2"), Some(1));
        assert_eq!(of("retry-after", "Wed, 21 Oct 2026 07:28:00 GMT"), None);
        assert_eq!(of("x-ratelimit-reset", "1000"), None); // a moment, not a number of seconds
        assert_eq!(wait_of(&HeaderMap::new(), "{\"details\":[{\"retryDelay\": \"34.4s\"}]}"), Some(35));
        assert_eq!(wait_of(&HeaderMap::new(), ""), None);
    }

    #[test]
    fn ids_that_every_provider_takes() {
        assert_eq!(id("call_1"), "call_1");
        assert_eq!(id("a b"), id("a b"));
        assert!(id(&"x".repeat(200)).len() < 64);
        assert_eq!((nine("abcdef123"), nine("call_1").len()), ("abcdef123".to_string(), 9));
    }
}
