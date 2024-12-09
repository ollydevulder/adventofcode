#!/bin/python

with open('input') as f:
    data = list(f.read().strip())

space = []

for i in range(len(data)):
    if i % 2:
        space.extend([-1] * int(data[i]))
    else:
        space.extend([i // 2] * int(data[i]))

# Part 1
while -1 in space:
    space[space.index(-1)] = space.pop()

def checksum(fs):
    return sum([i * x for i, x in enumerate(space)])

print(checksum(space))
