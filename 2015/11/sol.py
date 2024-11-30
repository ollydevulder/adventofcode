#!/bin/python

import re

A = ord('a')

def increment(s):
	n = len(s)
	x = sum([(ord(s[i]) - A)*26**(n-1-i) for i in range(n)])
	x += 1
	return ''.join([chr(A + x // (26**(n-i-1)) % 26) for i in range(n)])

straights = [chr(i) + chr(i + 1) + chr(i + 2) for i in range(A, A + 24)]

p = 'hxbxwxba'

p = 'hxbxxyzz'
while True:
	if (i := p.find('i')) != -1:
		p = p[:i] + 'j' + 'a'*(7 - i)
		continue
	if (i := p.find('o')) != -1:
		p = p[:i] + 'p' + 'a'*(7 - i)
		continue
	if (i := p.find('l')) != -1:
		p = p[:i] + 'm' + 'a'*(7 - i)
		continue
	
	p = increment(p)
	
	if not re.findall('|'.join(straights), p):
		continue

	if m := re.findall(r'(.)\1', p):
		if len(set(m)) > 1:
			break

print(p)	
