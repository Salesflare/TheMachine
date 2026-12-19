#!/bin/sh
# The plugin's Stop and SessionEnd hook: wakes the coding chat uploader (upload.py) in the background. Does nothing
# until `upload.py sign-in` ran on this computer, so the plugin runs nothing for anyone who didn't.
[ -f "$HOME/.the-machine/coding-upload.json" ] || exit 0
case "$OS" in Windows_NT) set -- py python3 python ;; *) set -- python3 python ;; esac
for found in "$@"; do
  if command -v "$found" >/dev/null 2>&1; then exec "$found" "$(dirname "$0")/upload.py" hook claude; fi
done
exit 0
