#!/bin/bash
# step.sh name from to : every 60-fps picture between two times, 40 % size -> name.jpg (12 in a row)
. "$(dirname "$0")/env.sh"
cd "$(dirname "$0")"; n=$1; l=$(python3 -c "
a,b=$2,$3
import math
print(*['%.4f'%((j*.5-.25)/30) for j in range(math.ceil(a*60),math.floor(b*60)+1)])"); COLS_=12 ./half.sh $n $l
