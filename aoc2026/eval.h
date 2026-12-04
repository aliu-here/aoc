#include <stdio.h>
#include <stdlib.h>
#include <time.h>

void eval(void solve(char *, int, int *)) {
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
  printf("time: %f us\n", ((finish.tv_sec * 1000000000ll + finish.tv_nsec) -
                           (start.tv_sec * 1000000000ll + start.tv_nsec)) /
                              1000.0);
}
