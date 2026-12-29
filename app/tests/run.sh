#!/bin/sh
# Builds the app and runs the browser checks against it.
#   sh app/tests/run.sh            quick checks (every family type, every button)
#   sh app/tests/run.sh snapshot   also writes screen snapshots to compare before/after a change
set -e
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
python3 "$ROOT/app/build/build_app.py"
SITE=$(mktemp -d)
{ printf '<meta charset="utf-8">'; cat "$ROOT/app/index.html"; } > "$SITE/app.html"
ln -s "$ROOT/app/units" "$SITE/units"; ln -s "$ROOT/app/content/media" "$SITE/media"; ln -s "$ROOT/web/public/vendor" "$SITE/vendor"
(cd "$SITE" && python3 -m http.server 8777 >/dev/null 2>&1) & SERVER=$!
trap 'kill $SERVER' EXIT
sleep 1
node "$ROOT/app/tests/matrix.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/clickall.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/unitflow.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/tutor.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/tutorsim.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/tutorvoice.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/gcal.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/lenscard.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/shelfplan.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/guide.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/chat.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/mybooks.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/research.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/life.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/accounts.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/twodevices.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/synckeep.js"
node "$ROOT/app/tests/money.mjs"
node "$ROOT/app/tests/marking.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/keepcopy.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/synced.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/othertrack.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/newlooks.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/seg.js" http://127.0.0.1:8777/app.html
for w in 360 820 1440; do W=$w node "$ROOT/app/tests/reach.js" http://127.0.0.1:8777/app.html; done
W=320 node "$ROOT/app/tests/pagefit.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/sizes.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/wide.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/refresher.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/quizdone.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/loop.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/shop.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/sideprep.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/unitlinks.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/unitopen.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/partplace.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/parts.js"  # the built website (web/public): run python3 web/build_web.py first
node "$ROOT/app/tests/offline.js"  # the built website too
node "$ROOT/app/tests/sims.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/reminders.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/web.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/journey.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/likes.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/libsubject.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/share.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/todaystay.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/kidlevel.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/kidmakes.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/search.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/websearch.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/shelfphotos.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/signinhere.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/subscription.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/bookshelf.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/itemshow.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/dayfixes.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/polish.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/addflow.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/findbar.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/spell.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/khan.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/iamlog.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/worklists.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/ontrack.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/obleave.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/signin.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/trackmatch.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/unitreturn.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/chapterpath.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/stream.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/progresstabs.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/showcase.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/logic.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/gallery.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/redraw.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/alive.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/learner.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/goals.js" http://127.0.0.1:8777/app.html
[ -f "$ROOT/web/public/app.js" ] && node "$ROOT/web/tests/test_older_family.js" && node "$ROOT/web/tests/test_copy.js" && node "$ROOT/web/tests/test_name.js" && node "$ROOT/web/tests/test_guest.js"
node "$ROOT/app/tests/families.js" http://127.0.0.1:8777/app.html
U=http://127.0.0.1:8777/app.html node "$ROOT/app/tests/anyfamily.js" 7000 12
node "$ROOT/app/tests/dayagree.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/allchapters.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/backtaps.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/interestboard.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/olddata.js" http://127.0.0.1:8777/app.html
DAYS=60 node "$ROOT/app/tests/longtime.js" http://127.0.0.1:8777/app.html
U=http://127.0.0.1:8777/app.html node "$ROOT/app/tests/restless.js" 50 3 200
node "$ROOT/app/tests/planread.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/lessonorder.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/tracking.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/subjectlists.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/twotabs.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/projects.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/newsubject.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/listsfollow.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/keys.js" http://127.0.0.1:8777/app.html
node "$ROOT/app/tests/roomfull.js" http://127.0.0.1:8777/app.html
[ "$1" = snapshot ] && node "$ROOT/app/tests/snapshot.js" http://127.0.0.1:8777/app.html "${2:-$ROOT/app/tests/snapshots}"
exit 0
