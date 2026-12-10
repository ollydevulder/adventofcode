#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define INF -1
#define MISSING -2
#define REALLOC_STEP 50
#define BUF_MAX 5000

struct Element {
	size_t index;
	int priority;
};

struct MinQueue {
	struct Element *elems;
	size_t nelems;
	size_t max_nelems;
};

struct Maze {
	char data[BUF_MAX];
	size_t width;
};


void init_queue(struct MinQueue *q, size_t max_nelems);
size_t insert(struct MinQueue *q, size_t index, int priority);
struct Element extract_min(struct MinQueue *q);
void decrease_priority(struct MinQueue *q, size_t index, int priority);
int get_priority(struct MinQueue *q, size_t index);
size_t parse_region(struct Maze *mazes, char *buf, size_t width, size_t height);
int dijkstra(struct Maze *maze);

int main(void)
{
	// get data -> turn data into amenable form -> do Dijkstra
	// each region has multiple grids of equal width
	size_t width, height, buflen, nmazes, i;
	unsigned long total, moves;
	char buf[BUF_MAX], c, prevc;
	struct Maze mazes[20];

	width = height = buflen = prevc = 0;
	total = 1;
	while ((c = getchar()) != EOF) {
		if (c == '\n') {
			if (!width)
				width = buflen;
			if (prevc == '\n') {
				moves = 0;
				nmazes = parse_region(mazes, buf, width, height);
				for (i = 0; i < nmazes; ++i)
					moves += dijkstra(mazes + i);
				total *= moves;
				height = buflen = width = 0;
			} else {
				prevc = c;
				height++;
			}
			continue;
		}

		buf[buflen++] = c;
		prevc = c;
	}
	// we need to parse mazes again for the last region (if there
	// are more than 1 mazes)
	moves = 0;
	nmazes = parse_region(mazes, buf, width, height);
	for (i = 0; i < nmazes; ++i)
		moves += dijkstra(mazes + i);
	total *= moves;
	
	printf("%lu\n", total);
}


void init_queue(struct MinQueue *q, size_t max_nelems)
{
	q->elems = malloc(max_nelems * sizeof(struct Element));
	q->nelems = 0;
	q->max_nelems = max_nelems;
}

size_t insert(struct MinQueue *q, size_t index, int priority)
{
	struct Element *el;
	size_t i;

	if (q->nelems == q->max_nelems) {
		q->max_nelems += REALLOC_STEP;
		q->elems = reallocarray(q->elems, q->max_nelems, sizeof(struct Element));
	}

	for (i = 0; i < q->nelems; ++i) {
		if (q->elems[i].priority == INF)
			continue;
		if (priority == INF)
			break;
		if (priority > q->elems[i].priority)
			break;
	}

	// insert element at i
	if (i != q->nelems)
		memmove(q->elems + i + 1, q->elems + i,
				(q->nelems - i) * sizeof(struct Element));
	el = &q->elems[i];
	el->index = index;
	el->priority = priority;

	q->nelems++;

	return q->nelems;
}

struct Element extract_min(struct MinQueue *q)
{
	// does not check that there is a min to extract!!!
	return q->elems[--q->nelems];
}

void decrease_priority(struct MinQueue *q, size_t index, int priority)
{
	// assumes that an element with this index exists!!!
	size_t i;
	struct Element el;

	// remove the element and reinsert
	for (i = 0; i < q->nelems; ++i)
		if (q->elems[i].index == index)
			break;

	el = q->elems[i];
	memmove(q->elems + i, q->elems + i + 1,
			(q->nelems - i - 1) * sizeof(struct Element));
	q->nelems--;
	insert (q, index, priority);
}

int get_priority(struct MinQueue *q, size_t index)
{
	size_t i;
	for (i = 0; i < q->nelems; ++i)
		if (q->elems[i].index == index)
			return q->elems[i].priority;
	return MISSING;
}

size_t parse_region(struct Maze *mazes, char *buf, size_t width, size_t height)
{
	size_t nmazes, m_width, i, j, k, x, y;

	// assumption: mazes are all square
	nmazes = (width - 1) / (height - 1);
	m_width = (width - nmazes - 1) / nmazes;

	for (i = 0; i < nmazes; ++i) {
		k = 0;
		mazes[i].width = m_width;
		for (j = width; j < width * height - 1; j++) {
			x = j % width;
			y = j / width;

			// check we are in the right square
			if (i * (m_width + 1) >= x
					|| x >= (i + 1) * (m_width + 1))
				continue;
			if (y == height - 1)
				continue;

			switch (buf[j]) {
				case '@':
				case 'S':
					// could store these separately
				case '.':
					mazes[i].data[k++] = '.';
					break;
				default:
					mazes[i].data[k++] = '#';
			}
		}
	}
	return nmazes;
}

int dijkstra(struct Maze *maze)
{
	// 1. make set of unvisited nodes
	// 2. extract unvisited node with smallest distance
	//    if current node is target, then we're done
	// 3. update distances of neighbours of current node
	//    (if they are smaller by passing through current node)
	// 4. go to (2)
	
	struct MinQueue q;
	struct Element cur;
	size_t i, n, x, y, width;
	int p;

	width = maze->width;
	n = width * width;

	init_queue(&q, n);

	// assumption: robot starts in top left
	insert(&q, 0, 0);
	for (i = 1; i < n; ++i) {
		if (maze->data[i] == '.')
			insert(&q, i, INF);
	}

	// assumption: safe zone is botton right
	while ((cur = extract_min(&q)).index != n - 1) {
		i = cur.index;
		x = i % width;
		y = i / width;
		// update distances for neighbours
		// above
		if (y > 0 && (p = get_priority(&q, i - width)) != MISSING)
			if (p == INF || p > cur.priority + 1)
				decrease_priority(&q, i - width,
						cur.priority + 1);
		// below
		if (y < width - 1 && (p = get_priority(&q, i + width)) != MISSING)
			if (p == INF || p > cur.priority + 1) 
				decrease_priority(&q, i + width,
						cur.priority + 1);
		// left
		if (x > 0 && (p = get_priority(&q, i - 1)) != MISSING)
			if (p == INF || p > cur.priority + 1)
				decrease_priority(&q, i - 1,
						cur.priority + 1);
		// right
		if (x < width - 1 && (p = get_priority(&q, i + 1)) != MISSING)
			if (p == INF || p > cur.priority + 1)
				decrease_priority(&q, i + 1,
						cur.priority + 1);
	}
	free(q.elems);
	return cur.priority;
}
