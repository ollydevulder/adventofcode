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

egg = False
seconds_elapsed = 0

while not egg:
    seconds_elapsed += 1
    display = [[' ' for _ in range(X)] for _ in range(Y)] 

    for i, ((x, y), (dx, dy)) in enumerate(robots):
        x += dx
        x %= X
        y += dy
        y %= Y
        robots[i] = ((x, y), (dx, dy))

        
        if display[y][x] == ' ':
            display[y][x] = '#'

    string = '\n'.join([''.join(line) for line in display])
    if '#'*8 in string:
        print(string)
        print(seconds_elapsed)
        break
