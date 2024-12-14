#!/bin/python

import re

X = 101
Y = 103
X_MID = X // 2 
Y_MID = Y // 2

# Reresent a robot as (p, v) where p is position vector and v is velocity
# vector.

ex = re.compile(r'(-?\d+)')

def packup(groups):
    x, y, dx, dy = groups
    return ((int(x), int(y)), (int(dx), int(dy)))

with open('input') as f:
    lines = f.read().strip().split('\n')
    robots = [packup(ex.findall(l)) for l in lines]

q1 = q2 = q3 = q4 = 0
for (x, y), (dx, dy) in robots:
    x += 101 * dx
    x %= X

    y += 101 * dy
    y %= Y

    if x == X_MID or y == Y_MID:
        continue

    if 0 <= y < Y_MID:
        if 0 <= x < X_MID:
            q1 += 1
        else:
            q2 += 1
    else:
        if 0 <= x < X_MID:
            q3 += 1
        else:
            q4 += 1

# Part 1
print(q1 * q2 * q3 * q4)
