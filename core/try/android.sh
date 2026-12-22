#!/usr/bin/env bash
# On a Linux runner with the Android SDK: the core for Android's chips, Kotlin's side of it, and a test on an emulator.
set -euo pipefail
cd "$(dirname "$0")/.."
ndk=$(ls -d "$ANDROID_HOME"/ndk/* | sort -V | tail -1)
echo "NDK $ndk"
bin="$ndk/toolchains/llvm/prebuilt/linux-x86_64/bin"
t() { local name=$1 start; shift; start=$(date +%s); "$@"; echo "TIME $name $(($(date +%s) - start)) s"; }
[ -f Cargo.lock ] || cargo generate-lockfile
export CARGO_TARGET_AARCH64_LINUX_ANDROID_LINKER="$bin/aarch64-linux-android24-clang"
export CARGO_TARGET_ARMV7_LINUX_ANDROIDEABI_LINKER="$bin/armv7a-linux-androideabi24-clang"
export CARGO_TARGET_X86_64_LINUX_ANDROID_LINKER="$bin/x86_64-linux-android24-clang"
export RUSTFLAGS='-C link-arg=-Wl,-z,max-page-size=16384'  # Google Play asks this of apps for Android 15 and later
for pair in arm64-v8a=aarch64-linux-android armeabi-v7a=armv7-linux-androideabi x86_64=x86_64-linux-android; do
  abi=${pair%%=*}; target=${pair#*=}
  rustup target add "$target"
  t "android-$abi" cargo build --release -p machine-core-mobile --lib --target "$target"
  mkdir -p "out/android/$abi"
  cp "target/$target/release/libmachine_core_mobile.so" "out/android/$abi/"
  echo "SIZE $abi $(stat -c %s "out/android/$abi/libmachine_core_mobile.so") align $("$bin/llvm-readelf" -lW "out/android/$abi/libmachine_core_mobile.so" | awk '/LOAD/{print $NF; exit}')"
done
unset RUSTFLAGS
# The names of the functions are in the library's symbols, which `strip` takes out: read them from a build that kept them
t bindgen cargo build -p machine-core-mobile --features bindgen
cargo run -q -p machine-core-mobile --features bindgen --bin uniffi-bindgen -- generate --language kotlin --no-format --out-dir out/kotlin target/debug/libmachine_core_mobile.so
find out/kotlin -name '*.kt' -exec wc -l {} +
t apk ../mobile/android/gradlew --no-daemon -q -p try/android :app:assembleRelease :app:assembleDebugAndroidTest :app:assembleDebug
find try/android/app/build/outputs -name '*.apk' -exec ls -l {} +
unzip -lv try/android/app/build/outputs/apk/release/*.apk | grep '\.so'
sdk="$ANDROID_HOME/cmdline-tools/latest/bin"
image='system-images;android-35;default;x86_64'
export ANDROID_AVD_HOME="$HOME/.android/avd"
mkdir -p "$ANDROID_AVD_HOME"
trap 'tail -30 emulator.log' EXIT
(yes || true) | "$sdk/sdkmanager" --install "$image" emulator platform-tools >/dev/null
echo no | "$sdk/avdmanager" create avd -n core -k "$image" --force >/dev/null
sudo chmod 666 /dev/kvm
"$ANDROID_HOME/emulator/emulator" -avd core -no-window -no-audio -no-boot-anim -no-snapshot -gpu swiftshader_indirect -partition-size 2048 -memory 2048 >emulator.log 2>&1 &
sleep 20
"$ANDROID_HOME/platform-tools/adb" devices
timeout 420 "$ANDROID_HOME/platform-tools/adb" wait-for-device shell 'while [ "$(getprop sys.boot_completed)" != 1 ]; do sleep 2; done'
t emulator-test ../mobile/android/gradlew --no-daemon -q -p try/android :app:connectedDebugAndroidTest
"$ANDROID_HOME/platform-tools/adb" logcat -d -s CoreTest
"$ANDROID_HOME/platform-tools/adb" emu kill || true
