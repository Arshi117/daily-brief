#!/usr/bin/env bash
# Pictures of the built issue, for checking the layout without a browser pane (unattended runs).
#   bash shots.sh <skill>/briefs/<id> <output folder>
# Writes three parts at both widths, from the readable copy in pages/: desktop.png and phone.png
# (top of the page and the first three stories), rest.png and rest-phone.png (the other main
# stories), extras.png and extras-phone.png (only the stories behind "再看一篇", the follow-up
# and the footer). Uses Edge or Chrome, headless.
set -u
page="$1/pages/index.html"; out="$2"; mkdir -p "$out"
for b in "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" "/c/Program Files/Google/Chrome/Application/chrome.exe" "$(command -v google-chrome chromium 2>/dev/null | head -1)"; do [ -x "$b" ] && break; done
[ -x "$b" ] || { echo "No Edge or Chrome found"; exit 1; }
shot() { timeout 45 "$b" --headless=new --disable-gpu --no-first-run --user-data-dir="$out/profile-$1" --hide-scrollbars --window-size="$2" --virtual-time-budget=3000 --screenshot="$out/$1.png" "file:///${3:-$page}" >/dev/null 2>&1; }
more="$out/extras.html"
sed 's#</head>#<style>article,header,.bar{display:none!important}article[hidden]{display:grid!important}</style></head>#' "$page" > "$more"
rest="$out/rest.html"
sed 's#</head>#<style>header,.bar,article:nth-of-type(-n+3){display:none!important}</style></head>#' "$page" > "$rest"
names="desktop phone rest rest-phone extras extras-phone"
for n in $names; do rm -f "$out/$n.png"; done
# Six browsers starting at once sometimes lose one, so take the missing pictures again.
need() { [ -s "$out/$1.png" ] || shot "$@"; }
for try in 1 2; do
  need desktop 1200,3600 & need phone 500,4600 &
  need rest 1200,3600 "$rest" & need rest-phone 500,4600 "$rest" &
  need extras 1200,3600 "$more" & need extras-phone 500,4600 "$more" & wait
done
rm "$more" "$rest"; ls "$out"/*.png
for n in $names; do [ -s "$out/$n.png" ] || { echo "Missing picture: $n.png"; bad=1; }; done
exit "${bad:-0}"
