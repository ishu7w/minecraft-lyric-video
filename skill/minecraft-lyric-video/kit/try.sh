#!/bin/bash
# try.sh sheet t1 t2 ... : build, and only if that worked render the stills
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")"; rm -f "$1.jpg"; python3 mk.py >/dev/null; ./b.sh </dev/null > build.log 2>&1; grep -E "Error|line [0-9]|HITS|FACE|BUILT|\!" build.log | cut -c1-230 | tail -34
grep -qE "Error|Traceback" build.log && exit 1; o=$1; shift; WD_=1900 COLS_=10 ./half.sh $o "$@" </dev/null
