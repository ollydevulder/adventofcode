#!/bin/python

from re import findall, finditer

with open('input') as f:
    txt = f.read()

# Part 1
ins = findall(r'mul\((\d+),(\d+)\)', txt)
t1 = sum(map(lambda x: int(x[0])*int(x[1]), ins))

# Part 2
ins = finditer(r'mul\((\d+),(\d+)\)|don\'t\(\)|do\(\)', txt)
t2 = 0

do = True
for i in ins:
    if 'don' in i.group():
        do = False
    elif 'do' in i.group():
        do = True
    elif do:
        t2 += int(i.group(1)) * int(i.group(2))

print(t1, t2)
