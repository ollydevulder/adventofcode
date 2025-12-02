#!/bin/sh
cat $1 | awk 'BEGIN {RS=","; FS="-"}; {for (i = $1; i <= $2; i++) print i}' | grep -Ex '([0-9]+)\1+' | awk 'BEGIN {sum=0}; {sum+=$1}; END {print sum}'
