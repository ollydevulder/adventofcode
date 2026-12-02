#include <stdio.h>
#include <ctype.h>

const char cols[] = "roygbv";

int map(char c);
int dist(int a, int b);

int main()
{
	int a, b, d;
	int counts[6] = {};

	d = 0;
	a = map('r');
	while (isalpha(b = getchar())) {
		b = map(b);
		++counts[b];
		d += dist(a, b);
		a = b;
	}
	printf("%d\n", d);

	d = 0;
	a = 0;
	for (int i=6; i>0; --i) {
		b = i % 6;
		while (counts[b]--) {
			d += dist(a, b);
			a = b;
		}
	}
	
	printf("%d\n", d);
}

int map(char c)
{
	int i;
	for (i = 0; i < 6; ++i)
		if (cols[i] == c)
			return i;
}

int dist(int a, int b)
{
	if (b > a)
		return b - a;
	return 6 + b - a;
}
