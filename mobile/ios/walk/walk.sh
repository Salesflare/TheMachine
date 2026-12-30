#!/bin/bash
# Walks the iPhone app in a simulator, on made-up data: walk.sh <an empty folder>. Pictures and the log go to its out/.
# For a Mac that is thrown away after (GitHub's, .github/workflows/ios.yml with walk ticked): it changes /etc/hosts and
# listens on 443, so it refuses to run anywhere else. Needs `npm run cap -- sync ios` done, Node and Python 3.12.
set -euo pipefail
[ "${GITHUB_ACTIONS:-}" = true ] || { echo "Only on GitHub's Mac: it changes /etc/hosts."; exit 1; }
here=$(cd "$(dirname "$0")" && pwd) root=$(cd "$(dirname "$0")/../../.." && pwd) work=$1 out=$1/out
mkdir -p "$out" "$work/home"

echo "::group::Build the app"
# Signed for this Mac only ("-"), so the app group and its keychain are there, as on a phone
xcodebuild -project "$root/mobile/ios/App/App.xcodeproj" -scheme App -configuration Debug \
  -destination 'generic/platform=iOS Simulator' -derivedDataPath "$work/app" \
  CODE_SIGN_IDENTITY=- CODE_SIGNING_REQUIRED=NO CODE_SIGN_STYLE=Manual ONLY_ACTIVE_ARCH=YES ARCHS="$(uname -m)" build | tail -n 40
app="$work/app/Build/Products/Debug-iphonesimulator/App.app"
[ -d "$app" ]
echo "::endgroup::"

echo "::group::A simulator and the stand-ins"
device=$(xcrun simctl list devices available -j | python3 -c '
import json, re, sys
found = [(tuple(map(int, re.findall(r"\d+", os.rsplit("iOS-", 1)[1]))), d["name"] == "iPhone 17 Pro", d["udid"], d["name"])
         for os, ds in json.load(sys.stdin)["devices"].items() if "iOS-" in os for d in ds if d["name"].startswith("iPhone")]
best = max(found); print(best[3], ".".join(map(str, best[0])), file=sys.stderr); print(best[2])')
openssl req -x509 -newkey rsa:2048 -nodes -days 2 -keyout "$work/key.pem" -out "$work/cert.pem" -subj '/CN=The walk' \
  -addext 'subjectAltName=DNS:app.themachine.computer,DNS:*.app.themachine.computer,DNS:auth.openai.com' -addext 'extendedKeyUsage=serverAuth' 2>/dev/null
printf '127.0.0.1 app.themachine.computer walk.app.themachine.computer auth.openai.com\n' | sudo tee -a /etc/hosts > /dev/null
sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder || true
(cd "$root" && HOME="$work/home" exec python3 sandbox/run.py --state busy --port 8870 --dir "$work/sandbox") > "$out/sandbox.log" 2>&1 & sandbox=$!
WALK_CERT="$work/cert.pem" WALK_KEY="$work/key.pem" WALK_OUT="$out" WALK_DEVICE="$device" WALK_HOST=0.0.0.0 node "$here/front.mjs" > "$out/front.log" 2>&1 & front=$!
trap 'kill $front $sandbox 2>/dev/null || true; sudo sed -i "" "/walk.app.themachine.computer/d" /etc/hosts' EXIT
for i in $(seq 120); do curl -fsS -o /dev/null http://127.0.0.1:8870/api/status 2>/dev/null && break; sleep 1; done
curl -fsS -o /dev/null http://127.0.0.1:8870/api/status
curl -fsS -o /dev/null http://127.0.0.1:8899/log
curl -fsS --cacert "$work/cert.pem" -o /dev/null https://app.themachine.computer/open
if [ -n "${WATCH:-}" ]; then  # a watch beside it (../watch-walk): paired before either starts
  watch=$(xcrun simctl create "walk watch" com.apple.CoreSimulator.SimDeviceType.Apple-Watch-Ultra-49mm \
    "$(xcrun simctl list runtimes available | grep -o 'com.apple.CoreSimulator.SimRuntime.watchOS[^ ]*' | sort -V | tail -n 1)")
  xcrun simctl pair "$watch" "$device"
fi
xcrun simctl boot "$device"; xcrun simctl bootstatus "$device" -b | tail -n 2
xcrun simctl keychain "$device" add-root-cert "$work/cert.pem"
if [ -n "${WATCH:-}" ]; then
  xcrun simctl boot "$watch"; xcrun simctl bootstatus "$watch" -b | tail -n 1
  xcrun simctl install "$watch" "$app/Watch/WatchApp.app"
fi
xcrun simctl install "$device" "$app"
echo "::endgroup::"

status=0
xcodebuild -project "$here/Walk.xcodeproj" -scheme Walk -sdk iphonesimulator -destination "id=$device" \
  -derivedDataPath "$work/walk" -resultBundlePath "$work/walk.xcresult" test > "$out/test.log" 2>&1 || status=$?
grep -E '^WALK (tapped|saw|missing|token|the |no |notif|the ext)|error:|Test Case|Executed' "$out/test.log" | head -n 60 || true
cat "$out/front.log"
if [ -n "${WATCH:-}" ]; then
  mkdir -p "$out/watch"
  WALK_DEVICE="$watch" WALK_OUT="$out/watch" python3 "$here/../watch-walk/echo.py" 8898 > "$out/watch/echo.log" 2>&1 & shots=$!
  xcrun simctl list pairs | tail -n 5; xcrun simctl launch "$device" computer.themachine.app; sleep 20; xcrun simctl list pairs | grep -A3 "walk watch" || true
  TEST_RUNNER_WALK_PORT=8898 xcodebuild -project "$here/../watch-walk/Walk.xcodeproj" -scheme Walk -destination "id=$watch" \
    -derivedDataPath "$work/watch-walk" -only-testing:Walk/WatchWalkTest/testPhone test > "$out/watch/testPhone.log" 2>&1 || status=$?
  kill $shots || true
  xcrun simctl spawn "$device" log show --last 30m --predicate 'eventMessage CONTAINS "WALK bridge"' --style compact | grep "WALK bridge" | cut -c1-300 | tail -n 5 || true
  grep -E '^WALK|error:|Executed' "$out/watch/testPhone.log" | cut -c1-300 | head -n 80 || true
fi
exit $status
