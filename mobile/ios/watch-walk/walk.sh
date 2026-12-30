#!/bin/bash
# Walks the Apple Watch trial in the simulator at 41 and 49 mm, on made-up data, without a phone: walk.sh <an empty folder>.
# Pictures and logs go to its out/<size>/. For GitHub's Mac (.github/workflows/watch-trial.yml).
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd) root=$(cd "$(dirname "$0")/../../.." && pwd) work=$1
mkdir -p "$work/out"
build() {  # build <folder> <address> <log>
  xcodebuild -project "$root/mobile/ios/App/App.xcodeproj" -scheme WatchApp -configuration Debug \
    -destination 'generic/platform=watchOS Simulator' -derivedDataPath "$work/$1" WATCH_ECHO_URL="$2" \
    CODE_SIGN_IDENTITY=- CODE_SIGNING_REQUIRED=NO CODE_SIGN_STYLE=Manual build > "$3" 2>&1 \
    || { grep -E 'error:' "$3" | sort -u | head -60; exit 1; }
}
build app http://127.0.0.1:8899/t "$work/out/build.log"
# With LIVE, the address of our real test server, also a build and a pass against that. Its build log has the address,
# so it stays on this Mac, and nothing with the address in it is kept.
live=${LIVE:-}
clean() {  # also when the walk stops halfway
  [ -n "$live" ] || return 0
  grep -rlF -e "${live##*/}" "$work/out" | while read -r f; do echo "left out, it has the address: ${f##*/}"; rm -f "$f"; done || true
}
trap clean EXIT
[ -z "$live" ] || build live "$live" "$work/live-build.log"
runtime=$(xcrun simctl list runtimes available -j | python3 -c '
import json, sys
print(max((tuple(map(int, r["version"].split("."))), r["identifier"]) for r in json.load(sys.stdin)["runtimes"] if "watchOS" in r["identifier"])[1])')
status=0
for size in ${SIZES:-49 41}; do  # 49 first: the tester has an Ultra
  type=$(xcrun simctl list devicetypes -j | SIZE=$size python3 -c '
import json, os, sys
print([d["identifier"] for d in json.load(sys.stdin)["devicetypes"] if "Watch" in d["name"] and os.environ["SIZE"] + "mm" in d["name"]][-1])')
  device=$(xcrun simctl create "walk $size" "$type" "$runtime"); out="$work/out/$size"; mkdir -p "$out"
  echo "$size mm: $type, $runtime"
  xcrun simctl boot "$device"; xcrun simctl bootstatus "$device" -b | tail -n 1
  xcrun simctl install "$device" "$work/app/Build/Products/Debug-watchsimulator/WatchApp.app"
  xcrun simctl privacy "$device" grant microphone computer.themachine.app.watchkitapp || true
  WALK_DEVICE="$device" WALK_OUT="$out" python3 "$here/echo.py" 8899 > "$out/echo.log" 2>&1 & echo=$!
  walk() { xcodebuild -project "$here/Walk.xcodeproj" -scheme Walk -destination "id=$device" -derivedDataPath "$work/walk" -only-testing:"Walk/WatchWalkTest/$1" test > "$out/$1.log" 2>&1 || status=$?; }
  walk testWalk
  walk testShortcut
  if [ -n "$live" ]; then
    xcrun simctl install "$device" "$work/live/Build/Products/Debug-watchsimulator/WatchApp.app"
    walk testLive
  fi
  xcrun simctl privacy "$device" reset microphone computer.themachine.app.watchkitapp || true
  walk testQuestion
  kill $echo || true
  for t in "$out"/test*.log; do echo "$size mm ${t##*/}: $(grep -hE 'Executed' "$t" | tail -n 1)"; grep -hE '^WALK (missing|way|no|shortcut)|error:' "$t" | sed "s/^/$size mm /" | cut -c1-300 | head -n 45 || true; done
  grep frames "$out/echo.log" | sed "s/^/$size mm /" || true
  xcrun simctl shutdown "$device"
done
exit $status
