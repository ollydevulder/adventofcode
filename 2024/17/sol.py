#!/bin/python

from re import findall

with open('input') as f:
    inpt = f.read().strip().split('\n\n')

# Initialise register values
A, B, C = map(int, findall(r'(\d+)', inpt[0]))

def combo(x):
    match x:
        case 4:
            return A
        case 5:
            return B
        case 6:
            return C
    return x

program = tuple(map(int, inpt[1].split(' ')[1].split(',')))
ip = 0

output = []

while ip < len(program):
    match program[ip: ip + 2]:
        case (0, op): # adv
            op = combo(op)
            A //= 2**op

        case (1, op): # bxl
            B ^= op

        case (2, op): # bst
            op = combo(op)
            B = op % 8

        case (3, op): # jnz
            if A:
                ip = op
                continue

        case (4, _): #bxc
            B ^= C

        case (5, op): # out
            op = combo(op)
            output.append(op % 8)

        case (6, op): # bdv
            op = combo(op)
            B = A // 2**op

        case (7, op): # cdv
            op = combo(op)
            C = A // 2**op

        case _:
            print('uh oh')

    ip += 2

print(*output, sep=',')
