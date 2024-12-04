#!/bin/python

with open('input') as f:
    txt = [l.strip() for l in f.readlines()]

SIZE = len(txt)

def get_strings(x, y, n):
    # Find the length n strings horizontally, vertically and diagonally
    # starting from (x, y).
    # 0 1 2
    # 7   3
    # 6 5 4

    strings = [' '] * 8

    # Horizontal backward 
    if x >= n - 1:
        strings[7] = ''.join([txt[y][x-i] for i in range(n)])

    # Horizontal forward
    if x <= SIZE - n:
        strings[3] = ''.join([txt[y][x+i] for i in range(n)])

    # Vertical up
    if y >= n - 1:
        strings[1] = ''.join([txt[y-i][x] for i in range(n)])

    # Vertical down
    if y <= SIZE - n:
        strings[5] = ''.join([txt[y+i][x] for i in range(n)])

    # Diagonal NW
    if x >= n - 1 and y >= n - 1:
        strings[0] = ''.join([txt[y-i][x-i] for i in range(n)])

    # Diagonal NE
    if x <= SIZE - n and y >= n - 1:
        strings[2] = ''.join([txt[y-i][x+i] for i in range(n)])

    # Diagonal SW
    if x >= n - 1 and y <= SIZE - n:
        strings[6] = ''.join([txt[y+i][x-i] for i in range(n)])
        
    # Diagonal SE
    if x <= SIZE - n and y <= SIZE - n:
        strings[4] = ''.join([txt[y+i][x+i] for i in range(n)])

    return strings

count1 = 0
count2 = 0
mas = ['SAM', 'MAS']

for j in range(SIZE):
    for i in range(SIZE):
        # Part 1
        count1 += get_strings(i, j, 4).count('XMAS')
        
        # Part 2
        if txt[j][i] != 'A':
            continue

        s = get_strings(i, j, 2)

        if s[4][-1] + s[0] in mas and s[6][-1] + s[2] in mas:
            count2 += 1
            
print(count1, count2)
