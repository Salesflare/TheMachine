//! One streamed call over HTTP, the same for every provider: sent, read line by line, and ended when the provider says so.
//! What the lines mean is the format's.
use super::{code, wait_of};
use crate::model::{Asked, End, Failed, Hear, Provider, Request, Usage, Why};
use reqwest::header::HeaderValue;
use serde_json::Value;
use std::time::{Duration, Instant};
use tokio::time::timeout;

const ERROR: usize = 64_000; // bytes read of an error
const MAX_ANSWER: usize = 64_000_000; // bytes of one streamed answer, most of it packaging
pub const FIRST: Duration = Duration::from_secs(45); // without a first byte, for a provider that says at once that it has begun
pub const THINKS: Duration = Duration::from_secs(120); // without a byte, for a model that may be thinking
const ODD: usize = 4_000; // bytes kept of lines that are no event: an error page, or an error in a shape of its own

/// How one kind of API is spoken.
pub trait Format: Send + Sync {
    fn url(&self) -> String;
    /// Its headers; the key's are among them.
    fn headers(&self, request: &Request) -> Vec<(&str, String)>;
    /// The same bytes for the same start every time, for the provider's prompt cache.
    fn body(&self, request: &Request) -> Value;
    /// Reads one answer.
    fn reader(&self, request: &Request) -> Box<dyn Reader + Send>;
    /// How long it may be silent: before the first byte, and after it.
    fn patience(&self, request: &Request) -> (Duration, Duration);
}

pub type Over = (Why, Option<Usage>);

pub trait Reader {
    /// One event of the stream. Some: the answer is whole.
    fn event(&mut self, event: Value, hear: Hear) -> Result<Option<Over>, Failed>;
    /// The stream is over without that; `said`: with the provider's [DONE]. Some: the answer was whole all the same.
    fn closed(&mut self, _said: bool, _hear: Hear) -> Option<Over> {
        None
    }
}

pub struct Streamed {
    pub client: reqwest::Client,
    pub format: Box<dyn Format>,
}

impl Provider for Streamed {
    fn ask<'a>(&'a self, request: Request<'a>, hear: Hear<'a>) -> Asked<'a> {
        Box::pin(self.answer(request, hear))
    }
}

impl Streamed {
    async fn answer(&self, request: Request<'_>, hear: Hear<'_>) -> Result<End, Failed> {
        let begun = Instant::now();
        let (before, quiet) = self.format.patience(&request);
        let mut call = self.client.post(self.format.url()).header("Content-Type", "application/json").header("Accept", "text/event-stream");
        for (name, value) in self.format.headers(&request) {
            let mut value = HeaderValue::from_str(&value).map_err(|_| Failed::from("auth_failed"))?; // a key no header can hold
            value.set_sensitive(true);
            call = call.header(name, value);
        }
        let sent = call.body(self.format.body(&request).to_string()).send();
        let mut response = timeout(before, sent).await.ok().and_then(Result::ok).ok_or("connection_error")?;
        let status = response.status().as_u16();
        if status != 200 {
            let headers = response.headers().clone();
            let mut said = Vec::new();
            let _ = timeout(Duration::from_secs(5), async {
                while let Ok(Some(piece)) = response.chunk().await {
                    said.extend_from_slice(&piece);
                    if said.len() > ERROR {
                        break;
                    }
                }
            }).await;
            let text = String::from_utf8_lossy(&said);
            return Err(Failed { code: code(Some(status), &text), wait: wait_of(&headers, &text), began: false });
        }
        let mut reader = self.format.reader(&request);
        let (mut rest, mut odd, mut some, mut first, mut total) = (Vec::new(), Vec::new(), false, None, 0);
        let over = 'answer: loop {
            let piece = timeout(if first.is_some() { quiet } else { before }, response.chunk()).await.ok().and_then(Result::ok).flatten();
            let Some(piece) = piece else {
                // Closed, broken off or silent: a last line can lack its end
                if let Some(event) = event(&rest) {
                    if let Some(over) = reader.event(event, &mut *hear)? {
                        break over;
                    }
                }
                if let Some(over) = reader.closed(false, &mut *hear) {
                    break over;
                }
                odd.extend_from_slice(&rest[..rest.len().min(ODD)]);
                let why = if some || odd.is_empty() { "connection_error" } else { code(None, &String::from_utf8_lossy(&odd)) };
                return Err(Failed::begun(why));
            };
            first.get_or_insert_with(|| begun.elapsed());
            total += piece.len();
            if total > MAX_ANSWER {
                return Err(Failed::begun("provider_error"));
            }
            let Some(end) = piece.iter().rposition(|&b| b == b'\n') else {
                rest.extend_from_slice(&piece);
                continue;
            };
            rest.extend_from_slice(&piece[..end]);
            for line in rest.split(|&b| b == b'\n') {
                if let Some(event) = event(line) {
                    some = true;
                    if let Some(over) = reader.event(event, &mut *hear)? {
                        break 'answer over;
                    }
                } else if line.starts_with(b"data: [DONE]") || line.starts_with(b"data:[DONE]") {
                    if let Some(over) = reader.closed(true, &mut *hear) {
                        break 'answer over;
                    }
                } else if odd.len() < ODD && !named(line) {
                    odd.extend_from_slice(&line[..line.len().min(ODD)]);
                }
            }
            rest.clear();
            rest.extend_from_slice(&piece[end + 1..]);
        };
        // What is left of the stream is read aside: only then is the connection there for the next call
        tokio::spawn(timeout(Duration::from_secs(5), async move { while let Ok(Some(_)) = response.chunk().await {} }));
        Ok(End { why: over.0, usage: over.1, first: first.unwrap_or_default(), whole: begun.elapsed() })
    }
}

/// The JSON object on a line, of server-sent events or of JSON lines.
fn event(line: &[u8]) -> Option<Value> {
    let data = line.strip_prefix(b"data:").unwrap_or(line);
    serde_json::from_slice::<Value>(data).ok().filter(Value::is_object)
}

/// A line that belongs to the packaging: empty, a comment that keeps the connection open, an event's name or number.
fn named(line: &[u8]) -> bool {
    line.iter().all(u8::is_ascii_whitespace) || [&b":"[..], b"event:", b"id:", b"retry:"].iter().any(|name| line.starts_with(name))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::model::{Event, Item, Role};
    use serde_json::json;
    use std::io::{Read, Write};

    /// Says `{"text"}` pieces and `{"whole"}`.
    struct Plain(String);
    struct Heard;

    impl Format for Plain {
        fn url(&self) -> String {
            self.0.clone()
        }
        fn headers(&self, _: &Request) -> Vec<(&str, String)> {
            vec![]
        }
        fn body(&self, _: &Request) -> Value {
            json!({})
        }
        fn reader(&self, _: &Request) -> Box<dyn Reader + Send> {
            Box::new(Heard)
        }
        fn patience(&self, _: &Request) -> (Duration, Duration) {
            (Duration::from_millis(400), Duration::from_millis(400))
        }
    }

    impl Reader for Heard {
        fn event(&mut self, event: Value, hear: Hear) -> Result<Option<Over>, Failed> {
            if let Some(text) = event["text"].as_str() {
                hear(Event::Text(text.to_string()));
            }
            Ok((event["whole"] == true).then_some((Why::Done, None)))
        }
    }

    /// What comes of these pieces, sent one by one; the connection then stays open and silent, or closes.
    fn heard(pieces: Vec<Vec<u8>>, stays: bool) -> (String, Result<Why, &'static str>) {
        let listener = std::net::TcpListener::bind("127.0.0.1:0").unwrap();
        let url = format!("http://{}", listener.local_addr().unwrap());
        std::thread::spawn(move || {
            let (mut to, _) = listener.accept().unwrap();
            let _ = to.read(&mut [0; 4096]);
            for piece in pieces {
                let _ = to.write_all(&piece);
                let _ = to.flush();
                std::thread::sleep(Duration::from_millis(2));
            }
            if stays {
                std::thread::sleep(Duration::from_secs(3));
            }
        });
        let mut text = String::new();
        let items = [Item::message(Role::User, "x")];
        let request = Request { instructions: "", items: &items, tools: &[], may_call: true, effort: None, shape: None, search: false, max_output: 1, cache_key: "" };
        let one = Streamed { client: super::super::client(), format: Box::new(Plain(url)) };
        let end = tokio::runtime::Builder::new_current_thread().enable_all().build().unwrap().block_on(one.ask(request, &mut |event| {
            if let Event::Text(more) = event {
                text.push_str(&more);
            }
        }));
        (text, end.map(|end| end.why).map_err(|failed| failed.code))
    }

    const HEAD: &[u8] = b"HTTP/1.1 200 OK\r\nConnection: close\r\n\r\n";

    #[test]
    fn pieces_cut_anywhere_are_put_together() {
        let whole = "event: x\r\ndata: {\"text\":\"D\u{e9}j\u{e0} \u{1f44b}\"}\r\n\r\n: still here\n\ndata:{\"text\":\"!\"}\n\ndata: {\"whole\":true}".as_bytes();
        let pieces = std::iter::once(HEAD.to_vec()).chain(whole.iter().map(|&b| vec![b])).collect();
        assert_eq!(heard(pieces, false), ("D\u{e9}j\u{e0} \u{1f44b}!".to_string(), Ok(Why::Done)));
    }

    #[test]
    fn a_stream_that_stops_or_falls_silent_is_no_answer() {
        let words = |text: &str| vec![HEAD.to_vec(), text.as_bytes().to_vec()];
        assert_eq!(heard(vec![], true).1, Err("connection_error"));
        assert_eq!(heard(words("data: {\"text\":\"Hi\"}\n\ndata: {\"text\":\"my usage limit"), false), ("Hi".to_string(), Err("connection_error")));
        assert_eq!(heard(words("data: {\"text\":\"Hi\"}\n\n"), true), ("Hi".to_string(), Err("connection_error")));
        assert_eq!(heard(words("<html>Too many requests</html>\n"), false).1, Err("rate_limited"));
    }
}
