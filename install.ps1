# The Machine on Windows (beta): runs inside WSL2 (Linux).
#
#   irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex
#
# It sets up WSL2 with Ubuntu (or uses the OpenClawGateway distro that OpenClaw's Windows Hub made), turns on
# systemd there, installs Git, Python, Node.js 24 and Tailscale inside it, gets The Machine's newest signed release
# and runs its own installer (./install.sh). Nothing of The Machine runs before the release's signature checks out. Rerunning it is safe: it updates to the newest signed release.
#
# Settings (environment variables, since `irm | iex` takes no arguments):
#   THE_MACHINE_DISTRO=<name>   the WSL distro to use (default: OpenClawGateway if it exists, else Ubuntu-24.04)
#   THE_MACHINE_DRY_RUN=1       only say what it would do (also: .\install.ps1 -DryRun)
#   THE_MACHINE_NO_AUTOSTART=1  do not start WSL at Windows sign-in

function Install-TheMachine {
    param([switch]$DryRun)
    $ErrorActionPreference = 'Continue'  # native commands report through exit codes, checked below
    $env:WSL_UTF8 = '1'  # wsl.exe prints UTF-16 otherwise
    $app = '~/.the-machine/app'
    # scripts/get-machine.sh, whole: it checks the signature before anything of the download runs. Change it there and
    # copy it here (tests/test_windows_installer.py compares them; scripts/release.py minimum moves both on).
    $getMachine = @'
#!/bin/sh
# Gets The Machine onto this computer and starts its installer, from a signed release only.
#
#   sh get-machine.sh                  get the newest release, then run its ./install.sh (in a terminal)
#   sh get-machine.sh --no-install     only get it; nothing of it runs
#   sh get-machine.sh --dir <folder>   somewhere else than ~/.the-machine/app (with OpenClaw here: its workspace, tools/personal-assistant)
#
# The public release key is in this file (KEY below; tests/test_get_machine.py keeps it equal to deploy/release-signers).
# Nothing from the repository runs, not even a git hook, before the newest release tag's signature checks out against
# that key. This file is the trust anchor: it is only as trustworthy as the place it came from.
#
# The download goes into a private folder next to the destination, and takes its place only once it is verified and
# complete. Any doubt stops it and removes that folder. A destination that is there already is never touched. It never
# uses sudo: what needs it is said as a command for the person to run.

REPO='https://github.com/Salesflare/TheMachine.git'
KEY='release@themachine.computer namespaces="git" ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIPA6jJ4Sqj3+xkMm/uLW+UFfIBo06Mf+ddgzTpUJ45HL'
# No release before this one is installed, also when the newer ones are kept from this computer. The daily translation
# job moves it on (scripts/release.py minimum).
MINIMUM='release-20261224-0417'

stop() {
  echo "$1" >&2
  [ -z "${2:-}" ] || echo "  fix: $2" >&2
  exit 1
}

# git without any setting of this computer's, its hooks, templates or replacement objects. main() unsets every GIT_*.
clean_git() {
  HOME="$stage/home" XDG_CONFIG_HOME="$stage/home" GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_ATTR_NOSYSTEM=1 \
    GIT_NO_REPLACE_OBJECTS=1 GIT_TERMINAL_PROMPT=0 git -c core.hooksPath=/dev/null "$@"
}

tools() {
  case "$(uname -s)" in
    Darwin) how='run xcode-select --install, then this again' ;;
    *) how='install git and the OpenSSH client (Debian, Ubuntu: sudo apt install git openssh-client), then run this again' ;;
  esac
  [ "$(id -u)" != 0 ] || stop 'Run this as your own user, not as root.'
  command -v git >/dev/null 2>&1 || stop 'git is missing.' "$how"
  command -v ssh-keygen >/dev/null 2>&1 || stop 'ssh-keygen is missing; it checks the signature.' "$how"
  case "$(ssh-keygen -Y verify 2>&1 </dev/null || true)" in
    *'option -- Y'*|*'option -- '"'Y'"*) stop 'ssh-keygen is too old to check the signature; OpenSSH 8.0 or newer is needed.' "$how" ;;
  esac
}

# Sets tag and commit: the newest release, its signature checked. The newest one counts or none does: a newer tag that
# doesn't check out means something is wrong, not that an older one will do.
verify() {
  tag=$(clean_git -C "$new" tag --list 'release-*' | LC_ALL=C grep -E '^release-[0-9]{8}-[0-9]{4}$' | LC_ALL=C sort | tail -n 1)
  [ -n "$tag" ] || stop 'There is no release to install.'
  [ "$(printf '%s\n' "$MINIMUM" "$tag" | LC_ALL=C sort | head -n 1)" = "$MINIMUM" ] ||
    stop "The newest release offered here is $tag, but $MINIMUM is out already. Nothing was installed." 'try again later, or over another network'
  wrong="$tag is not signed with The Machine's release key. Nothing was installed."
  clean_git -C "$new" cat-file tag "refs/tags/$tag" > "$stage/tag" 2>/dev/null || stop "$wrong"
  # One SSH signature at the end, and nothing else counts: ssh-keygen checks it here, never git, which would pick
  # another program for another kind of signature
  [ "$(grep -c '^-----BEGIN SSH SIGNATURE-----$' "$stage/tag")" = 1 ] &&
    [ "$(tail -n 1 "$stage/tag")" = '-----END SSH SIGNATURE-----' ] || stop "$wrong"
  sed '/^-----BEGIN SSH SIGNATURE-----$/,$d' "$stage/tag" > "$stage/signed"
  sed -n '/^-----BEGIN SSH SIGNATURE-----$/,$p' "$stage/tag" > "$stage/signature"
  printf '%s\n' "$KEY" > "$stage/signers"
  ssh-keygen -Y verify -f "$stage/signers" -I "${KEY%% *}" -n git -s "$stage/signature" < "$stage/signed" >/dev/null 2>&1 || stop "$wrong"
  # What was signed names this release and a commit: an older release's tag under a newer name is refused
  commit=$(sed -n '1s/^object \([0-9a-f]\{40\}\)$/\1/p' "$stage/signed")
  [ -n "$commit" ] && [ "$(sed -n 2p "$stage/signed")" = 'type commit' ] && [ "$(sed -n 3p "$stage/signed")" = "tag $tag" ] || stop "$wrong"
  echo "$tag: signature verified, commit $(echo "$commit" | cut -c1-8)"
}

unused() {
  [ -e "$dir" ] || [ -L "$dir" ] || return 0
  stop "$dir is there already. It was left alone." \
    "if it is The Machine, update it there: python3 scripts/release.py update, then ./install.sh. Or pick another folder with --dir"
}

main() {
  set -eu
  dir="$HOME/.the-machine/app" install=1 stage=''
  [ ! -d "$HOME/.openclaw/workspace" ] || dir="$HOME/.openclaw/workspace/tools/personal-assistant"
  while [ $# -gt 0 ]; do
    case "$1" in
      --no-install) install='' ;;
      --dir) [ -n "${2:-}" ] || stop '--dir needs a folder'; dir=$2; shift ;;
      *) stop "Unknown option: $1" 'the options are --no-install and --dir <folder>' ;;
    esac
    shift
  done
  # Nothing of the environment says where git or cd goes
  unset CDPATH
  for name in $(env | sed -n 's/^\(GIT_[A-Za-z0-9_]*\)=.*/\1/p'); do unset "$name"; done
  case "$dir" in /*) ;; *) dir="$(pwd -P)/$dir" ;; esac
  while [ "$dir" != "${dir%/}" ]; do dir=${dir%/}; done
  tools
  if [ -e "${ASSISTANT_CONFIG:-$HOME/.local/share/personal-assistant/config.json}" ]; then
    echo 'The Machine is installed here already. Nothing changed; it updates itself at night.'
    exit 0
  fi
  unused
  parent=$(dirname "$dir")
  mkdir -p "$parent"
  trap '[ -z "$stage" ] || rm -rf "$stage"' EXIT
  trap 'exit 130' INT TERM
  stage=$(mktemp -d "$parent/.get-machine.XXXXXX")  # only this account can open it
  new="$stage/machine"
  mkdir "$stage/home"
  echo 'Getting The Machine...'
  clean_git clone --quiet --template= --no-checkout --branch main "$REPO" "$new" ||
    stop 'The Machine could not be downloaded.' 'check that this computer is online (behind a proxy, set https_proxy), then run this again'
  verify
  clean_git -C "$new" checkout --quiet -B main "$commit" || stop "$tag could not be unpacked." 'check the free disk space, then run this again'
  unused
  mv "$new" "$dir"
  rm -rf "$stage"
  stage=''
  if [ -z "$install" ]; then
    echo "It is in $dir. Nothing of it ran yet."
  elif [ -t 0 ]; then
    cd "$dir" && "$dir/install.sh"
  elif (: < /dev/tty) 2>/dev/null; then  # piped into sh, in a terminal: the installer asks there
    cd "$dir" && "$dir/install.sh" < /dev/tty
  else
    echo "It is in $dir. Run the installer in a terminal: cd \"$dir\" && ./install.sh"
  fi
}

# Last, so a download that was cut off runs nothing
main "$@"
'@

    function Say([string]$text) { Write-Host $text }
    function Step([string]$text) { Write-Host ''; Write-Host "== $text" -ForegroundColor Cyan }

    if ($PSVersionTable.PSEdition -eq 'Core' -and -not $IsWindows) {
        Say 'This is for Windows. On Linux or macOS run ./install.sh in the checkout.'
        return
    }

    function Distros {
        $list = & wsl.exe --list --quiet 2>$null
        if ($LASTEXITCODE -ne 0) { return @() }
        return @($list | ForEach-Object { ($_ -replace "`0", '').Trim() } | Where-Object { $_ })
    }

    function In-Wsl([string]$user, [string]$script) {
        # The script goes in base64-encoded, with Linux line ends: no quoting trouble, and stdin stays this terminal.
        # --exec, and nothing for a shell to fill in on that line: with --, WSL's own shell reads it first, and a failed
        # step could look like a good one. The script removes its own file.
        $encoded = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("rm -f `"`$0`"`n" + ($script -replace "`r", '') + "`n"))
        & wsl.exe -d $distro -u $user --exec bash -c "echo $encoded | base64 -d > /tmp/the-machine-step.sh && bash /tmp/the-machine-step.sh"
        if ($LASTEXITCODE -ne 0) { throw "This step failed inside WSL (exit $LASTEXITCODE). See the lines above." }
    }

    Step 'Checking WSL'
    $wsl = Get-Command wsl.exe -ErrorAction SilentlyContinue
    $null = & wsl.exe --status 2>$null
    $hasWsl = $wsl -and $LASTEXITCODE -eq 0
    $have = if ($hasWsl) { Distros } else { @() }
    $distro = if ($env:THE_MACHINE_DISTRO) { $env:THE_MACHINE_DISTRO }
              elseif ($have -contains 'OpenClawGateway') { 'OpenClawGateway' }
              else { 'Ubuntu-24.04' }
    Say "WSL: $(if ($hasWsl) { 'installed' } else { 'not installed' }). Distro: $distro ($(if ($have -contains $distro) { 'there' } else { 'to install' }))."

    if ($DryRun) {
        Say ''
        Say 'Dry run: nothing is changed. A real run would:'
        if (-not $hasWsl) { Say '  - install WSL (wsl --install --no-distribution; needs Administrator), then ask you to restart Windows' }
        if ($have -notcontains $distro) { Say "  - install $distro (wsl --install -d $distro); it asks for a new Linux user name and password" }
        Say '  - turn on systemd in /etc/wsl.conf and restart the distro'
        Say '  - install git, python3, curl and dbus-x11 (apt), Node.js 24 (NodeSource) when missing, and Tailscale'
        Say '  - keep your Linux user''s services running (loginctl enable-linger)'
        Say "  - get The Machine into $app (its newest signed release; an existing install updates to it) and run ./install.sh"
        if (-not $env:THE_MACHINE_NO_AUTOSTART) { Say '  - start WSL at Windows sign-in (a small file in your Startup folder), so The Machine keeps running' }
        return
    }

    if (-not $hasWsl) {
        $admin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
            [Security.Principal.WindowsBuiltInRole]::Administrator)
        if (-not $admin) {
            Say 'WSL is not installed. Open PowerShell as Administrator (right-click, Run as administrator) and run this command again.'
            return
        }
        & wsl.exe --install --no-distribution
        Say ''
        Say 'WSL is installed. Restart Windows, then run the same command again (no Administrator needed).'
        return
    }

    if ($have -notcontains $distro) {
        Step "Installing $distro"
        Say 'It asks for a new Linux user name and password (any; you need the password for sudo).'
        Say 'When you see a Linux prompt ($), type exit and press Enter to continue here.'
        & wsl.exe --install -d $distro
        if ((Distros) -notcontains $distro) { throw "$distro did not install. Run: wsl --install -d $distro, then this command again." }
    }
    $user = ((& wsl.exe -d $distro -- whoami) | Out-String).Trim()
    if (-not $user -or $user -eq 'root') {
        throw "$distro has no own user (it runs as root). Add one (wsl -d $distro -u root -- adduser you), set it as default in /etc/wsl.conf ([user] default=you), then run this again."
    }
    Say "Linux user: $user"

    Step 'Turning on systemd inside WSL'
    In-Wsl 'root' @'
set -e
if ! grep -qs '^[[:space:]]*systemd[[:space:]]*=[[:space:]]*true' /etc/wsl.conf; then
  if grep -qs '^\[boot\]' /etc/wsl.conf; then sed -i 's/^\[boot\]/[boot]\nsystemd=true/' /etc/wsl.conf
  else printf '\n[boot]\nsystemd=true\n' >> /etc/wsl.conf; fi
  echo 'systemd turned on'
else
  echo 'systemd already on'
fi
'@
    if (((& wsl.exe -d $distro -- ps -p 1 -o comm=) | Out-String).Trim() -ne 'systemd') {
        & wsl.exe --terminate $distro | Out-Null
    }
    $init = ((& wsl.exe -d $distro -- ps -p 1 -o comm=) | Out-String).Trim()
    if ($init -ne 'systemd') { throw "systemd did not start in $distro (PID 1 is $init). Update WSL (wsl --update) and run this again." }
    Say 'systemd is running'

    Step 'Installing Git, Python, Node.js and Tailscale inside WSL (a few minutes the first time)'
    In-Wsl 'root' (@'
set -e
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq git openssh-client python3 curl ca-certificates dbus-x11 >/dev/null
python3 -c 'import sys; sys.exit(sys.version_info < (3, 12))' || { echo 'Python 3.12 or newer is needed; use Ubuntu 24.04 or newer'; exit 1; }
if ! node -e 'const [a,b,c]=process.versions.node.split(".").map(Number); process.exit((a==24&&(b>22||(b==22&&c>=1)))||a>26||(a==26&&(b>12||(b==12&&c>=1)))?0:1)' 2>/dev/null; then
  curl -fsSL https://deb.nodesource.com/setup_24.x | bash - >/dev/null
  apt-get install -y -qq nodejs >/dev/null
fi
echo "node $(node --version), $(python3 --version)"
command -v tailscale >/dev/null || curl -fsSL https://tailscale.com/install.sh | sh >/dev/null
systemctl enable --now tailscaled >/dev/null 2>&1 || true
loginctl enable-linger '__USER__'
if ! tailscale status >/dev/null 2>&1; then
  echo 'Sign this Linux machine in to Tailscale (the same tailnet as your phone): open the link below.'
  tailscale up --operator='__USER__'
fi
tailscale set --operator='__USER__' >/dev/null 2>&1 || true
echo "tailscale: $(tailscale ip -4 2>/dev/null | head -1)"
'@).Replace('__USER__', $user)

    # Next to an OpenClaw that is there, as before
    & wsl.exe -d $distro -u $user --exec sh -c 'test -d ~/.openclaw/workspace && ! test -d ~/.the-machine/app'
    if ($LASTEXITCODE -eq 0) { $app = '~/.openclaw/workspace/tools/personal-assistant' }

    Step 'Getting The Machine'
    In-Wsl $user ("[ ! -d $app/.git ] || exit 0`nset -- --no-install`n" + $getMachine)
    In-Wsl $user ("app=$app`n" + @'
set -e
if [ ! -d $app/.git ]; then
  echo 'The Machine is set up here already, in another folder than $app. Nothing changed; it updates itself at night.'
  exit 1
elif [ -f ~/.local/share/personal-assistant/config.json ]; then
  # Installed before: only to a release whose signature checks out. Without a config, ./install.sh does that itself.
  python3 $app/scripts/release.py update || {
    echo 'The Machine was not updated. Fix what the line above says (often: no internet), then run this command again.'
    exit 1
  }
  # This installer used to take main as it was. Such a checkout, with nothing of its owner's in it, goes to the release.
  sha=$(python3 $app/scripts/release.py verify | sed -n 's/^release-.* commit \([0-9a-f]\{40\}\)$/\1/p')
  [ -n "$sha" ] || { echo 'The newest release could not be checked. Nothing was installed. Run this command again later.'; exit 1; }
  if ! git -C $app merge-base --is-ancestor HEAD "$sha" && git -C $app merge-base --is-ancestor HEAD origin/main &&
     [ -z "$(git -C $app status --porcelain)" ]; then
    git -C $app reset -q --keep "$sha"
    echo 'It ran unreleased code; it is on the signed release now.'
  fi
fi
git -C $app log -1 --format='The Machine %h (%cd)' --date=short
'@)

    if (-not $env:THE_MACHINE_NO_AUTOSTART) {
        Step 'Starting WSL at Windows sign-in'
        $startup = [Environment]::GetFolderPath('Startup')
        $file = Join-Path $startup 'The Machine (WSL).vbs'
        # Keeps the distro, and so its services, running after sign-in; dbus-launch avoids WSL's idle shutdown.
        Set-Content -Path $file -Encoding ASCII -Value "CreateObject(""WScript.Shell"").Run ""wsl.exe -d $distro --exec dbus-launch true"", 0, False"
        Start-Process -WindowStyle Hidden wsl.exe -ArgumentList '-d', $distro, '--exec', 'dbus-launch', 'true'
        Say "Added $file"
    }

    Step 'Running The Machine installer inside WSL'
    & wsl.exe -d $distro --cd '~' --exec bash -lc "cd $app && ./install.sh"
    if ($LASTEXITCODE -ne 0) { throw "The Machine's installer stopped (exit $LASTEXITCODE). See the lines above, then run this command again." }
    Say ''
    Say "Done. Use The Machine's commands through WSL, for example:"
    Say "  wsl -d $distro -- bash -lc 'assistant doctor'"
    Say "  wsl -d $distro -- bash -lc 'assistant support-bundle'   (logs without secrets, saved on your Desktop)"
}

Install-TheMachine -DryRun:(($env:THE_MACHINE_DRY_RUN -eq '1') -or ($args -contains '-DryRun'))
