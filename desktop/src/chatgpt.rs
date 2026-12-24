//! The owner's sign-in to ChatGPT, or to Google with their own Google app, started in the dashboard on this computer while the
//! Machine runs on another one. That page comes back only to 127.0.0.1, which is the computer with the browser: so the app listens there, at the port the Machine put
//! in the address, from the moment that address leaves for the browser, and hands what comes back to the dashboard. Only a
//! one-time code passes here. The verifier it is worth something with, and the tokens, stay on the Machine. Nothing is kept
//! or logged. The phone app does the same (mobile/README.md).
use crate::{dash, later, signin, Shared};
use std::sync::atomic::{AtomicBool, Ordering};
use std::sync::Arc;
use std::time::{Duration, Instant};
use tauri::{AppHandle, Manager};
use url::Url;

/// As long as the Machine waits for it.
const LASTS: Duration = Duration::from_secs(10 * 60);

/// What the dashboard goes to on Cancel: nobody waits for the answer any more.
pub const STOPPED: &str = "computer.themachine.app://sign-in-stopped";

/// The sign-in going on: it ends its listener when it goes, so there is one at a time.
pub struct Going(Arc<AtomicBool>);

impl Drop for Going {
    fn drop(&mut self) {
        self.0.store(true, Ordering::Relaxed);
    }
}

/// A sign-in page's host, where on this computer it comes back to, and the dashboard's event for it.
const PAGES: [(&str, &str, &str); 2] =
    [("auth.openai.com", "auth/callback", "machinesignin"), ("accounts.google.com", "oauth2/callback", "machinegoogle")];

/// Where such a page comes back to on this computer (port, path), its state and its event. None: any other address.
fn asks(url: &Url) -> Option<(u16, &'static str, String, &'static str)> {
    let (_, path, event) = PAGES.into_iter().find(|p| url.host_str() == Some(p.0))?;
    if url.scheme() != "https" || url.port().is_some() || !url.username().is_empty() {
        return None;
    }
    let part = |name: &str| url.query_pairs().find(|(k, _)| k == name).map(|(_, v)| v.into_owned());
    let port = part("redirect_uri")?.strip_prefix("http://127.0.0.1:")?.strip_suffix(path)?.strip_suffix('/')?.parse().ok()?;
    let state = part("state").filter(|s| s.len() >= 32)?;
    (port >= 1024).then_some((port, path, state, event))
}

fn fits(query: &str, state: &str) -> bool {
    let mut states = url::form_urlencoded::parse(query.as_bytes()).filter(|(k, _)| k == "state");
    states.next().is_some_and(|(_, v)| v == state) && states.next().is_none()
}

/// Called with each address the dashboard sends to the browser, just before it goes.
pub fn leaves(app: &AppHandle, url: &Url) {
    let Some((port, path, state, event)) = asks(url) else { return };
    let shared = app.state::<Shared>();
    let Some(of) = shared.machine().map(|m| m.url) else { return };
    if stop(app) {
        signin::freed(port); // opened again: the same address, so the same port
    }
    let over = Arc::<AtomicBool>::default();
    let (here, done, to) = (app.clone(), over.clone(), of.clone());
    let there = signin::listen(port, path.into(), LASTS, over.clone(), move |query| {
        if !fits(query, &state) || done.swap(true, Ordering::Relaxed) {
            return false;
        }
        let query = query.to_string();
        let to = to.clone();
        later(&here, move |app| dash::came_back(app, &to, event, Some(&query)));
        true
    });
    if there.is_none() {
        // Its port is taken (the Machine itself, on this computer): it goes on without the app
        later(app, move |app| dash::came_back(app, &of, event, None)); // once the page's own step is done
        return;
    }
    *shared.chatgpt.lock().unwrap() = Some(Going(over.clone()));
    let here = app.clone();
    std::thread::spawn(move || {
        if ran_out(&over, LASTS) {
            later(&here, move |app| dash::came_back(app, &of, event, None));
        }
    });
}

/// Cancel in the dashboard, or signed out here: it listens no more. Whether it did.
pub fn stop(app: &AppHandle) -> bool {
    app.state::<Shared>().chatgpt.lock().unwrap().take().is_some()
}

/// Waits until it is over or its time is: true when nothing came in that time.
fn ran_out(over: &AtomicBool, lasts: Duration) -> bool {
    let since = Instant::now();
    while since.elapsed() < lasts {
        if over.load(Ordering::Relaxed) {
            return false;
        }
        std::thread::sleep(Duration::from_millis(500).min(lasts));
    }
    !over.swap(true, Ordering::Relaxed)
}

#[cfg(test)]
mod tests {
    use super::*;

    const STATE: &str = "abcdefghijklmnopqrstuvwxyz0123456789_-";

    fn page(host: &str, back: &str, state: &str) -> Url {
        let mut url = Url::parse(&format!("https://{host}/api/accounts/authorize?client_id=x")).unwrap();
        url.query_pairs_mut().append_pair("redirect_uri", back).append_pair("state", state);
        url
    }

    #[test]
    fn only_their_pages_that_come_back_here() {
        assert_eq!(asks(&page("auth.openai.com", "http://127.0.0.1:23456/auth/callback", STATE)), Some((23456, "auth/callback", STATE.into(), "machinesignin")));
        assert_eq!(asks(&page("accounts.google.com", "http://127.0.0.1:43599/oauth2/callback", STATE)), Some((43599, "oauth2/callback", STATE.into(), "machinegoogle")));
        for (host, back, state) in [
            ("auth.openai.com.evil.example", "http://127.0.0.1:23456/auth/callback", STATE),
            ("auth.openai.com:444", "http://127.0.0.1:23456/auth/callback", STATE),
            ("a@auth.openai.com", "http://127.0.0.1:23456/auth/callback", STATE),
            ("auth.openai.com", "http://127.0.0.1:80/auth/callback", STATE),
            ("auth.openai.com", "http://127.0.0.1:23456/other", STATE),
            ("auth.openai.com", "http://localhost:23456/auth/callback", STATE),
            ("auth.openai.com", "https://example.com/auth/callback", STATE),
            ("auth.openai.com", "http://127.0.0.1:23456/auth/callback", "short"),
            ("auth.openai.com", "http://127.0.0.1:23456/oauth2/callback", STATE),
            ("accounts.google.com.evil.example", "http://127.0.0.1:43599/oauth2/callback", STATE),
            ("accounts.google.com:444", "http://127.0.0.1:43599/oauth2/callback", STATE),
            ("a@accounts.google.com", "http://127.0.0.1:43599/oauth2/callback", STATE),
            ("myaccount.google.com", "http://127.0.0.1:43599/oauth2/callback", STATE),
            ("accounts.google.com", "http://127.0.0.1:43599/auth/callback", STATE),
            ("accounts.google.com", "http://localhost:43599/oauth2/callback", STATE),
            ("accounts.google.com", "https://example.com/oauth2/callback", STATE),
            ("accounts.google.com", "http://127.0.0.1:43599/oauth2/callback", "short"),
        ] {
            assert_eq!(asks(&page(host, back, state)), None, "{host} {back}");
        }
    }

    #[test]
    fn says_when_its_time_ran_out_but_not_when_it_was_stopped() {
        let short = Duration::from_millis(20);
        let over = AtomicBool::new(false);
        assert!(ran_out(&over, short));
        assert!(over.load(Ordering::Relaxed)); // an answer that comes then is none
        assert!(!ran_out(&over, short));
        let going = Arc::<AtomicBool>::default();
        drop(Going(going.clone())); // Cancel, signed out or another one
        assert!(!ran_out(&going, Duration::from_secs(60)));
    }

    #[test]
    fn only_with_its_state() {
        assert!(fits(&format!("code=x&state={STATE}"), STATE));
        for other in ["code=x".to_string(), "code=x&state=".into(), format!("code=x&state={STATE}x"), format!("state={STATE}&state=y")] {
            assert!(!fits(&other, STATE), "{other}");
        }
    }
}
