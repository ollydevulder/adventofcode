#!/bin/python

with open("input") as f:
    ins = f.read().strip().split()

pos = 50
ans1 = 0
ans2 = 0

for i in ins:
    d = 1 if i[0] == 'R' else -1
    n = int(i[1:])
    delta = d * n

    prev_pos = pos
    rel_pos = pos + delta
    rots, pos = divmod(rel_pos, 100)

    if pos == 0:
        ans1 += 1

    ans2 += abs(rots)

    if rel_pos <= 0:
        if prev_pos != 0 and (rel_pos % 100) == 0:
            ans2 += 1
        if prev_pos == 0 and rel_pos % 100:
            ans2 -= 1

print(ans1, ans2)
