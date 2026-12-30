#!/bin/bash
set -e
B="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$B/../../../.." && pwd)"
id=$1
D=$(mktemp -d)
cp -r "$ROOT"/p$id*/. "$D"
cd "$D"
sha256sum index.html
python "$B/P$id-oracle.py"
CHROME_BIN="${CHROME_BIN:-/usr/bin/chromium}" python browser_test.py
python "$B/offline-browser-check.py" index.html
