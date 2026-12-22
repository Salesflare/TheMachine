#!/usr/bin/env bash
# Inside quay.io/pypa/manylinux_2_28 (glibc 2.28, so the file loads on every Linux from 2018 on): builds and tries the
# Python module and the program. core/out/ gets the files and the numbers.
set -euo pipefail
cd "$(dirname "$0")/.."
arch=$(uname -m)
curl -sSf https://sh.rustup.rs | sh -s -- -y --profile minimal --default-toolchain none >/dev/null 2>&1
. "$HOME/.cargo/env"
rustup toolchain install >/dev/null 2>&1 || true  # rust-toolchain.toml
rustup target add "$arch-unknown-linux-musl"
mkdir -p out
python=/opt/python/cp312-cp312/bin/python3
t() { local name=$1 start; shift; start=$(date +%s.%N); "$@"; echo "TIME $name $(echo "$(date +%s.%N) - $start" | bc) s"; }
export PYO3_PYTHON=$python
[ -f Cargo.lock ] || cargo generate-lockfile
t kernel-tests cargo test --release -p machine-core
t python-module cargo build --release -p machine-core-python
RUSTFLAGS='-C linker=rust-lld -C link-self-contained=yes' t program-musl cargo build --release -p machine-core-program --target "$arch-unknown-linux-musl"
touch kernel/src/lib.rs
t python-module-again cargo build --release -p machine-core-python
cp target/release/libmachine_core.so "out/machine_core-$arch.abi3.so"
cp "target/$arch-unknown-linux-musl/release/machine-core" "out/machine-core-$arch"
for file in out/machine*"$arch"*; do echo "SIZE $file $(stat -c %s "$file") gz $(gzip -9c "$file" | wc -c)"; done
echo "NEEDS glibc: $(objdump -T "out/machine_core-$arch.abi3.so" | grep -o 'GLIBC_[0-9.]*' | sort -Vu | tail -1)"
for v in 312 313 314; do
  for p in /opt/python/cp$v-cp$v/bin/python3; do
    echo "=== $p"
    quick=--quick; [ $v = 312 ] && quick=
    "$p" bench/border.py "out/machine_core-$arch.abi3.so" "out/machine-core-$arch" $quick --json "out/border-$arch-$v.json"
  done
done
