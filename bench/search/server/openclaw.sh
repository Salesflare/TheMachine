# the hosted Gateway's program, without any key or account: only for its memory at rest
cd /root/w
/root/node/bin/node --version 2>/dev/null | grep -q 24.16 || { mkdir -p /root/node && curl -sSfL https://nodejs.org/dist/v24.16.0/node-v24.16.0-linux-arm64.tar.xz | tar xJ --strip-components 1 -C /root/node; }
export PATH=/root/node/bin:$PATH HOME=/root/oc-home; mkdir -p $HOME
node --version; [ -x /root/node/bin/openclaw ] || npm install -g openclaw@2026.11.33 2>&1 | tail -2
openclaw --version
