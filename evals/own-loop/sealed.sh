#!/usr/bin/env bash
# tests/test_engine_through_openclaw.py in a network of its own, where OpenAI's names are a made-up OpenAI: OpenClaw renews its
# (made-up) sign-in there as it does for real. Nothing can leave it, so 9.9.9.9 is this computer there: OpenClaw refuses the
# addresses that are set aside for tests. On a test server, as root or not, never on a Machine:
#   evals/own-loop/sealed.sh <folder> [test names]      REPEAT, OPENCLAW_MJS and ENGINE go through; SEALED_PROGRAM: another program than the tests
set -euo pipefail
here="$(cd "$(dirname "$0")/../.." && pwd)"
[ $# -ge 1 ] || { echo "usage: $0 <folder> [test names]"; exit 2; }
[ ! -e "$HOME/.local/share/personal-assistant" ] || { echo "a Machine lives here"; exit 2; }
folder="$1"; shift
mkdir -p "$folder"; cd "$folder"
openssl req -x509 -newkey rsa:2048 -nodes -days 2 -keyout ca.key -out ca.pem -subj '/CN=Made up' 2>/dev/null
openssl req -newkey rsa:2048 -nodes -keyout site.key -out site.csr -subj '/CN=openai.test' 2>/dev/null
printf 'subjectAltName=DNS:chatgpt.com,DNS:auth.openai.com,DNS:api.openai.com' > names
openssl x509 -req -in site.csr -CA ca.pem -CAkey ca.key -CAcreateserial -days 2 -extfile names -out site.pem 2>/dev/null
printf '127.0.0.1 localhost\n9.9.9.9 chatgpt.com auth.openai.com api.openai.com\n' > hosts
export SEALED=1 SEALED_CERT="$folder/site.pem" SEALED_KEY="$folder/site.key" NODE_EXTRA_CA_CERTS="$folder/ca.pem"
[ "$(id -u)" = 0 ] || as=--map-root-user
exec unshare ${as:-} --net --mount bash -c '
  ip link set lo up && ip addr add 9.9.9.9/32 dev lo && mount --bind "$1/hosts" /etc/hosts && cd "$2" && shift 2 &&
  exec python3 -W ignore "$@"' sealed "$folder" "$here" "${SEALED_PROGRAM:-tests/test_engine_through_openclaw.py}" "$@"
