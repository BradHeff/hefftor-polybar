#!/bin/sh

# Toggle the picom compositor (compton was renamed to picom)
# Always keep the -b argument!

if pgrep -x "picom" > /dev/null
then
	killall picom
else
	picom -b --config ~/.config/bspwm/picom.conf
fi
