#!/bin/python

# PART 1

MOVEMENT = {
    '>':  1 + 0j,
    'v':  0 + 1j,
    '<': -1 + 0j,
    '^':  0 - 1j
}

# Load the input data
with open('input') as f:
    raw_grid, instructions = f.read().strip().split('\n\n')


grid = []
for i, l in enumerate(raw_grid.split('\n')):
    # Get robot's initial position
    if '@' in l:
        pos = l.index('@') + i*1j
    grid.append(list(l))

def get(z):
    return grid[int(z.imag)][int(z.real)]

def grid_set(z, x):
    grid[int(z.imag)][int(z.real)] = x

instructions = instructions.replace('\n', '')

# Carry out the instructions
for inst in instructions:
        mv = MOVEMENT[inst]
        check_pos = pos + mv
        occ = get(check_pos)

        if occ == '#':
            continue
        
        if occ == 'O':
            while occ == 'O':
                check_pos += mv
                occ = get(check_pos)
            if occ == '#':
                continue
            # Move all these boxes
            grid_set(check_pos, 'O')
        # Move the robot
        grid_set(pos, '.')
        pos += mv
        grid_set(pos, '@')

# Get box sum
total = 0
for y, row in enumerate(grid):
    for x, el in enumerate(row):
        if el == 'O': total += 100 * y + x

print(total)
