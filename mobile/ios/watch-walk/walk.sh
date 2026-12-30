#!/bin/bash
# Walks the Apple Watch trial in the simulator at 41 and 49 mm, on made-up data, without a phone: walk.sh <an empty folder>.
# Pictures and logs go to its out/<size>/. For GitHub's Mac (.github/workflows/watch-trial.yml).
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd) root=$(cd "$(dirname "$0")/../../.." && pwd) work=$1
mkdir -p "$work/out"
xcodebuild -project "$root/mobile/ios/App/App.xcodeproj" -scheme WatchApp -configuration Debug \
  -destination 'generic/platform=watchOS Simulator' -derivedDataPath "$work/app" WATCH_ECHO_URL=http://127.0.0.1:8899/t \
  CODE_SIGN_IDENTITY=- CODE_SIGNING_REQUIRED=NO CODE_SIGN_STYLE=Manual build > "$work/out/build.log" 2>&1 \
  || { grep -E 'error:|warning: .*WatchApp' "$work/out/build.log" | sort -u | head -60; tail -5 "$work/out/build.log"; exit 1; }
app="$work/app/Build/Products/Debug-watchsimulator/WatchApp.app"
runtime=$(xcrun simctl list runtimes available -j | python3 -c '
import json, sys
print(max((tuple(map(int, r["version"].split("."))), r["identifier"]) for r in json.load(sys.stdin)["runtimes"] if "watchOS" in r["identifier"])[1])')
status=0
for size in 41 49; do
  type=$(xcrun simctl list devicetypes -j | SIZE=$size python3 -c '
import json, os, sys
print([d["identifier"] for d in json.load(sys.stdin)["devicetypes"] if "Watch" in d["name"] and os.environ["SIZE"] + "mm" in d["name"]][-1])')
  device=$(xcrun simctl create "walk $size" "$type" "$runtime"); out="$work/out/$size"; mkdir -p "$out"
  echo "$size mm: $type, $runtime"
  xcrun simctl boot "$device"; xcrun simctl bootstatus "$device" -b | tail -n 1
  xcrun simctl install "$device" "$app"
  xcrun simctl privacy "$device" grant microphone computer.themachine.app.watchkitapp || true
  WALK_DEVICE="$device" WALK_OUT="$out" python3 "$here/echo.py" 8899 > "$out/echo.log" 2>&1 & echo=$!
  xcodebuild -project "$here/Walk.xcodeproj" -scheme Walk -destination "id=$device" -derivedDataPath "$work/walk" test > "$out/test.log" 2>&1 || status=$?
  kill $echo || true
  grep -E '^WALK (saw|missing)|error:|Executed' "$out/test.log" | head -n 60 || true
  cat "$out/echo.log"
  xcrun simctl shutdown "$device"
done
exit $status
