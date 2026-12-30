#!/usr/bin/env bash
# Offline window preview: runs a throwaway copy of the client, no login, muted, off-screen.
#   preview.sh <case.lua> <out-dir> [--no-sync]
# --no-sync keeps your edits in the copy instead of copying the repo's files over them.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
repo="$(cd "$here/../../../.." && pwd)"
case_file="$(realpath "$1")"
out="$2"
sync="${3:-}"

if [ -e "$out" ] && [ ! -e "$out/.otc-preview" ] && [ -n "$(ls -A "$out")" ]; then
  echo "refusing: $out is not empty and not a preview folder" >&2
  exit 1
fi
mkdir -p "$out/data/things" "$out/data/sounds" "$out/user"
cd "$out"
touch .otc-preview

if [ "$sync" != "--no-sync" ] || [ ! -d modules ]; then
  cp -r "$repo/modules" "$repo/mods" . &
  cp -ru "$repo"/data/{images,cursors,fonts,json,locales,particles,setup.otml,styles} data/ &
  cp -u "$repo"/{otclient.exe,config.ini,meta.lua,cacert.pem} . &
  wait
fi
# client-assets installer off: the copy must never download or install anything
sed '0,/enabled = true/s//enabled = false/' "$repo/init.lua" > init.lua
cp "$here/otclientrc.lua" otclientrc.lua
cp "$case_file" case.lua

touch user/.started
timeout 30 ./otclient.exe --user-dir=./user || echo "client exit code $?"
grep -E "DUMP|CASE|Attribute Error|critical" otclient.log | cut -d' ' -f4- || true
find "$PWD/user" -maxdepth 1 -name '*.png' -newer user/.started
