#!/bin/sh
cd "$(dirname "$0")" && npx esbuild src/boot.js --bundle --minify --format=iife --target=chrome80 --outfile=www/game.js --log-level=warning
