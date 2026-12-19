#!/bin/sh
# Builds web/public/vendor/three-<version>.js: the pieces of three.js that entry.js names, as one classic script
# (global THREE). Needs network once. Run from anywhere:  sh app/build/three/build_three.sh
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
WORK=$(mktemp -d)
cd "$WORK"
npm init -y >/dev/null
npm i three@0.170.0 esbuild >/dev/null 2>&1
cp "$HERE/entry.js" .
npx esbuild entry.js --bundle --minify --format=iife --global-name=THREE --legal-comments=none --outfile=out.js
OUT="$HERE/../../../web/public/vendor/three-0.170.0.js"
cp out.js "$OUT"
cp node_modules/three/LICENSE "$HERE/../../../web/public/vendor/three-LICENSE.txt"
ls -l "$OUT"
rm -rf "$WORK"
