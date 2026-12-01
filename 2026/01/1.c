#include <stdio.h>
#include <stdlib.h>

#define N 1000

int count[N] = {};

int cmp(const void *a, const void *b);

int main()
{
	unsigned int ind[N];
	int i, cnt, sol2;
	bool did_swap;

	while (scanf("%d", &i) != EOF)
		 ++count[i];

	for (i = 0; i < N; ++i)
		ind[i] = i;

	qsort(ind, N, sizeof(unsigned int), cmp); 
	printf("%d\n", ind[0] * ind[1] * ind[2]);

	sol2 = 1;
	cnt = 0;
	for (i = N - 1; cnt < 3; i--) {
		if (!count[ind[i]])
			continue;
		sol2 *= ind[i];
		cnt++;
	}

	printf("%d\n", sol2);
}

int cmp(const void *a, const void *b)
	{
		unsigned int i = *(const unsigned int *)a;
		unsigned int j = *(const unsigned int *)b;
		return count[j] - count[i]; // descending order
	}
