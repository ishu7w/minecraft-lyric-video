#!/bin/bash
for w in "$@"; do ./win.sh ${w/-/ } 2>&1 | tail -1; done
