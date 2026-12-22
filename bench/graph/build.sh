#!/bin/bash
# build.sh: the Rust kernel as a Python module next to the scripts (rust_day.so, not in git).
set -e
here=$(dirname "$(readlink -f "$0")")
cargo build --release --manifest-path "$here/rust/Cargo.toml"
cp "$here/rust/target/release/librust_day.so" "$here/rust_day.so.new"
mv "$here/rust_day.so.new" "$here/rust_day.so"
ls -l "$here/rust_day.so"
