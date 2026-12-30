#!/bin/bash
set -e
B="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$B/../../../.." && pwd)"
LOCK="${TMPDIR:-/tmp}/dot-random-b30-review-chrome.lock"
export CHROME_BIN="${CHROME_BIN:-/usr/bin/chromium}"
id=$1
D=$(mktemp -d)
trap 'rm -rf "$D"' EXIT
cp -r "$ROOT"/p$id*/. "$D"
cd "$D"
sha256sum index.html
if [[ "$id" = 473 || "$id" = 474 || "$id" = 476 ]]; then flock "$LOCK" env CHROME_BIN="$CHROME_BIN" python "$B/P$id-oracle.py"; else python "$B/P$id-oracle.py"; fi
flock "$LOCK" env CHROME_BIN="$CHROME_BIN" python browser_test.py
flock "$LOCK" python "$B/offline-browser-check.py" index.html
