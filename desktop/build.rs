fn main() {
    if std::env::var("CARGO_CFG_TARGET_OS").as_deref() == Ok("macos") {
        println!("cargo:rerun-if-changed=src/record/mac_capture.m");
        cc::Build::new().file("src/record/mac_capture.m").flag("-fobjc-arc").flag("-fobjc-arc-exceptions").flag("-fblocks")
            .compile("machine_mac_capture");
        for framework in ["AVFoundation", "CoreAudio", "Foundation"] {
            println!("cargo:rustc-link-lib=framework={framework}");
        }
        // @available in Objective-C needs clang's own runtime, which rustc's link line leaves out.
        let found = std::process::Command::new("xcrun").args(["clang", "--print-runtime-dir"]).output().expect("xcrun clang");
        println!("cargo:rustc-link-search=native={}", String::from_utf8_lossy(&found.stdout).trim());
        println!("cargo:rustc-link-lib=clang_rt.osx");
    }
    // Every command is named, so each window only gets the ones its capability file lists (capabilities/).
    let commands = &[
        "robot_state", "robot_grab", "robot_drag", "robot_drop", "robot_click", "robot_menu", "robot_take", "robot_list", "robot_given", "box_given",
        "box_state", "box_look", "box_fit", "box_draft", "box_close", "connect", "sign_in", "add_todo", "add_file", "remove_file",
        "take_screenshot", "todo_quick", "todo_decide", "todo_undo", "ask", "open_dashboard", "menu_item", "card_open", "card_place", "card_close",
        "set_speaks", "bubble_state", "bubble_fit", "bubble_hold", "bubble_open", "bubble_join", "bubble_done",
        "record_state", "record_offered", "record_start", "record_pause", "record_stop", "record_discard", "record_audio_settings",
        "robot_notify", "app_state", "app_retry", "app_account", "settings_state", "settings_set", "settings_fit", "update_apply",
        "vault_state", "vault_set",
    ];
    if std::env::var("CARGO_CFG_TARGET_OS").as_deref() == Ok("linux") {
        // libgtk-layer-shell.so.0 from the system, or from lib/ next to the program. Called directly (windows.rs): pkg-config
        // says where to link it from, as its old Rust crate did.
        pkg_config::Config::new().atleast_version("0.6").probe("gtk-layer-shell-0").expect("gtk-layer-shell 0.6 or newer (README.md)");
        println!("cargo:rustc-link-arg-bins=-Wl,-rpath,$ORIGIN/lib");
    }
    tauri_build::try_build(
        tauri_build::Attributes::new().app_manifest(tauri_build::AppManifest::new().commands(commands)),
    )
    .expect("tauri build");
}
