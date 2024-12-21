#!/bin/python

with open('input') as f:
    inpt = f.read().strip().split('\n\n')

def f(a):
    # This is my puzzle program
    return (((a % 8) ^ 2) ^ 3) ^ (a >> ((a % 8) ^ 2)) % 8

def g(a):
    output = []
    while a:
        output.append(f(a))
        a >>= 3

    return output

program = tuple(map(int, inpt[1].split(' ')[1].split(',')))

# Represent A by 3-bit pieces where the index is the power of 8
A = [0] * 16

def s(l):
    return sum([x*8**i for i, x in enumerate(l)])


while g(s(A)) != program:
    print('Goal:', program)
    print('Cur.:', g(s(A)))
    print('A: ' + '\t'.join(map(str, A)))
    print('i: ' + '\t'.join(map(str, range(16))))
    inc = int(input('> '))
    A[inc] += 1
    A[inc] %= 8

print('You did it!')
print(s(A))
