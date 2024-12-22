#!/bin/python

def f(x):
    x ^= x << 6
    x ^= (x % 2**24) >> 5
    x ^= (x % 2**24) << 11
    return x % 2**24

with open('input') as fi:
    secrets = map(int, fi.read().strip().split())

for _ in range(2000):
    secrets = map(f, secrets)

print(sum(secrets))
