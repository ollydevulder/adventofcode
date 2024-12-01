#!/bin/python

with open('input') as f:
	ls = [l.strip() for l in f.readlines()]

a, b = [], []
for l in ls:
	s = l.split()
	a.append(int(s[0]))
	b.append(int(s[1]))

a.sort()
b.sort()

# Part 1
diffs = [abs(i - j) for i, j in zip(a, b)]
print(sum(diffs))

# Part 2
sim = [i * b.count(i) for i in a]
print(sum(sim))

