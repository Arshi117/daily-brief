#!/usr/bin/env bash
# Pictures of the built issue, for checking the layout without a browser pane (unattended runs).
#   bash shots.sh <skill>/briefs/<id> <output folder>
# Writes every part at both widths, from the readable copy in pages/: top.png (top of the page and
# the first three stories), main-N.png (the other main stories, four at a time) and extras-N.png
# (the stories behind "再看一篇", four at a time; the last one also shows the follow-up and the
# footer), each with a -phone.png beside it. Uses Edge or Chrome, headless, three at a time.
set -u
mkdir -p "$2"
page="$(cd "$1/pages" && { pwd -W 2>/dev/null || pwd; })/index.html"
out="$(cd "$2" && { pwd -W 2>/dev/null || pwd; })"
for b in "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" "/c/Program Files/Google/Chrome/Application/chrome.exe" "$(command -v google-chrome chromium 2>/dev/null | head -1)"; do [ -x "$b" ] && break; done
[ -x "$b" ] || { echo "No Edge or Chrome found"; exit 1; }
shot() { timeout 40 "$b" --headless=new --disable-gpu --no-first-run --disable-extensions --disable-background-networking --disable-sync --user-data-dir="$out/profile-$1" --hide-scrollbars --window-size="$2" --virtual-time-budget=3000 --screenshot="$out/$1.png" "file:///${3#/}" >/dev/null 2>&1; }

all=$(grep -c '<article ' "$page"); extras=$(grep -c '<article [^>]*class="extra"' "$page"); main=$((all - extras))
names=""
part() { # name, first story, last story, extra css
  sed "s#</head>#<style>article{display:none!important}article:nth-of-type(n+$2):nth-of-type(-n+$3){display:grid!important}$4</style></head>#" "$page" > "$out/$1.html"
  names="$names $1 $1-phone"
}
rm -f "$out"/{top,main-*,extras-*}.{png,html}
part top 1 3 ".end{display:none}"
n=1; for ((i = 4; i <= main; i += 4)); do part "main-$n" $i $((i + 3 < main ? i + 3 : main)) "header,.bar,.end{display:none!important}"; n=$((n + 1)); done
n=1; for ((i = main + 1; i <= all; i += 4)); do part "extras-$n" $i $((i + 3 < all ? i + 3 : all)) "header,.bar$([ $((i + 4)) -le "$all" ] && echo ",.end"){display:none!important}"; n=$((n + 1)); done
[ "$extras" -gt 0 ] || part extras-1 1 0 "header,.bar{display:none!important}" # no extras: only the follow-up and the footer

# Six browsers at once slowed each other down and lost pictures; three seldom do. Still, take missing ones again.
for try in 1 2; do
  k=0
  for n in $names; do
    [ -s "$out/$n.png" ] && continue
    case $n in *-phone) size=500,4600 ;; *) size=1200,2900 ;; esac
    shot "$n" "$size" "$out/${n%-phone}.html" &
    k=$((k + 1)); [ $((k % 3)) -eq 0 ] && wait
  done; wait
done
rm -f "$out"/{top,main-*,extras-*}.html; ls "$out"/*.png
for n in $names; do [ -s "$out/$n.png" ] || { echo "Missing picture: $n.png"; bad=1; }; done
exit "${bad:-0}"
