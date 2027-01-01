//! The windows: the robot, the box that opens at it, a to-do over the box (card.rs), and the robot's bubble. On Wayland with
//! layer-shell (Hyprland, Sway, KDE) they are layer surfaces: a normal Wayland window can't stay on top or choose its
//! place. Elsewhere they are borderless windows that stay on top, out of the taskbar. All of this runs on the main thread.
use crate::place::{self, box_at, peek, tail, Corner, Rect, BOX_WIDTH, BUBBLE_WIDTH, ROBOT, SHADOW};
#[cfg(any(not(target_os = "macos"), feature = "store"))]
use crate::later;
use crate::Shared;
use std::sync::atomic::Ordering;
use std::sync::OnceLock;
#[cfg(any(not(target_os = "macos"), feature = "store"))]
use std::time::Duration;
use tauri::{AppHandle, Emitter, Manager, PhysicalPosition, PhysicalSize, WebviewUrl, WebviewWindow, WebviewWindowBuilder};

/// A closed box's page stays loaded this long, so it opens at once again; then its memory goes. Not on Windows: there the
/// windows are made at the start and stay, as one that is made later, inside a page's call or a message, can wait forever.
/// Nor on macOS, where a window becomes another kind once it is made (mac.rs).
#[cfg(target_os = "linux")]
const KEEP: Duration = Duration::from_secs(120);

/// What Tauri asks of WebView2 itself. A sandbox build can also open its pages to smoke/windows.py, which reads them.
pub fn browser() -> String {
    let args = "--disable-features=msWebOOUI,msPdfOOUI,msSmartScreenProtection".to_string();
    match std::env::var("MACHINE_SANDBOX_DEBUG").ok().and_then(|p| p.parse::<u16>().ok()) {
        Some(port) if cfg!(feature = "sandbox") => format!("{args} --remote-debugging-port={port}"),
        _ => args,
    }
}

/// The box is a little see-through, over the system's blur of what is behind it (docs/design.md): on macOS without Reduce
/// transparency, and on Windows 11 22H2 and later with Transparency effects on. Solid elsewhere, and on Linux, which has no
/// blur to ask for. Decided once, as on Windows its window then has no room for a shadow of its own: the system draws it.
pub fn glass() -> bool {
    static GLASS: OnceLock<bool> = OnceLock::new();
    *GLASS.get_or_init(|| {
        #[cfg(target_os = "macos")]
        let on = !objc2_app_kit::NSWorkspace::sharedWorkspace().accessibilityDisplayShouldReduceTransparency();
        #[cfg(windows)]
        let on = windows_registry::LOCAL_MACHINE
            .open("SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion")
            .and_then(|key| key.get_string("CurrentBuildNumber"))
            .is_ok_and(|build| build.parse::<u32>().is_ok_and(|build| build >= 22621))
            && windows_registry::CURRENT_USER
                .open("Software\\Microsoft\\Windows\\CurrentVersion\\Themes\\Personalize")
                .and_then(|key| key.get_u32("EnableTransparency"))
                .is_ok_and(|on| on != 0);
        #[cfg(target_os = "linux")]
        let on = false;
        on
    })
}

/// The room around the box for its shadow: none on Windows with `glass`.
pub fn margin() -> f64 {
    if cfg!(windows) && glass() { 0.0 } else { SHADOW }
}

/// Windows 11 draws the box's shadow and round corners, and blurs what is behind it (`glass`).
#[cfg(windows)]
fn see_through(window: &WebviewWindow) {
    use windows_sys::Win32::Graphics::Dwm::{
        DwmExtendFrameIntoClientArea, DwmSetWindowAttribute, DWMSBT_TRANSIENTWINDOW, DWMWA_SYSTEMBACKDROP_TYPE, DWMWA_WINDOW_CORNER_PREFERENCE, DWMWCP_ROUND,
    };
    use windows_sys::Win32::UI::Controls::MARGINS;
    let Ok(hwnd) = window.hwnd() else { return };
    let all = MARGINS { cxLeftWidth: -1, cxRightWidth: -1, cyTopHeight: -1, cyBottomHeight: -1 };
    // SAFETY: the program's own window, on its own thread, and values that live through each call.
    unsafe {
        DwmExtendFrameIntoClientArea(hwnd.0, &all);
        DwmSetWindowAttribute(hwnd.0, DWMWA_WINDOW_CORNER_PREFERENCE as u32, (&DWMWCP_ROUND as *const i32).cast(), 4);
        DwmSetWindowAttribute(hwnd.0, DWMWA_SYSTEMBACKDROP_TYPE as u32, (&DWMSBT_TRANSIENTWINDOW as *const i32).cast(), 4);
    }
}

fn build(app: &AppHandle, label: &str, title: &str, (w, h): (f64, f64)) -> tauri::Result<WebviewWindow> {
    let keys = label == "box"; // only the box takes the keys
    let glass = label == "box" && glass();
    let window = WebviewWindowBuilder::new(app, label, WebviewUrl::App(format!("{label}.html").into()))
        .title(title)
        .inner_size(w, h)
        .decorations(false)
        .transparent(true)
        .shadow(glass && cfg!(windows))
        .resizable(false)
        .maximizable(false)
        .minimizable(false)
        .always_on_top(true)
        .visible_on_all_workspaces(true)
        .skip_taskbar(true)
        .focused(keys)
        .focusable(keys || cfg!(not(target_os = "linux")) || app.state::<Shared>().layer) // X11: it comes back by itself, so it never takes the keys
        .visible(false)
        .accept_first_mouse(true) // macOS: a click counts while another program is in front
        .disable_drag_drop_handler() // the page takes dropped files itself
        .additional_browser_args(&browser())
        .on_navigation(|url| url.scheme() == "tauri" || url.host_str() == Some("tauri.localhost")); // only its own pages
    #[cfg(feature = "sandbox")]
    let window = window.on_page_load(|w, page| trace!("page {}: {}", w.label(), if page.event() == tauri::webview::PageLoadEvent::Finished { "loaded" } else { "loads" }));
    // The page's style for it (style.css, data-glass): "win" without the room for a shadow
    let window = if glass {
        let kind = if cfg!(windows) { "win" } else { "mac" };
        window.initialization_script(format!("document.addEventListener('readystatechange', () => document.documentElement.dataset.glass = '{kind}', {{once: true}})"))
    } else {
        window
    };
    // WebKitGTK asks the first page there is, for all of them
    #[cfg(target_os = "linux")]
    let window = {
        let saves = app.clone();
        window.on_download(move |_, event| crate::files::download(&saves, event))
    };
    #[cfg(all(target_os = "macos", feature = "store"))]
    let window = crate::mac::panel(label, || window.build())?;
    #[cfg(not(all(target_os = "macos", feature = "store")))]
    let window = window.build()?;
    #[cfg(target_os = "linux")]
    {
        linux::prepare(app, &window, label)?;
        crate::linux_app::lives(&window);
        crate::linux_app::keeps(&window);
    }
    #[cfg(windows)]
    {
        no_menu(&window);
        crate::windows_app::lives(&window);
        if glass {
            see_through(&window);
        }
        place(app); // its page is as wide as it will be, also while it only measures itself
    }
    #[cfg(target_os = "macos")]
    {
        crate::mac::prepare(&window);
        if glass {
            crate::mac::see_through(&window, SHADOW);
        }
    }
    Ok(window)
}

/// One of the app's own windows is in front, with the keys.
pub fn front(window: &WebviewWindow) {
    #[cfg(target_os = "linux")]
    crate::linux_app::front(window);
    #[cfg(not(target_os = "linux"))]
    let _ = window.set_focus();
}

/// As `front`, unless the person went to another program since this one was started: on macOS 14 and later the system
/// decides (mac.rs). Elsewhere `front`.
pub fn offer_front(window: &WebviewWindow) {
    #[cfg(target_os = "macos")]
    crate::mac::offer_front(window);
    #[cfg(not(target_os = "macos"))]
    front(window);
}

/// The keys go to it. On macOS it shows with that, without the program coming to the front.
pub fn focus(window: &WebviewWindow) {
    #[cfg(target_os = "macos")]
    crate::mac::focus(window);
    #[cfg(not(target_os = "macos"))]
    let _ = window.set_focus();
}

/// Windows opens a window's menu on Alt alone: here an unseen one, that keeps the page waiting until a click. No menu then;
/// Alt and Space opens the one a title bar has.
#[cfg(windows)]
pub fn no_menu(window: &WebviewWindow) {
    use windows_sys::Win32::Foundation::{HWND, LPARAM, LRESULT, WPARAM};
    use windows_sys::Win32::UI::Shell::{DefSubclassProc, SetWindowSubclass};
    use windows_sys::Win32::UI::WindowsAndMessaging::{SC_KEYMENU, WM_SYSCOMMAND};
    unsafe extern "system" fn told(window: HWND, message: u32, w: WPARAM, l: LPARAM, _: usize, bar: usize) -> LRESULT {
        if message == WM_SYSCOMMAND && w & 0xFFF0 == SC_KEYMENU as usize && !(bar == 1 && l == 32) {
            return 0;
        }
        // SAFETY: what Windows gave, passed on.
        unsafe { DefSubclassProc(window, message, w, l) }
    }
    if let Ok(hwnd) = window.hwnd() {
        // SAFETY: the program's own window, on its own thread; the function is the program's.
        unsafe { SetWindowSubclass(hwnd.0, Some(told), 1, window.is_decorated().unwrap_or(false).into()) };
    }
}

pub fn start(app: &AppHandle) -> tauri::Result<()> {
    build(app, "robot", "The Machine", ROBOT)?;
    #[cfg(any(windows, target_os = "macos"))]
    build_box(app)?;
    #[cfg(any(windows, target_os = "macos"))]
    crate::card::build(app)?;
    build_bubble(app)?;
    let shared = app.state::<Shared>();
    let off = shared.saved.lock().unwrap().no_robot || shared.away.load(Ordering::Relaxed);
    if !off {
        show_robot(app);
    }
    Ok(())
}

fn build_box(app: &AppHandle) -> tauri::Result<WebviewWindow> {
    let height = *app.state::<Shared>().height.lock().unwrap();
    build(app, "box", "The Machine", (BOX_WIDTH + 2.0 * margin(), height + 2.0 * margin()))
}

fn build_bubble(app: &AppHandle) -> tauri::Result<WebviewWindow> {
    let height = *app.state::<Shared>().tall.lock().unwrap();
    build(app, "bubble", "The Machine", (BUBBLE_WIDTH + 2.0 * SHADOW, height + 2.0 * SHADOW))
}

/// The robot says something (speak.rs). Its page says how tall it is, then it shows: fit_bubble.
pub fn open_bubble(app: &AppHandle) {
    match app.get_webview_window("bubble") {
        Some(window) => {
            let _ = window.emit("say", ());
        }
        None => {
            if let Err(error) = build_bubble(app) {
                eprintln!("could not open the bubble: {error}");
            }
        }
    }
}

/// The bubble's page has its words: it shows, never taking the focus.
pub fn fit_bubble(app: &AppHandle, height: f64) {
    let height = height.clamp(40.0, 400.0);
    let same = std::mem::replace(&mut *app.state::<Shared>().tall.lock().unwrap(), height) == height;
    let Some(window) = app.get_webview_window("bubble") else { return };
    if crate::speak::now(&app.state::<Shared>()).is_some() {
        let there = window.is_visible().unwrap_or(false);
        if !there || !same {
            place(app);
        }
        if !there {
            seen(&window, true);
            place(app);
        }
        crate::speak::shown(app);
    }
}

/// Its page doesn't answer: the next one gets a new window, or on macOS a new page (mac.rs: its windows stay). In the Mac
/// App Store's build a new window too: there the App Sandbox ends no page's process (mac_app.rs, `end_page`).
pub fn drop_bubble(app: &AppHandle) {
    if let Some(window) = app.get_webview_window("bubble") {
        #[cfg(target_os = "macos")]
        seen(&window, false);
        #[cfg(all(target_os = "macos", not(feature = "store")))]
        crate::mac_app::end_page(window);
        #[cfg(any(not(target_os = "macos"), feature = "store"))]
        gone(&window);
    }
}

#[cfg(any(not(target_os = "macos"), feature = "store"))]
fn gone(window: &WebviewWindow) {
    #[cfg(target_os = "macos")]
    crate::mac::unprepare(window);
    let _ = window.destroy();
}

pub fn close_bubble(app: &AppHandle) {
    let Some(window) = app.get_webview_window("bubble") else { return };
    #[cfg(any(windows, target_os = "macos"))]
    seen(&window, false);
    #[cfg(target_os = "linux")]
    let _ = window.destroy();
}

/// Where the bubble's tail is, and whether the bubble is below the robot.
pub fn bubble_tail(app: &AppHandle) -> (f64, bool) {
    let Some((_, screen)) = screen(app) else { return (BUBBLE_WIDTH - 44.0, false) };
    let robot = corner(app, &screen).robot(screen.area);
    let at = box_at(robot, screen.area, BUBBLE_WIDTH, *app.state::<Shared>().tall.lock().unwrap(), SHADOW);
    (tail(robot, at), at.y > robot.y)
}

/// Its page doesn't answer any more (hangs.rs): a fresh one. In the Mac App Store's build a fresh window, as elsewhere:
/// there the App Sandbox ends no page's process (mac_app.rs, `end_page`), and WebKit ends that of a window that goes.
#[cfg(all(target_os = "macos", not(feature = "store")))]
pub fn again(app: &AppHandle, label: &'static str) {
    if let Some(window) = app.get_webview_window(label) {
        crate::mac_app::end_page(window);
    }
}

#[cfg(any(not(target_os = "macos"), feature = "store"))]
pub fn again(app: &AppHandle, label: &'static str) {
    if label == "box" {
        close_box(app);
        #[cfg(any(windows, target_os = "macos"))]
        if let Some(card) = app.get_webview_window("card") {
            gone(&card);
        }
    }
    if let Some(window) = app.get_webview_window(label) {
        gone(&window);
    }
    let app = app.clone();
    std::thread::spawn(move || {
        std::thread::sleep(Duration::from_millis(500));
        later(&app, move |app| {
            if label == "robot" {
                if build(app, "robot", "The Machine", ROBOT).is_ok() {
                    show_or_not(app);
                    place(app);
                }
                return;
            }
            #[cfg(any(windows, target_os = "macos"))]
            if build_box(app).is_ok() {
                let _ = crate::card::build(app);
            }
        });
    });
}

pub fn show_robot(app: &AppHandle) {
    place(app);
    if let Some(robot) = app.get_webview_window("robot") {
        #[cfg(not(target_os = "macos"))]
        let _ = robot.show();
        seen(&robot, true);
        place(app); // some window managers only take a place once the window is there
    }
}

/// Away while the Machine's app is in front or something is full screen. With its box open the person is here: it stays.
pub fn show_or_not(app: &AppHandle) {
    let Some(robot) = app.get_webview_window("robot") else { return };
    let shared = app.state::<Shared>();
    let off = shared.picking.load(Ordering::Relaxed) || shared.saved.lock().unwrap().no_robot;
    let wanted = !off && (box_open(app) || !shared.away.load(Ordering::Relaxed) && !shared.full.load(Ordering::Relaxed));
    #[cfg(target_os = "macos")]
    let wanted = wanted || crate::record::active(); // the menu bar may be hidden in full screen
    if robot.is_visible().unwrap_or(true) != wanted {
        trace!("robot shown {wanted}: away {}, full screen {}", shared.away.load(Ordering::Relaxed), shared.full.load(Ordering::Relaxed));
        seen(&robot, wanted);
        if wanted {
            place(app);
        } else {
            crate::speak::hush(app, true);
        }
    }
}

/// Shows or hides the robot or its bubble, never taking the focus: Tauri's show() does, on Windows and macOS.
fn seen(window: &WebviewWindow, shown: bool) {
    #[cfg(windows)]
    if let Ok(hwnd) = window.hwnd() {
        use windows_sys::Win32::UI::WindowsAndMessaging::{ShowWindow, SW_HIDE, SW_SHOWNOACTIVATE};
        // SAFETY: the program's own window, on its own thread.
        unsafe { ShowWindow(hwnd.0, if shown { SW_SHOWNOACTIVATE } else { SW_HIDE }) };
    }
    #[cfg(target_os = "macos")]
    if shown {
        return crate::mac::show(window);
    }
    #[cfg(not(windows))]
    let _ = if shown { window.show() } else { window.hide() };
}

pub fn box_open(app: &AppHandle) -> bool {
    app.state::<Shared>().open.load(Ordering::Relaxed)
}

pub fn open_box(app: &AppHandle) -> tauri::Result<()> {
    let shared = app.state::<Shared>();
    shared.open.store(true, Ordering::Relaxed);
    shared.over_dash.store(crate::dash::front(), Ordering::Relaxed);
    crate::looked(app);
    crate::speak::hush(app, false);
    show_or_not(app);
    shared.opened.fetch_add(1, Ordering::Relaxed);
    trace!("open box: {}", if app.get_webview_window("box").is_some() { "there" } else { "made" });
    let window = match app.get_webview_window("box") {
        Some(w) => {
            let _ = w.emit("opened", ());
            w
        }
        None => build_box(app)?,
    };
    place(app);
    #[cfg(not(target_os = "macos"))]
    window.show()?;
    place(app);
    focus(&window);
    let _ = app.emit_to("robot", "box", true);
    trace!("open box: shown, visible {:?}", window.is_visible());
    Ok(())
}

pub fn close_box(app: &AppHandle) {
    let shared = app.state::<Shared>();
    shared.notice.store(false, Ordering::Relaxed);
    if !shared.open.swap(false, Ordering::Relaxed) {
        return;
    }
    // Asked before the box goes: then macOS gives the keys to the dashboard's window, also when it was behind another program
    #[cfg(target_os = "macos")]
    let front = crate::dash::front();
    if !shared.picking.load(Ordering::Relaxed) {
        shared.added.lock().unwrap().clear();
        shared.waiting.lock().unwrap().added.clear();
    }
    crate::card::close(app);
    if let Some(window) = app.get_webview_window("box") {
        let _ = window.hide();
    }
    show_or_not(app);
    *shared.wanted.lock().unwrap() = None;
    crate::speak::closed(app);
    let _ = app.emit_to("robot", "box", false);
    #[cfg(target_os = "macos")]
    if !front && !shared.over_dash.load(Ordering::Relaxed) {
        crate::mac::give_back();
    }
    #[cfg(target_os = "linux")]
    {
        let (app, opened) = (app.clone(), shared.opened.load(Ordering::Relaxed));
        std::thread::spawn(move || {
            std::thread::sleep(KEEP);
            let gone = app.clone();
            let _ = app.run_on_main_thread(move || {
                let shared = gone.state::<Shared>();
                if !box_open(&gone) && !shared.draft.load(Ordering::Relaxed) && !shared.picking.load(Ordering::Relaxed) && shared.opened.load(Ordering::Relaxed) == opened {
                    if let Some(window) = gone.get_webview_window("box") {
                        let _ = window.destroy();
                    }
                }
            });
        });
    }
}

/// The box's page says how tall it is. Gives how tall it can be above or below the robot.
pub fn fit_box(app: &AppHandle, height: f64) -> f64 {
    *app.state::<Shared>().height.lock().unwrap() = height.clamp(80.0, 700.0);
    place(app);
    screen(app).map_or(f64::MAX, |(_, s)| place::room(corner(app, &s).robot(s.area), s.area))
}

/// A monitor: its name, its work area and its scale, on Windows with the person's Text size in it.
#[derive(Debug)]
struct Screen {
    name: String,
    area: Rect,
    scale: f64,
}

impl Screen {
    /// Whether this point of the whole desktop, in physical pixels, is in its work area.
    fn has(&self, x: f64, y: f64) -> bool {
        let (x, y, a) = (x / self.scale, y / self.scale, self.area);
        x >= a.x && x < a.x + a.w && y >= a.y && y < a.y + a.h
    }

    /// The corner of a robot that is held there, at this point of itself.
    fn corner(&self, x: f64, y: f64, held: (f64, f64)) -> Corner {
        Corner::at(x / self.scale - held.0, y / self.scale - held.1, self.area)
    }
}

fn screens(app: &AppHandle) -> Vec<Screen> {
    #[cfg(target_os = "linux")]
    if app.state::<Shared>().layer {
        return linux::screens();
    }
    #[cfg(target_os = "macos")]
    if !app.state::<Shared>().layer {
        return crate::mac::screens().into_iter().map(|(name, area)| Screen { name, area, scale: 1.0 }).collect();
    }
    app.available_monitors().unwrap_or_default().into_iter().enumerate().map(|(i, m)| {
        let (work, scale) = (m.work_area(), m.scale_factor());
        #[cfg(windows)]
        let scale = with_text(scale, work.size.width.into(), work.size.height.into());
        Screen {
            name: m.name().cloned().unwrap_or_else(|| i.to_string()),
            area: Rect {
                x: work.position.x as f64 / scale,
                y: work.position.y as f64 / scale,
                w: work.size.width as f64 / scale,
                h: work.size.height as f64 / scale,
            },
            scale,
        }
    }).collect()
}

/// The screens' free room, the main one first, in what the window system counts in (dash.rs), and how many of those make one
/// of a page's.
pub fn areas(app: &AppHandle) -> Vec<(Rect, f64)> {
    let main = app.primary_monitor().ok().flatten().and_then(|m| m.name().cloned());
    let mut all = screens(app);
    all.sort_by_key(|s| Some(&s.name) != main.as_ref()); // on macOS it is the first already
    all.into_iter().map(|s| (Rect { x: s.area.x * s.scale, y: s.area.y * s.scale, w: s.area.w * s.scale, h: s.area.h * s.scale }, s.scale)).collect()
}

/// The monitor the robot was dragged to when it is there; else the one the dashboard's window is on, or was on when it
/// was minimized or closed, where the person works; else the main one. Its place in the list, for layer-shell.
fn screen(app: &AppHandle) -> Option<(usize, Screen)> {
    let shared = app.state::<Shared>();
    let (wanted, window) = { let saved = shared.saved.lock().unwrap(); (saved.monitor.clone(), saved.window) };
    // On macOS those have other names: there the main one is the first
    let main = app.primary_monitor().ok().flatten().and_then(|m| m.name().cloned());
    let mut all: Vec<_> = screens(app).into_iter().enumerate().collect();
    // A layer-shell surface knows no place of its window on the whole desktop
    let working = window.filter(|_| !shared.layer).and_then(|w| working(all.iter().map(|(_, s)| s), w));
    let found = [wanted, working, main].into_iter().flatten().find_map(|name| all.iter().position(|(_, s)| s.name == name)).unwrap_or(0);
    (found < all.len()).then(|| all.swap_remove(found))
}

/// The screen with the middle of the dashboard's window, as saved: in what the window system counts in (dash.rs).
fn working<'a>(mut all: impl Iterator<Item = &'a Screen>, [x, y, w, h]: [f64; 4]) -> Option<String> {
    all.find(|s| s.has(x + w / 2.0, y + h / 2.0)).map(|s| s.name.clone())
}

/// Windows tells about a new scale, but not about a new resolution, a moved taskbar or a monitor that comes or goes (a
/// remote session changes them as it connects): then the robot goes back to its corner.
#[cfg(windows)]
pub fn follow_screens(app: &AppHandle) {
    let shared = app.state::<Shared>();
    let now = format!("{:?}", screens(app));
    let seen = shared.screens.lock().unwrap();
    let new = *seen != now;
    drop(seen);
    if new && shared.grab.lock().unwrap().is_none() {
        *shared.screens.lock().unwrap() = now;
        place(app);
        crate::settings::again(app);
    }
}

/// Windows' Text size (Settings, Accessibility), 100 to 225%: WebView2 draws its pages that much larger, and tells nobody.
/// All of it grows with that, while a screen of this size, in real pixels, has room.
#[cfg(windows)]
pub fn with_text(scale: f64, w: f64, h: f64) -> f64 {
    let text = windows_registry::CURRENT_USER.open("Software\\Microsoft\\Accessibility").and_then(|key| key.get_u32("TextScaleFactor"));
    let text = text.map_or(1.0, |percent| (f64::from(percent) / 100.0).clamp(1.0, 2.25));
    scale * place::larger(text, w / scale, h / scale)
}

/// Its page is drawn at this scale, the one its window is sized by, and no longer by what WebView2 finds itself.
#[cfg(windows)]
pub fn draw_at(window: &WebviewWindow, scale: f64) {
    use ::windows::core::Interface;
    use webview2_com::Microsoft::Web::WebView2::Win32::ICoreWebView2Controller3;
    let _ = window.with_webview(move |page| {
        let mut now = 0.0;
        // SAFETY: the window's own page, on its own thread, and a valid place.
        let _ = unsafe {
            page.controller().cast::<ICoreWebView2Controller3>().and_then(|page| {
                page.SetShouldDetectMonitorScaleChanges(false)?;
                page.RasterizationScale(&mut now)?;
                if (now - scale).abs() < 0.001 { Ok(()) } else { page.SetRasterizationScale(scale) }
            })
        };
    });
}

/// How tall the box is with a to-do open in it.
pub fn tall(app: &AppHandle) -> f64 {
    screen(app).map_or(480.0, |(_, s)| place::tall(corner(app, &s).robot(s.area), s.area))
}

pub fn place(app: &AppHandle) {
    let Some((index, screen)) = screen(app) else { return };
    let shared = app.state::<Shared>();
    let mut robot = corner(app, &screen).robot(screen.area);
    let hidden = shared.hidden.load(Ordering::Relaxed);
    #[cfg(target_os = "macos")]
    let hidden = hidden && !crate::record::active();
    if hidden {
        robot = peek(robot, screen.area);
    }
    let around = box_at(robot, screen.area, BOX_WIDTH, *shared.height.lock().unwrap(), margin());
    let bubble = box_at(robot, screen.area, BUBBLE_WIDTH, *shared.tall.lock().unwrap(), SHADOW);
    for (label, at) in [("robot", Some(robot)), ("box", Some(around)), ("card", crate::card::at(app, around)), ("bubble", Some(bubble))] {
        let Some(at) = at else { continue };
        let Some(window) = app.get_webview_window(label) else { continue };
        #[cfg(target_os = "linux")]
        if shared.layer {
            linux::put(&window, index, at, screen.area);
            continue;
        } else {
            linux::size(&window, at); // what Tauri's set_size leaves at 200 by 200 at least
        }
        let _ = index;
        #[cfg(target_os = "macos")]
        if !shared.layer {
            crate::mac::put(&window, at);
            continue;
        }
        #[cfg(windows)]
        draw_at(&window, screen.scale);
        // A window whose shadow the system draws (`glass`) has an unseen frame around its page: the page goes at the place
        #[cfg(windows)]
        let (fx, fy) = window.inner_position().ok().zip(window.outer_position().ok()).map_or((0, 0), |(i, o)| (i.x - o.x, i.y - o.y));
        #[cfg(not(windows))]
        let (fx, fy) = (0_i32, 0_i32);
        let _ = window.set_position(PhysicalPosition::new((at.x * screen.scale).round() - f64::from(fx), (at.y * screen.scale).round() - f64::from(fy)));
        // By its monitor's scale, not the window's: on the way to another monitor those differ
        let _ = window.set_size(PhysicalSize::new((at.w * screen.scale).round(), (at.h * screen.scale).round()));
    }
}

/// The robot, while it is dragged: where in its window it is held, and where it started.
pub struct Grab {
    held: (f64, f64),
    /// With layer-shell: the window itself only moves when it is dropped.
    #[cfg(target_os = "linux")]
    from: Corner,
    #[cfg(target_os = "linux")]
    to: Corner,
}

/// The robot is picked up at this point of its window.
pub fn grab(app: &AppHandle, x: f64, y: f64) {
    close_box(app);
    crate::speak::hush(app, false);
    #[cfg(target_os = "linux")]
    let Some((_, screen)) = screen(app) else { return };
    #[cfg(target_os = "linux")]
    let grab = Grab { held: (x, y), from: corner(app, &screen), to: corner(app, &screen) };
    #[cfg(not(target_os = "linux"))]
    let grab = Grab { held: (x, y) };
    *app.state::<Shared>().grab.lock().unwrap() = Some(grab);
    #[cfg(target_os = "linux")]
    if app.state::<Shared>().layer {
        carry(app, x, y);
    }
}

fn corner(app: &AppHandle, screen: &Screen) -> Corner {
    let saved = app.state::<Shared>().saved.lock().unwrap().places.get(&screen.name).copied().unwrap_or_default();
    saved.inside(screen.area.w, screen.area.h)
}

/// With layer-shell the window stays until the drop, since compositors don't agree on where the pointer is in a surface
/// that moves under it: a picture of the robot goes along instead. GTK says where the pointer is (linux::prepare), as
/// WebKit doesn't outside its own window.
#[cfg(target_os = "linux")]
fn carry(app: &AppHandle, x: f64, y: f64) {
    let Some((index, screen)) = screen(app) else { return };
    let shared = app.state::<Shared>();
    let grab = shared.grab.lock().unwrap().as_ref().map(|g| (g.from, g.held));
    let Some((from, held)) = grab else { return };
    let to = Corner { right: from.right - (x - held.0), bottom: from.bottom - (y - held.1) }.inside(screen.area.w, screen.area.h);
    if let Some(grab) = &mut *shared.grab.lock().unwrap() {
        grab.to = to;
    }
    linux::carry(index, to);
}

/// Elsewhere the window follows the pointer, onto another monitor too.
pub fn drag(app: &AppHandle) {
    let shared = app.state::<Shared>();
    if shared.layer {
        return;
    }
    let Some(held) = shared.grab.lock().unwrap().as_ref().map(|g| g.held) else { return };
    #[cfg(not(target_os = "macos"))]
    let pointer = app.cursor_position().ok().map(|p| (p.x, p.y));
    #[cfg(target_os = "macos")]
    let pointer = crate::mac::pointer();
    let Some((x, y)) = pointer else { return };
    let Some(screen) = screens(app).into_iter().find(|s| s.has(x, y)).or_else(|| screen(app).map(|s| s.1)) else { return };
    let at = screen.corner(x, y, held);
    put_down(app, screen.name, at);
}

pub fn dropped(app: &AppHandle) {
    let shared = app.state::<Shared>();
    let Some(_grab) = shared.grab.lock().unwrap().take() else { return };
    #[cfg(target_os = "linux")]
    if shared.layer {
        if let Some((_, screen)) = screen(app) {
            put_down(app, screen.name, _grab.to);
        }
        linux::put_away();
    }
}

fn put_down(app: &AppHandle, monitor: String, at: Corner) {
    {
        let shared = app.state::<Shared>();
        let mut saved = shared.saved.lock().unwrap();
        saved.places.insert(monitor.clone(), at);
        saved.monitor = Some(monitor);
    }
    place(app);
}

/// The newest GTK 3.24 that each gtk-layer-shell release is known to work with (its compatibility.md). It reads GTK's own
/// structures as the GTK versions it knows lay them out, and it watches the popups of every window, not only its layer
/// surfaces: on a newer GTK it can read a wrong field, and a tooltip, a right-click menu or a <select> of the dashboard
/// crashed the whole app. Bump with LAYER_SHELL in desktop.yml.
const LAYER_SHELL_KNOWS: [((u32, u32, u32), u32); 10] = [
    ((0, 6, 0), 31),
    ((0, 7, 0), 34),
    ((0, 8, 0), 34),
    ((0, 8, 1), 37),
    ((0, 8, 2), 39),
    ((0, 9, 0), 43),
    ((0, 9, 1), 49),
    ((0, 9, 2), 51),
    ((0, 10, 0), 51),
    ((0, 10, 1), 52),
];

/// Whether this gtk-layer-shell is known to work with this GTK 3. A release newer than the list is trusted, one older isn't.
#[cfg_attr(not(target_os = "linux"), allow(dead_code))]
fn layer_shell_knows(layer: (u32, u32, u32), gtk: (u32, u32, u32)) -> bool {
    if layer > LAYER_SHELL_KNOWS[LAYER_SHELL_KNOWS.len() - 1].0 {
        return true;
    }
    LAYER_SHELL_KNOWS.iter().rev().find(|(release, _)| *release <= layer).is_some_and(|(_, newest)| gtk <= (3, 24, *newest))
}

#[cfg(target_os = "linux")]
pub mod linux {
    use super::{Corner, Rect, Screen, ROBOT};
    use gtk::{cairo, gdk, prelude::*};
    use layer::{Edge, KeyboardMode, Layer, LayerShell};
    use std::cell::RefCell;
    use tauri::{AppHandle, Manager, WebviewWindow};

    /// gtk-layer-shell (libgtk-layer-shell.so.0, 0.6 or newer), called directly: only what the windows here use.
    mod layer {
        use gtk::glib::translate::{from_glib_none, IntoGlib, ToGlibPtr};
        use gtk::{ffi::GtkWindow, gdk, prelude::*};
        use std::ffi::{c_char, c_int, c_uint, CString};

        #[derive(Clone, Copy)]
        #[repr(i32)]
        pub enum Edge {
            Right = 1,
            Bottom = 3,
        }

        #[derive(Clone, Copy)]
        #[repr(i32)]
        pub enum Layer {
            Top = 2,
            Overlay = 3,
        }

        #[derive(Clone, Copy)]
        #[repr(i32)]
        pub enum KeyboardMode {
            None = 0,
            OnDemand = 2,
        }

        #[link(name = "gtk-layer-shell")]
        extern "C" {
            pub fn gtk_layer_get_major_version() -> c_uint;
            pub fn gtk_layer_get_minor_version() -> c_uint;
            pub fn gtk_layer_get_micro_version() -> c_uint;
            fn gtk_layer_is_supported() -> gtk::glib::ffi::gboolean;
            fn gtk_layer_init_for_window(window: *mut GtkWindow);
            fn gtk_layer_set_namespace(window: *mut GtkWindow, name_space: *const c_char);
            fn gtk_layer_set_layer(window: *mut GtkWindow, layer: c_int);
            fn gtk_layer_set_monitor(window: *mut GtkWindow, monitor: *mut gdk::ffi::GdkMonitor);
            fn gtk_layer_get_monitor(window: *mut GtkWindow) -> *mut gdk::ffi::GdkMonitor;
            fn gtk_layer_set_anchor(window: *mut GtkWindow, edge: c_int, anchor_to_edge: gtk::glib::ffi::gboolean);
            fn gtk_layer_set_margin(window: *mut GtkWindow, edge: c_int, margin_size: c_int);
            fn gtk_layer_set_exclusive_zone(window: *mut GtkWindow, exclusive_zone: c_int);
            fn gtk_layer_set_keyboard_mode(window: *mut GtkWindow, mode: c_int);
        }

        /// Whether the compositor has the layer shell. After GTK started.
        pub fn is_supported() -> bool {
            // SAFETY: no arguments; the library asks the display GTK opened.
            unsafe { gtk_layer_is_supported() != 0 }
        }

        /// The calls take a GtkWindow that is alive for the call: `self` holds a reference to it.
        pub trait LayerShell: IsA<gtk::Window> {
            fn raw(&self) -> *mut GtkWindow {
                self.as_ref().to_glib_none().0
            }
            fn init_layer_shell(&self) {
                // SAFETY: a live window, not yet realized (prepare() unrealizes it first).
                unsafe { gtk_layer_init_for_window(self.raw()) }
            }
            fn set_namespace(&self, name: &str) {
                let name = CString::new(name).unwrap_or_default();
                // SAFETY: the library copies the string.
                unsafe { gtk_layer_set_namespace(self.raw(), name.as_ptr()) }
            }
            fn set_layer(&self, layer: Layer) {
                // SAFETY: a live window and a value of the library's enum.
                unsafe { gtk_layer_set_layer(self.raw(), layer as c_int) }
            }
            fn set_monitor(&self, monitor: &gdk::Monitor) {
                // SAFETY: both live; the library takes its own reference to the monitor.
                unsafe { gtk_layer_set_monitor(self.raw(), monitor.to_glib_none().0) }
            }
            fn monitor(&self) -> Option<gdk::Monitor> {
                // SAFETY: the library keeps the monitor it returns (transfer none), or returns null.
                unsafe { from_glib_none(gtk_layer_get_monitor(self.raw())) }
            }
            fn set_anchor(&self, edge: Edge, anchor: bool) {
                // SAFETY: a live window and values of the library's types.
                unsafe { gtk_layer_set_anchor(self.raw(), edge as c_int, anchor.into_glib()) }
            }
            fn set_layer_shell_margin(&self, edge: Edge, margin: i32) {
                // SAFETY: as set_anchor.
                unsafe { gtk_layer_set_margin(self.raw(), edge as c_int, margin) }
            }
            fn set_exclusive_zone(&self, zone: i32) {
                // SAFETY: a live window.
                unsafe { gtk_layer_set_exclusive_zone(self.raw(), zone) }
            }
            fn set_keyboard_mode(&self, mode: KeyboardMode) {
                // SAFETY: as set_layer.
                unsafe { gtk_layer_set_keyboard_mode(self.raw(), mode as c_int) }
            }
        }

        impl<W: IsA<gtk::Window>> LayerShell for W {}

        #[cfg(test)]
        #[test]
        fn values_are_the_library_s() {
            // gtk-layer-shell.h: GtkLayerShellEdge, GtkLayerShellLayer, GtkLayerShellKeyboardMode
            assert_eq!((Edge::Right as i32, Edge::Bottom as i32), (1, 3));
            assert_eq!((Layer::Top as i32, Layer::Overlay as i32), (2, 3));
            assert_eq!((KeyboardMode::None as i32, KeyboardMode::OnDemand as i32), (0, 2));
        }
    }

    /// Layer-shell when this is Wayland, its compositor has it and the library knows this GTK. GNOME has not: there main()
    /// picks XWayland, as it does for a library that doesn't know this GTK.
    pub fn has_layer_shell() -> bool {
        layer_shell_fits() && layer::is_supported()
    }

    /// Whether the gtk-layer-shell that was loaded (lib/ next to the program, or the system's) knows the GTK that was.
    /// Before GTK starts: neither library is started by it.
    pub fn layer_shell_fits() -> bool {
        use layer::{gtk_layer_get_major_version, gtk_layer_get_micro_version, gtk_layer_get_minor_version};
        // SAFETY: plain getters of the library's version, which the program is linked to; no arguments and no state.
        let layer = unsafe { (gtk_layer_get_major_version(), gtk_layer_get_minor_version(), gtk_layer_get_micro_version()) };
        super::layer_shell_knows(layer, (gtk::major_version(), gtk::minor_version(), gtk::micro_version()))
    }

    /// The library next to the program can't be written over while it runs: Linux drops a library's pages when its file is
    /// cut short, also what the program had in them, and the next call into it goes nowhere. A copy is refused then; what
    /// makes a new file (cp -f, install, mv, tar) leaves the running one its own.
    pub fn keep(library: &std::path::Path) {
        use std::os::unix::fs::PermissionsExt;
        if let Ok(now) = std::fs::metadata(library) {
            let mode = now.permissions().mode();
            if mode & 0o222 != 0 {
                let _ = std::fs::set_permissions(library, std::fs::Permissions::from_mode(mode & 0o555));
            }
        }
    }

    /// Files dropped on it: WebKitGTK gives its page none. Links and text are the page's.
    fn files(app: &AppHandle, label: &str, page: &impl IsA<gtk::Widget>) {
        let (app, label) = (app.clone(), label.to_string());
        dropped(page, true, |_| (), move |paths, _| {
            let (app, label) = (app.clone(), label.clone());
            std::thread::spawn(move || crate::take_given(&app, &label, crate::given::Given::read(&paths)));
        });
    }

    /// Where files are above a page (None: no longer), and those dropped there. `all`: links and text are for it too.
    pub fn dropped(page: &impl IsA<gtk::Widget>, all: bool, over: impl Fn(Option<(i32, i32)>) + 'static, drop: impl Fn(Vec<std::path::PathBuf>, (i32, i32)) + 'static) {
        use std::path::PathBuf;
        use std::rc::Rc;
        let (above, over) = (Rc::new(over), Rc::<RefCell<Vec<PathBuf>>>::default());
        let held = over.clone();
        page.connect_drag_data_received(move |_, _, _, _, data, _, _| {
            let uris = data.uris();
            if !uris.is_empty() {
                let found: Vec<PathBuf> = uris.iter().filter_map(|u| gtk::glib::filename_from_uri(u).ok().filter(|(_, host)| host.is_none()).map(|(path, _)| path)).collect();
                *held.borrow_mut() = if found.len() == uris.len() { found } else { Vec::new() };
            }
        });
        // WebKit's yes comes after the motion it is to, and only counts with the next one: a quick drop would be refused
        let here = Rc::new(std::cell::Cell::new(false));
        let (on, held, told) = (here.clone(), over.clone(), above.clone());
        page.connect_drag_motion(move |_, drag, x, y, time| {
            on.set(true);
            if !held.borrow().is_empty() {
                told(Some((x, y)));
            }
            let (on, drag, held) = (on.clone(), drag.clone(), held.clone());
            if drag.list_targets().iter().any(|t| ["text/uri-list", "text/plain", "text/plain;charset=utf-8", "UTF8_STRING"].contains(&t.name().as_str())) {
                gtk::glib::timeout_add_local_once(std::time::Duration::from_millis(30), move || {
                    if on.get() && (all || !held.borrow().is_empty()) {
                        drag.drag_status(gdk::DragAction::COPY, time);
                    }
                });
            }
            false
        });
        // It leaves before it drops
        let held = over.clone();
        page.connect_drag_leave(move |_, _, _| {
            here.set(false);
            let (held, told) = (held.clone(), above.clone());
            gtk::glib::idle_add_local_once(move || {
                if !std::mem::take(&mut *held.borrow_mut()).is_empty() {
                    told(None);
                }
            });
        });
        page.connect_drag_drop(move |_, drag, x, y, time| {
            let paths = std::mem::take(&mut *over.borrow_mut());
            if paths.is_empty() {
                return false;
            }
            drag.drop_finish(true, time);
            drop(paths, (x, y));
            true
        });
    }

    pub fn prepare(app: &AppHandle, window: &WebviewWindow, label: &str) -> tauri::Result<()> {
        let robot = label == "robot";
        let gtk = window.gtk_window()?;
        if app.state::<crate::Shared>().layer {
            if gtk.is_realized() {
                gtk.unrealize();
            }
            gtk.init_layer_shell();
            gtk.set_namespace(&format!("the-machine-{label}"));
            gtk.set_layer(Layer::Top); // under full-screen windows
            gtk.set_exclusive_zone(0);
            for edge in [Edge::Right, Edge::Bottom] {
                gtk.set_anchor(edge, true);
            }
            gtk.set_keyboard_mode(if label == "box" || label == "card" { KeyboardMode::OnDemand } else { KeyboardMode::None });
        }
        if robot && app.state::<crate::Shared>().layer {
            let app = app.clone();
            window.with_webview(move |page| {
                page.inner().connect_event(move |_, e| {
                    if let (gdk::EventType::MotionNotify, Some((x, y))) = (e.event_type(), e.coords()) {
                        super::carry(&app, x, y);
                    }
                    gtk::glib::Propagation::Proceed
                });
            })?;
        }
        if label == "robot" || label == "box" {
            let (app, label) = (app.clone(), label.to_string());
            window.with_webview(move |page| files(&app, &label, &page.inner()))?;
        }
        if label == "bubble" {
            // WebKit doesn't tell the page that the pointer left its window
            let app = app.clone();
            window.with_webview(move |page| {
                page.inner().connect_event(move |_, e| {
                    if let gdk::EventType::EnterNotify | gdk::EventType::LeaveNotify = e.event_type() {
                        let _ = tauri::Emitter::emit_to(&app, "bubble", "over", e.event_type() == gdk::EventType::EnterNotify);
                    }
                    gtk::glib::Propagation::Proceed
                });
            })?;
        }
        if label == "card" {
            // As tall as it is asked to be: a web view's own wish is its whole page, an overlay's is none
            window.with_webview(move |page| {
                let (page, over) = (page.inner(), gtk::Overlay::new());
                let Some(vbox) = page.parent().and_downcast::<gtk::Box>() else { return };
                vbox.remove(&page);
                over.add_overlay(&page);
                vbox.pack_start(&over, true, true, 0);
                over.show();
            })?;
        }
        if robot {
            // Only the robot itself takes clicks: an ellipse, the window's corners let them through
            gtk.connect_size_allocate(|gtk, a| {
                let region = cairo::Region::create();
                let (w, h) = (a.width() as f64, a.width() as f64); // a hidden one is cut off below
                for y in 0..a.height() {
                    let t = ((y as f64 + 0.5) - h / 2.0) / (h / 2.0);
                    let half = (w / 2.0 * (1.0 - t * t).max(0.0).sqrt()).ceil();
                    let row = cairo::RectangleInt::new((w / 2.0 - half) as i32, y, (2.0 * half) as i32, 1);
                    let _ = region.union_rectangle(&row);
                }
                gtk.input_shape_combine_region(Some(&region));
            });
        }
        Ok(())
    }

    fn name(index: usize, monitor: &gdk::Monitor) -> String {
        format!("{index} {}", monitor.model().unwrap_or_default())
    }

    pub(super) fn screens() -> Vec<Screen> {
        let Some(display) = gdk::Display::default() else { return vec![] };
        (0..display.n_monitors()).filter_map(|i| display.monitor(i)).enumerate().map(|(i, m)| {
            let g = m.workarea();
            let area = Rect { x: 0.0, y: 0.0, w: g.width() as f64, h: g.height() as f64 };
            Screen { name: name(i, &m), area, scale: 1.0 }
        }).collect()
    }

    pub fn put(window: &WebviewWindow, monitor: usize, at: Rect, area: Rect) {
        let Ok(gtk) = window.gtk_window() else { return };
        if let Some(m) = gdk::Display::default().and_then(|d| d.monitor(monitor as i32)) {
            if gtk.monitor().as_ref() != Some(&m) {
                gtk.set_monitor(&m);
            }
        }
        gtk.set_layer_shell_margin(Edge::Right, (area.w - at.x - at.w).round() as i32);
        gtk.set_layer_shell_margin(Edge::Bottom, (area.h - at.y - at.h).round() as i32);
        size(window, at);
    }

    pub fn size(window: &WebviewWindow, at: Rect) {
        let Ok(gtk) = window.gtk_window() else { return };
        gtk.set_size_request(at.w as i32, at.h as i32);
        gtk.resize(at.w as i32, at.h as i32);
    }

    thread_local! { static CARRIED: RefCell<Option<gtk::Window>> = const { RefCell::new(None) }; }

    /// The picture of the robot that follows the pointer in a drag, at this corner.
    pub fn carry(monitor: usize, at: Corner) {
        CARRIED.with_borrow_mut(|carried| {
            let window = carried.get_or_insert_with(|| picture(monitor));
            window.set_layer_shell_margin(Edge::Right, at.right.round() as i32);
            window.set_layer_shell_margin(Edge::Bottom, at.bottom.round() as i32);
            window.show_all();
        });
    }

    pub fn put_away() {
        if let Some(window) = CARRIED.take() {
            // A moment later, once the robot itself is there
            gtk::glib::timeout_add_local_once(std::time::Duration::from_millis(60), move || window.close());
        }
    }

    fn picture(monitor: usize) -> gtk::Window {
        let window = gtk::Window::new(gtk::WindowType::Toplevel);
        window.set_app_paintable(true);
        if let Some(visual) = GtkWindowExt::screen(&window).and_then(|s| s.rgba_visual()) {
            window.set_visual(Some(&visual));
        }
        window.init_layer_shell();
        window.set_namespace("the-machine-robot");
        window.set_layer(Layer::Overlay);
        window.set_exclusive_zone(0);
        window.set_anchor(Edge::Right, true);
        window.set_anchor(Edge::Bottom, true);
        if let Some(m) = gdk::Display::default().and_then(|d| d.monitor(monitor as i32)) {
            window.set_monitor(&m);
        }
        let scale = window.scale_factor().max(1);
        let stream = gtk::gio::MemoryInputStream::from_bytes(&gtk::glib::Bytes::from_static(include_bytes!("../ui/img/machine.png")));
        let px = 80 * scale; // as in style.css: the window less its padding
        let image = gdk::gdk_pixbuf::Pixbuf::from_stream_at_scale(&stream, px, px, true, gtk::gio::Cancellable::NONE)
            .ok()
            .and_then(|p| p.create_surface(scale, None::<&gdk::Window>));
        window.add(&gtk::Image::from_surface(image.as_ref()));
        window.set_size_request(ROBOT.0 as i32, ROBOT.1 as i32);
        window.connect_size_allocate(|w, _| w.input_shape_combine_region(Some(&cairo::Region::create())));
        window
    }
}

/// Windows says when something is full screen or presenting: the robot goes away.
#[cfg(windows)]
pub fn full_screen() -> bool {
    use windows_sys::Win32::UI::Shell::{
        SHQueryUserNotificationState, QUNS_BUSY, QUNS_PRESENTATION_MODE, QUNS_RUNNING_D3D_FULL_SCREEN,
    };
    let mut state = 0;
    // SAFETY: the one argument is a valid place for the answer.
    let told = unsafe { SHQueryUserNotificationState(&mut state) } == 0;
    told && matches!(state, QUNS_BUSY | QUNS_RUNNING_D3D_FULL_SCREEN | QUNS_PRESENTATION_MODE)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[cfg(target_os = "linux")]
    #[test]
    fn its_library_is_not_written_over() {
        let file = std::env::temp_dir().join(format!("library-{}", std::process::id()));
        std::fs::write(&file, "x").unwrap();
        linux::keep(&file);
        linux::keep(&file);
        let root = std::os::unix::fs::MetadataExt::uid(&std::fs::metadata(&file).unwrap()) == 0;
        assert!(root || std::fs::File::create(&file).is_err());
        assert_eq!(std::fs::read(&file).unwrap(), b"x");
        std::fs::write(file.with_extension("new"), "y").unwrap();
        std::fs::rename(file.with_extension("new"), &file).unwrap(); // a new one may take its place
        std::fs::remove_file(&file).unwrap();
        linux::keep(&file); // not there
    }

    #[test]
    fn layer_shell_only_with_a_gtk_it_knows() {
        for (layer, gtk, fits) in [
            ((0, 7, 0), (3, 24, 52), false), // the AppImage's from Ubuntu 22.04 on Arch: every popup crashed
            ((0, 7, 0), (3, 24, 33), true),  // on Ubuntu 22.04 itself
            ((0, 7, 0), (3, 24, 34), true),
            ((0, 7, 0), (3, 24, 35), false),
            ((0, 8, 1), (3, 24, 41), false), // Ubuntu 24.04's own
            ((0, 9, 2), (3, 24, 51), true),
            ((0, 10, 1), (3, 24, 52), true), // the AppImage's now
            ((0, 10, 1), (3, 24, 53), false),
            ((0, 10, 1), (3, 22, 30), true),
            ((0, 10, 1), (3, 25, 0), false),
            ((0, 10, 2), (3, 24, 60), true), // newer than the list
            ((1, 0, 0), (3, 24, 60), true),
            ((0, 5, 2), (3, 24, 20), false), // older than the list
        ] {
            assert_eq!(layer_shell_knows(layer, gtk), fits, "{layer:?} {gtk:?}");
        }
    }

    #[test]
    fn a_drag_goes_to_the_monitor_under_the_pointer() {
        // The main one at 150%, one to its left at 100%, one to its right at 200%, as Windows lays them out
        let screen = |name: &str, x: f64, w: f64, h: f64, scale: f64| Screen {
            name: name.into(),
            area: Rect { x: x / scale, y: 0.0, w: w / scale, h: h / scale },
            scale,
        };
        let all = [screen("left", -1920.0, 1920.0, 1040.0, 1.0), screen("main", 0.0, 2560.0, 1400.0, 1.5), screen("right", 2560.0, 3840.0, 2080.0, 2.0)];
        for (x, y, name) in [(-960.0, 500.0, "left"), (-1.0, 0.0, "left"), (0.0, 0.0, "main"), (2559.0, 1399.0, "main"), (2560.0, 30.0, "right"), (6000.0, 2000.0, "right")] {
            let found: Vec<_> = all.iter().filter(|s| s.has(x, y)).collect();
            assert_eq!(found.iter().map(|s| s.name.as_str()).collect::<Vec<_>>(), [name], "{x},{y}");
            // Held at its middle, it stands around the pointer, kept inside that monitor
            let s = found[0];
            let r = s.corner(x, y, (44.0, 44.0)).robot(s.area);
            let wanted = |at: f64, from: f64, size: f64| (at / s.scale - 44.0).clamp(from, from + size - 88.0);
            assert!((r.x - wanted(x, s.area.x, s.area.w)).abs() < 0.01 && (r.y - wanted(y, s.area.y, s.area.h)).abs() < 0.01, "{x},{y} {r:?}");
        }
        assert!(!all.iter().any(|s| s.has(100.0, 1401.0))); // on the taskbar: it stays on the monitor it is on
        // Not dragged: it stands where the dashboard's window is, by the window's middle
        assert_eq!(working(all.iter(), [-1800.0, 100.0, 1200.0, 800.0]).as_deref(), Some("left"));
        assert_eq!(working(all.iter(), [2000.0, 100.0, 1600.0, 900.0]).as_deref(), Some("right"));
        assert_eq!(working(all.iter(), [300.0, 200.0, 1296.0, 899.0]).as_deref(), Some("main"));
        assert_eq!(working(all.iter(), [90000.0, 0.0, 800.0, 600.0]), None); // a monitor that is gone: the main one then
    }
}
