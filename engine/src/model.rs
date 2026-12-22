//! One streamed call of the Responses API: its items and what it used, or why there is no answer.
use serde_json::{json, Value};
use std::time::{Duration, Instant};
use tokio::time::timeout;

const MAX_ANSWER: usize = 20_000_000; // bytes of one streamed answer
const FIRST: Duration = Duration::from_secs(45); // for the first byte: a provider says at once that it has begun, also before long thinking
const THINKS: Duration = Duration::from_secs(120); // without a byte after that, for a model that may be thinking; else FIRST again

/// Where the model is. No Debug: the key is never printed.
pub struct Route {
    pub base_url: String,
    pub key: String,
    pub window: u64,
    pub thinks: bool,
}

pub struct Answer {
    pub items: Vec<Value>,
    pub usage: Value,
    pub cut: bool,       // it ran into its length limit
    pub first: Duration, // from sending to the first byte back
    pub whole: Duration,
}

/// Why something ended without its result: a code, never the provider's words, and how long it asked to wait.
pub struct Failed {
    pub code: &'static str,
    pub wait: Option<u64>,
}

impl From<&'static str> for Failed {
    fn from(code: &'static str) -> Failed {
        Failed { code, wait: None }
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

/// The body goes out as it was made: the same start every time, for the provider's prompt cache.
pub async fn ask(client: &reqwest::Client, route: &Route, body: &Value) -> Result<Answer, Failed> {
    let begun = Instant::now();
    let sent = client
        .post(format!("{}/responses", route.base_url.trim_end_matches('/')))
        .bearer_auth(&route.key)
        .header("Content-Type", "application/json")
        .header("Accept", "text/event-stream")
        .body(body.to_string())
        .send();
    let broken = |_| Failed::from("connection_error");
    let mut response = timeout(FIRST, sent).await.map_err(|_| Failed::from("connection_error"))?.map_err(broken)?;
    let status = response.status().as_u16();
    if status != 200 {
        let wait = response.headers().get("retry-after").and_then(|v| v.to_str().ok()).and_then(|v| v.parse().ok());
        let text = timeout(Duration::from_secs(5), response.text()).await.ok().and_then(Result::ok).unwrap_or_default();
        return Err(Failed { code: code(Some(status), &text), wait });
    }
    let (mut items, mut rest, mut first, mut total) = (Vec::new(), Vec::new(), None, 0);
    loop {
        let Some(piece) = timeout(if first.is_some() && route.thinks { THINKS } else { FIRST }, response.chunk()).await.map_err(|_| Failed::from("connection_error"))?.map_err(broken)? else {
            return Err("connection_error".into()); // an answer says itself that it is complete
        };
        first.get_or_insert_with(|| begun.elapsed());
        total += piece.len();
        if total > MAX_ANSWER {
            return Err("provider_error".into());
        }
        rest.extend_from_slice(&piece);
        let Some(end) = rest.iter().rposition(|&b| b == b'\n') else { continue };
        for line in rest.drain(..=end).collect::<Vec<_>>().split(|&b| b == b'\n') {
            let Some(mut event) = line.strip_prefix(b"data:").and_then(|data| serde_json::from_slice::<Value>(data).ok()) else { continue };
            match event["type"].as_str().unwrap_or_default() {
                "response.output_item.done" => items.push(event["item"].take()),
                "response.failed" | "error" => return Err(code(None, &event.to_string()).into()),
                kind @ ("response.completed" | "response.incomplete") => {
                    let cut = kind == "response.incomplete";
                    let mut answer = event["response"].take();
                    if let (true, Some(whole)) = (items.is_empty(), answer["output"].as_array_mut()) {
                        items.append(whole);
                    }
                    return Ok(Answer { items, usage: answer["usage"].take(), cut, first: first.unwrap_or_default(), whole: begun.elapsed() });
                }
                _ => {}
            }
        }
    }
}

/// What the model wrote in these items.
pub fn said(items: &[Value]) -> String {
    let texts: Vec<&str> = items
        .iter()
        .filter(|item| item["type"] == "message")
        .flat_map(|item| item["content"].as_array().into_iter().flatten())
        .filter(|part| part["type"] == "output_text")
        .filter_map(|part| part["text"].as_str())
        .collect();
    texts.join("\n").trim().to_string()
}

pub fn message(text: &str, role: &str) -> Value {
    json!({"type": "message", "role": role, "content": [{"type": "input_text", "text": text}]})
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
