#!/bin/sh
# Builds this checkout and checks its 3D scenes in a real browser. Own server on a free port, own temp folder, so several
# checkouts can run at once.
#   sh app/tests/sims.sh                      every scene
#   ONLY=moon-phases sh app/tests/sims.sh     only these scene ids (comma list)
#   SHOTS=/some/folder sh app/tests/sims.sh   also saves a picture of each scene (phone size)
set -e
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
cd "$ROOT"
[ -f app/build/data.json ] || { python3 app/build/make_data.py >/dev/null; git checkout -q -- app/*.xlsx 2>/dev/null || true; }
python3 app/build/combined/build.py >/dev/null
python3 app/build/build_app.py >/dev/null
SITE=$(mktemp -d)
{ printf '<meta charset="utf-8">'; cat app/index.html; } > "$SITE/app.html"
ln -s "$ROOT/app/units" "$SITE/units"; ln -s "$ROOT/app/content/media" "$SITE/media"; ln -s "$ROOT/web/public/vendor" "$SITE/vendor"
PORT=$(python3 -c 'import socket;s=socket.socket();s.bind(("",0));print(s.getsockname()[1])')
(cd "$SITE" && python3 -m http.server "$PORT" >/dev/null 2>&1) & SERVER=$!
trap 'kill $SERVER' EXIT
sleep 1
node "$ROOT/app/tests/sims.js" "http://127.0.0.1:$PORT/app.html"
