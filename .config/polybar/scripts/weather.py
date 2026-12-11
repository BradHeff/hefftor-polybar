#!/bin/python
# -*- coding: utf-8 -*-

# Procedure
# Surf to https://openweathermap.org/city
# Fill in your CITY
# e.g. Antwerp Belgium
# Check url
# https://openweathermap.org/city/2803138
# you will the city code at the end
# create an account on this website
# create an api key (free)
# LANG included thanks to krive001 on discord


import os
import sys

import requests

CITY = "2077347"
# Set your own key: export OPENWEATHER_API_KEY=... (e.g. in ~/.profile)
# or put it on one line in ~/.config/polybar/scripts/weather.key
API_KEY = os.environ.get("OPENWEATHER_API_KEY", "")
_KEYFILE = os.path.expanduser("~/.config/polybar/scripts/weather.key")
if not API_KEY and os.path.exists(_KEYFILE):
    with open(_KEYFILE) as _f:
        API_KEY = _f.read().strip()
if not API_KEY:
    print("Weather: no API key")
    sys.exit(0)
UNITS = "Metric"
UNIT_KEY = "C"
#UNIT_KEY = "F"
LANG = "en"
#LANG = "nl"
#LANG = "hu"

REQ = requests.get("https://api.openweathermap.org/data/2.5/weather?id={}&lang={}&appid={}&units={}".format(CITY, LANG,  API_KEY, UNITS))
try:
    # HTTP CODE = OK
    if REQ.status_code == 200:
        CURRENT = REQ.json()["weather"][0]["description"].capitalize()
        TEMP = int(float(REQ.json()["main"]["temp"]))
        print("{}, {} °{}".format(CURRENT, TEMP, UNIT_KEY))
    else:
        print("Error: BAD HTTP STATUS CODE " + str(REQ.status_code))
except (ValueError, IOError):
    print("Error: Unable print the data")
