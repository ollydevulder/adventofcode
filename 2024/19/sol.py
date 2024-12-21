#!/bin/python

from functools import cache

with open('input') as f:
    patterns, towels = f.read().strip().split('\n\n')

patterns = patterns.split(', ')
towels = towels.split('\n')

patterns.sort(key=len, reverse=True)

@cache
def check(t):
    if len(t) == 0:
        return True

    for p in patterns:
        if t.startswith(p):
            if check(t[len(p):]):
                return True

    return False


total = 0
for t in towels:
    print('checking', t)
    total += int(check(t))

print(total)
