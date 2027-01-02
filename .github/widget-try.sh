set -x; mkdir -p out; P=computer.themachine.app; R=$P.test/androidx.test.runner.AndroidJUnitRunner; H=com.google.android.apps.nexuslauncher; API=$(adb shell getprop ro.build.version.sdk | tr -d '\r')
adb root; sleep 4; adb wait-for-device
shot() { adb exec-out screencap -p > out/$1.png; }
dump() { adb shell uiautomator dump /sdcard/u.xml >/dev/null; adb exec-out cat /sdcard/u.xml > out/$1.xml; }
tapon() { dump u; xy=$(python3 - "$1" <<'P'
import re,sys
s=open('out/u.xml').read()
for m in re.finditer(r'<node [^>]*>',s):
    n=m.group(0)
    if re.search(r'(text|content-desc)="(%s)"'%sys.argv[1],n,re.I):
        a=list(map(int,re.findall(r'\d+',re.search(r'bounds="([^"]*)"',n).group(1)))); print((a[0]+a[2])//2,(a[1]+a[3])//2); break
P
); [ -n "$xy" ] && adb shell input tap $xy; }
home() { adb shell input keyevent KEYCODE_HOME; sleep 2; adb shell input keyevent KEYCODE_HOME; sleep 3; }
rec() { adb shell screenrecord --time-limit $2 --bit-rate 12000000 /sdcard/$1.mp4; adb pull /sdcard/$1.mp4 out/; }
ticks() { adb shell cat /proc/$1/stat | awk '{print $14+$15}'; }
frames() { adb shell dumpsys gfxinfo $1 | awk '/Total frames rendered/{print $4; exit}'; }
cost() { [ "$2" = $P ] || return 0 # cost <label> <package>: pictures drawn and processor time of the launcher (and of the screen's own process) in 90 s
  p=$(adb shell pidof $2 | tr -d '\r' | awk '{print $1}'); s=$(adb shell pidof surfaceflinger | tr -d '\r'); sleep 4; a=$(ticks $p); b=$(ticks $s); f=$(frames $2); sleep 90; echo "COST android=$API $1: launcher $(( $(ticks $p)-a ))0 ms, screen $(( $(ticks $s)-b ))0 ms, pictures $(( $(frames $2)-f )) in 90 s, launcher memory $(adb shell dumpsys meminfo $2 | awk '/TOTAL/{print $2" "$3; exit}')" | tee -a out/cost.txt; }
run() { adb shell am instrument -w "$@" $R | tail -14 | cut -c1-400; }
adb install -r -g apk/old.apk || adb install -r apk/old.apk; adb install -r -g apk/test.apk || adb install -r apk/test.apk
adb shell input keyevent KEYCODE_WAKEUP; adb shell wm dismiss-keyguard; adb shell input keyevent 82; adb shell svc power stayon true; adb shell settings put system screen_off_timeout 1800000; home
run -e class $P.PinTry#wall -e wall busy
if [ "$API" -ge 26 ]; then
  adb shell am instrument -w -e class $P.PinTry#pin -e count 14 $R > out/pin.txt & sleep 14; shot ask; tapon 'Add to home screen|Add automatically|Add'; sleep 4; wait %%; cat out/pin.txt; home
  D=/data/data/$H/databases; for i in 1 2 3 4 5 6; do B=$(adb shell "ls -t $D/*.db | grep -v -i cache | grep launcher" | tr -d '\r' | head -1); [ -n "$(adb shell "sqlite3 $B 'select _id from favorites where itemType=4'")" ] && break; sleep 5; done
  adb shell "sqlite3 $B 'select _id,title,itemType,screen,container,cellX,cellY,spanX,spanY from favorites'" | tee out/rows.txt
  Y=$(adb shell "sqlite3 $B \"select cellY from favorites where title='Gmail' and container=-100 limit 1\"" | tr -d '\r'); W=$(adb shell "sqlite3 $B 'select min(_id) from favorites where itemType=4 and appWidgetProvider like \"%themachine%\"'" | tr -d '\r')
  adb shell am force-stop $H; adb shell "sqlite3 $B \"update favorites set screen=0,cellX=0,cellY=${Y:-3},spanX=1,spanY=1 where _id=$W\""; home; sleep 6; shot before
  cost "51" $H
  adb install -r apk/new.apk; sleep 20; home; run -e class $P.PinTry#told -e count 14 -e wait 2000; home; shot after
  cost "52, moving" $H; rec moves 36
  (sleep 3; adb shell am instrument -w -e class $P.PinTry#poses -e poses calm,coffee,happy,coffee,sleepy,coffee,music,happy,calm,happy $R > out/poses.txt) & rec poses 44; wait %%; cat out/poses.txt
  # his pose changes while it's looked at: to-dos all done, and back; then only the number
  (sleep 5; adb shell am instrument -w -e class $P.PinTry#several $R > out/several.txt) & rec changes 40; wait %%; cat out/several.txt
  home; adb shell am start -a android.settings.SETTINGS; sleep 5; cost "52, another app in front" $H; home
  adb shell svc power stayon false; adb shell input keyevent KEYCODE_SLEEP; cost "52, screen off" $H; adb shell input keyevent KEYCODE_WAKEUP; adb shell wm dismiss-keyguard; adb shell svc power stayon true; home
  adb shell settings put global animator_duration_scale 0; run -e class $P.PinTry#told -e count 14 -e wait 2000; home; cost "52, animations off" $H; rec off 36; adb shell settings put global animator_duration_scale 1
  run -e class $P.PinTry#told -e count 14 -e wait 2000; home; shot on-again
else
  adb install -r apk/new.apk; adb shell appwidget grantbind --package $P --user 0
fi
# in a home screen of our own: also where the launcher can't be asked (Android 7)
adb shell appwidget grantbind --package $P --user 0
(sleep 12; cost "52, own host" $P) & adb shell am instrument -w -e class $P.PinTry#host -e seconds 150 $R > out/host.txt & sleep 110; rec host 34; wait; cat out/host.txt
run -e class $P.RobotWidgetTest | tee out/test.txt; adb pull /sdcard/Android/data/$P/files/widget out/widget
adb logcat -d | grep -aE "FATAL EXCEPTION|RobotWidget|RemoteViews|AppWidgetHostView" -A3 | head -60 > out/log.txt; cat out/log.txt out/cost.txt
grep -q "^OK" out/test.txt
