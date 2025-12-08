#!/bin/python

with open("input") as f:
    lines = f.readlines()

total = 0
opTotal = 0
op = None
for i, c in enumerate(lines[-1]):
    if c != ' ':
        total += opTotal
        op = c
        if op == '+':
            opTotal = 0
        else:
            opTotal = 1

    num = ''.join([line[i] for line in lines[:-1]])
    try:
        num = int(num)
    except:
        num = 0 if op == '+' else 1

    if op == '+':
        opTotal += num
    else:
        opTotal *= num

print(total)
