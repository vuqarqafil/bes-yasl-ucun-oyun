#!/bin/sh
cd "$(dirname "$0")"
# səsi yazılmış nağıl sətirlərinin siyahısı
(cd www/audio && ls | sed -n 's/^\(t[0-9][0-9]_[0-9]*\)\.mp3$/"\1"/p' | paste -sd, - | sed 's/.*/[&]/;s/^$/[]/') > www/audio/nagil.json
[ -s www/audio/nagil.json ] || echo '[]' > www/audio/nagil.json
npx esbuild src/boot.js --bundle --minify --format=iife --target=chrome80 --outfile=www/game.js --log-level=warning
