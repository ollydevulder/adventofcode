#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#define MAX_ID 2027

struct Light {
	size_t id;
	size_t nnbs;
	struct Light* nbs[4];
};

void add_nb(struct Light *nb, struct Light *li);
void connect(struct Light *li1, struct Light *li2);
void remove_nb(struct Light *nb, struct Light *li);
size_t intersect_nb(struct Light **nbs, struct Light *li1, struct Light *li2);

int main()
{
	struct Light *lights[MAX_ID] = {}, **stage, **grid, *nbs[4];
	struct Light *light, *next_light, *corner, *left, *above;
	size_t buf[5], i, j, n, width, nstage;
	int res;

	n = 0;
	while ((res = scanf("%d-%d,%d,%d,%d", buf, buf+1, buf+2, buf+3, buf+4))
			!= EOF) {
		// create lights if they do not exist
		for (i = 0; i < res; ++i) {
			if (lights[buf[i]] != nullptr)
				continue;
			lights[buf[i]] = malloc(sizeof(struct Light));
			lights[buf[i]]->id = buf[i];
			n++;
		}
		// add connections
		for (i = 1; i < res; ++i) {
			connect(lights[buf[0]], lights[buf[i]]);
		}
	}
	width = sqrt(n);

	// find a corner
	for (i = 0; i < MAX_ID; ++i)
		if (lights[i] != nullptr && lights[i]->nnbs == 2)
			break;
	corner = lights[i];

	// choose an arbitrary orientation
	grid = calloc(n, sizeof(struct Light *));
	grid[0] = corner;
	grid[1] = corner->nbs[0];
	grid[width] = corner->nbs[1];

	for (i = 2; i < width; ++i) {
		light = grid[i - 1];
		for (j = 0; j < light->nnbs; ++j) {
			if (light->nbs[j]->nnbs == 4)
				continue;
			if (light->nbs[j] == grid[i - 2])
				continue;
			break;
		}
		grid[i] = light->nbs[j];
	}

	for (i = width + 1; i < n; ++i) {
		above = grid[i - width];
		left = grid[i - 1];

		if (i % width == 0) {
			// lies on left edge so only need to use above light
			for (j = 0; j < above->nnbs; ++j) {
				if (above->nbs[j]->nnbs == 4)
					continue;
				if (above->nbs[j] == grid[i - 2 * width])
					continue;
				break;
			}
			grid[i] = above->nbs[j];
			continue;
		}

		// intersect nbs of above and left and pick the one which
		// isn't grid[i - 1 - width]
		for (j = 0; j < intersect_nb(nbs, above, left); ++j) {
			if (nbs[j] == grid[i - 1 - width])
				continue;
			break;
		}
		grid[i] = nbs[j];
	}

	// print grid
	for (i = 0; i < n; ++i) {
		if (grid[i] == nullptr)
			printf("      ");
		else
			printf("%5d ", grid[i]->id);
		if (i % width == width - 1)
			printf("\n");
	}

	printf("%d\n", grid[n / 2]->id);

	for (i = 0; i < n; ++i) {
		switch (grid[i]->id) {
		case 1:
		case 2:
		case 3:
		case 2026:
			printf("%d: %d,%d\n", grid[i]->id, i % width, i / width);
			// worked out solution 2 by hand from ^^^
		}
	}

}

void connect(struct Light *li1, struct Light *li2)
{
	add_nb(li1, li2);
	add_nb(li2, li1);
}

void add_nb(struct Light *nb, struct Light *li)
{
	size_t i;
	for (i = 0; i < li->nnbs; ++i) {
		if (li->nbs[i] == nb)
			return;
	}
	li->nbs[li->nnbs] = nb;
	li->nnbs++;
}

void remove_nb(struct Light *nb, struct Light *li)
{
	int i, j;
	for (i = 0; i < li->nnbs; ++i) {
		if (li->nbs[i] == nb)
			break;
	}
	if (i == li->nnbs)
		return;

	for (j = i + 1;  j < li->nnbs; ++j)
		li->nbs[j-1] = li->nbs[j];
	li->nnbs--;
}

size_t intersect_nb(struct Light **nbs, struct Light *li1, struct Light *li2)
{
	size_t i, j, n;
	n = 0;
	for (i = 0; i < li1->nnbs; ++i) {
		for (j = 0; j < li2->nnbs; ++j) {
			if (li1->nbs[i] != li2->nbs[j])
				continue;
			nbs[n++] = li1->nbs[i];
		}
	}
	return n;
}
