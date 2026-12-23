#!/usr/bin/env bash
# Open the app launcher from the polybar menu icon.
# noVNC often delivers one press as two clicks. The second click must not
# start another launcher or dismiss the one that just opened.
set -euo pipefail

stamp="${XDG_RUNTIME_DIR:-/tmp}/hefftor-launcher.stamp"
now=$(date +%s%3N)
if [[ -f $stamp ]]; then
    prev=$(<"$stamp")
    if [[ $prev =~ ^[0-9]+$ ]] && (( now - prev < 450 )); then
        exit 0
    fi
fi
printf '%s\n' "$now" > "$stamp"

if pgrep -x rofi >/dev/null; then
    exit 0
fi

exec rofi -show drun -no-click-to-exit
