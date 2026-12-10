#include <stdio.h>
#include <stdlib.h>
#include <time.h>

static inline void read(char **file, int *size) {
  FILE *in = fopen("input.txt", "r");

  fseek(in, 0L, SEEK_END);
  *size = ftell(in);
  rewind(in);

  *file = (char *)malloc(*size * sizeof(char));
  fread(*file, sizeof(char), *size, in);
}

static inline void eval(void solve(char *, int, int *)) {
  char *file;
  int size;
  read(&file, &size);
  struct timespec start, finish;
  int outs[2];
  clock_gettime(CLOCK_MONOTONIC, &start);
  solve(file, size, outs);
  clock_gettime(CLOCK_MONOTONIC, &finish);

  printf("part 1: %d, part 2: %d\n", outs[0], outs[1]);
  printf("time: %f us\n", ((finish.tv_sec * 1000000000ll + finish.tv_nsec) -
                           (start.tv_sec * 1000000000ll + start.tv_nsec)) /
                              1000.0);
}

static inline void eval_d6(void solve(char *, int, int *)) {
  char *file;
  int size;
  read(&file, &size);
  struct timespec start, finish;
  int outs[3];
  clock_gettime(CLOCK_MONOTONIC, &start);
  solve(file, size, outs);
  clock_gettime(CLOCK_MONOTONIC, &finish);

  printf("part 1: %d, part 2: %d,%d\n", outs[0], outs[1], outs[2]);
  printf("time: %f us\n", ((finish.tv_sec * 1000000000ll + finish.tv_nsec) -
                           (start.tv_sec * 1000000000ll + start.tv_nsec)) /
                              1000.0);
}

static inline void eval_d8(void solve(char *, int, char[2][1024])) {
  char *file;
  int size;
  read(&file, &size);
  struct timespec start, finish;
  char outs[2][1024];
  clock_gettime(CLOCK_MONOTONIC, &start);
  solve(file, size, outs);
  clock_gettime(CLOCK_MONOTONIC, &finish);

  printf("part 1: %s, part 2: %s\n", outs[0], outs[1]);
  printf("time: %f us\n", ((finish.tv_sec * 1000000000ll + finish.tv_nsec) -
                           (start.tv_sec * 1000000000ll + start.tv_nsec)) /
                              1000.0);
}
