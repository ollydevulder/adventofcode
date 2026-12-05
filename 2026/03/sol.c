#include <stdio.h>
#include <stdlib.h>

int comp(const void *a, const void *b);

int main()
{
	int trees[1500];
	int i, j, c, n, width, height;
	int x1, y1, x2, y2, x3, y3, x4, y4, dx, dy, p3, p4;
	int nsquares, nrsquares;

	i = 0; n = 0; width = 0;
	while ((c = getchar()) != EOF) {
		switch (c) {
		case '#':
			trees[n++] = i;
		case '.':
			i++;
			break;
		case '\n':
			if (!width) width = i;
		}
	}
	height = i / width;

	nsquares = 0; nrsquares = 0;
	for (i = 0; i < n; ++i) {
		x1 = trees[i] % width;
		y1 = trees[i] / width;
		for (j = i + 1; j < n; ++j) {
			x2 = trees[j] % width;
			y2 = trees[j] / width;
			if (x2 <= x1 || y2 >= height)
				continue;

			dx = x2 - x1;
			dy = y2 - y1;
			x3 = x2 - dy; x4 = x1 - dy;
			y3 = y2 + dx; y4 = y1 + dx;
			if (x3 < 0 || x4 < 0 || y3 >= height || y4 >= height)
				continue;

			p3 = x3 + y3 * width;
			p4 = x4 + y4 * width;
			if (bsearch(&p3, trees, n, sizeof(int), comp) &&
			    bsearch(&p4, trees, n, sizeof(int), comp)) {
				if (y1 == y2)
					++nsquares;
				++nrsquares;
			}
		}
	}
	printf("%d\n%d\n", nsquares, nrsquares);
}

int comp(const void *a, const void *b)
{
	const int *A = a;
	const int *B = b;
	return *A - *B;
}
