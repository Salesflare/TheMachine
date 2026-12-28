//! The app's own link, computer.themachine.desktop://open: a page opens it to bring this app to the front, as starting it
//! again does. It carries no command and no data. The one thing it may add is a to-do's place in the owner's own
//! dashboard, `?card=<id>` or `?chat=<id>` (16 hex characters), which the dashboard offers on a computer that opened a
//! to-do's link from a task app (dashboard/settings-desk-link.js), or a source's step in Connections, `?connect=<source>`,
//! for a sign-in that comes back by itself only in the app (dashboard/settings-device.js handOpen): the app then opens its
//! own Machine's dashboard there, as a tap on its notification does, and starts nothing. Any other link of this scheme (another path, query or a fragment) does
//! nothing at all. Not the sign-in's computer.themachine.app://, which the phone app shares and which is only taken while
//! a sign-in runs (signin.rs).
pub const SCHEME: &str = "computer.themachine.desktop";

/// Whether `link` is exactly the open link. Windows may add a slash.
pub fn open(link: &str) -> bool {
    matches!(link, "computer.themachine.desktop://open" | "computer.themachine.desktop://open/")
}

/// The dashboard's place a link asks for ("#card=<id>", "#chat=<id>" or "#connect=<source>"), else None.
pub fn place(link: &str) -> Option<String> {
    let query = link.strip_prefix("computer.themachine.desktop://open?").or_else(|| link.strip_prefix("computer.themachine.desktop://open/?"))?;
    let (kind, id) = query.split_once('=')?;
    let plain = id.len() == 16 && id.bytes().all(|b| matches!(b, b'0'..=b'9' | b'a'..=b'f'));
    let source = (1..=32).contains(&id.len()) && id.bytes().all(|b| matches!(b, b'a'..=b'z' | b'_'));
    (matches!(kind, "card" | "chat") && plain || kind == "connect" && source).then(|| format!("#{kind}={id}"))
}

/// Whether `link` is of this scheme at all (then only `open` and `place` may do something).
pub fn ours(link: &str) -> bool {
    link.get(..SCHEME.len() + 1).is_some_and(|s| s.eq_ignore_ascii_case(&format!("{SCHEME}:")))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn only_the_open_link_opens() {
        assert!(open("computer.themachine.desktop://open"));
        assert!(open("computer.themachine.desktop://open/"));
        for other in [
            "computer.themachine.desktop://open?to=x",
            "computer.themachine.desktop://open#x",
            "computer.themachine.desktop://open/x",
            "computer.themachine.desktop://quit",
            "computer.themachine.desktop://",
            "computer.themachine.desktop:open",
            "computer.themachine.desktop://open ",
            "computer.themachine.app://open",
            "computer.themachine.app://signed-in?u=x",
            "https://computer.themachine.desktop/open",
            "--quit",
            "",
        ] {
            assert!(!open(other), "{other}");
        }
    }

    #[test]
    fn a_link_opens_only_a_todo_or_a_sources_step() {
        assert_eq!(place("computer.themachine.desktop://open?connect=search_console").as_deref(), Some("#connect=search_console"));
        assert_eq!(place("computer.themachine.desktop://open/?connect=chatgpt").as_deref(), Some("#connect=chatgpt"));
        assert_eq!(place("computer.themachine.desktop://open?card=0123456789abcdef").as_deref(), Some("#card=0123456789abcdef"));
        assert_eq!(place("computer.themachine.desktop://open/?chat=0123456789abcdef").as_deref(), Some("#chat=0123456789abcdef"));
        for other in [
            "computer.themachine.desktop://open",
            "computer.themachine.desktop://open?to=quit",
            "computer.themachine.desktop://open?connect=",
            "computer.themachine.desktop://open?connect=stripe/c_0123456789abcdef",
            "computer.themachine.desktop://open?connect=Gmail",
            "computer.themachine.desktop://open?connect=gmail&x=1",
            "computer.themachine.desktop://open?card=0123456789ABCDEF",
            "computer.themachine.desktop://open?card=0123456789abcde",
            "computer.themachine.desktop://open?card=0123456789abcdef0",
            "computer.themachine.desktop://open?card=0123456789abcdef&x=1",
            "computer.themachine.desktop://open?card=0123456789abcdef#x",
            "computer.themachine.desktop://open?settings=0123456789abcdef",
            "computer.themachine.desktop://open#card=0123456789abcdef",
            "computer.themachine.desktop://open/x?card=0123456789abcdef",
            "computer.themachine.desktop://quit?card=0123456789abcdef",
            "computer.themachine.app://open?card=0123456789abcdef",
            "https://computer.themachine.desktop/open?card=0123456789abcdef",
        ] {
            assert_eq!(place(other), None, "{other}");
        }
    }

    #[test]
    fn its_scheme_is_told_apart_from_the_sign_ins() {
        assert!(SCHEME != crate::signin::SCHEME);
        assert!(ours("computer.themachine.desktop://open?to=x"));
        assert!(ours("COMPUTER.THEMACHINE.DESKTOP://x"));
        assert!(!ours("computer.themachine.app://signed-in?u=x"));
        assert!(!ours("computer.themachine.desktopx://open"));
        assert!(!ours("--toggle"));
        assert!(!ours("ü"));
    }
}
