#!/bin/bash
# b.sh: build, short report
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")"; python3 names.py song.py $(ls worlds*.py | sort -t s -k 2 -V | tail -1) 2>&1 | cut -c1-200; ./make.sh build > .b.txt 2>&1; grep -E "Error|line [0-9]|File|BUILT|HITS|hand" .b.txt | cut -c1-300; grep -E "FACE|!" .b.txt | cut -c1-230
