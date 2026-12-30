#!/bin/bash
set -e
B="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$B/../../../.." && pwd)"
LOCK="${TMPDIR:-/tmp}/dot-random-b35-review-chrome.lock"
export CHROME_BIN="${CHROME_BIN:-/usr/bin/chromium}"
id=$1
D=$(mktemp -d)
trap 'rm -rf "$D"' EXIT
cp -r "$ROOT"/p$id*/. "$D"
cd "$D"
sha256sum index.html
if [[ -f "$B/P$id-oracle.py" ]]; then
 python "$B/P$id-oracle.py"
fi
if [[ -f "$B/P$id-ui.py" ]]; then
 flock "$LOCK" env CHROME_BIN="$CHROME_BIN" python "$B/P$id-ui.py"
else
 flock "$LOCK" env CHROME_BIN="$CHROME_BIN" python browser_test.py
fi
