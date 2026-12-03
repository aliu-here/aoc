#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

void solve(char *file, int filesize, int *outputs) {
  int counts[1000];

  char skip_max[1000], skip_min[1000];
  for (int i = 0; i < 1000; i++) {
    counts[i] = 0;
    skip_max[i] = 0;
    skip_min[i] = 0;
  }
  int start = 0;
  for (int i = 0; i < filesize; i++) {
    if (file[i] == '\n') {
      file[i] = 0; // what
      counts[atoi(file + start)]++;
      start = i + 1;
    }
  }

  int maxes[4] = {filesize, 0, 0, 0},
      mins[4] = {1, filesize, filesize, filesize}, max_idxs[3], min_idxs[3];
  for (int run_num = 1; run_num <= 3; run_num++) {
    for (int i = 0; i < 1000; i++) {
      if (counts[i] > maxes[run_num] && counts[i] <= maxes[run_num - 1] &&
          !skip_max[i]) {
        maxes[run_num] = counts[i];
        max_idxs[run_num - 1] = i;
      }
      if (counts[i] < mins[run_num] && counts[i] >= mins[run_num - 1] &&
          !skip_min[i]) {
        mins[run_num] = counts[i];
        min_idxs[run_num - 1] = i;
      }
    }
    skip_max[max_idxs[run_num - 1]] = 1;
    skip_min[min_idxs[run_num - 1]] = 1;
  }

  outputs[0] = max_idxs[0] * max_idxs[1] * max_idxs[2];
  outputs[1] = min_idxs[0] * min_idxs[1] * min_idxs[2];
}

int main() {
  FILE *in = fopen("input.txt", "r");
  int outs[2];

  fseek(in, 0L, SEEK_END);
  int size = ftell(in);
  rewind(in);

  char *file_contents = (char *)malloc(size * sizeof(char));
  fread(file_contents, sizeof(char), size, in);

  struct timespec start, finish;
  clock_gettime(CLOCK_MONOTONIC, &start);
  solve(file_contents, size, outs);
  clock_gettime(CLOCK_MONOTONIC, &finish);

  printf("part 1: %d, part 2: %d\n", outs[0], outs[1]);
  printf("time: %f us\n", (finish.tv_nsec - start.tv_nsec) / 1000.0);
}
