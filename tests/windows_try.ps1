# On a throwaway Windows of GitHub's only: The Machine in WSL2, by install.ps1. Made-up data. install: a first install. update: from an older
# release. beside: tests/beside_openclaw.py inside WSL. Tailscale is a stand-in (nobody signs in here).
param([string]$Way, [string]$From, [string]$To)
$env:WSL_UTF8 = '1'
$d = 'Ubuntu-24.04'
$failed = @()
function Lin([string]$script, [string]$user = 'robin') {
    $encoded = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes(($script -replace "`r", '') + "`n"))
    & wsl.exe -d $d -u $user --exec bash -lc "echo $encoded | base64 -d > /tmp/try-$user.sh && bash -l /tmp/try-$user.sh"
}
function Step([string]$words, [scriptblock]$work) {
    Write-Host "`n######## $words"
    $began = Get-Date
    try { & $work | Out-Host; $ok = $true } catch { Write-Host $_; $ok = $false }
    if (-not $ok) { $script:failed += $words }
    Write-Host "######## $(if ($ok) { 'OK' } else { 'FAILED' }) $words ($([int]((Get-Date) - $began).TotalSeconds) s)"
}
function Need([string]$why) { if ($LASTEXITCODE -ne 0) { throw "$why (exit $LASTEXITCODE)" } }
$look = @'
set -e
export XDG_RUNTIME_DIR=/run/user/$(id -u)
for _ in $(seq 60); do curl -fsS http://127.0.0.1:8787/health >/dev/null 2>&1 && break; sleep 1; done
curl -fsS http://127.0.0.1:8787/health; echo
git -C ~/.the-machine/app describe --tags --always
systemctl --user show personal-assistant -p ActiveState,NRestarts,MainPID
systemctl --user list-timers --all --no-pager | cat
'@
$is = "set -e`n[ `"`$(git -C ~/.the-machine/app rev-parse HEAD)`" = `"`$(git -C ~/.the-machine/app rev-parse '$To^{commit}')`" ]"

Step 'Ubuntu in WSL2, with a person' {
    & wsl.exe --install -d $d --no-launch; Need 'no Ubuntu'
    Lin "useradd -m -s /bin/bash robin && printf '[user]\ndefault=robin\n' >> /etc/wsl.conf" 'root'; Need 'no person'
    Lin @'
cat > /usr/local/bin/tailscale <<'T'
#!/bin/sh
[ "$*" != 'status --json' ] || echo '{}'
exit 0
T
chmod 755 /usr/local/bin/tailscale
cat >> /home/robin/.profile <<'T'
export ASSISTANT_OWNER_NAME=Robin ASSISTANT_TAILSCALE_OWNER=robin@northfold.example ASSISTANT_DASHBOARD_HOST=clean.example.ts.net ASSISTANT_CONNECTORS=none ASSISTANT_TIMEZONE=Europe/Brussels
T
'@ 'root'; Need 'no stand-in'
    & wsl.exe --terminate $d
    & wsl.exe --list --verbose
}
function Ready {
    Lin @'
set -e
export DEBIAN_FRONTEND=noninteractive
grep -q systemd=true /etc/wsl.conf || printf '[boot]\nsystemd=true\n' >> /etc/wsl.conf
apt-get update -qq; apt-get install -y -qq git openssh-client python3 curl ca-certificates dbus-x11 >/dev/null
curl -fsSL https://deb.nodesource.com/setup_24.x | bash - >/dev/null; apt-get install -y -qq nodejs >/dev/null
'@ 'root'; Need 'no Node.js'
    & wsl.exe --terminate $d
    Lin "loginctl enable-linger robin; for _ in `$(seq 100); do [ -S /run/user/1000/bus ] && break; sleep .2; done; [ -S /run/user/1000/bus ]; ps -p 1 -o comm=" 'root'; Need 'no systemd for the person'
}
if ($Way -ne 'install') {
    Step 'what install.ps1 puts in it' { Ready }
}
if ($Way -eq 'beside') {
    Step 'the check beside a real OpenClaw, in WSL' {
        Lin 'set -e; npm install --global openclaw@2026.11.33 @anthropic-ai/claude-code >/dev/null; curl -fsSL -o /tmp/chrome.deb https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb; apt-get install -y -qq /tmp/chrome.deb >/dev/null; google-chrome --version' 'root'; Need 'no OpenClaw or Chrome'
        Lin "set -e; git clone -q https://github.com/Salesflare/TheMachine.git ~/checkout; cd ~/checkout; git checkout -q $env:GITHUB_SHA; unset `${!ASSISTANT_*}; python3 tests/beside_openclaw.py"; Need 'the check failed'
    }
} else {
    if ($Way -eq 'update') {
        Step "$From is installed" {
            Lin "set -e; mkdir -p ~/.the-machine; git clone -q --branch main https://github.com/Salesflare/TheMachine.git ~/.the-machine/app; cd ~/.the-machine/app; git checkout -q -B main $From; XDG_RUNTIME_DIR=/run/user/1000 ./install.sh --from-main --non-interactive"; Need 'the older release did not install'
            Lin $look; Need 'the older release does not run'
        }
    }
    Step "install.ps1 brings $To" {
        & powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$PSScriptRoot\..\install.ps1"; Need 'install.ps1 failed'
        Lin $look; Need 'it does not run'
        Lin $is; Need 'another version is there'
    }
    Step 'Windows itself opens the dashboard address' { (Invoke-WebRequest -UseBasicParsing -TimeoutSec 20 http://localhost:8787/health).StatusCode }
    Step 'it goes on running with no window open' {
        $pid1 = (Lin 'XDG_RUNTIME_DIR=/run/user/1000 systemctl --user show personal-assistant -p MainPID --value' | Out-String).Trim()
        Start-Sleep 150
        $running = (& wsl.exe --list --running --quiet | Out-String)
        $pid2 = (Lin 'XDG_RUNTIME_DIR=/run/user/1000 systemctl --user show personal-assistant -p MainPID --value' | Out-String).Trim()
        Write-Host "running: $($running.Trim()); process $pid1, then $pid2"
        if ($running -notmatch $d -or $pid1 -ne $pid2 -or $pid1 -eq '0') { throw 'WSL stopped it' }
    }
    Step 'WSL stops, as with a Windows restart, and the sign-in file brings it back' {
        & wsl.exe --shutdown; Start-Sleep 5
        $file = Join-Path ([Environment]::GetFolderPath('Startup')) 'The Machine (WSL).vbs'
        Get-Content $file
        & cscript.exe //nologo $file
        $up = $false
        foreach ($n in 1..60) { try { $null = Invoke-WebRequest -UseBasicParsing -TimeoutSec 3 http://localhost:8787/health; $up = $true; break } catch { Start-Sleep 2 } }
        if (-not $up) { Lin $look; throw 'it did not come back by itself' }
        "back after about $($n * 2) s"
    }
    Step 'install.ps1 once more changes nothing' {
        & powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$PSScriptRoot\..\install.ps1"; Need 'install.ps1 failed'
        Lin $is; Need 'another version is there'
    }
    Step 'doctor, and no traceback in the log' {
        Lin 'export XDG_RUNTIME_DIR=/run/user/1000; ~/.local/bin/assistant doctor; journalctl --user -u personal-assistant --no-pager -n 40 | cut -c1-250; ! journalctl --user -u personal-assistant --no-pager | grep Traceback'; Need 'a traceback'
    }
}
Write-Host $(if ($failed) { "$($failed.Count) failed: $($failed -join '; ')" } else { 'All of it went well.' })
exit $failed.Count
