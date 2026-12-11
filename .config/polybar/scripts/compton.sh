#!/bin/sh

# Shows whether the picom compositor is running (compton was renamed to picom)
icon=""

if pgrep -x "picom" > /dev/null
then
	echo "%{F#00AF02}$icon " #Green
else
	echo "%{F#65737E}$icon " #Gray
fi
