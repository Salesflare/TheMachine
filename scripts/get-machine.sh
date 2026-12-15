#!/bin/sh
# Gets The Machine onto this computer and starts its installer, from a signed release only.
#
#   sh get-machine.sh                  get the newest release, then run its ./install.sh (in a terminal)
#   sh get-machine.sh --no-install     only get it; nothing of it runs
#   sh get-machine.sh --dir <folder>   somewhere else than ~/.openclaw/workspace/tools/personal-assistant
#
# The public release key is in this file (KEY below; tests/test_get_machine.py keeps it equal to deploy/release-signers).
# Nothing from the repository runs, not even a git hook, before the newest release tag's signature checks out against
# that key. Any doubt stops it and leaves no half-made folder behind. This file is the trust anchor: it is only as
# trustworthy as the place it came from.
#
# Running it again is safe. It goes on where it stopped, and an installed Machine or a folder with changes of its own is
# left alone. It never uses sudo: what needs it is said as a command for the person to run.

REPO='https://github.com/Salesflare/TheMachine.git'
KEY='release@themachine.computer namespaces="git" ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIPA6jJ4Sqj3+xkMm/uLW+UFfIBo06Mf+ddgzTpUJ45HL'

stop() {
  echo "$1" >&2
  [ -z "${2:-}" ] || echo "  fix: $2" >&2
  exit 1
}

# git on the folder, without its hooks
at() { git -c core.hooksPath=/dev/null -C "$dir" "$@"; }

# git with no settings but ours: the signature check never takes a key, a program or a trust level from a config file
strict() { GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 at "$@"; }

tools() {
  case "$(uname -s)" in
    Darwin) how='run xcode-select --install, then this again' ;;
    *) how='install git and the OpenSSH client (Debian, Ubuntu: sudo apt install git openssh-client), then run this again' ;;
  esac
  [ "$(id -u)" != 0 ] || stop 'Run this as your own user, not as root.'
  command -v git >/dev/null 2>&1 || stop 'git is missing.' "$how"
  command -v ssh-keygen >/dev/null 2>&1 || stop 'ssh-keygen is missing; it checks the signature.' "$how"
  version=$(git --version | sed 's/[^0-9]*\([0-9]*\)\.\([0-9]*\).*/\1 \2/')
  # 2.34 is the first git that checks SSH signatures
  [ "${version% *}" -gt 2 ] || { [ "${version% *}" = 2 ] && [ "${version#* }" -ge 34 ]; } ||
    stop "$(git --version) is too old to check the signature; 2.34 or newer is needed." "$how"
}

# The folder as git made it, nothing checked out. made=1 when it is new and goes again if anything fails.
fetch() {
  if [ -e "$dir/.git" ]; then
    at fetch --quiet "$REPO" '+refs/heads/main:refs/remotes/origin/main' '+refs/tags/release-*:refs/tags/release-*' ||
      stop 'The releases could not be fetched.' 'check that this computer is online, then run this again'
    return
  fi
  if [ -e "$dir" ] && [ -n "$(ls -A "$dir")" ]; then
    stop "$dir is there already and is not The Machine's. It was left alone." 'move it away, or pick another folder with --dir'
  fi
  made=1
  mkdir -p "$(dirname "$dir")"
  echo 'Getting The Machine...'
  git -c core.hooksPath=/dev/null clone --quiet --no-checkout --branch main "$REPO" "$dir" ||
    stop 'The Machine could not be downloaded.' 'check that this computer is online, then run this again'
}

# Sets tag and commit: the newest release, its signature checked. The newest one counts or none does: a newer tag that
# doesn't check out means something is wrong, not that an older one will do.
verify() {
  tag=$(at tag --list 'release-*' | LC_ALL=C grep -E '^release-[0-9]{8}-[0-9]{4}$' | LC_ALL=C sort | tail -n 1)
  [ -n "$tag" ] || stop 'There is no release to install.'
  wrong="$tag is not signed with The Machine's release key. Nothing was installed."
  object=$(at rev-parse --verify --quiet "refs/tags/$tag") || stop "$wrong"
  [ "$(at cat-file -t "$object")" = tag ] || stop "$wrong"
  strict -c gpg.ssh.program=ssh-keygen -c gpg.ssh.allowedSignersFile="$tmp/signers" -c gpg.minTrustLevel=fully \
    verify-tag "$object" >/dev/null 2>&1 || stop "$wrong"
  # What was signed names this release and a commit: an older release's tag under a newer name is refused
  at cat-file tag "$object" > "$tmp/tag"
  commit=$(sed -n '1s/^object \([0-9a-f]\{40\}\)$/\1/p' "$tmp/tag")
  [ -n "$commit" ] && [ "$(sed -n 2p "$tmp/tag")" = 'type commit' ] && [ "$(sed -n 3p "$tmp/tag")" = "tag $tag" ] || stop "$wrong"
  echo "$tag: signature verified, commit $(echo "$commit" | cut -c1-8)"
}

move() {
  if [ -z "$made" ]; then  # a first install that stopped halfway, or someone's own checkout
    if [ -n "$(at ls-files)" ] && [ -n "$(at status --porcelain --untracked-files=no)" ] ||
       [ -n "$(at rev-list --max-count=1 HEAD --not "$commit" refs/remotes/origin/main)" ]; then
      stop "$dir has changes of its own. It was left alone." "go on from there yourself: cd $dir && ./install.sh"
    fi
  fi
  at checkout --quiet -B main "$commit" || stop "$dir could not be moved to $tag." "move $dir away, then run this again"
  made=''
}

main() {
  set -eu
  dir="$HOME/.openclaw/workspace/tools/personal-assistant" install=1 made=''
  while [ $# -gt 0 ]; do
    case "$1" in
      --no-install) install='' ;;
      --dir) [ -n "${2:-}" ] || stop '--dir needs a folder'; dir=$2; shift ;;
      *) stop "Unknown option: $1" 'the options are --no-install and --dir <folder>' ;;
    esac
    shift
  done
  tools
  if [ -e "${ASSISTANT_CONFIG:-$HOME/.local/share/personal-assistant/config.json}" ]; then
    echo 'The Machine is installed here already. Nothing changed; it updates itself at night.'
    exit 0
  fi
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"; [ -z "$made" ] || rm -rf "$dir"' EXIT
  trap 'exit 130' INT TERM
  printf '%s\n' "$KEY" > "$tmp/signers"
  fetch
  verify
  move
  if [ -z "$install" ]; then
    echo "It is in $dir. Nothing of it ran yet."
  elif [ -t 0 ]; then
    cd "$dir" && ./install.sh
  elif (: < /dev/tty) 2>/dev/null; then  # piped into sh, in a terminal: the installer asks there
    cd "$dir" && ./install.sh < /dev/tty
  else
    echo "It is in $dir. Run the installer in a terminal: cd $dir && ./install.sh"
  fi
}

# Last, so a download that was cut off runs nothing
main "$@"
