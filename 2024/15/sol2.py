#!/bin/python

# PART 2

MOVEMENT = {
    '>':  1 + 0j,
    'v':  0 + 1j,
    '<': -1 + 0j,
    '^':  0 - 1j
}

# Load the input data
with open('input') as f:
    raw_grid, instructions = f.read().strip().split('\n\n')


def doubleup(c):
    if c == '@':
        return '@.'
    if c == 'O':
        return '[]'
    return 2 * c

grid = []
for y, l in enumerate(raw_grid.split('\n')):
    line = ''.join([doubleup(c) for c in l])
    if '@' in line:
        pos = line.index('@') + y*1j
    grid.append(list(line))


def get(z):
    return grid[int(z.imag)][int(z.real)]

def grid_set(z, x):
    grid[int(z.imag)][int(z.real)] = x

def can_push_vertical(box_pos, dz):
    # Make sure we're checking from the left part of the box
    if get(box_pos) == ']':
        box_pos = box_pos - 1

    left_check_pos = box_pos + dz
    left_check = get(left_check_pos)

    right_check_pos = box_pos + dz + 1
    right_check = get(right_check_pos)

    if '#' in left_check + right_check:
        return False

    if left_check == '[':
        return can_push_vertical(left_check_pos, dz)

    left = left_check == '.'
    right = right_check == '.'

    if not left:
        left = can_push_vertical(left_check_pos, dz)

    if not right:
        right = can_push_vertical(right_check_pos, dz)

    return left and right
    

def push(box_pos, dz):
    # If the push is horizontal:
    if not dz.imag:
        # We need to check 2 spaces ahead of box_pos
        check_pos = box_pos + 2*dz
        check = get(check_pos)
        if check == '.' or check in '[]' and push(check_pos, dz):
            # Great! We can push this box!
            grid_set(check_pos, get(box_pos + dz))
            grid_set(box_pos + dz, get(box_pos))
            return True # Success!
        return False

    # The push is vertical
    #    [][]    []   [] 
    #     []  or [] or [] etc.
    
    if not can_push_vertical(box_pos, dz):
        return False

    if get(box_pos) == ']':
        box_pos = box_pos - 1

    left_check_pos = box_pos + dz
    left_check = get(left_check_pos)

    right_check_pos = box_pos + dz + 1
    right_check = get(right_check_pos)

    if left_check in '[]':
        push(left_check_pos, dz)

    if right_check == '[':
        push(right_check_pos, dz)

    # Push!
    grid_set(box_pos + dz, '[')
    grid_set(box_pos + 1 + dz, ']')
    # Clean up
    grid_set(box_pos, '.')
    grid_set(box_pos + 1, '.')
    
    return True

instructions = instructions.replace('\n', '')

# Carry out the instructions
for inst in instructions:
    mv = MOVEMENT[inst]
    check_pos = pos + mv
    check_val = get(check_pos)

    if check_val == '#':
        continue

    if check_val in '[]' and not push(check_pos, mv):
        continue
        
    # Move the robot
    grid_set(pos, '.')
    pos += mv
    grid_set(pos, '@')


total = 0
for y, line in enumerate(grid):
    for x, c in enumerate(line):
        if c != '[':
            continue
        total += 100 * y + x

print(total)

