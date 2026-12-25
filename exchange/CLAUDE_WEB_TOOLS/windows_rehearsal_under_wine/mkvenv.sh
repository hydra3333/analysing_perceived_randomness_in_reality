#!/bin/bash
# mkvenv.sh <Windows path of tree> <Linux path of tree>: the tree's .venv, packages unpacked by hand (pip does not run under Wine)
printf '@echo off\r\npython -m venv --without-pip "%s\\.venv"\r\n' "$1" > /tmp/w53/mk.bat; /tmp/w53/w.sh /tmp/w53/mk.bat; cp -r /tmp/w53/site/. "$2/.venv/Lib/site-packages/"
