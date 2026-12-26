#!/bin/sh
# Gets The Machine onto this computer and starts its installer, from a signed release only.
#
#   sh get-machine.sh                  get the newest release, then run its ./install.sh (in a terminal)
#   sh get-machine.sh --no-install     only get it; nothing of it runs
#   sh get-machine.sh --where          only say which folder it goes in here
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
MINIMUM='release-20261225-1917'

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
  # Next to an OpenClaw that is installed (as machine/engine/own_install.py never() sees it), and where the app is already
  old="$HOME/.openclaw/workspace/tools/personal-assistant"
  settings="${OPENCLAW_CONFIG_PATH:-${OPENCLAW_STATE_DIR:-$HOME/.openclaw}/openclaw.json}"
  if [ -e "$old" ] || { [ ! -e "$dir" ] && { command -v openclaw >/dev/null 2>&1 || [ -s "$settings" ]; }; }; then dir=$old; fi
  while [ $# -gt 0 ]; do
    case "$1" in
      --no-install) install='' ;;
      --where) echo "$dir"; exit 0 ;;
      --dir) [ -n "${2:-}" ] || stop '--dir needs a folder'; dir=$2; shift ;;
      *) stop "Unknown option: $1" 'the options are --no-install, --where and --dir <folder>' ;;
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
