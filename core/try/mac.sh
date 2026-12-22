#!/usr/bin/env bash
# On a Mac runner, once for everything Apple: Python on the Mac, Swift on the Mac, Swift in an iPhone simulator, and the
# iPhone's own build (not started: that needs a phone).
set -euo pipefail
cd "$(dirname "$0")/.."
t() { local name=$1 start; shift; start=$(python3 -c 'import time;print(time.time())'); "$@"; echo "TIME $name $(python3 -c "import time;print(round(time.time()-$start,1))") s"; }
export MACOSX_DEPLOYMENT_TARGET=12.0 IPHONEOS_DEPLOYMENT_TARGET=15.0
[ -f Cargo.lock ] || cargo generate-lockfile
rustup target add aarch64-apple-darwin x86_64-apple-darwin aarch64-apple-ios aarch64-apple-ios-sim
mkdir -p out/swift
for target in aarch64-apple-darwin x86_64-apple-darwin; do
  RUSTFLAGS='-C link-arg=-undefined -C link-arg=dynamic_lookup' t "python-$target" cargo build --release -p machine-core-python --target "$target"
  t "program-$target" cargo build --release -p machine-core-program --target "$target"
  cp "target/$target/release/libmachine_core.dylib" "out/machine_core-$target.abi3.so"
  cp "target/$target/release/machine-core" "out/machine-core-$target"
done
for target in aarch64-apple-darwin aarch64-apple-ios aarch64-apple-ios-sim; do
  t "mobile-$target" cargo build --release -p machine-core-mobile --lib --target "$target"
done
t bindgen cargo build -p machine-core-mobile --features bindgen
cargo run -q -p machine-core-mobile --features bindgen --bin uniffi-bindgen -- generate --language swift --no-format --out-dir out/swift target/debug/libmachine_core_mobile.dylib
wc -l out/swift/*
for file in out/machine* target/*/release/libmachine_core_mobile.a; do echo "SIZE $file $(stat -f %z "$file") gz $(gzip -9c "$file" | wc -c)"; done
codesign -dv out/machine_core-aarch64-apple-darwin.abi3.so 2>&1 | grep -E 'Signature|flags'

echo '=== Python on the Mac'
for p in python3 /opt/homebrew/bin/python3.13 /opt/homebrew/bin/python3.14; do
  if "$p" -c 'import sys; sys.exit(sys.version_info < (3, 12))' 2>/dev/null; then
    "$p" bench/border.py out/machine_core-aarch64-apple-darwin.abi3.so out/machine-core-aarch64-apple-darwin --json "out/border-mac-$(basename "$p").json"
    break
  fi
done

swift_build() { # <sdk> <triple> <rust target> <out>
  xcrun --sdk "$1" swiftc -O -target "$2" -Xcc "-fmodule-map-file=out/swift/machine_core_mobileFFI.modulemap" -I out/swift \
    try/swift/main.swift out/swift/machine_core_mobile.swift "target/$3/release/libmachine_core_mobile.a" -o "$4"
}
echo '=== Swift on the Mac'
t swift-mac swift_build macosx arm64-apple-macos12.0 aarch64-apple-darwin out/swift-mac
ls -l out/swift-mac && out/swift-mac
echo '=== Swift for an iPhone (built, not started)'
t swift-iphone swift_build iphoneos arm64-apple-ios15.0 aarch64-apple-ios out/swift-iphone
strip out/swift-iphone; ls -l out/swift-iphone
echo '=== Swift in the iPhone simulator'
t swift-simulator swift_build iphonesimulator arm64-apple-ios15.0-simulator aarch64-apple-ios-sim out/swift-simulator
phone=$(xcrun simctl list devices available -j | python3 -c 'import json,sys; print(next(d["udid"] for r, ds in json.load(sys.stdin)["devices"].items() if "iOS" in r for d in ds if "iPhone" in d["name"]))')
t simulator-boot xcrun simctl bootstatus "$phone" -b >/dev/null
xcrun simctl spawn "$phone" "$PWD/out/swift-simulator"
xcrun simctl shutdown "$phone"
