#!/bin/python

with open('input') as f:
    lvls = [[int(i) for i in l.split()] for l in f.readlines()]

t1 = 0
t2 = 0

def check(l):
    diffs = [l[i+1] - l[i] for i in range(len(l) - 1)]
    f = lambda x: 1 <= x <= 3
    g = lambda x: -3 <= x <= -1

    return all(map(f, diffs)) or all(map(g, diffs))

for l in lvls:
    if check(l):
        t1 += 1
        t2 += 1
    else:
        for i in range(len(l)):
            ll = l.copy()
            ll.pop(i)
            if check(ll):
                t2 += 1
                break

        
print(t1, t2)
