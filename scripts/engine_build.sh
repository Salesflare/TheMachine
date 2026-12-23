#!/usr/bin/env bash
# engine_build.sh <folder>: builds engine/ for each `computer=target` in $BUILDS, starts what this computer can start, and
# packs it into <folder>. The same source gives the same program: a fixed compiler (engine/rust-toolchain.toml), the
# locked crates, and no folder of this computer in it. Linux builds twice and says so when the two differ.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
out=$(mkdir -p "$1" && cd "$1" && pwd)
cargo_home=${CARGO_HOME:-$HOME/.cargo}
cd "$root/engine" # rust-toolchain.toml counts from here

build() { # <target> <folder for the build>
  local plain="--remap-path-prefix=$root=/src --remap-path-prefix=$cargo_home=/cargo --remap-path-prefix=$2=/target"
  local c="-ffile-prefix-map=$root=/src -ffile-prefix-map=$cargo_home=/cargo -ffile-prefix-map=$2=/target"
  RUSTFLAGS="$plain" CFLAGS="$c" SOURCE_DATE_EPOCH=0 ZERO_AR_DATE=1 CARGO_TARGET_DIR="$2" cargo build --release --locked --target "$1"
}

for pair in $BUILDS; do
  computer=${pair%%=*}
  target=${pair#*=}
  rustup target add "$target"
  first="$root/engine/target/first"
  build "$target" "$first"
  program="$first/$target/release/the-machine-engine"
  if [ "$(uname)" = Linux ]; then
    second="$root/engine/target/a-second-one"
    build "$target" "$second"
    if cmp "$program" "$second/$target/release/the-machine-engine"; then
      echo "::notice::$computer: built twice, the same program"
    else
      echo "::warning::$computer: built twice, not the same program"
    fi
  fi
  (cd "$root" && python3 scripts/engine_pin.py try "$program")
  (cd "$root" && python3 scripts/engine_pin.py pack "$program" "$computer" "$out")
  ls -l "$program" "$out"
done
