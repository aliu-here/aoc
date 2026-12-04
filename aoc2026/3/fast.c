#include "../eval.c"
#include <memory.h>
#include <stdlib.h>

typedef struct {
  int x, y;
} point;

typedef struct {
  void *data;
  size_t dat_size;
  int maxsize, current_size;
} vec;

vec create_vec(size_t item_size, unsigned int initial_len) {
  vec tmp;
  tmp.dat_size = item_size;
  tmp.data = malloc(item_size * initial_len);
  tmp.maxsize = initial_len;
  tmp.current_size = 0;
  return tmp;
}

void add_item(vec *vec, void *item) {
  if (vec->current_size == vec->maxsize) {
    vec->maxsize *= 2;
    void *tmp = malloc(vec->dat_size * vec->maxsize);
    memcpy(tmp, vec->data, vec->current_size * vec->dat_size);
    free(vec->data);
    vec->data = tmp;
  }
  memcpy(vec->data + vec->current_size * vec->dat_size, item, vec->dat_size);
  vec->current_size += 1;
}

void *access(vec *vec, unsigned int idx) {
  if (idx >= vec->current_size)
    return 0;
  return vec->data + idx * vec->dat_size;
}

void solve(char *file, int file_size, int *outputs) {
  vec points = create_vec(sizeof(point), 512);
  int height = -1, width = -1;
  for (int i = 0; i < file_size; i++) {
    if (file[i] != '#' && file[i] != '.' && width == -1) {
      width = i;
      height = file_size / (i + 1);
    }
    if (file[i] == '#') {
      point pt;
      if (width == -1) {
        pt.x = 0;
        pt.y = i;
      } else {
        pt.x = i / (width + 1);
        pt.y = i - (pt.x * (width + 1));
      }
      add_item(&points, &pt);
    }
  }

  int pt1 = 0, pt2 = 0;
  for (int i = 0; i < points.current_size; i++) {
    for (int j = i + 1; j < points.current_size; j++) {
      point *pt_a = access(&points, i), *pt_b = access(&points, j);
      if (pt_b->y <= pt_a->y)
        continue;

      point diff;
      diff.x = (pt_b->x - pt_a->x);
      diff.y = (pt_b->y - pt_a->y);
      point test_1, test_2;
      test_1.x = pt_a->x + diff.y;
      test_1.y = pt_a->y - diff.x;
      test_2.x = pt_b->x + diff.y;
      test_2.y = pt_b->y - diff.x;
      if (test_1.x < 0 || test_1.y < 0 || test_1.x >= height ||
          test_1.y >= width || test_2.x < 0 || test_2.y < 0 ||
          test_2.x >= height || test_2.y >= width)
        continue;
      if (file[test_1.x * (width + 1) + test_1.y] == '#' &&
          file[test_2.x * (width + 1) + test_2.y] == '#') {
        pt2++;
        if (pt_a->x == pt_b->x)
          pt1++;
      }
    }
  }
  outputs[0] = pt1;
  outputs[1] = pt2;
}

int main() { eval(solve); }
