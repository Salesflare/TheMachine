#!/usr/bin/env bash
# On any Linux with Rust and Node: the core for the dashboard's page, tried in Node (the engine Chrome has).
set -euo pipefail
cd "$(dirname "$0")/.."
version=$(sed -n 's/^wasm-bindgen = "=\([0-9.]*\)".*/\1/p' web/Cargo.toml)
rustup target add wasm32-unknown-unknown
tools="$PWD/target/tools"
[ -x "$tools/bin/wasm-bindgen" ] || cargo install --locked --root "$tools" wasm-bindgen-cli --version "$version"
for kind in plain simd; do
  flags=''; [ $kind = simd ] && flags='-C target-feature=+simd128'
  start=$(date +%s)
  RUSTFLAGS="$flags" cargo build --release -p machine-core-web --target wasm32-unknown-unknown
  "$tools/bin/wasm-bindgen" --target nodejs --out-dir "out/web-$kind" target/wasm32-unknown-unknown/release/machine_core_web.wasm
  echo '{"type":"commonjs"}' >"out/web-$kind/package.json"
  echo "TIME web-$kind $(($(date +%s) - start)) s"
  file="out/web-$kind/machine_core_web_bg.wasm"
  echo "SIZE $file $(stat -c %s "$file") gz $(gzip -9c "$file" | wc -c)"
  for i in 1 2 3; do node try/web.mjs "out/web-$kind"; done
done
