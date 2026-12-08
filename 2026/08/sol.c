#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <unistd.h>

long double get_seed_i(size_t seed_len, long double i);


int main()
{
	char seed[10], *str;
	size_t  slen;
	int pstart, plength, i, n;

	scanf("Seed: %[a-z]\n", seed);
	scanf("Password start: %d\n", &pstart);
	scanf("Password length: %d", &plength);

	//str = malloc((pstart + plength) * sizeof(char) + 1);
	str = malloc(2 * (pstart + plength) * sizeof(char));
	strcpy(str, seed);
	slen = strlen(str);
	n = 1;
	while (slen < pstart + plength)
	{
		// add str[n:n+n] in reverse to end of str
		for (i = 2*(n - 1); i >= n - 1; --i) {
			str[slen++] = str[i];
		}
		str[slen + 1] = '\0';
		n++;
	}

	str[pstart + plength - 1] = '\0';
	puts(str + pstart - 1);

	size_t seedl = strlen(seed);

	for (i = 0; i < plength; ++i)
		printf("%c", seed[(int)get_seed_i(seedl, 100000000000000 + pstart + i) - 1]);
	printf("\n");
	
}

// i uses array-indexing starting at 1
long double get_seed_i(size_t seed_len, long double i)
{
	//printf("get_seed_i(%d, %Lf)\n", seed_len, i);
	if (i <= seed_len)
		return i;

	// work out which chunk i is in
	// solving 1/2 * n(n + 1) = i
	// ==> n = (-2 + sqrt(1 + 8i)) / 2
	long double n;
	long double offset;
	
	// we are in the n-th chunk
	n = ceill((-1 + sqrtl(1 + 8 * (i - seed_len))) / 2);
	
	// now we need the offset
	offset = n * (n + 1) / 2 - (i - seed_len);
	//printf("n=%Lf, offset=%Lf\n", n, offset);

	// this chunk starts reading at index n - 1
	// so i corresponds to 2*n - offset
	return get_seed_i(seed_len, n + offset);
}

