#!/bin/bash
# check.sh <work dir> <out dir> <shot@fraction ...> - renders stills with 3 workers
W=$1; O=$2; shift 2; rm -rf $O; a=("$@"); for k in 0 1 2; do b=(); for ((i=k;i<${#a[@]};i+=3)); do b+=("${a[i]}"); done; [ ${#b[@]} -gt 0 ] && (timeout 110 node $(dirname $0)/render.js $W still 540 $O "${b[@]}" 2>&1 | grep -v "ms$" | head -5) & done; wait
